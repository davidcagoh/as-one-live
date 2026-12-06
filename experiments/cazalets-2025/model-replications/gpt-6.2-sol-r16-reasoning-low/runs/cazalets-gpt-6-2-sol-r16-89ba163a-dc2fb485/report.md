# As One Run: cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485

Generated: `2026-12-06T07:24:33.525828+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 261 | 261 |
| Wins/matches | 261 | 234 |
| Wins within 16 rounds | 261 | 195 |
| Match rate within 16 rounds | 100.0% | 74.7% |
| Match rate | 100.0% | 89.7% |
| Mean rounds | 1.28 | - |

Human baseline uses the source status as recorded. 27 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 667 |
| Prompt tokens | 82,011 |
| Cached prompt tokens | 0 |
| Completion tokens | 2,931 |
| Reasoning tokens | 0 |
| Total tokens | 84,942 |
| Estimated cost | $0.193332 |
| Mean latency | 893.5 ms |
| p95 latency | 1131.5 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 334 | 41,076 | 0 | 1,470 | 0 | $0.096852 |
| B | 333 | 40,935 | 0 | 1,461 | 0 | $0.096480 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 227 | 28,942 | 0 | $0.065812 |
| 2 | 232 | 29,601 | 0 | $0.067450 |
| 3 | 208 | 26,399 | 0 | $0.060070 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `41148042-1bae-4cf7-99d6-438766047b34` | hot / dog | 4 | 1,074 | $0.002468 |
| `89fc8e6e-8bcd-4874-a101-68b33aa4ead9` | dog / tired | 4 | 1,074 | $0.002452 |
| `3fb8cca3-2d3e-4660-88be-c4f7e83755fc` | dog / bin | 4 | 1,069 | $0.002450 |
| `cd928747-0ce3-41d7-b82d-ec91ecd408aa` | paper / hound | 4 | 1,062 | $0.002396 |
| `32bc3b99-cf8d-41bf-a437-b02fd982e1a7` | bed / play | 4 | 1,048 | $0.002352 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
