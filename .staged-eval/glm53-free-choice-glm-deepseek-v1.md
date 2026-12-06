# glm53-free-choice-glm-deepseek-v1

## Stage 1 dry

- 5/5 complete and matched; 30 decisions; mean 3.0 submitted rounds.
- Cost `$0.004896`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- First words: water/apple, sun/ocean, water/ocean, apple/ocean, hello/ocean.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 275 decisions; mean 3.513 submitted rounds.
- Cost `$0.046779`; projected full-arm cost `$0.313059`.
- Reviewed `001/r01`, `006/r03`, and `013/r03`; varied openings and valid traces.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 948 decisions; mean 3.576 submitted rounds.
- Cost `$0.156740`; projected full-arm cost `$0.309918`.
- Reviewed `001/r01`, `016/r01`, and `044/r03`; valid traces and varied openings.
- Gate: PASS.
