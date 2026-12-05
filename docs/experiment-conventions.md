# Experiment Conventions

## Layout

```text
experiments/<study>/
  README.md
  protocol.md
  human-baseline/
    README.md
    data/
  model-replications/
    <player-configuration>/
      README.md
      config.json
      runs/
```

Use a new `<player-configuration>` directory when model, pairing,
decoding, prompt family, round policy, or validity policy changes.

## Immutability

- Source human data is never rewritten by a run.
- Generated runs are append-only once a stage passes.
- A changed dataset or configuration requires a new run id.
- Failed-run evidence stays in `.staged-eval/`; do not relabel failed
  checkpoints as successful.

## Run Record

Each run directory contains:

- `manifest.json`: dataset hash, exact role models/policies/prompt hashes,
  repetition count, and selection order
- `run.log`: chronological stage progress
- `results/*.json`: one atomic checkpoint per game and stochastic
  repetition
- `decisions` inside each result: one validated trace per player
  invocation attempt, with tagged token or runtime compute
- `summary.json`: aggregate machine-readable results
- `per_game.csv`: analysis-ready game-level table
- `report.md`: human-readable report

Checkpoint names include the stable selection rank, repetition, and
source `gameId`. The manifest's dataset/config hashes, prompt hashes,
and repetition count all participate in run identity.

## Stage Gates

Use the `staged-eval` skill for any multi-game or expensive run.
Before each stage, fix thresholds for:

- Schema completeness
- API/transport errors
- Empty or unparseable outputs
- Invalid-move rates
- Usage-field coverage
- Token/cost reconciliation

Read raw records at every stage. Aggregate scores alone are not a gate.

## Naming

- Study: lowercase year/hyphen form, e.g. `cazalets-2025`
- Player configuration: model or policy plus meaningful controls
- Run id: generated from dataset and configuration hashes
- Result file: zero-padded rank plus immutable source `gameId`
