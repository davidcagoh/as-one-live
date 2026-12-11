# Protocol and Methods (redraft)

> Notes for David. Formula used: five questions for a methods section
> (What did you do? How did you do it? Who did what? Why did you do it
> that way? When were the decisions made?), from JACC, "Writing the
> Methods: Advice and Aspirations" (2026). Applied as: architecture
> first, then one decision per paragraph, each decision in What, How,
> Why order, topic sentence first. This revision applies the
> one-sentence-per-idea rule throughout, 7 December 2026, including the
> exclusions rewrite we worked out in chat. The reusable template for
> this way of writing is `academic-writing-templates.md` in this folder,
> entry 1 of a growing collection of templates, formats, and formulas.
> This revision follows your rule that a methods section states the
> method, not the history of the project: the paired comparison covers
> all nine model populations, and the
> direction-change drop is not mentioned here at all. That history lives
> in the preregistration amendment and the decision record of 6 December
> 2026. The median-intervals deviation also lives there, not here. Two
> whys for you to verify against the records: three repetitions to
> average out sampling noise, and three embeddings so the result does
> not rest on one representation. The Hall 2014 citation uses a
> placeholder key `[@hall2014mindmeld]` because `references.bib` has no
> Hall entry yet.

## Protocol and Methods
### Setup and Conventions of the As One word game

As One is a party game by Clarendon Games similar to the viral TikTok
trend "Running a lap until we say the same word". Two players try to say the same word at the same time. In our setup, aligned with the Cazalets dataset [@cazalets2025benchmark], 
both players receive the same pre-round snapshot with the rules of the game and a list of words that have been used, including the most recent pair of words. Both players submit a word (validated as a new lowercased alphabetic token with three tries for invalid submissions), which is revealed simultaneously. A pair of players wins only when both submit the same valid, new word in that round.

We cap the total number of rounds at 16 as in the Cazalets dataset. We first allow players to choose any starting words for the first round. We then run a second experiment where the LLM players are given fixed words for round 1, matched to an observed human game in the Cazalets dataset. This allows us to isolate the effect of LLM-moves in As One beyond choices that are simply most likely in distribution; under free choice, we found that models tend to output the same few frequent starters. 
### Measurements 

The study has two parts. The first part compares how quickly
pairs converge over both free-word games and fixed-starting-word games. The
second part compares how "directly" the words converge. To do this, we measure the cosine embedding distances between each pair of words submitted by the players each round. This forms a trajectory of embedding distances from the starting words to the end of the game (frequently ending in a match––where embedding distance is zero). We compute a metric we call "path efficiency": the net reduction in embedding distance divided by
the total variation along the trajectory, such that a value of 1 means monotone
movement toward the match. We then compare the LLM-played games to a human baseline derived from Cazalets and colleagues [@cazalets2025human]. To keep the effects measurable, we only consider games of at least four rounds. (Games won on the second round, for example, have a path efficiency that is trivially 1.)
#### Path efficiency

We embed each matched game's simultaneous word sequence and compute
cosine distance at every round. We use three embeddings so the result
does not rest on one representation. Word2Vec [@mikolov2013wordvec] and GloVe
[@pennington2014glove] use exact, lowercased lookup. MiniLM
(`all-MiniLM-L6-v2`) uses the pinned revision
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`
[@sentence_transformers_minilm]. MiniLM covers every word in the
data; a game with any out-of-vocabulary word for GloVe and Word2Vec is
excluded. 

Let $d_t$ be the distance at round $t$, with $d_0$ the opening words
and $d_T$ the match. Path efficiency is

$$
\mathrm{PE}
= \frac{\lvert d_0-d_T\rvert}
{\sum_{t=0}^{T-1}\lvert d_{t+1}-d_t\rvert}.
$$

The numerator is net reduction, the distance covered from the opening
words to the match. The denominator is total variation, the sum of every
round-to-round distance change. A value of 1 denotes monotone movement.
Lower values indicate wandering relative to net progress. Embedding
scale has no effect, because the ratio cancels the initial distance.
### Human baseline

Human evaluation uses the public English human-human games from the Word
Synchronization Challenge [@cazalets2025human]. The baseline contains 87 games' words and round counts, including 78 wins and 9 in-progress records. Humans chose first words freely before playing simultaneously, and we similarly run 87 free-choice games where the LLMs can choose any starting word. 

In our fixed-starting-word games, we start LLM players with words that the humans started with in their first round. After removing 4 cases where humans started with the same word, this left 83 nonidentical starts as our control. 
### Model conditions and repeated units

We tested three model families, where we got them to play against a copy of themselves, and play against each other. 
- Sol (`gpt-6.2-sol`, OpenAI API) used low reasoning effort,
`max_completion_tokens=2048`, and `store=false`. 
- DeepSeek (`deepseek-v4.1-flash`, Ollama Cloud) used no reasoning effort, and 2048 maximum tokens. 
- GLM (`glm-5.3`, Ollama Cloud) used low reasoning effort,
and 2048 maximum tokens. All use the default prompt policy and temperature settings (1.0 where applicable). Manifests record exact prompts, settings, and dataset hashes.

Each model unit is repeated thrice to average out sampling noise: for instance, 83 games with fixed starting pairs times three repetitions is 249 units, whereas we play a total of 87 times three is 261 units of free-choice games. We average the results within source starting words or free slot, before bootstrap resampling. (In this way, one hard starting word cannot dominate the result through its repetitions.)

We compared each of the nine model populations with matched historical human-human play, subtracting the human value from the model value and averaging repetitions within canonical starting pair before resampling. Paired differences use bootstrap resampling, with 5,000 replicates, seed 20251205, and two-sided 95% percentile intervals on the mean.

One free-choice Sol/DeepSeek unit had a protocol failure. We kept the
record but excluded it from the valid count. That leaves 260 units.

### Exclusions and limitations

As earlier mentioned, we excluded four fixed-start pairs because both words were identical, and one Sol/DeepSeek free-choice game had a protocol failure leaving 260 of 261 units. We consider the path efficiency of a trajectory when the game
matched and lasted at least four rounds. We accept that length may be confounded with path efficiency. 

We acknowledge that the harness used to play the LLM games differs from the historical interface and population used for our human baseline. We also acknowledge that path efficiency is a descriptive behavioral summary under a chosen embedding, leaving investigations into internal representation and causal mechanism for future work. 
