# As One Run: glm53-fixed-start-sol-glm-v1

Generated: `2026-12-06T22:17:51.989510+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | 261 |
| Wins/matches | 259 | 234 |
| Wins within 16 rounds | 259 | 195 |
| Match rate within 16 rounds | 99.2% | 74.7% |
| Match rate | 99.2% | 89.7% |
| Mean rounds | 3.58 | - |

Human baseline uses the source status as recorded. 27 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1349 |
| Prompt tokens | 177,290 |
| Cached prompt tokens | 0 |
| Completion tokens | 24,865 |
| Reasoning tokens | 0 |
| Total tokens | 202,155 |
| Estimated cost | $0.427331 |
| Mean latency | 993.2 ms |
| p95 latency | 1328.4 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 674 | 87,479 | 0 | 3,077 | 0 | $0.205728 |
| B | 675 | 89,811 | 0 | 21,788 | 0 | $0.221603 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 474 | 71,833 | 0 | $0.151717 |
| 2 | 463 | 69,420 | 0 | $0.146795 |
| 3 | 412 | 60,902 | 0 | $0.128818 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `64bdca10-9682-439a-8460-ca3a5bcfe878` | pen / bumble | 16 | 5,348 | $0.011095 |
| `3a5cb534-d535-41ae-a981-6f1febc99ff7` | tree / blue | 16 | 5,017 | $0.010013 |
| `c77e7ea2-cf48-4c59-ba03-c915d3a54571` | feet / one | 13 | 3,862 | $0.007915 |
| `08637c26-01ec-4bdc-b3fe-f3c8465fd900` | robot / star | 12 | 3,775 | $0.007787 |
| `a8c260e9-d742-4c09-a0fc-7fe84f41c262` | dog / cosmetics | 12 | 3,440 | $0.006746 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-glm-5.3-2026-12-06: $1.400/M input, $0.260/M cached, $4.40/M output
