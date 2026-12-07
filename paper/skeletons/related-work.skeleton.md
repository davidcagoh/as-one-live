# Related Work Skeleton

## Critical-path positioning

| DAG node | External coverage | Required positioning |
|---|---|---|
| `def:as-one` | `SRC-PROTOCOL` | Define the benchmark task |
| `def:path-eff` | `SRC-PREREG`; `SRC-PATH-CODE` | Distinguish path shape from timing |
| `assume:embedding` | `SRC-PREREG` | State representation dependence |
| `claim:c1-speed` | No locked external analogue | Compare with human-versus-model synchronization findings |
| `claim:c1-mixed` | No locked external analogue | Situate mixed-policy convergence |
| `claim:c2` | No locked external analogue | State the narrow trajectory-shape contribution |

## Citation-role table

| Role | Citation key | Claim supported | Status |
|---|---|---|---|
| Human benchmark | `cazalets2025human` | Human-synchronization study context | Bibliography present |
| Word-association benchmark | `cazalets2025benchmark` | As One task lineage | Bibliography present |
| Source implementation | `finebouche2025word` | Human data and protocol source | Bibliography present |
| JEPA context | Pending | Training-objective comparison | Unresolved |
| Platonic Representation Hypothesis | Pending | Representation-convergence framing | Unresolved |

## Gap statements

| Gap node | Evidence state |
|---|---|
| C1 confirmatory behavioral test | Missing; current evidence exploratory |
| C2 beyond GLM fixed-start self-play | Not supported |
| C2 Wu-Palmer robustness | `question:wup`; no human-containing analysis |
| C2 free-association robustness | `question:free-association`; no artifact |
| JEPA comparison | `question:jepa-prh`; no implementation |
| Direct semantic-world test | `question:semantic-world`; absent |

## Attribution limits

| Do not attribute | Reason |
|---|---|
| Universal LLM superiority | `lim:generalization` |
| Universal semantic ranking | `lim:generalization` |
| General path-efficiency effect across models | `claim:c2` |
| Confirmed mechanism | `mechanism:correlated-guesses` |
| Tested PRH implication | `question:jepa-prh` |
| Wu-Palmer or free-association confirmation | `EQ-D4`, `EQ-D5` |
