# Abstract Skeleton

| Slot | DAG nodes | Status | Fact |
|---|---|---|---|
| Probe | `def:as-one`, `question:semantic-world` | open-gap | As One is a behavioral semantic-convergence probe |
| Question | `question:semantic-world` | open-gap | Human versus model convergence speed and directness |
| C1 headline | `claim:c1-speed` | provisional | Tested model dyads match more often and sooner; exploratory |
| C1 fixed-start fact | `evidence:human-fixed`, `evidence:glm-fixed` | locked evidence | Human `73.5%`; corrected model arms `98.8%-100%` |
| C1 timing fact | `evidence:free-choice` | locked evidence | Human capped mean `7.64`; model arms `1.79-4.39` |
| C1 boundary | `claim:c1-mixed` | provisional | Mixed model dyads can take more rounds than self-play |
| C2 headline | `claim:c2` | locked | GLM-5.3 fixed-start self-play exceeds matched human path efficiency |
| C2 gate | `evidence:glm-qualify` | locked | Qualifying GLM games: `50/49/55` |
| C2 exact values | `evidence:c2-reported`, `evidence:c2-recalc` | needs-reverification | Do not draft exact intervals yet |
| Interpretation | `interpretation:shape` | provisional | Consistent with a convergence-shape difference |
| Generalization boundary | `lim:generalization` | locked | No general LLM superiority or universal ranking |

## Allowed quantitative slots

| Quantity | Value | Node | Permission |
|---|---|---|---|
| Human fixed-start match rate | `61/83 = 73.5%` | `evidence:human-fixed` | Use with nonidentical-start qualifier |
| Corrected fixed-start model match range | `98.8%-100%` | `evidence:mixed-fixed`, `evidence:glm-fixed` | Use with model-arm qualifier |
| Human free-choice capped mean | `7.64` rounds | `evidence:free-choice` | Use as exploratory comparison |
| Free-choice model capped mean range | `1.79-4.39` rounds | `evidence:free-choice` | Use as exploratory comparison |
| C2 exact effects and intervals | Pending | `evidence:c2-reported`, `evidence:c2-recalc` | No prose until reconciled |

## Exclusions

| Excluded statement | Reason |
|---|---|
| General LLM superiority | `lim:generalization` |
| Universal model ranking | `lim:generalization` |
| All model dyads are faster than every human pair | `claim:c1-mixed` |
| C2 applies to every model or free choice | `claim:c2` |
| Models inhabit different semantic worlds | `question:semantic-world` |
| JEPA or PRH is established | `question:jepa-prh` |
| Wu-Palmer robustness holds | `question:wup`, `EQ-D4` |
| Free-association robustness holds | `question:free-association`, `EQ-D5` |
