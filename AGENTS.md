# Project Instructions

## Tech Stack

- Python CLI, standard library only; no packages are declared in `requirements.txt`.
- `pyproject.toml` defines the `as_one` package and console commands without runtime dependencies.
- Tested locally with Python 3.13.1. No minimum Python version is documented.
- Networking is limited to OpenAI-compatible `/chat/completions` calls via `urllib`.
- The default provider is Ollama Cloud at `https://ollama.com/v1`, model `deepseek-v4.1-flash`.

## Project Structure

- `as_one/game.py`: state, validation, snapshots, outcomes, Markdown, atomic writes.
- `as_one/players/`: player contract, prompts, LLM/human/echo implementations.
- `as_one/cli.py`: one-game CLI and player construction.
- `as_one/batch.py`: resumable staged runs and per-game analytics.
- `experiments/cazalets-2025/human-baseline/`: provenance and immutable human data.
- `experiments/cazalets-2025/model-replications/`: versioned player configurations and runs.
- `docs/research-program.md`: research questions and comparison axes.
- `docs/architecture.md`: package boundaries and extension points.
- `examples/dog-cat.md`: reference output, not application state.

## Game Invariants

- Build one snapshot per round and pass that same snapshot to both players. Neither player may see the other's current move.
- Put the rules and current used-word list in every LLM prompt.
- A match requires both moves to be valid and equal.
- An invalid move leaves that player's previous word in play.
- A fixed-pair start is not a played round. A free-choice first word pair is a played round.
- Rewrite the Markdown board through `Game.write_markdown()` so updates stay atomic.

## Code Style

- Use snake_case for functions/modules, PascalCase for classes, and type hints like the existing modules.
- Keep the engine independent of HTTP and player implementations.
- Use small direct functions; do not add abstraction layers without a concrete caller.
- Raise errors with actionable context. Do not swallow API or file errors.
- Read API keys through `as_one.config`; never print or commit secrets.

## Testing

- Use standard-library `unittest` tests under `tests/` as `test_*.py`.
- Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests`
- For a quick import check: `PYTHONDONTWRITEBYTECODE=1 python3 -c "import as_one, as_one.players, as_one.cli, as_one.batch"`

## Build & Run

- Help: `python3 run_game.py --help`
- Fixed pair: `python3 run_game.py --pair dog,cat --out live-game.md`
- Free choice: `python3 run_game.py --free --out live-game.md`
- Human opponent: `python3 run_game.py --pair dog,cat --player-b human --out live-game.md`
- Cazalets replication: `python3 -m as_one.batch run --limit 7 --workers 1 --stage-label dry`

## Known Gaps

- The Markdown file is output only; the code does not parse it back or resume from it.
- Embedding and JEPA player policies are not implemented.
- Batch analytics currently assume the LLM `call_history` trace format.
- There is no Git repository or CI configuration in this directory.

## Task Completion Commit

For each successfully completed Beads task, verify the task-specific changes, stage only those files, and commit locally before closing the Beads issue. Check the staged diff to prevent unrelated or pre-existing changes from entering the commit. Include the Beads issue ID in the commit subject. Do not push or sync unless separately authorized. If there are no file changes, record the successful outcome in Beads and close the task without creating an empty commit.