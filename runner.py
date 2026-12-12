"""
Dauerläufer: prüft im Minutentakt statt einmal pro Durchlauf.

Hintergrund: Der Zeitplan von GitHub ist unzuverlaessig - eingestellte
5 Minuten wurden in der Praxis zu durchschnittlich 76 Minuten. Statt auf
viele kurze Durchlaeufe zu warten, laeuft hier ein einziger Auftrag mehrere
Stunden und prueft darin selbst alle TAKT_SEKUNDEN.

Damit das in die Laufzeit passt, werden die Kerzen nicht jedes Mal neu
geholt: Tageskerzen aendern sich einmal am Tag, 2-Minuten-Kerzen alle zwei
Minuten. Jedes Zeitfenster hat deshalb seinen eigenen Auffrisch-Abstand.

Der Stand wird regelmaessig committet, damit nichts verloren geht, wenn
GitHub den Auftrag abbricht.
"""

import ccxt
import json
import os
import subprocess
import sys
import time
import yaml
from datetime import datetime, timezone

import marktdaten
import trader
import build_dashboard

ORDNER = os.path.dirname(os.path.abspath(__file__))

# ---- Takt ----
TAKT_SEKUNDEN = 120          # wie oft entschieden wird
LAUFZEIT_MINUTEN = 330       # danach beendet sich der Auftrag selbst
COMMIT_MINUTEN = 10          # wie oft der Stand gesichert wird
VERLAUF_MINUTEN = 10         # wie oft ein Punkt fuer den Chart entsteht

# Wie oft die Kerzen eines Zeitfensters neu geholt werden (Sekunden)
AUFFRISCHEN = {'1d': 1800, '1h': 900, '15m': 300, '5m': 120, '2m': 120, '1m': 120}


def jetzt():
    return datetime.now(timezone.utc)


def ausgabe(text):
    print(f"[{jetzt():%H:%M:%S}] {text}", flush=True)


# ------------------------------------------------------------------ Kurse

class Kursspeicher:
    """Haelt die Kerzen im Speicher und holt je Zeitfenster nur so oft wie noetig."""

    def __init__(self, boerse, cfg, zeitfenster):
        self.boerse = boerse
        self.cfg = cfg
        self.zeitfenster = zeitfenster
        self.reihen = {}          # {symbol: {zf: [schlusskurse]}}
        self.stammdaten = {}      # {symbol: {'typ','name'}}
        self.geholt = {}          # {zf: zeitstempel}

    def faellig(self, zf):
        return time.time() - self.geholt.get(zf, 0) >= AUFFRISCHEN.get(zf, 300)

    def aktualisieren(self):
        faellige = [zf for zf in self.zeitfenster if self.faellig(zf)]
        if faellige:
            frisch = marktdaten.alles_holen(self.boerse, self.cfg, faellige)
            for symbol, d in frisch.items():
                self.stammdaten[symbol] = {'typ': d['typ'], 'name': d['name'],
                                           'alter_min': d['alter_min']}
                ziel = self.reihen.setdefault(symbol, {})
                for zf, werte in d['reihen'].items():
                    if werte:
                        ziel[zf] = werte
            for zf in faellige:
                self.geholt[zf] = time.time()
            ausgabe(f"Kerzen geholt: {', '.join(faellige)}")

        # Aktuelle Preise bei jedem Takt - eine einzige Anfrage
        preise = {}
        try:
            tickers = self.boerse.fetch_tickers(self.cfg['krypto'])
            for markt, t in tickers.items():
                if t.get('last') is not None:
                    preise[markt] = float(t['last'])
        except Exception as fehler:
            ausgabe(f"Preise nicht abrufbar: {fehler}")

        daten = {}
        for symbol, stamm in self.stammdaten.items():
            reihen = self.reihen.get(symbol, {})
            preis = preise.get(symbol)
            if preis is None:
                # Aktien: letzter Schlusskurs aus dem feinsten Zeitfenster
                for zf in ('1m', '2m', '5m', '15m', '1h', '1d'):
                    if reihen.get(zf):
                        preis = reihen[zf][-1]
                        break
            if preis is None:
                continue
            alter = 0.0 if symbol in preise else stamm['alter_min']
            daten[symbol] = {'preis': preis, 'typ': stamm['typ'],
                             'name': stamm['name'], 'reihen': reihen,
                             'alter_min': alter}
        return daten


# ------------------------------------------------------------------ Sichern

def sichern(meldung):
    befehle = [
        ['git', 'config', 'user.name', 'trading-bot'],
        ['git', 'config', 'user.email', 'bot@users.noreply.github.com'],
        ['git', 'add', 'state', 'docs'],
    ]
    for b in befehle:
        subprocess.run(b, cwd=ORDNER, check=False, capture_output=True)

    geaendert = subprocess.run(['git', 'diff', '--staged', '--quiet'],
                               cwd=ORDNER).returncode != 0
    if not geaendert:
        return True

    subprocess.run(['git', 'commit', '-m', meldung], cwd=ORDNER,
                   check=False, capture_output=True)
    for versuch in range(3):
        if subprocess.run(['git', 'push'], cwd=ORDNER,
                          capture_output=True).returncode == 0:
            ausgabe(f"gesichert: {meldung}")
            return True
        subprocess.run(['git', 'pull', '--rebase', '--autostash'],
                       cwd=ORDNER, check=False, capture_output=True)
        time.sleep(5)
    ausgabe("Sichern fehlgeschlagen")
    return False


# ------------------------------------------------------------------ Takt

def ein_takt(cfg, daten, symbole, verlauf_schreiben=True):
    zeitpunkt = jetzt()
    zeit = zeitpunkt.replace(microsecond=0).isoformat()

    uebersicht, alle_signale = {}, {}
    alle_meldungen = []

    for st in cfg['strategien']:
        zustand = trader.zustand_laden(st['kuerzel'], symbole, cfg['startkapital'])
        meldungen, gesamt, inv, signale = trader.strategie_durchlaufen(
            st, zustand, daten, cfg, zeit, zeitpunkt)
        trader.zustand_speichern(st['kuerzel'], zustand)
        if verlauf_schreiben:
            trader.verlauf_anhaengen(st['kuerzel'], zeit, gesamt, inv, len(symbole))

        uebersicht[st['kuerzel']] = {
            'name': st['name'], 'zeitfenster': st.get('zeitfenster', '1d'),
            'gesamtwert': gesamt, 'investiert': inv, 'meldungen': meldungen}
        alle_signale[st['kuerzel']] = signale
        alle_meldungen += [f"[{st['name']}] {m}" for m in meldungen]

    json.dump({
        'zeit': zeit, 'aktiv': cfg['aktiv'], 'anzahl_werte': len(symbole),
        'strategien': uebersicht, 'signale': alle_signale,
        'werte': {s: {'preis': round(daten[s]['preis'], 8), 'typ': daten[s]['typ'],
                      'name': daten[s]['name'],
                      'alter_min': round(daten[s]['alter_min'], 1)} for s in symbole},
    }, open(os.path.join(ORDNER, 'state', 'last_run.json'), 'w'),
        indent=2, sort_keys=True)

    build_dashboard.main()
    return uebersicht, alle_meldungen


def main():
    cfg = yaml.safe_load(open(os.path.join(ORDNER, 'config.yaml')))
    os.makedirs(os.path.join(ORDNER, 'state'), exist_ok=True)

    zeitfenster = sorted({st.get('zeitfenster', '1d') for st in cfg['strategien']}
                         | {st['trend_zeitfenster'] for st in cfg['strategien']
                            if st.get('trend_zeitfenster')})

    ausgabe(f"Start. Takt {TAKT_SEKUNDEN} s, Laufzeit {LAUFZEIT_MINUTEN} min, "
            f"Zeitfenster {', '.join(zeitfenster)}")

    boerse = ccxt.kraken({'enableRateLimit': True})
    boerse.load_markets()
    cfg['krypto'] = [m for m in cfg.get('krypto', []) if m in boerse.markets]

    speicher = Kursspeicher(boerse, cfg, zeitfenster)
    ende = time.time() + LAUFZEIT_MINUTEN * 60
    letztes_sichern = time.time()
    letzter_verlauf = 0.0
    takte = 0
    fehler = 0

    while time.time() < ende:
        beginn = time.time()
        try:
            daten = speicher.aktualisieren()
            if not daten:
                raise RuntimeError("keine Kursdaten")
            symbole = sorted(daten)
            verlauf_faellig = time.time() - letzter_verlauf > VERLAUF_MINUTEN * 60
            uebersicht, meldungen = ein_takt(cfg, daten, symbole, verlauf_faellig)
            if verlauf_faellig:
                letzter_verlauf = time.time()
            takte += 1
            fehler = 0

            for m in meldungen:
                ausgabe(f"  >> {m}")
            if takte % 10 == 0 or meldungen:
                stand = ' | '.join(f"{v['name'].split()[0]} {v['gesamtwert']:.0f}"
                                   for v in uebersicht.values())
                ausgabe(f"Takt {takte}: {stand}")

        except Exception as f:
            fehler += 1
            ausgabe(f"FEHLER ({fehler}): {f}")
            if fehler >= 10:
                ausgabe("Zehn Fehler hintereinander - Abbruch.")
                break
            time.sleep(30)

        if time.time() - letztes_sichern > COMMIT_MINUTEN * 60:
            sichern(f"Takte bis {jetzt():%Y-%m-%d %H:%M} UTC")
            letztes_sichern = time.time()

        rest = TAKT_SEKUNDEN - (time.time() - beginn)
        if rest > 0:
            time.sleep(rest)

    sichern(f"Abschluss {jetzt():%Y-%m-%d %H:%M} UTC")
    ausgabe(f"Fertig. {takte} Takte.")


if __name__ == '__main__':
    main()
