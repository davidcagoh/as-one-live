# glm53-free-choice-sol-glm-v1

## Stage 1 dry

- 5/5 complete and matched; 30 decisions; mean 3.0 submitted rounds.
- Cost `$0.008674`; all schema, usage, parse, invalid-round, error, and cost gates passed.
- First words: sunflower/bread, ocean/bread, ocean/dog, sunflower/pizza, lantern/apple.
- Gate: PASS.

## Stage 2 canary

- 39/39 complete and matched; 250 decisions; mean 3.205 submitted rounds.
- Cost `$0.073142`; projected full-arm cost `$0.489491`.
- Reviewed `001/r01`, `006/r01`, and `013/r03`; varied openings and valid traces.
- Gate: PASS.

## Stage 3 half

- 132/132 complete and matched; 916 decisions; mean 3.470 submitted rounds.
- Cost `$0.271027`; projected full-arm cost `$0.535894`.
- Reviewed `001/r01`, `033/r01`, and `044/r03`; valid traces and varied openings.
- Gate: PASS.

## Stage 4 full

- 260/261 complete: 259 matches, one draw, and one preserved protocol error;
  1,920 decisions; all-unit capped mean 3.72 total rounds; median 3.
- Cost `$0.567233`; the strict gate failed schema/error completeness.
- Reviewed `045/r01`, `060/r01`, and `087/r01`. At `045/r01`, Sol normalized
  three variants of `jack-o'-lantern` to the already-used `jack` and stopped
  after the third invalid attempt. The other boards matched on anvil (round 7)
  and crab (round 2).
- Gate: FAIL, preserved without rerolling. The error is censored at 16 rounds
  in the all-unit analysis; complete-case and all-unit estimates are reported.
