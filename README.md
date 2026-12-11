# As One Live

A reproducible research harness and archived evidence for studying how
different kinds of agents play the cooperative word game **As One**.

This repository accompanies [Running a Lap Until LLMs Output the Same
Word: Language Models Converge Faster and More Directly Than Humans in
As One](https://arxiv.org/abs/2612.15785), arXiv:2612.15785.

The public artifact contains:

- The Cazalets et al. 2025 human-human and human-GPT-4o data extraction
- A fixed-pair As One protocol with inspectable decision traces
- Staged identical-model and cross-model LLM experiments
- Archived raw runs, reports, token accounting, and stage-gate evidence
- Analysis code for semantic trajectories and policy comparisons
- The arXiv v1 paper source, Markdown sections, figures, and compiled PDF

**Evidence status:** arXiv preprint, not peer reviewed. The findings
apply to the tested models, prompts, and game conditions. The project
does not claim general LLM superiority or a universal model ranking.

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
    llm.py            OpenAI/Ollama-compatible model player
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
  research-claims.md
  public-release-checklist.md
  beads/               Sanitized public tracker snapshot

paper/
  redrafts/            Markdown paper sections and compiled PDF
  latex/               arXiv v1 LaTeX source, bibliography, and figures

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

- [Paper on arXiv](https://arxiv.org/abs/2612.15785)
- [Compiled paper PDF](paper/redrafts/as-one-full-paper.pdf)
- [Research program](docs/research-program.md)
- [Architecture](docs/architecture.md)
- [Experiment conventions](docs/experiment-conventions.md)
- [Public Beads snapshot and next steps](docs/beads/README.md)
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

The core harness and tests use the Python standard library. Live model
runs read provider credentials from the ignored local `.env`; archived
reports and offline tests require no credentials.

Create a local `.env` with only the providers you use:

```text
OPENAI_API_KEY=...
OLLAMA_API_KEY=...
```

Never commit this file. The repository's full-history release scan and
security policy are documented in
[the public release checklist](docs/public-release-checklist.md) and
[SECURITY.md](SECURITY.md).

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
python3 -m as_one.batch run \
  --players-config experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/players.json \
  --results-root experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/runs \
  --limit 7 --repetitions 3 --repetition-limit 1 \
  --workers 1 --stage-label dry \
  --max-estimated-cost-usd 15
```

Each game writes a checkpoint immediately. Increasing `--limit` with
the same configuration and run ID resumes completed games without
repeating them. The frozen runbooks contain the complete canary, half,
and full commands.

Free choice uses the same checkpoint and report machinery:

```bash
python3 -m as_one.batch run --free-choice \
  --limit 7 --repetitions 3 --repetition-limit 1 \
  --results-root experiments/cazalets-2025/free-choice/runs \
  --stage-label dry
```

The default free-choice generator provides 87 deterministic slots. Its
first submitted pair is round 1, matching the human protocol.

## Current Cazalets Result

The first public artifact includes four evidence layers:

| Comparison | Evidence | Main result |
|---|---|---|
| DeepSeek self-play | 87 pairs, one run each | 87/87 matched, mean 1.64 rounds |
| Sol self-play replication | 87 pairs × 3 repetitions | 261/261 matched, mean 1.28 rounds |
| Sol versus DeepSeek | 83 nonidentical starts × 3 repetitions × 2 seat orders | 249/249 valid units per orientation, means 4.49 and 4.40 rounds |
| GLM-5.3 panel | 5 dyads × 2 initializations × 87 × 3 | 2,602/2,610 matched; exploratory |

Those are the archived raw-round values. The corrected source-compatible
fixed-start report excludes all four identical starts: Sol self-play
averages **2.28 total rounds** over 83 pairs, mixed play averages
**4.49** with Sol in seat A and **4.40** with DeepSeek in seat A. Mixed play is **2.16 rounds slower**
than matched Sol self-play (pair-clustered bootstrap 95% interval
`[1.81, 2.52]`), slower on 72 starts, equal on 10, and faster on one.
This remains exploratory evidence that breaking identical-player
symmetry changes convergence speed.

Regenerate the correction offline with:

```bash
python3 -m as_one.analysis.fixed_start_correction report
```

See the
[corrected report](experiments/cazalets-2025/analysis/fixed-start-corrected-83/report.md).

The protocol-aligned free-choice panel is more directly comparable to
the human first-word protocol. The human baseline matched within 16
rounds in 65/87 games (74.7%), with a capped mean of 7.64 rounds.
Sol/Sol matched 261/261 in a capped mean of 1.79 rounds; DeepSeek/
DeepSeek matched 261/261 in 1.85. Mixed play stayed above 99% match
probability but took 2.60 more rounds than Sol self-play and 1.74 more
than DeepSeek self-play. These remain exploratory comparisons, not
evidence of general LLM superiority.

See the
[free-choice comparison](experiments/cazalets-2025/analysis/free-choice-comparison/report.md).

The GLM-5.3 cross-pairing panel added GLM self-play and both GLM seat
orientations against Sol and DeepSeek. Under free choice, GLM self-play
matched 261/261 in 2.59 capped rounds; mixed GLM arms took 3.42-4.01
rounds. Among 83 nonidentical fixed starts, GLM self-play averaged 2.98
rounds and mixed GLM arms averaged 3.71-4.44. The panel made 16,343
calls and cost `$4.006513`. One Sol/GLM protocol error is preserved.
These results remain exploratory but extend the slower-mixed-dyad
direction to a third model family.

See the
[GLM-5.3 panel report](experiments/cazalets-2025/analysis/glm-5.3-panel/report.md).

Seat orientation did not show a reliable aggregate advantage:
Sol-A minus DeepSeek-A was `0.08` rounds with interval
`[-0.37, 0.55]` across all 83 starts.

Detailed records:

- [Sol self-play gate](experiments/cazalets-2025/model-replications/gpt-6.2-sol-r16-reasoning-low/replication-gate.md)
- [Cross-model decision and dry stop](experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/cross-model-dry-decision.md)
- [Cross-model full exploratory results](experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/exploratory-results.md)
- [GLM-5.3 full panel](experiments/cazalets-2025/model-replications/glm-5.3-panel/README.md)
- [GLM path-efficiency confirmatory report](experiments/cazalets-2025/analysis/glm-5.3-panel/report-trajectory.md)

## Claims Ladder

- **Reported in the paper:** in the tested conditions, model pairs
  matched in nearly every game and converged faster than the human
  baseline. Cross-model pairs were slower than self-play pairs but
  still faster than humans. Paired by starting pair, model trajectories
  had higher path efficiency than human trajectories in 26 of 27
  population-by-embedding comparisons.
- **Open:** the causal mechanism, whether the result generalizes to
  other model families or training objectives, and whether a
  JEPA-trained player behaves differently.
- **Not established:** LLMs are generally better than humans, one model
  is universally better, path efficiency generalizes to every model or
  initialization, there is one universal trajectory signature, or seat
  has a population-level advantage.

The paper is the authoritative statement of the current claims. Earlier
analysis records and claim-status notes remain in the repository as
project history.

## Reproduction

Archived reports can be regenerated without provider credentials:

```bash
python3 -m as_one.batch report \
  --results-root experiments/cazalets-2025/model-replications/gpt-6.2-sol-vs-deepseek-v4.1-flash/runs \
  --run-id cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-89ba163a-a5a28921 \
  --limit 32
```

Live runs require provider credentials and may incur cost. Every frozen
runbook records model, decoding, stage sizes, spend cap, and gate rules.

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
python3 -m pytest -q
ruff check as_one tests
```

The suite covers environment loading, provider-key routing, dataset
ordering, invalid-word feedback, token accounting, decision traces,
result completeness, mixed-player configuration, and stage gates.

## Paper

The paper is available on
[arXiv](https://arxiv.org/abs/2612.15785). The Markdown sections and
compiled PDF are in [`paper/redrafts/`](paper/redrafts/). The arXiv v1
LaTeX source, bibliography, style files, and figures are in
[`paper/latex/`](paper/latex/).

Build the PDF from the LaTeX source with:

```bash
cd paper/latex
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

`acl.sty` already sets the bibliography style, so `main.tex` does not
contain a separate `\bibliographystyle` command.

## Data, Licensing, and Secrets

- `.env` is ignored and owner-readable only.
- API keys are never printed or copied into run records.
- Generated run records retain the dataset and configuration hashes.
- Original harness code is MIT licensed in [LICENSE](LICENSE).
- Cazalets source data is derived from upstream MIT-licensed commit
  `034c478f0db8d2e08d03ba4c93acf003008f6ab0`.
- Exact upstream attribution and license text are in
  [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- Extraction filters, hashes, and de-identification are documented in
  [DATA_PROVENANCE.md](experiments/cazalets-2025/human-baseline/DATA_PROVENANCE.md).

## Limitations

- Human data is a baseline and naturally occurring comparison, not a
  randomized replay of the model protocol.
- Fixed starting-pair replications are not the source study's
  free-choice initialization.
- Current mixed-model evidence is exploratory and spans different pair
  samples, initialization regimes, and provider controls.
- Provider sampling defaults and reasoning controls differ by model and
  are frozen in each configuration.
- Path efficiency is measured on qualifying matched games with at
  least four total rounds. The aggregate paired comparison is positive
  in 26 of 27 population-by-embedding comparisons, with 18 of 27
  intervals excluding zero. Cross-model differences are smaller than
  self-play differences, and several self-play comparisons rest on few
  paired starts.

## Citation

Cite the paper as:

```bibtex
@misc{goh2026running,
  title = {Running a Lap Until LLMs Output the Same Word: Language Models Converge Faster and More Directly Than Humans in As One},
  author = {Cheng Arn David Goh},
  year = {2026},
  eprint = {2612.15785},
  archivePrefix = {arXiv},
  primaryClass = {cs.CL},
  url = {https://arxiv.org/abs/2612.15785}
}
```

Repository citation metadata is in [CITATION.cff](CITATION.cff). Cite
the upstream Cazalets publications and source repository when reusing
the human or human-bot data.
