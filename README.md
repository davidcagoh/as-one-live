# As One Research

A Python research repository for studying how different kinds of agents
play the cooperative word game As One.

The current work compares:

- Human-human play from the Cazalets et al. 2025 study
- Identical DeepSeek-V4.1-Flash players on the observed human
  first-word pairs

Embedding-space and JEPA-style player policies are planned research
arms, not implemented modules.

## Repository Map

```text
as_one/
  game.py             Rules, state, snapshots, match logic, Markdown
  config.py           Provider defaults, env loading, API-key selection
  cli.py              One-game CLI
  batch.py            Resumable staged runs and analytics
  players/
    base.py           Player callable contract
    prompts.py        State-to-prompt rendering
    llm.py            OpenAI-compatible model player
    human.py          Interactive player
    echo.py           Deterministic test player

experiments/
  cazalets-2025/
    protocol.md
    human-baseline/
      README.md
      data/
    model-replications/
      <player-configuration>/
        README.md
        config.json
        runs/

docs/
  research-program.md
  architecture.md
  experiment-conventions.md

.staged-eval/          Stage-gate evidence for expensive runs
tests/                 Standard-library unit tests
examples/              Rendered game examples
```

The root `run_game.py` and `batch_game.py` files are compatibility
wrappers. New code should import from the `as_one` package.
`pyproject.toml` defines `as-one` and `as-one-batch` console entry points
without adding runtime dependencies.

## Research Documentation

Start here:

- [Research program](docs/research-program.md)
- [Architecture](docs/architecture.md)
- [Experiment conventions](docs/experiment-conventions.md)
- [Cazalets study](experiments/cazalets-2025/README.md)

## Game Rules

1. A game begins with a fixed pair or with each player freely choosing
   one starting word.
2. Each round, both players receive the same pre-round snapshot.
3. Each player submits one new word intended to link the two words in
   play.
4. Reused, non-alphabetic, or out-of-vocabulary words are invalid.
5. A valid equal response wins; otherwise play continues to the cap.
6. The Markdown board is written atomically after every round.

The engine does not call models or perform network I/O.

## Quick Start

The project uses the Python standard library. The current provider is
Ollama Cloud and reads `OLLAMA_API_KEY` from the owner-only `.env`.

### One game

```bash
python3 run_game.py --pair dog,cat --rounds 16 --temperature 1.0 \
  --reasoning-effort none --out live-game.md
```

Or use the package entry point:

```bash
python3 -m as_one.cli --pair dog,cat --rounds 16
```

### Human against a model

```bash
python3 run_game.py --pair dog,cat --player-b human --out human-game.md
```

### Staged Cazalets replication

```bash
python3 -m as_one.batch run --limit 7 --workers 1 \
  --stage-label dry --temperature 1.0 --rounds 16 \
  --reasoning-effort none
```

Each game writes a checkpoint immediately. Increasing `--limit` with
the same configuration resumes completed games without repeating them.

## Current Cazalets Result

The completed 87-game self-play run is documented in the
[model configuration](experiments/cazalets-2025/model-replications/deepseek-v4.1-flash-r16-t1-reasoning-none/README.md)
and its
[final report](experiments/cazalets-2025/model-replications/deepseek-v4.1-flash-r16-t1-reasoning-none/runs/cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/report.md).

- 87/87 matches, zero draws or errors
- Mean rounds: 1.64
- 36,096 tokens
- Estimated model spend: $0.0114489

## Player Extension Contract

The game depends only on a callable:

```python
def player(snapshot: dict) -> str | None:
    ...
```

The current batch analytics understand the LLM-specific
`call_history` trace. Embedding, JEPA, or other computational players
will need their own trace adapter or an explicit shared cost schema
before their runs can be compared directly.

See [Architecture](docs/architecture.md) and
[Experiment conventions](docs/experiment-conventions.md) before adding
a new policy or benchmark arm.

## Tests

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

The suite covers environment loading, key selection, dataset ordering,
invalid-word feedback, token accounting, result completeness, and LLM
usage capture.

## Data and Secrets

- `.env` is ignored and owner-readable only.
- API keys are never printed or copied into run records.
- Human source data is immutable.
- Generated run records retain the dataset and configuration hashes.
