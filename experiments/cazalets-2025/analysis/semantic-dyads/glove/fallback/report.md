# Semantic Dyads: glove (fallback)

Semantic trajectory style remains exploratory unless every
preregistered promotion condition passes.

## Coverage

| Population | Games | Complete | Excluded OOV | Round coverage |
|---|---:|---:|---:|---:|
| deepseek-bridge | 87 | 86 | 1 | 96.1% |
| human-bot | 193 | 185 | 8 | 93.2% |
| human-human | 87 | 85 | 2 | 96.0% |
| pilot-bridge-bridge | 96 | 96 | 0 | 100.0% |
| pilot-bridge-mirror | 96 | 96 | 0 | 100.0% |
| pilot-mirror-bridge | 96 | 96 | 0 | 100.0% |

## Primary descriptive contrast

| Type | Baseline - contrast | n | Difference | 95% CI |
|---|---|---:|---:|---:|
| independent | human-human - deepseek-bridge | 33 | 0.0721 | [-0.2665, 0.4721] |
| independent | human-human - human-bot | 33 | 0.1991 | [-0.0241, 0.5396] |
| independent | human-human - pilot-bridge-bridge | 33 | 0.2082 | [-0.0331, 0.5844] |
| independent | human-human - pilot-bridge-mirror | 33 | 0.1833 | [-0.0494, 0.5424] |
| independent | human-human - pilot-mirror-bridge | 33 | 0.2031 | [-0.0418, 0.5594] |
| paired | pilot-bridge-bridge - pilot-mirror-bridge | 11 | 0.0086 | [-0.0943, 0.1037] |
| paired | pilot-bridge-bridge - pilot-bridge-mirror | 10 | -0.0861 | [-0.1933, 0.0318] |
| paired | pilot-mirror-bridge - pilot-bridge-mirror | 12 | -0.1120 | [-0.2260, -0.0067] |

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
| pilot-bridge-bridge | 3-4 | 12 | 0.7875 | 0.8217 |
| pilot-bridge-bridge | 5-8 | 4 | 0.5780 | 0.5588 |
| pilot-bridge-mirror | 3-4 | 22 | 0.7696 | 0.7794 |
| pilot-bridge-mirror | 5-8 | 17 | 0.7087 | 0.6589 |
| pilot-bridge-mirror | 9-16 | 2 | 0.6632 | 0.6632 |
| pilot-mirror-bridge | 3-4 | 21 | 0.7211 | 0.6267 |
| pilot-mirror-bridge | 5-8 | 12 | 0.7397 | 0.7042 |
| pilot-mirror-bridge | 9-16 | 2 | 0.8942 | 0.8942 |

Bootstrap repetitions: 5000.
Seed: 20251205.
