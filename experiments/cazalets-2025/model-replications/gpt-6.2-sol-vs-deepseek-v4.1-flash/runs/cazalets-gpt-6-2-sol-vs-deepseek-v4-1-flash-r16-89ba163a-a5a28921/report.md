# As One Run: cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921

Generated: `2026-12-06T14:35:29.781085+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 15 | 15 |
| Wins/matches | 15 | 15 |
| Wins within 16 rounds | 15 | 12 |
| Match rate within 16 rounds | 100.0% | 80.0% |
| Match rate | 100.0% | 100.0% |
| Mean rounds | 4.33 | - |

Human baseline uses the source status as recorded. 0 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 130 |
| Prompt tokens | 17,073 |
| Cached prompt tokens | 0 |
| Completion tokens | 455 |
| Reasoning tokens | 0 |
| Total tokens | 17,528 |
| Estimated cost | $0.022967 |
| Mean latency | 775.6 ms |
| p95 latency | 1315.9 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 65 | 8,654 | 0 | 294 | 0 | $0.020248 |
| B | 65 | 8,419 | 0 | 161 | 0 | $0.002719 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 60 | 8,382 | 0 | $0.010932 |
| 2 | 44 | 5,799 | 0 | $0.007627 |
| 3 | 26 | 3,347 | 0 | $0.004408 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `b00d6863-d05e-43bc-9082-c7275886090c` | dog / hello | 12 | 3,504 | $0.004554 |
| `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0` | sushi / computer | 10 | 2,842 | $0.003707 |
| `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0` | sushi / computer | 7 | 1,894 | $0.002513 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 6 | 1,604 | $0.002122 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 5 | 1,316 | $0.001734 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
