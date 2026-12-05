# As One Run: cazalets-deepseek-v4-1-flash-r16-t1.0-c8093f70-40493869

Generated: `2026-12-05T16:20:15.657360+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 96 | - |
| Wins/matches | 96 | - |
| Wins within 16 rounds | 96 | - |
| Match rate | 100.0% | - |
| Mean rounds | 2.49 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 485 |
| Prompt tokens | 76,189 |
| Cached prompt tokens | 0 |
| Completion tokens | 1,125 |
| Total tokens | 77,314 |
| Estimated cost | $0.024207 |
| Mean latency | 612.5 ms |
| p95 latency | 999.4 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Cost |
|---|---:|---:|---:|---:|---:|
| A | 242 | 38,975 | 0 | 565 | $0.012370 |
| B | 243 | 37,214 | 0 | 560 | $0.011836 |

## Repetition spend

| Repetition | Calls | Tokens | Cost |
|---|---:|---:|---:|
| 1 | 154 | 24,328 | $0.007613 |
| 2 | 173 | 27,806 | $0.008704 |
| 3 | 158 | 25,180 | $0.007891 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `165e462e-070a-436a-bd05-312afebb9f21` | stand / galaxy | 10 | 3,429 | $0.001075 |
| `5f0d3565-5a39-4cb0-ac87-5d124fe27b6e` | pet / panda | 9 | 3,394 | $0.001054 |
| `8d0b34c0-9c1f-47ed-a2c7-ae12e4df9815` | chocolate / chicago | 7 | 2,326 | $0.000732 |
| `910ecf64-5484-48d6-b4cf-bf33ae1c4603` | hat / apple | 7 | 2,312 | $0.000728 |
| `8d0b34c0-9c1f-47ed-a2c7-ae12e4df9815` | chocolate / chicago | 7 | 2,306 | $0.000719 |

Cost uses Ollama Cloud list prices: $0.300/M input, $0.006/M cached input, $1.20/M output.
