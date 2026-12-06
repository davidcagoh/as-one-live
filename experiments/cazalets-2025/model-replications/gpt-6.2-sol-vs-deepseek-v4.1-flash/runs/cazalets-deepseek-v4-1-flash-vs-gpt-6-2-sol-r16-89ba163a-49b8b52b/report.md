# As One Run: cazalets-deepseek-v4-1-flash-vs-gpt-6-2-sol-r16-89ba163a-49b8b52b

Generated: `2026-12-06T14:37:32.592631+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 48 | 48 |
| Wins/matches | 47 | 42 |
| Wins within 16 rounds | 47 | 33 |
| Match rate within 16 rounds | 97.9% | 68.8% |
| Match rate | 97.9% | 87.5% |
| Mean rounds | 3.38 | - |

Human baseline uses the source status as recorded. 6 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 334 |
| Prompt tokens | 44,120 |
| Cached prompt tokens | 0 |
| Completion tokens | 1,166 |
| Reasoning tokens | 0 |
| Total tokens | 45,286 |
| Estimated cost | $0.057767 |
| Mean latency | 715.1 ms |
| p95 latency | 1144.7 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 172 | 22,574 | 0 | 427 | 0 | $0.007285 |
| B | 162 | 21,546 | 0 | 739 | 0 | $0.050482 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 127 | 17,763 | 0 | $0.022405 |
| 2 | 120 | 16,285 | 0 | $0.020668 |
| 3 | 87 | 11,238 | 0 | $0.014693 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `df75d9ee-38ee-40b1-a9de-543032a62790` | hot / hot | 16 | 5,280 | $0.006464 |
| `09ca5422-e460-4a37-90a4-450f32e92f33` | hello / flower | 11 | 3,754 | $0.004417 |
| `9fc2af40-7b6e-495e-a77c-649a79906d76` | scotland / cat | 9 | 2,761 | $0.003416 |
| `26db41ac-266c-4f29-96e4-7b7e58b73035` | dog / star | 9 | 2,859 | $0.003386 |
| `c1502148-bf5f-4fab-90d0-374bd72e4f3b` | dog / planet | 9 | 2,700 | $0.003365 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
