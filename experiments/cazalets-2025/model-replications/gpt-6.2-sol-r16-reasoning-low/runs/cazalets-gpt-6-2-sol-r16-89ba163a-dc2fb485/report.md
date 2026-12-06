# As One Run: cazalets-gpt-6-2-sol-r16-89ba163a-dc2fb485

Generated: `2026-12-06T07:20:07.287944+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 132 | 132 |
| Wins/matches | 132 | 120 |
| Wins within 16 rounds | 132 | 96 |
| Match rate | 100.0% | 90.9% |
| Mean rounds | 1.35 | - |

Human baseline uses the source status as recorded. 12 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 357 |
| Prompt tokens | 43,987 |
| Cached prompt tokens | 0 |
| Completion tokens | 1,576 |
| Total tokens | 45,563 |
| Estimated cost | $0.103734 |
| Mean latency | 915.7 ms |
| p95 latency | 1192.9 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Cost |
|---|---:|---:|---:|---:|---:|
| A | 179 | 22,064 | 0 | 792 | $0.052048 |
| B | 178 | 21,923 | 0 | 784 | $0.051686 |

## Repetition spend

| Repetition | Calls | Tokens | Cost |
|---|---:|---:|---:|
| 1 | 127 | 16,267 | $0.036982 |
| 2 | 120 | 15,306 | $0.034884 |
| 3 | 110 | 13,990 | $0.031868 |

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
