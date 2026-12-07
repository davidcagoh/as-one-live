# glm53-fixed-start-glm-deepseek-v1

## Stage 1 dry

- 5/5 complete and matched; 27 decisions; mean 2.6 submitted rounds.
- Cost `$0.004242`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- Reviewed `dog/hello`, `dog/planet`, `hot/hot`, `hot/rap`, and `sushi/computer`.
- `hot/hot` was an immediate source-round-1 match with zero calls.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 284 decisions; mean 3.590 submitted rounds.
- Cost `$0.052191`; projected full-arm cost `$0.349278`.
- Reviewed `001/r01`, `006/r02`, and `013/r03`; identical start remained zero-call.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 816 decisions; mean 3.030 submitted rounds.
- Cost `$0.144835`; projected full-arm cost `$0.286378`.
- Reviewed `001/r01`, `044/r01`, and `044/r03`; identical starts remained zero-call.
- Gate: PASS.

## Stage 4 full

- 261/261 complete and matched; 1,738 decisions; mean 3.280 total rounds;
  median 2.
- Cost `$0.315642`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: make-up/blanket matched on
  cover in round 2, apple/happy on pure in round 5, and one/nose on star in
  round 5.
- Gate: PASS.
