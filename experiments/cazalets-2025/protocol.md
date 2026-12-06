# Cazalets First-Word-Pair Replication Protocol

## Source Games

- Dataset: `human-baseline/data/human-first-word-pairs.json`
- Unit: one source `gameId`
- Starting pair: source `player1_first`, `player2_first`, lowercased
- Duplicate word pairs remain separate games

## Initializations

- `fixed_start` supplies each source game's observed first-word pair
- `free_choice` creates independent slots; each player chooses the first
  word without a supplied pair
- Free-choice slots are `free-0001` through `free-0087` by default
- Free-choice first words are outcomes, not fixed inputs

## Game

- Both players receive the same pre-round snapshot
- Each response must be an alphabetic word
- A word already used anywhere in the game is invalid
- A word is also invalid if the configured vocabulary excludes it
- Both moves must be valid and equal in the same round to win
- Invalid moves are not committed to play
- Round cap: 16 total source rounds
- A fixed starting pair is round 1, leaving up to 15 submitted moves
- An identical fixed starting pair is an immediate round-1 win
- A free-choice first submission is round 1
- A valid match in round 16 wins

## Model Policy

- Two instrumented model players
- Same model and system prompt unless the configuration says otherwise
- Temperature: recorded per configuration
- Reasoning effort: recorded per configuration
- Transport retries: separate from invalid-word retries
- Invalid-word handling: send the offending response back to only that
  player and request a different new word
- Maximum invalid attempts: three unless overridden

## Analysis

- Match rate and draws
- Total source rounds, submitted played rounds, and round distribution
- Empty, invalid, and retry rates
- Prompt, cached, completion, and total tokens
- Estimated cost from explicit per-million-token prices
- Latency mean, median, and p95
- Human-baseline comparison at the same round cap
