# As One Run: glm53-free-choice-glm-deepseek-v1

Generated: `2026-12-06T22:17:50.898912+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 261 | - |
| Wins within 16 rounds | 261 | - |
| Match rate within 16 rounds | 100.0% | - |
| Match rate | 100.0% | - |
| Mean rounds | 3.42 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1791 |
| Prompt tokens | 227,839 |
| Cached prompt tokens | 8 |
| Completion tokens | 23,620 |
| Reasoning tokens | 0 |
| Total tokens | 251,459 |
| Estimated cost | $0.293678 |
| Mean latency | 708.1 ms |
| p95 latency | 1155.3 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 893 | 116,281 | 0 | 21,586 | 0 | $0.257772 |
| B | 898 | 111,558 | 8 | 2,034 | 0 | $0.035906 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 627 | 88,791 | 0 | $0.103874 |
| 2 | 568 | 78,226 | 0 | $0.089032 |
| 3 | 596 | 84,442 | 0 | $0.100772 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0016` | happy / ocean | 14 | 4,473 | $0.005239 |
| `free-0039` | fire / ocean | 14 | 4,582 | $0.005225 |
| `free-0067` | tree / ocean | 12 | 3,801 | $0.004578 |
| `free-0037` | apple / ocean | 10 | 3,354 | $0.004491 |
| `free-0022` | apple / ocean | 11 | 3,417 | $0.004067 |

## Pricing

- Player A: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
