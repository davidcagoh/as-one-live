# Architecture

## Package Layout

```text
as_one/
  game.py             Rules, state, snapshots, match logic, Markdown
  config.py           Provider defaults, env loading, API-key selection
  cli.py              One-game CLI
  batch.py            Resumable staged runs and analytics
  trace.py            Unified decision/compute/cost trace
  analysis/
    stage_gate.py     Deterministic staged-run gates
    glm_panel.py      GLM-5.3 panel outcomes, first words, and spend
    wordnet_trajectories.py
                      WordNet path and Wu-Palmer distance trajectories
    dyad_trajectories.py
                      Semantic trajectory and bootstrap analysis
    semantic_pilot.py
                      Fixed starting-pair pilot construction
  players/
    base.py           Player callable contract
    prompts.py        State-to-prompt rendering
    llm.py            OpenAI-compatible model player
    human.py          Interactive player
    echo.py           Deterministic test player
```

Root `run_game.py` and `batch_game.py` are compatibility wrappers. New
code should import from `as_one`, not from the wrappers.

The shared protocol is defined in
[Cross-Policy Protocol](cross-policy-protocol.md). Claim status is
defined in [Research Claim Register](research-claims.md).

## Game Boundary

`Game` owns rules and state. It has no networking or model dependency.
Each round:

1. `Game.snapshot()` captures words in play, used words, played and
   total source rounds, cap, and rules.
2. Both players receive that same pre-round snapshot.
3. `Game.record_round()` validates both responses against the same
   pre-round used-word set.
4. Invalid moves leave that side's previous word in play.
5. A valid equal pair wins; otherwise play continues to the cap. A
   fixed starting pair is total round 1, while a free-choice first
   submission is played and total round 1.

The no-leakage requirement applies even if player calls are executed
sequentially for practical reasons.

## Player Boundary

The minimal contract is:

```python
class Player(Protocol):
    def __call__(self, snapshot: dict) -> str | None: ...
```

Players may expose `decision_history` using the
[Unified Decision Trace](decision-trace.md). Each invocation attempt
records action, validity, latency, tagged compute, tagged cost, optional
candidates, and diagnostics. `LLMPlayer.call_history` remains a
compatibility source and is adapted by the batch runner.

## Batch Data Flow

```text
dataset JSON
  -> manifest with dataset/config/prompt hashes
  -> stable game ordering by SHA-256(gameId)
  -> repetition-expanded game units
  -> one atomic result JSON per game and repetition
  -> per-game CSV
  -> summary JSON and Markdown report
```

A schema-v2 result record contains the source game metadata, normalized
starting pair, configuration, committed rounds, per-attempt decisions,
tagged decision-compute totals, legacy call/usage projections, match
result, and rendered board. Schema-v1 archives remain readable without
rewriting.

Cross-model runs use one manifest per seat orientation because player
order is part of run identity. Both orientations reuse the same
dataset/config hash and SHA-ranked starting-pair prefix. Stage gates
validate result completeness, schema, provider usage, cost
reconciliation, parse failures, and both-invalid rounds. Behavioral
metrics are progression gates only where the frozen protocol says so.

## Extension Points

- New player policy: implement the callable contract under
  `as_one/players/` and add a builder/configuration path.
- New protocol: define it under the relevant study in `experiments/`
  before implementing a runner variant.
- New result metric: add it to the per-game record first, then derive
  aggregates from raw records.
- New provider: keep the HTTP adapter in `players/llm.py` or add a
  sibling provider module without changing `Game`.
- New staged study: freeze the manifest, stage sizes, technical gates,
  behavioral status, spend cap, and stop rules before execution.
