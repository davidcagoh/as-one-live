# Introduction Skeleton

| Order | DAG node | Role | Fact / dependency |
|---:|---|---|---|
| 1 | `def:as-one` | Definition | Same-word simultaneous convergence under shared rules |
| 2 | `def:init` | Design distinction | Fixed starts versus free choice |
| 3 | `def:match` | C1 estimand | Match within `16`; capped timing |
| 4 | `evidence:human-fixed` | C1 baseline | `61/83`, `73.5%` |
| 5 | `evidence:free-choice` | C1 timing | Human `7.64`; models `1.79-4.39` |
| 6 | `evidence:glm-fixed` | C1 replication | GLM self `2.98`; mixed `3.71-4.44` |
| 7 | `claim:c1-speed` | Headline 1 | More often and sooner; exploratory |
| 8 | `claim:c1-mixed` | Headline boundary | Mixed dyads can be slower |
| 9 | `def:path-eff` | C2 estimand | Net reduction divided by total variation |
| 10 | `assume:qualify` | C2 selection | Matched games, at least `4` rounds |
| 11 | `evidence:glm-qualify` | C2 gate | `50/49/55` qualifying GLM games |
| 12 | `claim:c2` | Headline 2 | Narrow GLM fixed-start result |
| 13 | `interpretation:shape` | Interpretation slot | Shape-consistency only |

## Figure slots

| Figure | DAG node | Data status | Asset status |
|---|---|---|---|
| Cumulative fixed-start convergence | `artifact:fig1` | C1 evidence available | Not generated |
| Path-efficiency explainer | `artifact:fig2` | Selected trajectories available | Not generated |
| Ten-population dot plot | `artifact:fig3` | Raw trajectory coverage available | Not generated |

## Citation slots

| Slot | Citation key | State |
|---|---|---|
| Human baseline and benchmark | `cazalets2025human`, `cazalets2025benchmark` | Present in bibliography |
| Human source implementation | `finebouche2025word` | Present in bibliography |
| JEPA comparison | Pending | No bibliography key |
| Platonic Representation Hypothesis | Pending | No bibliography key |

## Prohibited movements

| Movement | DAG reason |
|---|---|
| Merge C1 exploratory status with C2 supported status | Different claim gates |
| Treat fixed-start and free-choice arms as interchangeable | `def:init` |
| Convert C1 into confirmatory evidence | `claim:c1-speed`, `claim:c1-mixed` |
| Generalize C2 beyond GLM fixed-start self-play | `claim:c2` |
| State exact C2 intervals | `evidence:c2-*` unresolved |
| Claim mechanism or semantic-world difference | `mechanism:correlated-guesses`, `question:semantic-world` |
