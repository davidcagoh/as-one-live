# glm53-fixed-start-deepseek-glm-v1

## Stage 1 dry

- 5/5 complete and matched; 27 decisions; mean 2.6 submitted rounds.
- Cost `$0.005217`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- Reviewed `dog/hello`, `dog/planet`, `hot/hot`, `hot/rap`, and `sushi/computer`.
- `hot/hot` was an immediate source-round-1 match with zero calls.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 237 decisions; mean 2.974 submitted rounds.
- Cost `$0.043226`; projected full-arm cost `$0.289284`.
- Reviewed `001/r01`, `005/r03`, and `013/r03`; identical start remained zero-call.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 755 decisions; mean 2.826 submitted rounds.
- Cost `$0.134870`; projected full-arm cost `$0.266675`.
- Reviewed `001/r01`, `034/r02`, and `044/r03`; identical starts remained zero-call.
- Gate: PASS.

## Stage 4 full

- 261/261 complete and matched; 1,679 decisions; mean 3.176 total rounds;
  median 2.
- Cost `$0.302921`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: make-up/blanket matched on
  cover in round 2, apple/happy on heart in round 9, and one/nose on green
  in round 8.
- Gate: PASS.
