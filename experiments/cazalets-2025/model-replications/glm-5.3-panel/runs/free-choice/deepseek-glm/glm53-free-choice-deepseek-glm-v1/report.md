# As One Run: glm53-free-choice-deepseek-glm-v1

Generated: `2026-12-06T22:17:50.328633+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 260 | - |
| Wins within 16 rounds | 260 | - |
| Match rate within 16 rounds | 99.6% | - |
| Match rate | 99.6% | - |
| Mean rounds | 4.01 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 2105 |
| Prompt tokens | 270,252 |
| Cached prompt tokens | 62 |
| Completion tokens | 29,838 |
| Reasoning tokens | 0 |
| Total tokens | 300,090 |
| Estimated cost | $0.355829 |
| Mean latency | 718.1 ms |
| p95 latency | 1184.0 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 1057 | 132,693 | 62 | 2,447 | 0 | $0.042726 |
| B | 1048 | 137,559 | 0 | 27,391 | 0 | $0.313103 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 738 | 106,491 | 0 | $0.127532 |
| 2 | 698 | 99,695 | 0 | $0.117945 |
| 3 | 669 | 93,904 | 0 | $0.110352 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0002` | ocean / apple | 16 | 5,490 | $0.006609 |
| `free-0017` | ocean / home | 12 | 3,827 | $0.004735 |
| `free-0034` | ocean / pizza | 12 | 3,781 | $0.004662 |
| `free-0066` | sun / hello | 12 | 3,791 | $0.004619 |
| `free-0064` | ocean / apple | 12 | 3,680 | $0.004226 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
