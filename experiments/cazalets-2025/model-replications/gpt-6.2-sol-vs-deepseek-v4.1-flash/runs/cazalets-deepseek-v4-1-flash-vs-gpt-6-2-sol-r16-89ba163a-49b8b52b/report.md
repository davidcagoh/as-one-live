# As One Run: cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b

Generated: `2026-12-06T07:26:23.293181+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 3 | 3 |
| Wins/matches | 2 | 3 |
| Wins within 16 rounds | 2 | 3 |
| Match rate within 16 rounds | 66.7% | 100.0% |
| Match rate | 66.7% | 100.0% |
| Mean rounds | 7.33 | - |

Human baseline uses the source status as recorded. 0 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 46 |
| Prompt tokens | 6,688 |
| Cached prompt tokens | 0 |
| Completion tokens | 154 |
| Reasoning tokens | 0 |
| Total tokens | 6,842 |
| Estimated cost | $0.008530 |
| Mean latency | 729.9 ms |
| p95 latency | 1143.0 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 24 | 3,472 | 0 | 55 | 0 | $0.001108 |
| B | 22 | 3,216 | 0 | 99 | 0 | $0.007422 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 46 | 6,842 | 0 | $0.008530 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 16 | 5,280 | $0.006464 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 5 | 1,316 | $0.001734 |
| `b00d6863-d05e-43bc-9082-c7275886090c` | dog / hello | 1 | 246 | $0.000331 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
