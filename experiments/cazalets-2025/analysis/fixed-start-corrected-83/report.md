# Corrected Fixed-Start Analysis

Status: exploratory. This report reuses archived checkpoints and makes no model calls.

The fixed-start comparison excludes all four identical observed starts. The original 87-game source file remains unchanged.

## Outcomes

| Arm | Games | Units | Raw full-panel matches | Compatible matches | Mean total rounds |
|---|---:|---:|---:|---:|---:|
| sol_self | 83 | 249 | 261/261 | 249 | 2.2811 |
| sol_a_mixed | 30 | 90 | 96/96 | 90 | 4.6556 |
| deepseek_a_mixed | 30 | 90 | 95/96 | 90 | 4.4111 |

## Paired comparisons

| Comparison | Pairs | Mean difference | 95% bootstrap CI |
|---|---:|---:|---:|
| Mixed minus Sol self | 30 | 2.2333 | [1.6667, 2.8167] |
| Sol-A minus DeepSeek-A | 30 | 0.2444 | [-0.4667, 0.9444] |

Mixed play was slower on 27 pairs, equal on 3, and faster on 0.

## Human context

Among 83 nonidentical human starts, 61 reached the source win condition within 16 total rounds (73.5%).

## Limits

- Archived records originally allowed 16 submitted moves; corrected totals project a match at submission 16 to a draw at the source cap.
- Three repetitions estimate stochasticity but are not independent source pairs.
- The cross-model panel remains exploratory.
