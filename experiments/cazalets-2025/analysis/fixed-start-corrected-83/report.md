# Corrected Fixed-Start Analysis

Status: exploratory. This report reuses archived checkpoints and makes no model calls.

The fixed-start comparison excludes all four identical observed starts. The original 87-game source file remains unchanged.

## Outcomes

| Arm | Games | Units | Raw full-panel matches | Compatible matches | Mean total rounds |
|---|---:|---:|---:|---:|---:|
| sol_self | 83 | 249 | 261/261 | 249 | 2.2811 |
| sol_a_mixed | 83 | 249 | 255/255 | 249 | 4.4859 |
| deepseek_a_mixed | 83 | 249 | 254/255 | 249 | 4.4016 |

## Paired comparisons

| Comparison | Pairs | Mean difference | 95% bootstrap CI |
|---|---:|---:|---:|
| Mixed minus Sol self | 83 | 2.1627 | [1.8112, 2.5201] |
| Sol-A minus DeepSeek-A | 83 | 0.0843 | [-0.3655, 0.5462] |

Mixed play was slower on 72 pairs, equal on 10, and faster on 1.

## Human context

Among 83 nonidentical human starts, 61 reached the source win condition within 16 total rounds (73.5%).

## Limits

- Archived records originally allowed 16 submitted moves; corrected totals project a match at submission 16 to a draw at the source cap.
- Three repetitions estimate stochasticity but are not independent source pairs.
- The cross-model panel remains exploratory.
