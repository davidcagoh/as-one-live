# glm53-fixed-start-glm-sol-v1

## Stage 1 dry

- 5/5 complete and matched; 14 decisions; mean 1.4 submitted rounds.
- Cost `$0.004120`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- Reviewed `dog/hello`, `dog/planet`, `hot/hot`, `hot/rap`, and `sushi/computer`.
- `hot/hot` was an immediate source-round-1 match with zero calls.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 158 decisions; mean 2.026 submitted rounds.
- Cost `$0.049766`; projected full-arm cost `$0.333052`.
- Reviewed `001/r01`, `008/r03`, and `013/r03`; identical start remained zero-call.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 658 decisions; mean 2.485 submitted rounds.
- Cost `$0.203555`; projected full-arm cost `$0.402483`.
- Reviewed `001/r01`, `042/r03`, and `044/r03`; identical starts remained zero-call.
- Gate: PASS.

## Stage 4 full

- 261/261 complete: 258 matches and three round-16 draws; 1,502 decisions;
  capped mean 3.870 total rounds; median 3.
- Cost `$0.473753`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: make-up/blanket matched on
  cover in round 2, apple/happy on bread in round 4, and one/nose on puppet
  in round 4.
- Gate: PASS.
