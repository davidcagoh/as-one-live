# As One Run: cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b

Generated: `2026-12-06T14:40:06.831435+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 96 | 96 |
| Wins/matches | 95 | 87 |
| Wins within 16 rounds | 95 | 66 |
| Match rate within 16 rounds | 99.0% | 68.8% |
| Match rate | 99.0% | 90.6% |
| Mean rounds | 3.45 | - |

Human baseline uses the source status as recorded. 9 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 681 |
| Prompt tokens | 89,805 |
| Cached prompt tokens | 0 |
| Completion tokens | 2,360 |
| Reasoning tokens | 0 |
| Total tokens | 92,165 |
| Estimated cost | $0.118333 |
| Mean latency | 719.1 ms |
| p95 latency | 1154.9 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 348 | 45,507 | 0 | 854 | 0 | $0.014677 |
| B | 333 | 44,298 | 0 | 1,506 | 0 | $0.103656 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 248 | 34,115 | 0 | $0.043920 |
| 2 | 236 | 31,863 | 0 | $0.040804 |
| 3 | 197 | 26,187 | 0 | $0.033609 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 16 | 5,280 | $0.006464 |
| `6cc4b675-c1dd-4149-b594-e42b0e6517f4` | hop / dog | 14 | 4,400 | $0.005466 |
| `098e83bb-c7ed-4483-8adb-39e539b63a97` | hello / cold | 12 | 3,499 | $0.004553 |
| `09ca5422-e460-4a37-90a4-450f32e92f33` | hello / flower | 11 | 3,754 | $0.004417 |
| `89fc8e6e-8bcd-4874-a101-68b33aa4ead9` | dog / tired | 11 | 3,274 | $0.004375 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
