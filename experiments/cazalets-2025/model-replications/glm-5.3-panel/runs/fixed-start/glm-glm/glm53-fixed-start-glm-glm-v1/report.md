# As One Run: glm53-fixed-start-glm-glm-v1

Generated: `2026-12-06T22:17:51.439529+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | 261 |
| Wins/matches | 261 | 234 |
| Wins within 16 rounds | 261 | 195 |
| Match rate within 16 rounds | 100.0% | 74.7% |
| Match rate | 100.0% | 89.7% |
| Mean rounds | 2.89 | - |

Human baseline uses the source status as recorded. 27 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 986 |
| Prompt tokens | 127,280 |
| Cached prompt tokens | 0 |
| Completion tokens | 33,351 |
| Reasoning tokens | 0 |
| Total tokens | 160,631 |
| Estimated cost | $0.324936 |
| Mean latency | 949.5 ms |
| p95 latency | 1365.2 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 493 | 63,638 | 0 | 17,344 | 0 | $0.165407 |
| B | 493 | 63,642 | 0 | 16,007 | 0 | $0.159530 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 321 | 52,557 | 0 | $0.107249 |
| 2 | 329 | 53,215 | 0 | $0.106976 |
| 3 | 336 | 54,859 | 0 | $0.110712 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `fdc6f6ed-f8d3-4639-b2e1-72801e8c1ac7` | sushi / magic | 9 | 3,108 | $0.007027 |
| `9e9fc04b-1679-44d1-baf3-926b31288602` | hot / blue | 9 | 2,935 | $0.006290 |
| `44260898-b476-49bc-b78a-0a6270cda90f` | hi / hot | 10 | 3,117 | $0.006041 |
| `6d4d0096-c4a0-4fd0-9a99-816f29c8c665` | cat / star | 10 | 3,007 | $0.005671 |
| `81800cbf-defb-4139-90d0-1d1c49a0822a` | dog / car | 10 | 3,027 | $0.005555 |

## Pricing

- Player A: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
- Player B: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
