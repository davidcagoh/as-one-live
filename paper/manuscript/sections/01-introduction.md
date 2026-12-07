# Introduction

Two people playing a word-association game must do more than retrieve familiar
words: they must repeatedly choose words that a partner can also choose without
communication. Their agreement and the route to agreement therefore provide a
behavioral view of lexical-semantic convergence. We operationalize that view in
As One, a cooperative game derived from the Word Synchronization Challenge
[@cazalets2025benchmark]. Both players receive the same current word pair and
history, but neither sees the other player's simultaneous response. A round is
won only when both submit the same new, valid word. Comparing observed word
sequences across dyads lets us ask whether they reach agreement equally often
and whether they approach agreement through comparably direct trajectories.

We ask two questions. First, do tested language-model self-play dyads match
more often and sooner than historical human dyads on fixed starting pairs?
Second, once a game matches, does its word sequence reduce embedding-defined
semantic distance in a more direct way? The introduction previews both answers.
On 83 nonidentical fixed starts, historical human games matched in 61 cases
(73.5%), whereas the tested Sol, DeepSeek, and GLM-5.3 self-play panels all
matched within the 16-round cap. This convergence result (C1) is exploratory:
tested model self-play panels **matched more often** than the historical human
sample, with capped means from 2.28 to 2.98 rounds, but no held-out
confirmatory behavioral comparison isolates a general model effect. The
trajectory result (C2) is narrower and confirmatory. Under the frozen
path-efficiency rule, GLM-5.3 fixed-start self-play had **higher path
efficiency** than matched historical human games. The estimated GLM-minus-human
difference was +0.150 (95% CI [-0.010, 0.318]) in Word2Vec, +0.135
([0.010, 0.247]) in GloVe, and +0.198 ([0.017, 0.359]) in MiniLM. The rule
promoted C2 because two intervals excluded zero and MiniLM did not reverse
direction, not because every embedding agreed.

The distinction between C1 and C2 matters because they answer related but
unequal questions. C1 concerns whether a dyad matched at all and how many
rounds passed before it did. It spans several tested model configurations and
uses a historical human baseline. C2 concerns the geometry of only matched
games and is supported for one population: GLM-5.3 fixed-start self-play versus
historical human-human play. A dense model condition producing a more direct
trajectory does not promote every model comparison, nor does it explain why the
trajectory was more direct.

The game has two initializations, and we keep them separate. With a fixed
start, an observed human opening pair supplies round 1, leaving up to 15
submitted moves. The human baseline contains 87 games
[@cazalets2025human]; four identical normalized starts are removed because
they are immediate matches, leaving 83 nonidentical starts. A fixed start
prevents the first move from becoming an outcome, so it controls exposure to a
peaked first-word prior. It does not turn historical human play into a
controlled replay: the human data retain their original interface,
instructions, timing, population, and interaction conditions. In free choice,
by contrast, each first word is an outcome. We retain a free-choice comparison
as corroborating context but do not pool it with fixed starts, because the
first words have different causal status across the two protocols.

For trajectory analysis, we embed each simultaneous word pair and compute
cosine distance at every round, using Word2Vec, GloVe, and MiniLM. Path
efficiency divides the net reduction in distance by the total variation along
the sequence. A value of 1 denotes monotone movement toward the match; lower
values indicate more backtracking for the same net progress. Higher path
efficiency therefore means a more direct path in an external,
embedding-defined space. It is not a measure of a player's internal
representation or of semantic understanding. The confirmatory contrast also
conditions on games that matched with at least four total rounds and pairs GLM
and human games by canonical starting pair.

The closest prior comparison is Cazalets et al. [@cazalets2025human], who
compare human-human and human-GPT-4o synchronization and find similar task
success but slower successful convergence with the model. Their study
establishes direct human-model comparison and motivates fixing human opening
pairs for replication. Here we add a paired, whole-trajectory score and
evaluate it under a rule fixed before the GLM run. This contribution is
behavioral and conditional. It describes convergence under one game, three
model families, the registered embeddings, and disclosed exclusions. The
design does not identify search, prompt following, decoding, or a causal
training mechanism. Two GLM instances in self-play share a prompt and model
snapshot, so correlated outputs remain a leading alternative explanation for a
direct-looking sequence. The human comparison also retains a historical
harness mismatch. Selection on matched games with at least four rounds leaves
10 to 13 paired starts and may confound path efficiency with game length.
Exact Word2Vec and GloVe lookup additionally removes out-of-vocabulary games.
The results therefore do not establish general LLM superiority, a universal
ordering across model dyads, or a representation-level difference.

Section 2 positions this study against prior work on word association,
human-model synchronization, coordination, and representational measurement.
Section 3 specifies the game, human baseline, model conditions, repeated units,
path-efficiency calculation, and frozen promotion rule. Section 4 reports the
exploratory fixed-start convergence result, the free-choice context, and the
narrow GLM path-efficiency result, including its embedding-specific intervals.
Section 5 separates the measured differences from competing policy and
baseline explanations and states the selection, length, and coverage limits.
Section 6 concludes by retaining only the claims licensed by these analyses
and identifies the controls needed before a broader mechanism claim can be
evaluated.
