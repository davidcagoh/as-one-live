# Cazalets DeepSeek Run: Harness Sanity Baseline

- Beads task: `aso-o32.1.1`
- Run: `cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6`
- Status: **harness-validation evidence only**

## Verified Result

The archived run contains 87 complete per-game records and agrees with
its generated report:

- 87/87 games matched; zero draws and zero error records
- 143 played rounds; mean 1.64 rounds per game
- 54 games matched in round 1
- 33 games required at least two rounds
- Two games required eight rounds
- 289 model calls, all with usage data
- 35,407 prompt tokens and 689 completion tokens
- 36,096 total tokens; estimated cost $0.0114489
- Mean/p95 latency 607.6 ms / 1,027.2 ms
- No invalid moves remained in committed rounds
- Three repeated-word responses were recovered through validation retries

The underlying records and report are under
`experiments/cazalets-2025/model-replications/deepseek-v4.1-flash-r16-t1-reasoning-none/runs/cazalets-deepseek-v4-1-flash-r16-t1.0-89ba163a-ae0fc9a6/`.

## Experimental Conditions

The manifest records:

- One model for both players: `deepseek-v4.1-flash`
- Identical system-prompt variant for both players
- Temperature `1.0`
- Reasoning effort `none`
- Maximum 2,048 completion tokens per call
- 16-round cap, with a match in round 16 counting as a win
- Fixed starting pairs taken from observed human first words
- One run for each of 87 source `gameId` values

Both players received the same pre-round snapshot. This preserves the
simultaneous-move and no-leakage protocol.

## Why This Is Not Substantive Evidence

The run establishes that the harness, parsing, validation recovery,
token accounting, checkpointing, and reporting work end to end. It does
not establish that LLMs generally excel at As One, or that DeepSeek's
default behavior is captured by this result.

The main threats to inference are:

1. **Strong symmetry:** both players use the same model and prompt.
   Outcomes primarily measure convergence mechanics under self-play.
2. **Reasoning disabled:** `reasoning_effort: none` is not the model's
   default thinking behavior.
3. **Fixed initialization:** the human baseline used free first-word
   choice; this run freezes each observed pair as a starting condition.
4. **Single configuration:** there is one model, one provider, one
   temperature, one prompt family, and one run per game.
5. **No cross-policy controls:** random, deterministic, embedding,
   JEPA, mixed-model, and role-swapped conditions are absent.
6. **Descriptive human comparison:** the 87 model matches versus 78
   raw human matches, or 65 human wins within 16 rounds, is not a causal
   comparison between agents.

## Conditions Needed for Substantive Inference

- Same-model self-play versus cross-model and distinct-prompt pairings
- Reasoning-off versus the model's supported reasoning levels
- Repeated stochastic runs per starting pair
- A/B seat reversals to detect role effects
- Random-legal and deterministic controls
- Centroid and maximin embedding baselines under a fixed vocabulary
- A separately approved JEPA operationalization, if feasible
- Held-out starting pairs and source-independent validation
- Full human move sequences for word-choice and convergence analysis

## Disposition

Use this run as:

- A regression fixture for the current runner
- A demonstration of checkpointed staged execution
- A sanity check for token and latency accounting
- An example of extreme same-policy symmetry

Do not cite it as evidence that DeepSeek-V4.1-Flash or LLM players are
generally better at As One than humans.
