# As One Run: cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921

Generated: `2026-12-06T14:40:06.181727+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 96 | 96 |
| Wins/matches | 96 | 87 |
| Wins within 16 rounds | 96 | 66 |
| Match rate within 16 rounds | 100.0% | 68.8% |
| Match rate | 100.0% | 90.6% |
| Mean rounds | 3.55 | - |

Human baseline uses the source status as recorded. 9 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 689 |
| Prompt tokens | 89,957 |
| Cached prompt tokens | 0 |
| Completion tokens | 2,391 |
| Reasoning tokens | 0 |
| Total tokens | 92,348 |
| Estimated cost | $0.120019 |
| Mean latency | 731.9 ms |
| p95 latency | 1218.5 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 341 | 45,070 | 0 | 1,539 | 0 | $0.105530 |
| B | 348 | 44,887 | 0 | 852 | 0 | $0.014488 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 291 | 40,090 | 0 | $0.052275 |
| 2 | 200 | 26,144 | 0 | $0.034097 |
| 3 | 198 | 26,114 | 0 | $0.033647 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `e11a4425-d182-46b0-8fd1-39a2186f001b` | love / model | 12 | 3,586 | $0.004678 |
| `b00d6863-d05e-43bc-9082-c7275886090c` | dog / hello | 12 | 3,504 | $0.004554 |
| `5e8c5288-e18f-435f-9e41-979b71936764` | cat / smile | 11 | 3,207 | $0.004205 |
| `7ffc5e8a-6bab-4f08-a9eb-6876c49ed777` | happy / one | 10 | 2,976 | $0.003740 |
| `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0` | sushi / computer | 10 | 2,842 | $0.003707 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
