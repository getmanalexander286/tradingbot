# KI-Research-Report – 24 Märkte (Tageskerzen)
Erstellt: 2026-12-06T04:14:46+00:00  |  Daten: kraken+yahoo  |  Zeitraum: 2021-11-25 – 2026-12-05
Out-of-Sample ab: 2023-09-06  |  Getestete Hypothesen: 10 (Bonferroni-korrigiert)
Depot je Strategie: 24 Teildepots à 100 € (wie die MA-Bots)

| ID | Strategie | Trades | Depot | PF | Sharpe | MaxDD | 2x Kosten PF | p (korr.) | Urteil |
|---|---|---|---|---|---|---|---|---|---|
| S001 | EMA Trend Following | 230 | +0.2% | 1.03 | 0.04 | 3.4% | 0.79 | 1.000 | UNCLEAR |
| S002 | RSI Mean Reversion | 22 | -0.1% | 0.93 | -0.08 | 0.5% | 0.68 | 1.000 | INSUFFICIENT |
| S003 | Donchian Volatility Breakout | 114 | +0.2% | 1.04 | 0.06 | 2.7% | 0.81 | 1.000 | UNCLEAR |
| S004 | Momentum + Volume Confirmation | 223 | +0.5% | 1.06 | 0.08 | 4.8% | 0.83 | 1.000 | UNCLEAR |
| S005 | Liquidity Sweep / Stop Hunt Reversal (SMC) | 246 | -6.6% | 0.56 | -1.34 | 7.4% | 0.43 | 1.000 | NO_EDGE |
| S006 | Bollinger Band Mean Reversion | 173 | -1.8% | 0.66 | -0.78 | 2.1% | 0.48 | 1.000 | NO_EDGE |
| S007 | Time-Series Momentum (vol-gefiltert) | 319 | -1.7% | 0.79 | -0.29 | 4.0% | 0.61 | 1.000 | NO_EDGE |
| S008 | ML Logistic Regression | 158 | -0.3% | 0.87 | -0.17 | 1.4% | 0.59 | 1.000 | NO_EDGE |
| S009 | ML Gradient Boosting | 312 | -2.5% | 0.58 | -1.00 | 2.6% | 0.36 | 1.000 | NO_EDGE |
| HYBRID | Hybrid (Regime-Auswahl) | 0 | +0.0% | 0.00 | 0.00 | 0.0% | 0.00 | 1.000 | INSUFFICIENT |

Buy & Hold (alle Märkte, gleicher Zeitraum): -26.1%, MaxDD 39.2%

## Begründungen
- **S001**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S002**: Nur 22 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.
- **S003**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S004**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S005**: Out-of-Sample nicht profitabel (PF 0.56) – kein Vorteil nachweisbar.
- **S006**: Out-of-Sample nicht profitabel (PF 0.66) – kein Vorteil nachweisbar.
- **S007**: Out-of-Sample nicht profitabel (PF 0.79) – kein Vorteil nachweisbar.
- **S008**: Out-of-Sample nicht profitabel (PF 0.87) – kein Vorteil nachweisbar.
- **S009**: Out-of-Sample nicht profitabel (PF 0.58) – kein Vorteil nachweisbar.
- **HYBRID**: Nur 0 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.

**Hinweis:** Vergangene Ergebnisse garantieren nichts. EDGE_PLAUSIBLE heißt nur: weiter im Paper-Trading beobachten.