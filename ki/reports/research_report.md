# KI-Research-Report – 24 Märkte (Tageskerzen)
Erstellt: 2026-12-13T05:08:06+00:00  |  Daten: kraken+yahoo  |  Zeitraum: 2021-11-25 – 2026-12-12
Out-of-Sample ab: 2023-09-07  |  Getestete Hypothesen: 10 (Bonferroni-korrigiert)
Depot je Strategie: 24 Teildepots à 100 € (wie die MA-Bots)

| ID | Strategie | Trades | Depot | PF | Sharpe | MaxDD | 2x Kosten PF | p (korr.) | Urteil |
|---|---|---|---|---|---|---|---|---|---|
| S001 | EMA Trend Following | 232 | -0.0% | 1.00 | 0.01 | 3.5% | 0.77 | 1.000 | NO_EDGE |
| S002 | RSI Mean Reversion | 22 | -0.1% | 0.88 | -0.14 | 0.5% | 0.64 | 1.000 | INSUFFICIENT |
| S003 | Donchian Volatility Breakout | 113 | +0.2% | 1.04 | 0.06 | 2.7% | 0.81 | 1.000 | UNCLEAR |
| S004 | Momentum + Volume Confirmation | 222 | +0.5% | 1.06 | 0.08 | 4.8% | 0.83 | 1.000 | UNCLEAR |
| S005 | Liquidity Sweep / Stop Hunt Reversal (SMC) | 250 | -6.6% | 0.57 | -1.32 | 7.5% | 0.43 | 1.000 | NO_EDGE |
| S006 | Bollinger Band Mean Reversion | 173 | -1.5% | 0.71 | -0.62 | 2.1% | 0.52 | 1.000 | NO_EDGE |
| S007 | Time-Series Momentum (vol-gefiltert) | 320 | -1.9% | 0.77 | -0.33 | 4.1% | 0.59 | 1.000 | NO_EDGE |
| S008 | ML Logistic Regression | 159 | -0.4% | 0.85 | -0.20 | 1.4% | 0.58 | 1.000 | NO_EDGE |
| S009 | ML Gradient Boosting | 394 | -1.9% | 0.72 | -0.71 | 2.4% | 0.42 | 1.000 | NO_EDGE |
| HYBRID | Hybrid (Regime-Auswahl) | 0 | +0.0% | 0.00 | 0.00 | 0.0% | 0.00 | 1.000 | INSUFFICIENT |

Buy & Hold (alle Märkte, gleicher Zeitraum): -26.1%, MaxDD 39.2%

## Begründungen
- **S001**: Out-of-Sample nicht profitabel (PF 1.00) – kein Vorteil nachweisbar.
- **S002**: Nur 22 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.
- **S003**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S004**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S005**: Out-of-Sample nicht profitabel (PF 0.57) – kein Vorteil nachweisbar.
- **S006**: Out-of-Sample nicht profitabel (PF 0.71) – kein Vorteil nachweisbar.
- **S007**: Out-of-Sample nicht profitabel (PF 0.77) – kein Vorteil nachweisbar.
- **S008**: Out-of-Sample nicht profitabel (PF 0.85) – kein Vorteil nachweisbar.
- **S009**: Out-of-Sample nicht profitabel (PF 0.72) – kein Vorteil nachweisbar.
- **HYBRID**: Nur 0 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.

**Hinweis:** Vergangene Ergebnisse garantieren nichts. EDGE_PLAUSIBLE heißt nur: weiter im Paper-Trading beobachten.