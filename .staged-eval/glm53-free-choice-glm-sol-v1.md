# glm53-free-choice-glm-sol-v1

## Stage 1 dry

- 5/5 complete and matched; 24 decisions; mean 2.4 submitted rounds.
- Cost `$0.006267`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- First words: hello/ocean, banana/sunflower, apple/sunshine, apple/sunflower, ocean/sunflower.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 249 decisions; mean 3.179 submitted rounds.
- Cost `$0.071630`; projected full-arm cost `$0.479370`.
- Reviewed `001/r01`, `009/r03`, and `013/r03`; varied openings and valid traces.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 957 decisions; mean 3.621 submitted rounds.
- Cost `$0.282830`; projected full-arm cost `$0.559232`.
- Reviewed `001/r01`, `020/r01`, and `044/r03`; valid traces and varied openings.
- Gate: PASS.

## Stage 4 full

- 261/261 complete and matched; 1,919 decisions; mean 3.674 total rounds;
  median 3.
- Cost `$0.561537`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: apple/lantern matched on
  orange in round 3, apple/ocean on Chesapeake in round 4, and
  sun/sunflower on yellow in round 2.
- Gate: PASS.
