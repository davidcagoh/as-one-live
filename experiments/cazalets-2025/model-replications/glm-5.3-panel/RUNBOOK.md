# GLM-5.3 Panel Runbook

The frozen matrix is in [panel.json](panel.json). GLM uses Ollama Cloud
`glm-5.3`, temperature `1.0`, reasoning `low`, `max_tokens` 2048, and
the frozen per-token prices in the config. Do not substitute GLM-5.4 or
GLM-5.3 Flash.

## Guards

- USD 5 per arm and USD 40 across all ten arms.
- At most three GLM-involving processes concurrently.
- One worker per process to stay inside Ollama's three-request limit.
- Stop on a technical gate failure, missing usage, schema error, cost
  mismatch, or projected cap breach.

## Uniform stage commands

For each arm in `panel.json`, use its `players_config`, `results_root`,
and `run_id`.

```bash
python3 -m as_one.batch run --free-choice \
  --players-config "$PLAYERS_CONFIG" \
  --results-root "$RESULTS_ROOT" --run-id "$RUN_ID" \
  --limit 5 --repetitions 3 --repetition-limit 1 \
  --workers 1 --stage-label dry --max-estimated-cost-usd 5

python3 -m as_one.batch run --free-choice \
  --players-config "$PLAYERS_CONFIG" \
  --results-root "$RESULTS_ROOT" --run-id "$RUN_ID" \
  --limit 13 --repetitions 3 --repetition-limit 3 \
  --workers 1 --stage-label canary --max-estimated-cost-usd 5

python3 -m as_one.batch run --free-choice \
  --players-config "$PLAYERS_CONFIG" \
  --results-root "$RESULTS_ROOT" --run-id "$RUN_ID" \
  --limit 44 --repetitions 3 --repetition-limit 3 \
  --workers 1 --stage-label half --max-estimated-cost-usd 5

python3 -m as_one.batch run --free-choice \
  --players-config "$PLAYERS_CONFIG" \
  --results-root "$RESULTS_ROOT" --run-id "$RUN_ID" \
  --limit 87 --repetitions 3 --repetition-limit 3 \
  --workers 1 --stage-label full --max-estimated-cost-usd 5
```

For fixed-start arms, replace `--free-choice` with:

```bash
--pairs-file experiments/cazalets-2025/human-baseline/data/human-first-word-pairs.json
```

## Gates

```bash
python3 -m as_one.analysis.stage_gate \
  --run-dir "$RESULTS_ROOT/$RUN_ID" \
  --limit "$SLOTS" --repetition-limit "$REPETITIONS"
```

Use slot/repetition pairs `5/1`, `13/3`, `44/3`, and `87/3`.

At dry, hand-read all five boards per arm. Free-choice first words must
be non-empty and include at least two distinct normalized words across
the five games. Fixed-start variation is supplied by the corpus and is
not a model behavior.

After canary and half, project full-arm cost as cumulative cost divided
by completed units, multiplied by 261. Do not advance when the arm
projection exceeds USD 5 or the ten-arm total exceeds USD 40.

At every stage, record metrics, projections, and reviewed records in
`.staged-eval/<run-id>.md`. Read at least three raw boards after the dry
stage.

## Primary comparison

- Free choice: all 87 generated slots.
- Fixed start: run and preserve all 87 source games, but use the 83
  nonidentical starts for the primary corrected comparison.
- Keep free-choice, fixed-start, and raw-versus-corrected results
  separate.
- Results remain exploratory.

## Analysis

After all ten arms pass or stop with preserved evidence, regenerate the
machine-readable summary, outcome tables, first-word distributions, and
token accounting:

```bash
python3 -m as_one.analysis.glm_panel
```

See the [panel summary](README.md) and
[consolidated report](../../analysis/glm-5.3-panel/report.md).
