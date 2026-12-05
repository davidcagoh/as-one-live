# Whole-Path Metric Qualification

Qualified: **FAIL**

| Check | Measurement | Threshold | Pass |
|---|---:|---:|---|
| Noise-free area effect | 0.4375 | >= 0.20 | True |
| Noisy area effect | 0.4381 | >= 0.15 | True |
| Length effect range | 0.0968 | <= 0.10 | True |
| Gradual area vs length correlation | -0.4651 | abs <= 0.20 | False |
| Abrupt-vs-gradual AUC | 1.0000 | >= 0.80 | True |
| Largest-drop AUC | 0.9999 | >= 0.75 | True |
| Path-efficiency AUC | 0.9651 | >= 0.75 | True |
| Power for 0.10 difference | 1.0000 | >= 0.80 | True |

Seed: `20251205`. Samples per scenario: 2000.
