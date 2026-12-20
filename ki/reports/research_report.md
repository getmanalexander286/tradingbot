# KI-Research-Report – 24 Märkte (Tageskerzen)
Erstellt: 2026-12-20T03:54:42+00:00  |  Daten: kraken+yahoo  |  Zeitraum: 2021-11-25 – 2026-12-19
Out-of-Sample ab: 2023-09-09  |  Getestete Hypothesen: 10 (Bonferroni-korrigiert)
Depot je Strategie: 24 Teildepots à 100 € (wie die MA-Bots)

| ID | Strategie | Trades | Depot | PF | Sharpe | MaxDD | 2x Kosten PF | p (korr.) | Urteil |
|---|---|---|---|---|---|---|---|---|---|
| S001 | EMA Trend Following | 231 | +0.1% | 1.02 | 0.03 | 3.6% | 0.79 | 1.000 | UNCLEAR |
| S002 | RSI Mean Reversion | 23 | -0.0% | 0.97 | -0.03 | 0.5% | 0.71 | 1.000 | INSUFFICIENT |
| S003 | Donchian Volatility Breakout | 112 | +0.4% | 1.06 | 0.08 | 2.7% | 0.83 | 1.000 | UNCLEAR |
| S004 | Momentum + Volume Confirmation | 222 | +0.5% | 1.06 | 0.07 | 4.8% | 0.83 | 1.000 | UNCLEAR |
| S005 | Liquidity Sweep / Stop Hunt Reversal (SMC) | 252 | -6.6% | 0.57 | -1.31 | 7.5% | 0.43 | 1.000 | NO_EDGE |
| S006 | Bollinger Band Mean Reversion | 175 | -1.2% | 0.76 | -0.49 | 2.1% | 0.56 | 1.000 | NO_EDGE |
| S007 | Time-Series Momentum (vol-gefiltert) | 318 | -1.7% | 0.78 | -0.30 | 4.2% | 0.60 | 1.000 | NO_EDGE |
| S008 | ML Logistic Regression | 159 | -0.4% | 0.86 | -0.18 | 1.4% | 0.58 | 1.000 | NO_EDGE |
| S009 | ML Gradient Boosting | 370 | -1.7% | 0.73 | -0.67 | 2.2% | 0.43 | 1.000 | NO_EDGE |
| HYBRID | Hybrid (Regime-Auswahl) | 0 | +0.0% | 0.00 | 0.00 | 0.0% | 0.00 | 1.000 | INSUFFICIENT |

Buy & Hold (alle Märkte, gleicher Zeitraum): -23.7%, MaxDD 39.1%

## Begründungen
- **S001**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S002**: Nur 23 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.
- **S003**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S004**: Leicht positiv, aber nicht signifikant (p=1.00), bricht bei doppelten Kosten ein, Profit Factor zu knapp – kann Zufall sein.
- **S005**: Out-of-Sample nicht profitabel (PF 0.57) – kein Vorteil nachweisbar.
- **S006**: Out-of-Sample nicht profitabel (PF 0.76) – kein Vorteil nachweisbar.
- **S007**: Out-of-Sample nicht profitabel (PF 0.78) – kein Vorteil nachweisbar.
- **S008**: Out-of-Sample nicht profitabel (PF 0.86) – kein Vorteil nachweisbar.
- **S009**: Out-of-Sample nicht profitabel (PF 0.73) – kein Vorteil nachweisbar.
- **HYBRID**: Nur 0 Out-of-Sample-Trades (< 50) – zu wenig Evidenz für ein Urteil.

**Hinweis:** Vergangene Ergebnisse garantieren nichts. EDGE_PLAUSIBLE heißt nur: weiter im Paper-Trading beobachten.