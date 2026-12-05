# Semantic Dyads: minilm (exact)

Semantic trajectory style remains exploratory unless every
preregistered promotion condition passes.

## Coverage

| Population | Games | Complete | Excluded OOV | Round coverage |
|---|---:|---:|---:|---:|
| deepseek-bridge | 87 | 87 | 0 | 100.0% |
| human-bot | 193 | 193 | 0 | 100.0% |
| human-human | 87 | 87 | 0 | 100.0% |
| pilot-bridge-bridge | 96 | 96 | 0 | 100.0% |
| pilot-bridge-mirror | 96 | 96 | 0 | 100.0% |
| pilot-mirror-bridge | 96 | 96 | 0 | 100.0% |

## Primary descriptive contrast

| Type | Baseline - contrast | n | Difference | 95% CI |
|---|---|---:|---:|---:|
| independent | human-human - deepseek-bridge | 34 | 0.1405 | [-0.0203, 0.3161] |
| independent | human-human - human-bot | 34 | 0.1343 | [0.0431, 0.2288] |
| independent | human-human - pilot-bridge-bridge | 34 | 0.1239 | [0.0162, 0.2354] |
| independent | human-human - pilot-bridge-mirror | 34 | 0.0877 | [-0.0083, 0.1889] |
| independent | human-human - pilot-mirror-bridge | 34 | 0.0586 | [-0.0430, 0.1656] |
| paired | pilot-bridge-bridge - pilot-mirror-bridge | 11 | -0.0351 | [-0.1142, 0.0344] |
| paired | pilot-bridge-bridge - pilot-bridge-mirror | 10 | -0.0601 | [-0.1488, 0.0356] |
| paired | pilot-mirror-bridge - pilot-bridge-mirror | 12 | -0.0072 | [-0.1023, 0.0817] |

## Match-length strata

| Population | Transitions | n | Mean | Median |
|---|---:|---:|---:|---:|
| deepseek-bridge | 3-4 | 7 | 0.8543 | 0.9475 |
| deepseek-bridge | 5-8 | 3 | 0.7413 | 0.8247 |
| human-bot | 3-4 | 25 | 0.7479 | 0.7930 |
| human-bot | 5-8 | 39 | 0.8614 | 0.8878 |
| human-bot | 9-16 | 42 | 0.8409 | 0.8258 |
| human-human | 3-4 | 9 | 0.9192 | 0.8971 |
| human-human | 5-8 | 17 | 0.9879 | 0.9511 |
| human-human | 9-16 | 8 | 0.9502 | 0.9389 |
| pilot-bridge-bridge | 3-4 | 12 | 0.8146 | 0.7782 |
| pilot-bridge-bridge | 5-8 | 4 | 0.8356 | 0.8187 |
| pilot-bridge-mirror | 3-4 | 22 | 0.8954 | 0.9203 |
| pilot-bridge-mirror | 5-8 | 17 | 0.8309 | 0.8754 |
| pilot-bridge-mirror | 9-16 | 2 | 0.8479 | 0.8479 |
| pilot-mirror-bridge | 3-4 | 21 | 0.8503 | 0.8712 |
| pilot-mirror-bridge | 5-8 | 12 | 0.9000 | 0.8767 |
| pilot-mirror-bridge | 9-16 | 2 | 1.0548 | 1.0548 |

Bootstrap repetitions: 5000.
Seed: 20251205.
