# As One Run: glm53-free-choice-sol-glm-v1

Generated: `2026-12-06T22:17:49.223235+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 260 | - |
| Wins/matches | 259 | - |
| Wins within 16 rounds | 259 | - |
| Match rate within 16 rounds | 99.6% | - |
| Match rate | 99.6% | - |
| Mean rounds | 3.67 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1911 |
| Prompt tokens | 245,784 |
| Cached prompt tokens | 0 |
| Completion tokens | 28,018 |
| Reasoning tokens | 0 |
| Total tokens | 273,802 |
| Estimated cost | $0.564247 |
| Mean latency | 952.2 ms |
| p95 latency | 1247.2 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 955 | 121,103 | 0 | 4,323 | 0 | $0.285436 |
| B | 956 | 124,681 | 0 | 23,695 | 0 | $0.278811 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 709 | 102,179 | 0 | $0.209077 |
| 2 | 574 | 81,968 | 0 | $0.170374 |
| 3 | 628 | 89,655 | 0 | $0.184797 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `free-0052` | ocean / apple | 16 | 5,624 | $0.011736 |
| `free-0033` | sunshine / apple | 12 | 3,841 | $0.007898 |
| `free-0079` | ocean / apple | 10 | 3,279 | $0.007134 |
| `free-0067` | moon / hello | 9 | 2,724 | $0.005551 |
| `free-0036` | moon / sun | 9 | 2,678 | $0.005399 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
