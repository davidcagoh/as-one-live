# Semantic Dyads: glove (fallback)

Semantic trajectory style remains exploratory unless every
preregistered promotion condition passes.

## Coverage

| Population | Games | Complete | Excluded OOV | Round coverage |
|---|---:|---:|---:|---:|
| deepseek-bridge | 87 | 86 | 1 | 96.1% |
| human-bot | 193 | 185 | 8 | 93.2% |
| human-human | 87 | 85 | 2 | 96.0% |

## Primary descriptive contrast

| Contrast | Baseline n | Contrast n | Difference | 95% CI |
|---|---:|---:|---:|---:|
| human-human - deepseek-bridge | 33 | 9 | 0.0721 | [-0.2665, 0.4721] |
| human-human - human-bot | 33 | 105 | 0.1991 | [-0.0241, 0.5396] |

## Match-length strata

| Population | Transitions | n | Mean | Median |
|---|---:|---:|---:|---:|
| deepseek-bridge | 3-4 | 7 | 0.8397 | 0.8587 |
| deepseek-bridge | 5-8 | 2 | 0.9461 | 0.9461 |
| human-bot | 3-4 | 25 | 0.6880 | 0.6510 |
| human-bot | 5-8 | 39 | 0.7554 | 0.7227 |
| human-bot | 9-16 | 41 | 0.7480 | 0.7593 |
| human-human | 3-4 | 9 | 0.7021 | 0.7818 |
| human-human | 5-8 | 16 | 1.1178 | 0.9051 |
| human-human | 9-16 | 8 | 0.8333 | 0.8301 |

Bootstrap repetitions: 5000.
Seed: 20251205.
