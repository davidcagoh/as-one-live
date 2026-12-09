# Research Program

## Core Question

How do different kinds of agents play As One, and how much of the
observed outcome is attributable to the participant policy rather than
the game protocol?

This is a comparison program, not a single benchmark. Every comparison
must state which factors are held fixed and which factor is changing.

## Player Families

### Instruction-Following Language Models

Implemented through `as_one.players.LLMPlayer`. The player receives the
same pre-round snapshot as its partner and returns one word through an
OpenAI-compatible chat-completions endpoint.

### Embedding-Space Policies

Not implemented. A future player could map candidate words into an
embedding space and select a word using a centroid, maximin, or other
decision rule. Operational choices still to define include:

- Candidate vocabulary and out-of-vocabulary behavior
- Which two words are embedded and how pair context is represented
- Centroid versus maximin selection and tie-breaking
- Whether word embeddings change per round or remain static
- Whether the policy can recover after an invalid word

### JEPA-Style Prediction Policies

Not implemented. Possible operationalizations remain open, including
what representation is predicted, whether the partner's next word is
modeled explicitly, and whether action selection uses prediction error,
latent distance, or another objective.

## Comparison Axes

| Axis | Current options | Must be recorded |
|---|---|---|
| Players | LLM, human, embedding policy, JEPA policy | Exact player class and version |
| Pairing | self-play, cross-model, human-AI, human-human | A and B assignments |
| Initialization | free choice or fixed pair | Dataset and pairing rule |
| Round cap | 10, 16, source-specific | Exact cap and win-at-cap rule |
| Sampling | temperature, reasoning effort, token cap | Every decoding parameter |
| Validity handling | record invalid, retry, terminate | Retry count and feedback |
| Information | current words, used list, history | Full prompt/context contract |
| Metrics | match, rounds, word diversity, tokens, latency | Measurement source |

## Outcomes to Compare

- Match/convergence rate
- Rounds to match, conditioned on success
- Terminal-collapse fraction and semantic-distance trajectories, as
  secondary diagnostics only
- Invalid-word and retry rate
- Word diversity and repeated-choice behavior
- Token use, estimated cost, and latency for model-based players
- Human-baseline agreement at the same starting pairs and round cap

Token accounting applies only to callable services that report usage.
Non-token player families should report their own compute or decision
cost in a separate trace format.

## Comparability Rules

1. Do not compare arms with different round caps or validity policies.
2. Fixed starting pairs and free-choice games are different
   initialization regimes.
3. Identical-player self-play measures convergence mechanics; mixed
   player pairs measure interaction and adaptation.
4. Human data is a baseline, not a direct replay, when only its first
   words are reused.
5. Every run must retain the exact dataset hash, protocol, player
   configuration, prompts, and code revision.

## Current Status

Implemented and evaluated:

- Human-human Cazalets 2025 baseline
- Extracted and validated human-GPT-4o Cazalets sequences
- Identical DeepSeek-V4.1-Flash self-play on Cazalets first-word pairs
- Identical GPT-6.2 Sol self-play replication
- Cross-model GPT-6.2 Sol versus DeepSeek full exploratory panel
- Four-arm free-choice panel for both self-play and mixed orientations
- GLM-5.3 cross-pairing panel under free choice and fixed start
- Human versus free-choice model comparison with capped timing
- Exploratory MiniLM semantic trajectories
- Cross-embedding semantic dyad analysis
- Preregistered GLM-5.3 path-efficiency confirmatory comparison
- Staged DeepSeek mirror/bridge pilot

Not yet operationalized:

- Embedding centroid and maximin policies
- JEPA-style players
- Mixed human/model and mixed model-family tournaments
- A unified compute-cost metric across token and non-token players

Claim status and promotion rules are recorded in
[Research Claim Register](research-claims.md). Path efficiency is
supported narrowly for GLM-5.3 fixed-start self-play versus the
historical human baseline. Other dyads, initializations, and
trajectory-shape measures remain exploratory.

The frozen comparison design, exclusions, statistical procedure, and
pilot budget are in
[Semantic Dyad Preregistration](preregistration-semantic-dyad.md).
The pilot did not meet the C2 promotion threshold; see
[Semantic Dyad Pilot Decision](evidence/2026-12-05-semantic-dyad-pilot-decision.md).
The whole-path replacement endpoint then failed synthetic
length-invariance qualification, so the planned v2 LLM run was stopped
before allocation.
The shuffle-calibrated reduction-timing index likewise failed
length-stability qualification; v3 was stopped before allocation.
The exact-length conditional retention model then failed its type-I
error qualification; v4 was stopped before preregistration and
allocation.

The corrected fixed-start panel excludes all identical starts. Mixed
Sol/DeepSeek play averaged 4.49 total rounds with Sol in seat A and
4.40 with DeepSeek in seat A versus 2.28 for Sol self-play. Across all
83 nonidentical starts, the paired increase was 2.16 rounds with a
bootstrap interval of 1.81 to 2.52.

The free-choice panel aligns the initialization with the human
protocol. Humans matched within 16 rounds in 65/87 games (74.7%) with
a capped mean of 7.64 rounds. Model free-choice arms matched at or
above 99.2%, with capped means from 1.79 to 4.39. Mixed Sol/DeepSeek
took 2.60 more capped rounds than Sol self-play; DeepSeek/Sol took
1.74 more than DeepSeek self-play. Sol in seat A was 0.79 rounds slower
than DeepSeek in seat A.

The GLM-5.3 panel extended the model-family comparison to five
GLM-containing dyads under both initializations. GLM self-play matched
261/261 in 2.59 capped free-choice rounds; mixed GLM arms took
3.42-4.01 rounds. Among 83 nonidentical fixed starts, GLM self-play
averaged 2.98 total rounds and mixed GLM arms averaged 3.71-4.44. The
panel cost `$4.006513`; one Sol/GLM protocol stop is preserved. This
reproduces the slower-mixed-dyad direction in a third model family
without promoting the claim out of exploratory status.

The preregistered GLM path-efficiency comparison found higher model
path efficiency in GloVe (`+0.135`, 95% CI `[+0.010, +0.247]`) and
MiniLM (`+0.198`, `[+0.017, +0.359]`). Word2Vec was directionally
positive (`+0.150`) but crossed zero (`[-0.010, +0.318]`). The
qualifying-game gate passed in all three embeddings, so path efficiency
is supported under the frozen rule. See the
[confirmatory report](../experiments/cazalets-2025/analysis/glm-5.3-panel/report-trajectory.md).

The C1 panel results remain exploratory because those behavioral
analyses were not preregistered and the free-choice panel was run after
prior model observations. The supported path-efficiency result does
not establish general model superiority, a broader trajectory
signature, or interchangeability with human players.
