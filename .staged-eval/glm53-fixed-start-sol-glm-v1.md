# glm53-fixed-start-sol-glm-v1

## Stage 1 dry

- 5/5 complete and matched; 12 decisions; mean 1.2 submitted rounds.
- Cost `$0.003772`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- Reviewed `dog/hello`, `dog/planet`, `hot/hot`, `hot/rap`, and `sushi/computer`.
- `hot/hot` was an immediate source-round-1 match with zero calls.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 192 decisions; mean 2.462 submitted rounds.
- Cost `$0.060238`; projected full-arm cost `$0.403134`.
- Reviewed `001/r01`, `006/r03`, and `013/r03`; identical start remained zero-call.
- Gate: PASS.

## Stage 3 half

- 132/132 complete; 131 matches and 1 cap draw; 653 decisions; mean 2.470.
- Cost `$0.205275`; projected full-arm cost `$0.405885`.
- Reviewed `001/r01`, `040/r01`, and `044/r03`; the draw is preserved.
- Gate: PASS.

## Stage 4 full

- 261/261 complete: 259 matches and two round-16 draws; 1,349 decisions;
  capped mean 3.582 total rounds; median 3.
- Cost `$0.427331`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: make-up/blanket matched on
  cover in round 2, apple/happy on morning in round 9, and one/nose on heal
  in round 4.
- Gate: PASS.
