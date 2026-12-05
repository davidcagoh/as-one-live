# Semantic Dyads: glove (exact)

Semantic trajectory style remains exploratory unless every
preregistered promotion condition passes.

## Coverage

| Population | Games | Complete | Excluded OOV | Round coverage |
|---|---:|---:|---:|---:|
| deepseek-bridge | 87 | 84 | 3 | 94.3% |
| human-bot | 193 | 179 | 14 | 88.6% |
| human-human | 87 | 79 | 8 | 86.7% |
| pilot-bridge-bridge | 96 | 96 | 0 | 100.0% |
| pilot-bridge-mirror | 96 | 96 | 0 | 100.0% |
| pilot-mirror-bridge | 96 | 96 | 0 | 100.0% |

## Primary descriptive contrast

| Type | Baseline - contrast | n | Difference | 95% CI |
|---|---|---:|---:|---:|
| independent | human-human - deepseek-bridge | 30 | 0.1036 | [-0.2418, 0.5304] |
| independent | human-human - human-bot | 30 | 0.2369 | [-0.0057, 0.6210] |
| independent | human-human - pilot-bridge-bridge | 30 | 0.2397 | [-0.0212, 0.6288] |
| independent | human-human - pilot-bridge-mirror | 30 | 0.2148 | [-0.0346, 0.6046] |
| independent | human-human - pilot-mirror-bridge | 30 | 0.2346 | [-0.0233, 0.6162] |
| paired | pilot-bridge-bridge - pilot-mirror-bridge | 11 | 0.0086 | [-0.0943, 0.1037] |
| paired | pilot-bridge-bridge - pilot-bridge-mirror | 10 | -0.0861 | [-0.1933, 0.0318] |
| paired | pilot-mirror-bridge - pilot-bridge-mirror | 12 | -0.1120 | [-0.2260, -0.0067] |

## Match-length strata

| Population | Transitions | n | Mean | Median |
|---|---:|---:|---:|---:|
| deepseek-bridge | 3-4 | 7 | 0.8397 | 0.8587 |
| deepseek-bridge | 5-8 | 2 | 0.9461 | 0.9461 |
| human-bot | 3-4 | 25 | 0.6880 | 0.6510 |
| human-bot | 5-8 | 38 | 0.7403 | 0.7163 |
| human-bot | 9-16 | 40 | 0.7468 | 0.7536 |
| human-human | 3-4 | 8 | 0.7217 | 0.7995 |
| human-human | 5-8 | 15 | 1.1491 | 0.9541 |
| human-human | 9-16 | 7 | 0.8571 | 0.8684 |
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
