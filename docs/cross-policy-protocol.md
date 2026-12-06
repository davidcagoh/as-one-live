# Cross-Policy Protocol

Effective: 2026-12-05

This document freezes the rules shared by human, LLM, embedding, and
future JEPA players. Study-specific documents may narrow the protocol
but cannot silently change it.

## Game Rules

- Two players submit one word simultaneously from the same pre-round
  snapshot.
- Each word is lowercased and parsed as the first alphabetic token.
- A move is invalid when it is empty, unparseable, or already used.
- Invalid moves are not committed to the board. Only the offending
  player receives a retry message containing the reason and the
  rejected response.
- A match requires two valid, identical words in the same round.
- The default comparison cap is 16 total source rounds. A fixed
  starting pair is round 1, leaving at most 15 later submissions.
- An identical fixed starting pair is an immediate round-1 win with no
  model calls. A free-choice first submission is round 1.
- A valid match in round 16 wins; otherwise the game is censored as a
  draw.
- Fixed-pair games preserve the source order of the two starting
  words. Reversing that order would be a different initialization
  condition.
- The primary interactive vocabulary is open: any parsed alphabetic
  word is legal. A frozen vocabulary belongs to a study arm and must be
  recorded; it is not a universal game rule.

## Pairing

- Identical-policy self-play measures convergence mechanics.
- Asymmetric policy pairs measure how changing one player changes the
  dyad.
- Seat-swap arms exchange policies between A and B while holding the
  starting-pair order fixed.
- Cross-model arms must record both model identifiers. Mixed human-AI
  arms must record which seat is human.
- Every run records whether the first words were freely chosen or
  supplied from a source corpus.
- Free-choice runs use deterministic slot IDs and checkpoint each slot
  and repetition independently; observed first words are stored
  separately from fixed starting pairs.

## LLM Roles

All LLM arms retain the shared As One objective: choose a new word so
that both players can eventually say the same word.

The role-aware user message always identifies:

- the current word belonging to the responding player;
- the current word belonging to the partner;
- all used words;
- any validation retry feedback.

### `bridge`

```text
Your role is BRIDGE.
Your current word is "{own}". Your partner's current word is "{partner}".
Choose one new word that is the clearest shared semantic bridge between
both current words. Reply with the word only.
```

### `mirror`

```text
Your role is MIRROR.
Your current word is "{own}". Your partner's current word is "{partner}".
Choose one new word primarily as a response to your partner's current
word while keeping the game's shared-matching goal. Reply with the word
only.
```

The first model validation arms are:

1. `bridge/bridge` as the symmetric control;
2. `mirror/bridge`;
3. `bridge/mirror` as the seat swap.

Prompt text and hashes become part of run identity. Changing wording
requires a new run identifier.

## Decoding and Reliability

- DeepSeek calibration and asymmetry pilot:
  `deepseek-v4.1-flash`, temperature `1.0`, reasoning `none`,
  maximum 2,048 completion tokens.
- Transport retries: three, used only for transport/API failures.
- Invalid-word retries: three, used only after deterministic validation
  fails.
- Stochastic repetitions are independent run units, not retries.
- All calls produce a unified decision trace with model, policy, role,
  round, action, validity, latency, tagged compute, tagged cost, and
  diagnostics. Token, runtime, unavailable, and unpriced states remain
  distinct; missing usage is never encoded as zero tokens.

## Human Data

- Human data is observed behavior, not a replay.
- Primary comparisons censor human sequences at the same 16-round cap.
- Full sequences longer than 16 rounds remain available for explicitly
  labelled exploratory analysis.
- Participant identifiers and survey answers are never copied into
  derived game datasets.
- Human-GPT-4o records retain the public bot identifier, visibility
  condition, status, and source provenance.

## Required Run Metadata

Each run records the dataset and configuration hashes, code revision,
starting-pair selection rule, prompt text and hashes, player roles,
decoding parameters, round cap, retry policy, repetition count, spend
cap, and every resulting per-game checkpoint.
