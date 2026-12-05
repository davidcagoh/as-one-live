# As One Run: cazalets-deepseek-v4-1-flash-r16-t1.0-c8093f70-7a06bd27

Generated: `2026-12-05T16:20:15.288973+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 96 | - |
| Wins/matches | 96 | - |
| Wins within 16 rounds | 96 | - |
| Match rate | 100.0% | - |
| Mean rounds | 1.68 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 328 |
| Prompt tokens | 49,190 |
| Cached prompt tokens | 0 |
| Completion tokens | 761 |
| Total tokens | 49,951 |
| Estimated cost | $0.015670 |
| Mean latency | 589.5 ms |
| p95 latency | 1003.5 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Cost |
|---|---:|---:|---:|---:|---:|
| A | 163 | 24,426 | 0 | 382 | $0.007786 |
| B | 165 | 24,764 | 0 | 379 | $0.007884 |

## Repetition spend

| Repetition | Calls | Tokens | Cost |
|---|---:|---:|---:|
| 1 | 109 | 16,600 | $0.005209 |
| 2 | 125 | 19,163 | $0.006010 |
| 3 | 94 | 14,188 | $0.004451 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `0b10761f-ca30-4fe8-b0d1-ff04cd46b6b2` | hand / chimera | 6 | 1,932 | $0.000608 |
| `6dc78f91-5b83-4572-8f74-a0936900cc17` | tennis / phenom | 3 | 1,659 | $0.000527 |
| `5e4d5cfa-79e9-4ce7-bbe7-7653d784c34b` | carpet / starlight | 5 | 1,581 | $0.000493 |
| `8d0b34c0-9c1f-47ed-a2c7-ae12e4df9815` | chocolate / chicago | 5 | 1,573 | $0.000493 |
| `b90a874b-8079-409c-b6ee-baf4a872061b` | planet / caterpillar | 5 | 1,570 | $0.000491 |

Cost uses Ollama Cloud list prices: $0.300/M input, $0.006/M cached input, $1.20/M output.
