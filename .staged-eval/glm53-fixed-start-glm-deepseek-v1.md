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
