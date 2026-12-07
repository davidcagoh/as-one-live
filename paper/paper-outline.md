# Paper Outline: As One as a Probe into the Semantic World of LLMs

Structure follows CSC2552 (Ashton Anderson): front matter, meat, back matter.
Three figures: cumulative convergence curves, path-efficiency explainer,
path-efficiency dot plot.

## Front matter

### Motivation

Much remains to be understood about the linguistic-semantic level of
reality that LLMs live in, versus how humans experience words and
associations. Models produce fluent language, but whether they inhabit
the same world of meaning is an open question. As One is a probe into
that world, because two players must converge on the same word with no
direct communication, so the path they take reveals how they navigate
meaning.

### Research question

Do LLMs live in the same semantic world as humans, and does the shape
of their convergence reveal a difference?

### Concrete operationalization

In the As One word game, do LLM dyads match faster than human dyads,
and is the path they take to the match more direct? Speed is match
rate and capped mean rounds on fixed human starting pairs under a
16-round cap. Directness is path efficiency, the net reduction in
distance divided by the total variation along the trajectory.

## Meat

### Methods

The game and the 16-round protocol; the human baseline from Cazalets
et al., 87 games; the models, Sol, DeepSeek, and GLM; fixed-start
pairs as the control for the peaked prior in free choice; trajectories
in MiniLM, Word2Vec, and GloVe with exact lookup; qualifying games are
matched in at least 4 rounds; the preregistered confirmatory test for
path efficiency.

### Results, first claim: models converge faster

Figure 1, the cumulative convergence curves on fixed starts, shows
Sol, DeepSeek, and GLM reaching 100 percent while humans plateau at
73.5 percent. The free-choice peak in first words is the confound,
and forcing human starting pairs is the control that keeps the claim
standing.

### Results, second claim: models take a more direct path

Figure 2, the explainer, shows how path efficiency is computed from a
real GLM game and a real human game. Figure 3, the dot plot, shows the
spectrum across all ten populations, with humans lowest, self-play
highest, and cross-play in between. The confirmatory test promotes the
claim, and the robustness checks hold under Wu-Palmer and free
association. Direction-change count is dropped, because its per-step
rate does not survive length normalization.

## Back matter

### Interpretation

The two claims together say the difference is in shape, not just
speed. Models walk straight to the match, humans wander, and mixed
pairs fall in between, which is consistent with model guesses being
more correlated across rounds. That pattern is what you would expect
if models and humans navigate different semantic worlds.

### Limitations

Qualifying games are the longest and hardest ones, so the sample is
selected; the paired confirmatory n is small at 10 to 13 pairs; MiniLM
is the figure measure while the other embeddings are the robustness
check; WordNet covers only 5 human games, so that check is noisy.

### Open questions and research directions

The main one is JEPA-trained language models versus these next-token
models. If the training objective shapes the semantic world a model
lives in, then a JEPA model should converge differently in As One
than the models tested here, and that difference would bear directly
on the Platonic Representation Hypothesis, which claims different
models converge on the same representation of reality. Testing that
claim is the next step.
