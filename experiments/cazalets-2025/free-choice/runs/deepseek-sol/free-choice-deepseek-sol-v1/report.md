# As One Run: free-choice-deepseek-sol-v1

Generated: `2026-12-06T19:16:55.281563+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | - |
| Wins/matches | 261 | - |
| Wins within 16 rounds | 261 | - |
| Match rate within 16 rounds | 100.0% | - |
| Match rate | 100.0% | - |
| Mean rounds | 3.60 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1885 |
| Prompt tokens | 237,565 |
| Cached prompt tokens | 0 |
| Completion tokens | 6,470 |
| Reasoning tokens | 0 |
| Total tokens | 244,035 |
| Estimated cost | $0.321705 |
| Mean latency | 835.8 ms |
| p95 latency | 1285.5 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 945 | 117,350 | 0 | 2,117 | 0 | $0.037745 |
| B | 940 | 120,215 | 0 | 4,353 | 0 | $0.283960 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 620 | 80,080 | 0 | $0.105591 |
| 2 | 598 | 77,210 | 0 | $0.102085 |
| 3 | 667 | 86,745 | 0 | $0.114029 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0007` | apple / ocean | 13 | 3,826 | $0.004986 |
| `free-0052` | apple / ocean | 9 | 2,671 | $0.003728 |
| `free-0018` | apple / lantern | 10 | 2,926 | $0.003706 |
| `free-0047` | mountain / ocean | 10 | 2,757 | $0.003649 |
| `free-0077` | ocean / sunflower | 10 | 2,766 | $0.003632 |

## Pricing

- Player A: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
