# As One Run: cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b

Generated: `2026-12-06T14:35:30.414731+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 15 | 15 |
| Wins/matches | 14 | 15 |
| Wins within 16 rounds | 14 | 12 |
| Match rate within 16 rounds | 93.3% | 80.0% |
| Match rate | 93.3% | 100.0% |
| Mean rounds | 4.00 | - |

Human baseline uses the source status as recorded. 0 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 123 |
| Prompt tokens | 16,558 |
| Cached prompt tokens | 0 |
| Completion tokens | 417 |
| Reasoning tokens | 0 |
| Total tokens | 16,975 |
| Estimated cost | $0.021684 |
| Mean latency | 723.6 ms |
| p95 latency | 1134.8 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 63 | 8,417 | 0 | 147 | 0 | $0.002701 |
| B | 60 | 8,141 | 0 | 270 | 0 | $0.018982 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 56 | 8,097 | 0 | $0.010176 |
| 2 | 39 | 5,281 | 0 | $0.006773 |
| 3 | 28 | 3,597 | 0 | $0.004734 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 16 | 5,280 | $0.006464 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 9 | 2,700 | $0.003365 |
| `9087a2c3-b7d8-4c38-b3ab-933efa0d66a0` | sushi / computer | 6 | 1,591 | $0.002087 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 5 | 1,316 | $0.001734 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 5 | 1,316 | $0.001734 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
