# glm53-free-choice-glm-glm-v1

## Stage 1 dry

- 5/5 complete and matched; 22 decisions; mean 2.2 submitted rounds.
- Cost `$0.006220`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- First words: water/tree, apple/apple, water/water, sunshine/apple, music/sun.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 202 decisions; mean 2.590 submitted rounds.
- Cost `$0.056688`; projected full-arm cost `$0.379371`.
- Reviewed `001/r01`, `006/r01`, and `013/r03`; varied openings and valid traces.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 713 decisions; mean 2.697 submitted rounds.
- Cost `$0.203192`; projected full-arm cost `$0.401766`.
- Reviewed `001/r01`, `014/r02`, and `044/r03`; valid traces and varied openings.
- Gate: PASS.

## Stage 4 full

- 261/261 complete and matched; 1,354 decisions; mean 2.590 total rounds;
  median 2.
- Cost `$0.383653`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: apple/water matched on juice
  in round 2, apple/apple in round 1, and sun/hello on joy in round 4.
- Gate: PASS.
