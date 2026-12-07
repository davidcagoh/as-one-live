# As One Run: glm53-fixed-start-deepseek-glm-v1

Generated: `2026-12-06T22:17:53.112768+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | 261 |
| Wins/matches | 261 | 234 |
| Wins within 16 rounds | 261 | 195 |
| Match rate within 16 rounds | 100.0% | 74.7% |
| Match rate | 100.0% | 89.7% |
| Mean rounds | 4.18 | - |

Human baseline uses the source status as recorded. 27 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1679 |
| Prompt tokens | 219,766 |
| Cached prompt tokens | 86 |
| Completion tokens | 27,497 |
| Reasoning tokens | 0 |
| Total tokens | 247,263 |
| Estimated cost | $0.302921 |
| Mean latency | 723.4 ms |
| p95 latency | 1228.0 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 845 | 108,335 | 86 | 2,045 | 0 | $0.034929 |
| B | 834 | 111,431 | 0 | 25,452 | 0 | $0.267992 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 519 | 75,225 | 0 | $0.091546 |
| 2 | 611 | 91,098 | 0 | $0.110509 |
| 3 | 549 | 80,940 | 0 | $0.100867 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `4a7bc677-4617-4900-bf74-3de8ba1e95ae` | happy / rebel | 16 | 4,887 | $0.005456 |
| `b8fd482b-e3c3-45f0-8188-52ee2a9599bf` | sushi / movie | 14 | 4,465 | $0.005398 |
| `1eedc07e-2c63-4f4c-b530-21d9a03eb23b` | pen / good | 14 | 4,575 | $0.005379 |
| `10bc8b34-0f3c-4e3a-894a-28d3d7e20bac` | family # / sea# | 16 | 4,835 | $0.005066 |
| `4ae5323e-b97e-4877-9dd4-3f65312fddad` | one / orange | 12 | 3,678 | $0.004218 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
