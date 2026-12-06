# As One Run: glm53-free-choice-glm-sol-v1

Generated: `2026-12-06T22:17:49.769766+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 261 | - |
| Wins within 16 rounds | 261 | - |
| Match rate within 16 rounds | 100.0% | - |
| Match rate | 100.0% | - |
| Mean rounds | 3.67 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1919 |
| Prompt tokens | 247,389 |
| Cached prompt tokens | 0 |
| Completion tokens | 26,711 |
| Reasoning tokens | 0 |
| Total tokens | 274,100 |
| Estimated cost | $0.561537 |
| Mean latency | 944.7 ms |
| p95 latency | 1251.2 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 960 | 125,477 | 0 | 22,333 | 0 | $0.273933 |
| B | 959 | 121,912 | 0 | 4,378 | 0 | $0.287604 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 680 | 98,083 | 0 | $0.200380 |
| 2 | 647 | 92,605 | 0 | $0.190379 |
| 3 | 592 | 83,412 | 0 | $0.170779 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0020` | apple / moon | 14 | 4,635 | $0.009404 |
| `free-0046` | hello / sunflower | 13 | 4,191 | $0.008595 |
| `free-0039` | hello / sunflower | 12 | 3,839 | $0.007981 |
| `free-0084` | pizza / sunflower | 11 | 3,543 | $0.007462 |
| `free-0047` | tree / sunshine | 12 | 3,718 | $0.007352 |

## Pricing

- Player A: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
