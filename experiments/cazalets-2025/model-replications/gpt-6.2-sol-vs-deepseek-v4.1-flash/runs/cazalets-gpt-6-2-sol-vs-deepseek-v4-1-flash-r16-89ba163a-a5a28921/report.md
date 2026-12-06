# As One Run: cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921

Generated: `2026-12-06T07:26:22.671295+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 3 | 3 |
| Wins/matches | 3 | 3 |
| Wins within 16 rounds | 3 | 3 |
| Match rate within 16 rounds | 100.0% | 100.0% |
| Match rate | 100.0% | 100.0% |
| Mean rounds | 6.00 | - |

Human baseline uses the source status as recorded. 0 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 36 |
| Prompt tokens | 4,918 |
| Cached prompt tokens | 0 |
| Completion tokens | 124 |
| Reasoning tokens | 0 |
| Total tokens | 5,042 |
| Estimated cost | $0.006565 |
| Mean latency | 780.2 ms |
| p95 latency | 1136.3 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 18 | 2,487 | 0 | 81 | 0 | $0.005784 |
| B | 18 | 2,431 | 0 | 43 | 0 | $0.000781 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 36 | 5,042 | 0 | $0.006565 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `b00d6863-d05e-43bc-9082-c7275886090c` | dog / hello | 12 | 3,504 | $0.004554 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 4 | 1,042 | $0.001363 |
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 2 | 496 | $0.000648 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
