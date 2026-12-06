# Free-Choice Panel Results

Status: exploratory. All four arms completed the 7/39/132/261 staged
tranches. Three arms pass the final technical gate. Sol/DeepSeek
preserves one protocol stop and therefore fails the final zero-error
gate.

## Final outcomes

| Arm | Complete | Matches | Draws | Errors | Mean submitted rounds | Median |
|---|---:|---:|---:|---:|---:|---:|
| Sol / Sol | 261 | 261 | 0 | 0 | 1.793 | 2 |
| DeepSeek / DeepSeek | 261 | 261 | 0 | 0 | 1.854 | 2 |
| Sol / DeepSeek | 260 | 258 | 2 | 1 | 4.392 | 3 |
| DeepSeek / Sol | 261 | 261 | 0 | 0 | 3.598 | 3 |

`free-0063/r01` in Sol/DeepSeek is the retained error. Sol parsed
`Jack-o'-lantern` to the already-used word `jack`, then repeated the
same invalid response for all three protocol retries. The unit was not
deleted, rerolled, or replaced.

## Token and spend analytics

These totals include every call in every result, including the failed
protocol unit and the recovered DeepSeek 502 transport attempt.

| Arm | Calls | Prompt | Completion | Total tokens | Estimated cost |
|---|---:|---:|---:|---:|---:|
| Sol / Sol | 936 | 114,976 | 4,185 | 119,161 | $0.271802 |
| DeepSeek / DeepSeek | 969 | 114,994 | 2,015 | 117,009 | $0.036916 |
| Sol / DeepSeek | 2,307 | 298,837 | 7,989 | 306,826 | $0.401743 |
| DeepSeek / Sol | 1,885 | 237,565 | 6,470 | 244,035 | $0.321705 |
| **Total** | **6,097** | **766,372** | **20,659** | **787,031** | **$1.032166** |

The combined spend is below the USD 8 panel guard. Every arm remained
below its USD 2 guard.

## Technical gates

| Arm | Final gate |
|---|---|
| Sol / Sol | PASS |
| DeepSeek / DeepSeek | PASS after correcting token coverage to exclude recovered transport attempts |
| Sol / DeepSeek | FAIL: one preserved invalid-retry stop |
| DeepSeek / Sol | PASS |

Stage evidence is under `.staged-eval/free-choice-*.md`.

The cross-family and human-baseline comparison is in
[`../analysis/free-choice-comparison/report.md`](../analysis/free-choice-comparison/report.md).

## Reports

- [Sol / Sol](runs/sol-sol/free-choice-sol-sol-v1/report.md)
- [DeepSeek / DeepSeek](runs/deepseek-deepseek/free-choice-deepseek-deepseek-v1/report.md)
- [Sol / DeepSeek](runs/sol-deepseek/free-choice-sol-deepseek-v1/report.md)
- [DeepSeek / Sol](runs/deepseek-sol/free-choice-deepseek-sol-v1/report.md)
