# Free-Choice Panel Runbook

The frozen panel is in [panel.json](panel.json). It runs four arms:
Sol/Sol, DeepSeek/DeepSeek, Sol/DeepSeek, and DeepSeek/Sol. Each arm
uses 87 deterministic free-choice slots and three repetitions.

## Spend and stop rules

- Per-arm guard: USD 2.
- Combined panel guard: USD 8.
- Stop on any technical gate failure, missing provider usage, cost
  mismatch, schema failure, or transport error.
- Do not raise limits across a changed configuration or run ID.

## Stage commands

Set the arm's variables from `panel.json`, then run:

```bash
python3 -m as_one.batch run --free-choice \
  --players-config "$PLAYERS_CONFIG" \
  --results-root "$RESULTS_ROOT" --run-id "$RUN_ID" \
  --limit 7 --repetitions 3 --repetition-limit 1 \
  --workers 1 --stage-label dry --max-estimated-cost-usd 2
```

Advance with the same run ID:

```bash
# 39 units
--limit 13 --repetitions 3 --repetition-limit 3 --workers 3 \
  --stage-label canary

# 132 units
--limit 44 --repetitions 3 --repetition-limit 3 --workers 3 \
  --stage-label half

# 261 units
--limit 87 --repetitions 3 --repetition-limit 3 --workers 3 \
  --stage-label full
```

Check each stage with:

```bash
python3 -m as_one.analysis.stage_gate \
  --run-dir "$RESULTS_ROOT/$RUN_ID" \
  --limit "$SLOTS" --repetition-limit "$REPETITIONS"
```

`SLOTS/REPETITIONS` are `7/1`, `13/3`, `44/3`, and `87/3`.

## Manual review

At every stage, read at least three full result records. Confirm:

- the observed first words are present and are not treated as a fixed pair;
- round 1 is the first submitted pair;
- both players receive identical pre-round snapshots;
- each decision has a valid word, positive token usage, and reconciled cost;
- no trace repeatedly chooses an already-used or malformed word.

Write the stage evidence to `.staged-eval/<run-id>.md` before advancing.
