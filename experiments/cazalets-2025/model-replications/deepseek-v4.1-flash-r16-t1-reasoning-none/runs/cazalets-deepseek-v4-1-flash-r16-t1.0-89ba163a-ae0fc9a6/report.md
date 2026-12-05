# Cazalets Replication: cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6

Generated: `2026-12-04T23:45:12.393659+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 87 | 87 |
| Wins/matches | 87 | 78 |
| Wins within 16 rounds | 87 | 65 |
| Match rate | 100.0% | 89.7% |
| Mean rounds | 1.64 | - |

Human baseline uses the source status as recorded. 9 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 289 |
| Prompt tokens | 35,407 |
| Cached prompt tokens | 0 |
| Completion tokens | 689 |
| Total tokens | 36,096 |
| Estimated cost | $0.011449 |
| Mean latency | 607.6 ms |
| p95 latency | 1027.2 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Cost |
|---|---:|---:|---:|---:|---:|
| A | 146 | 17,928 | 0 | 351 | $0.005800 |
| B | 143 | 17,479 | 0 | 338 | $0.005649 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `fed80256-ac46-49ad-87a5-30693385857a` | apple / happy | 8 | 2,386 | $0.000762 |
| `73b891c6-078c-4c88-9e31-791695b253f7` | icecream / hot | 8 | 2,225 | $0.000708 |
| `dba2a937-d307-42dc-abd4-77b57dd28ab3` | family / bear | 5 | 1,435 | $0.000453 |
| `f4c0f537-f9a3-456f-8b2f-9c74da42af06` | dog / hard | 4 | 1,018 | $0.000323 |
| `1ecbfec5-2aa8-48d9-acf9-e59e225bb18a` | swan / book | 3 | 899 | $0.000283 |

Cost uses Ollama Cloud list prices: $0.300/M input, $0.006/M cached input, $1.20/M output.
