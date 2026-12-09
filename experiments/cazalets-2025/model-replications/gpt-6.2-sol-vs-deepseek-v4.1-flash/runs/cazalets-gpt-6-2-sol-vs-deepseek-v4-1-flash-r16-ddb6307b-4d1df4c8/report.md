# As One Run: cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-ddb6307b-4d1df4c8

Generated: `2026-12-09T04:16:49.767427+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 159 | 159 |
| Wins/matches | 159 | 141 |
| Wins within 16 rounds | 159 | 123 |
| Match rate within 16 rounds | 100.0% | 77.4% |
| Match rate | 100.0% | 88.7% |
| Mean rounds | 4.39 | - |

Human baseline uses the source status as recorded. 18 source games remain in progress.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 1090 |
| Prompt tokens | 140,847 |
| Cached prompt tokens | 0 |
| Completion tokens | 3,795 |
| Reasoning tokens | 38 |
| Total tokens | 144,642 |
| Estimated cost | $0.188319 |
| Mean latency | 786.1 ms |
| p95 latency | 1201.0 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Reasoning | Cost |
|---|---:|---:|---:|---:|---:|---:|
| A | 539 | 70,487 | 0 | 2,464 | 38 | $0.165614 |
| B | 551 | 70,360 | 0 | 1,331 | 0 | $0.022705 |

## Repetition spend

| Repetition | Calls | Tokens | Reasoning | Cost |
|---|---:|---:|---:|---:|
| 1 | 340 | 44,918 | 0 | $0.058295 |
| 2 | 348 | 45,677 | 0 | $0.059602 |
| 3 | 402 | 54,047 | 38 | $0.070423 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `df54a253-6457-4646-bb1a-7ceea640508f` | hello# / rain | 14 | 4,101 | $0.005184 |
| `08cee6d5-9e92-4cc2-a219-ab83d72b446a` | laptop / puppy | 14 | 3,852 | $0.004996 |
| `92266ba6-f5ef-4c59-a643-af6eb30439f9` | red / foot | 14 | 3,813 | $0.004944 |
| `9e9fc04b-1679-44d1-baf3-926b31288602` | hot / blue | 12 | 3,203 | $0.004191 |
| `df54a253-6457-4646-bb1a-7ceea640508f` | hello# / rain | 11 | 3,007 | $0.003743 |

## Pricing

- Player A: openai-gpt-6.2-sol-standard-2026-12-06: $2.000/M input, $0.100/M cached, $10.00/M output
- Player B: ollama-deepseek-v4.1-flash-2026-12-06: $0.300/M input, $0.006/M cached, $1.20/M output
