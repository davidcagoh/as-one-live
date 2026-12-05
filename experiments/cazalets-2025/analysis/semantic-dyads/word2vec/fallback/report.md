# Semantic Dyads: word2vec (fallback)

Semantic trajectory style remains exploratory unless every
preregistered promotion condition passes.

## Coverage

| Population | Games | Complete | Excluded OOV | Round coverage |
|---|---:|---:|---:|---:|
| deepseek-bridge | 87 | 86 | 1 | 96.1% |
| human-bot | 193 | 164 | 29 | 77.0% |
| human-human | 87 | 79 | 8 | 80.5% |
| pilot-bridge-bridge | 96 | 96 | 0 | 100.0% |
| pilot-bridge-mirror | 96 | 96 | 0 | 100.0% |
| pilot-mirror-bridge | 96 | 96 | 0 | 100.0% |

## Primary descriptive contrast

| Type | Baseline - contrast | n | Difference | 95% CI |
|---|---|---:|---:|---:|
| independent | human-human - deepseek-bridge | 31 | 0.0586 | [-0.1549, 0.3003] |
| independent | human-human - human-bot | 31 | 0.0718 | [-0.0770, 0.2657] |
| independent | human-human - pilot-bridge-bridge | 31 | -0.0037 | [-0.1705, 0.2032] |
| independent | human-human - pilot-bridge-mirror | 31 | -0.0574 | [-0.2144, 0.1448] |
| independent | human-human - pilot-mirror-bridge | 31 | -0.0036 | [-0.1707, 0.2063] |
| paired | pilot-bridge-bridge - pilot-mirror-bridge | 11 | -0.0104 | [-0.0980, 0.0799] |
| paired | pilot-bridge-bridge - pilot-bridge-mirror | 10 | -0.0898 | [-0.1945, 0.0258] |
| paired | pilot-mirror-bridge - pilot-bridge-mirror | 12 | -0.1115 | [-0.1883, -0.0366] |

## Match-length strata

| Population | Transitions | n | Mean | Median |
|---|---:|---:|---:|---:|
| deepseek-bridge | 3-4 | 7 | 0.8025 | 0.9130 |
| deepseek-bridge | 5-8 | 2 | 0.9642 | 0.9642 |
| human-bot | 3-4 | 25 | 0.7920 | 0.8052 |
| human-bot | 5-8 | 39 | 0.8357 | 0.8337 |
| human-bot | 9-16 | 30 | 0.8392 | 0.8029 |
| human-human | 3-4 | 9 | 0.6873 | 0.6960 |
| human-human | 5-8 | 15 | 0.9922 | 0.9528 |
| human-human | 9-16 | 7 | 0.9626 | 0.8743 |
| pilot-bridge-bridge | 3-4 | 12 | 0.8967 | 0.9063 |
| pilot-bridge-bridge | 5-8 | 4 | 0.8740 | 0.9061 |
| pilot-bridge-mirror | 3-4 | 22 | 0.9447 | 0.9785 |
| pilot-bridge-mirror | 5-8 | 17 | 0.9214 | 0.9401 |
| pilot-bridge-mirror | 9-16 | 2 | 0.9179 | 0.9179 |
| pilot-mirror-bridge | 3-4 | 21 | 0.8634 | 0.8442 |
| pilot-mirror-bridge | 5-8 | 12 | 0.8804 | 0.8517 |
| pilot-mirror-bridge | 9-16 | 2 | 1.0905 | 1.0905 |

Bootstrap repetitions: 5000.
Seed: 20251205.
