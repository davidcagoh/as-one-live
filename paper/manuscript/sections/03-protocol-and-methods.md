# Protocol and Methods

We study whether an As One dyad matches within the round cap and how
directly its word pairs approach the match. Convergence is exploratory.
Path efficiency was preregistered before the GLM run and supports a
narrow GLM-5.3 fixed-start self-play claim.[^sources]

## Game and round convention

As One is a two-player word-association game adapted from the Word
Synchronization Challenge [@cazalets2025benchmark]. Both players receive
the same pre-round snapshot with the current pair, rules, used-word
list, and cap. Simultaneous responses stay hidden. A response is
parsed as one lowercased alphabetic token and must be new. An invalid
response does not replace that player's word. The player may retry, at
most three times. The dyad wins only when both submit the same valid,
new word in that round.

All analyses use **16 total rounds including the opening pair**. A fixed
pair is round 1 and leaves up to 15 submitted moves. Identical fixed
starts are immediate round-1 matches. Under free choice, the first
submitted words are outcomes and constitute round 1. A round-16 match
wins. $p_{\mathrm{match}}$ is the probability of a valid match by round
16. Timing censors misses and protocol errors at 16.

## Human baseline and initializations

Human evaluation uses the public English human-human games from the Word
Synchronization Challenge [@cazalets2025human]. The source repository is
@finebouche2025word. The baseline contains 87 games, including 78 wins and 9
in-progress records. Humans chose first words freely before playing
simultaneously.

Fixed start freezes each observed human pair and supplies it as round 1.
Four identical normalized starts are removed, leaving 83 nonidentical
starts. This is a starting-pair replication in a different interaction
context. Free choice creates 87 independent slots. The models' first
words are outcomes. We do not pool initializations because their opening
words have different causal status. The fixed-start human source lacks a
separate harness, but its stored round counts support the same capped
cumulative and mean-round summaries used for the model arms. Free-choice
timing remains a separate comparison.

## Model conditions and repeated units

We tested self-play and ordered cross-play among three model families.
Sol (`gpt-6.2-sol`, OpenAI API) used low reasoning effort,
`max_completion_tokens=2048`, and `store=false`. Its manifests record no
temperature. DeepSeek (`deepseek-v4.1-flash`, Ollama Cloud) used
temperature 1.0, no reasoning effort, and 2048 maximum tokens. GLM
(`glm-5.3`, Ollama Cloud) used temperature 1.0, low reasoning effort,
and 2048 maximum tokens. All use the default prompt policy. Manifests
record exact prompts, settings, and dataset hashes.

Each model unit is repeated three times. A fixed-start arm
therefore has 249 units (83 starts times three repetitions). A
free-choice arm has 261 (87 slots times three). Repetitions are not
independent games. Comparisons average within source starting pair or
slot before bootstrap resampling. One free-choice Sol/DeepSeek protocol
error is retained but excluded from the valid denominator, leaving 260
units.

## Semantic trajectories and path efficiency

We embed each matched game's simultaneous word sequence and compute
cosine distance at every round. Equal words receive exactly zero
distance. Word2Vec
[@mikolov2013wordvec] and GloVe [@pennington2014glove] use exact,
lowercased lookup. MiniLM (`all-MiniLM-L6-v2`) uses the pinned revision
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`
[@sentence_transformers_minilm].

Let $d_t$ be the distance at round $t$, with $d_0$ the opening pair and
$d_T$ the match. Path efficiency is

$$
\mathrm{PE}
= \frac{\lvert d_0-d_T\rvert}
{\sum_{t=0}^{T-1}\lvert d_{t+1}-d_t\rvert}.
$$

The denominator is total variation and the numerator net reduction.
Initial-distance normalization cancels, so embedding scale has no
effect. A value of 1 denotes monotone movement. Lower values indicate
wandering relative to net progress.

A game qualifies only if matched with at least four total rounds.
Shorter games lack a measurable path. In-progress games have truncated
reductions. Exact Word2Vec or GloVe lookup excludes a game if any word is
out of vocabulary. Missing embeddings are never zero. Fixed-start
coverage (human/GLM) is 74/87 and 249/261 for Word2Vec, 79/87 and 252/261
for GloVe, and 87/87 and 261/261 for MiniLM.

## Paired analysis and claim status

The confirmatory contrast is paired GLM-5.3 fixed-start self-play minus
human path efficiency, averaging GLM repetitions. The advance gate
requires at least 16 qualifying self-play games. Observed gate samples
contain 50 Word2Vec, 49 GloVe, and 55 MiniLM games. Paired samples
contain 10, 10, and 13 starts. Bootstrap resampling uses 5,000
replicates, seed `20251205`, and two-sided 95% percentile intervals.
The preregistration specified mean and median intervals. The frozen
record contains only mean intervals, so no median is claimed.

Promotion requires two embedding intervals excluding zero, MiniLM not
reversing direction, and a passing gate. The claim is therefore
supported only for GLM-5.3 fixed-start self-play versus the historical
human baseline. Other dyads, free-choice trajectories, and behavioral
convergence remain exploratory. No direction-change result is reported.

## Exclusions and limitations

Fixed start excludes four identical starts, free choice excludes one
protocol failure from valid denominators, and trajectories exclude
unmatched, short, or out-of-vocabulary games. Requiring a match with at
least four rounds selects on success and duration. Length may remain
confounded with path efficiency. Paired samples contain 10 to 13 starts.

Human data come from a historical interface and population that need not
match the API harness. Fixed starts hold only opening words constant,
not instructions, deliberation, or interaction conditions. Same-model
self-play shares prompt and decoding conditions. Path efficiency is a
behavioral summary under a chosen embedding, not evidence of internal
representation, a semantic world, search, or causal mechanism.

[^sources]: Design and evidence records: [claim DAG](../../claim-dag.md),
    [evidence map](../../evidence-map.md), and
    [preregistration](../../../docs/preregistration-path-efficiency-glm.md).
    Run manifests and machine-readable summaries accompany the artifact.
