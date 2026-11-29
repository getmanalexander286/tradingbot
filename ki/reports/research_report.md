# KI-Research-Report – 24 Märkte (Tageskerzen)
Erstellt: 2026-11-29T04:13:27+00:00  |  Daten: kraken+yahoo  |  Zeitraum: 2021-11-25 – 2026-11-28
Out-of-Sample ab: 2023-09-05  |  Getestete Hypothesen: 10 (Bonferroni-korrigiert)
Depot je Strategie: 24 Teildepots à 100 € (wie die MA-Bots)

| ID | Strategie | Trades | Depot | PF | Sharpe | MaxDD | 2x Kosten PF | p (korr.) | Urteil |
|---|---|---|---|---|---|---|---|---|---|
| S001 | EMA Trend Following | 228 | +0.3% | 1.04 | 0.06 | 3.4% | 0.81 | 1.000 | UNCLEAR |
| S002 | RSI Mean Reversion | 22 | +0.0% | 1.04 | 0.04 | 0.5% | 0.75 | 1.000 | INSUFFICIENT |
| S003 | Donchian Volatility Breakout | 115 | +0.1% | 1.02 | 0.04 | 2.7% | 0.79 | 1.000 | UNCLEAR |
| S004 | Momentum + Volume Confirmation | 222 | +0.5% | 1.06 | 0.08 | 4.8% | 0.83 | 1.000 | UNCLEAR |
| S005 | Liquidity Sweep / Stop Hunt Reversal (SMC) | 245 | -5.1% | 0.64 | -1.05 | 5.9% | 0.50 | 1.000 | NO_EDGE |
| S006 | Bollinger Band Mean Reversion | 156 | -1.3% | 0.72 | -0.60 | 1.7% | 0.53 | 1.000 | NO_EDGE |
| S007 | Time-Series Momentum (vol-gefiltert) | 320 | -1.7% | 0.79 | -0.30 | 4.0% | 0.61 | 1.000 | NO_EDGE |
| S008 | ML Logistic Regression | 148 | -0.3% | 0.90 | -0.12 | 1.4% | 0.62 | 1.000 | NO_EDGE |
| S009 | ML Gradient Boosting | 474 | -2.6% | 0.68 | -0.93 | 2.7% | 0.38 | 1.000 | NO_EDGE |
| HYBRID | Hybrid (Regime-Auswahl) | 0 | +0.0% | 0.00 | 0.00 | 0.0% | 0.00 | 1.000 | INSUFFICIENT |

Buy & Hold (alle Märkte, gleicher Zeitraum): -22.6%, MaxDD 39.4%

## Begründungen
- **S001**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S002**: Nur 22 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.
- **S003**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S004**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S005**: Out-of-Sample nicht profitabel (PF 0.64) – kein Vorteil nachweisbar.
- **S006**: Out-of-Sample nicht profitabel (PF 0.72) – kein Vorteil nachweisbar.
- **S007**: Out-of-Sample nicht profitabel (PF 0.79) – kein Vorteil nachweisbar.
- **S008**: Out-of-Sample nicht profitabel (PF 0.90) – kein Vorteil nachweisbar.
- **S009**: Out-of-Sample nicht profitabel (PF 0.68) – kein Vorteil nachweisbar.
- **HYBRID**: Nur 0 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.

**Hinweis:** Vergangene Ergebnisse garantieren nichts. EDGE_PLAUSIBLE heißt nur: weiter im Paper-Trading beobachten.