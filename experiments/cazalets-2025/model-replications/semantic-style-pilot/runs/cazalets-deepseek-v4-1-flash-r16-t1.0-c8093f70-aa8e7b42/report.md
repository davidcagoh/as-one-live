# As One Run: cazalets-deepseek-v4-1-flash-r16-t1.0-c8093f70-aa8e7b42

Generated: `2026-12-05T16:20:16.116338+00:00`

## Outcomes

| Metric | Model | Human baseline |
|---|---:|---:|
| Games | 96 | - |
| Wins/matches | 96 | - |
| Wins within 16 rounds | 96 | - |
| Match rate | 100.0% | - |
| Mean rounds | 2.84 | - |

Human baseline: not applicable.

## Token spend

| Metric | Value |
|---|---:|
| LLM calls | 552 |
| Prompt tokens | 86,979 |
| Cached prompt tokens | 0 |
| Completion tokens | 1,283 |
| Total tokens | 88,262 |
| Estimated cost | $0.027633 |
| Mean latency | 609.3 ms |
| p95 latency | 971.5 ms |

## Player spend

| Player | Calls | Prompt | Cached | Completion | Cost |
|---|---:|---:|---:|---:|---:|
| A | 275 | 42,191 | 0 | 638 | $0.013423 |
| B | 277 | 44,788 | 0 | 645 | $0.014210 |

## Repetition spend

| Repetition | Calls | Tokens | Cost |
|---|---:|---:|---:|
| 1 | 148 | 23,326 | $0.007302 |
| 2 | 230 | 37,184 | $0.011647 |
| 3 | 174 | 27,752 | $0.008684 |

## Highest-cost games

| Game | Pair | Rounds | Tokens | Cost |
|---|---|---:|---:|---:|
| `0b10761f-ca30-4fe8-b0d1-ff04cd46b6b2` | hand / chimera | 9 | 3,633 | $0.001135 |
| `def6b8fd-148b-4df2-99a4-022fbde78a07` | planet / nimbus | 9 | 3,263 | $0.001018 |
| `15edfde5-1d0f-499b-9200-7af0a68b0388` | dog / potato | 8 | 2,669 | $0.000838 |
| `6dc78f91-5b83-4572-8f74-a0936900cc17` | tennis / phenom | 7 | 2,343 | $0.000734 |
| `5e4d5cfa-79e9-4ce7-bbe7-7653d784c34b` | carpet / starlight | 7 | 2,332 | $0.000728 |

Cost uses Ollama Cloud list prices: $0.300/M input, $0.006/M cached input, $1.20/M output.
