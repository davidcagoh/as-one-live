# glm53-free-choice-deepseek-glm-v1

## Stage 1 dry

- 5/5 complete; 4 matches and 1 cap draw; 67 decisions; mean 6.6 submitted rounds.
- Cost `$0.012728`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- First words: ocean/ocean, ocean/apple, ocean/apple, table/start, apple/hello.
- The `ocean/apple` draw reached source round 16 without a match.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete; 38 matches and 1 cap draw; 351 decisions; mean 4.436 submitted rounds.
- Cost `$0.061151`; projected full-arm cost `$0.409244`.
- Reviewed `001/r01`, `002/r01`, and `013/r03`; the high-cost record is the preserved draw.
- Gate: PASS.

## Stage 3 half

- 132/132 complete; 131 matches and 1 cap draw; 1059 decisions; mean 3.985.
- Cost `$0.180901`; projected full-arm cost `$0.357691`.
- Reviewed `001/r01`, `002/r01`, and `044/r03`; the draw is preserved.
- Gate: PASS.

## Stage 4 full

- 261/261 complete: 260 matches and one round-16 draw; 2,105 decisions;
  capped mean 4.011 total rounds; median 4.
- Cost `$0.355829`; all technical checks passed.
- Reviewed `045/r01`, `060/r01`, and `087/r01`: table/water matched on dry
  in round 6, mountain/bread on smoke in round 5, and ocean/water on sea in
  round 2.
- Gate: PASS.
