# Semantic Dyads: word2vec (exact)

Semantic trajectory style remains exploratory unless every
preregistered promotion condition passes.

## Coverage

| Population | Games | Complete | Excluded OOV | Round coverage |
|---|---:|---:|---:|---:|
| deepseek-bridge | 87 | 83 | 4 | 93.5% |
| human-bot | 193 | 159 | 34 | 73.3% |
| human-human | 87 | 74 | 13 | 74.7% |
| pilot-bridge-bridge | 96 | 96 | 0 | 100.0% |
| pilot-bridge-mirror | 96 | 96 | 0 | 100.0% |
| pilot-mirror-bridge | 96 | 96 | 0 | 100.0% |

## Primary descriptive contrast

| Type | Baseline - contrast | n | Difference | 95% CI |
|---|---|---:|---:|---:|
| independent | human-human - deepseek-bridge | 28 | 0.0872 | [-0.1323, 0.3498] |
| independent | human-human - human-bot | 28 | 0.1008 | [-0.0620, 0.3107] |
| independent | human-human - pilot-bridge-bridge | 28 | 0.0249 | [-0.1477, 0.2450] |
| independent | human-human - pilot-bridge-mirror | 28 | -0.0288 | [-0.1961, 0.1819] |
| independent | human-human - pilot-mirror-bridge | 28 | 0.0251 | [-0.1486, 0.2475] |
| paired | pilot-bridge-bridge - pilot-mirror-bridge | 11 | -0.0104 | [-0.0980, 0.0799] |
| paired | pilot-bridge-bridge - pilot-bridge-mirror | 10 | -0.0898 | [-0.1945, 0.0258] |
| paired | pilot-mirror-bridge - pilot-bridge-mirror | 12 | -0.1115 | [-0.1883, -0.0366] |

## Match-length strata

| Population | Transitions | n | Mean | Median |
|---|---:|---:|---:|---:|
| deepseek-bridge | 3-4 | 7 | 0.8025 | 0.9130 |
| deepseek-bridge | 5-8 | 2 | 0.9642 | 0.9642 |
| human-bot | 3-4 | 25 | 0.7920 | 0.8052 |
| human-bot | 5-8 | 38 | 0.8316 | 0.8284 |
| human-bot | 9-16 | 29 | 0.8442 | 0.8047 |
| human-human | 3-4 | 7 | 0.7335 | 0.6960 |
| human-human | 5-8 | 15 | 0.9922 | 0.9528 |
| human-human | 9-16 | 6 | 0.9835 | 0.9476 |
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
