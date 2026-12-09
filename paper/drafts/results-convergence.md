## Fixed-start convergence (C1)

We first asked whether dyads matched within 16 total rounds when both players
received the same fixed opening pair. After excluding four identical
normalized starts from the 87 human source games, the comparison contained 83
nonidentical starts. The fixed pair is round 1, and misses are censored at
round 16. Figure 1 plots cumulative convergence and the corresponding censored
mean over this same denominator.

![Figure 1: cumulative fixed-start convergence](../assets/fig1-fixed-start-convergence.svg)

> **Figure 1: Cumulative convergence on fixed starts.** [Caption placeholder:
> Use the Figure 1 caption in `paper/figure-contract.md`. The final caption
> must describe the cumulative match panel and the round-16 censored-mean
> panel over the same 83 nonidentical starts, with the fixed start counted as
> round 1 and misses censored at 16. It must report human 61/83 (73.5%; mean
> 7.96 rounds), tested self-play at 100% with source-start means of 2.28,
> 2.67, and 2.98 rounds, repetition averaging within starting pair, intervals
> resampling the 83 starts, and C1's exploratory status.]

The historical human games matched in 61/83 cases (73.5%), with a round-16
censored mean of 7.96 total rounds. Their cumulative curve therefore reached
73.5% only by the cap; the remaining 22 starts did not match within the
observed window. This mean treats every missed start as a 16-round observation
rather than averaging only successful games.

On the same 83 starts, all tested self-play panels reached 100%. Sol and GLM
contributed three repetitions per start, yielding 249/249 matching units in
each panel; DeepSeek contributed one unit per start and matched 83/83. After
averaging repetitions within each start and giving the 83 starts equal weight,
the censored means were 2.28 rounds for Sol, 2.67 for DeepSeek, and 2.98 for
GLM-5.3. Thus the full cumulative curves reached 100% for these panels, while
their timing concentrated in approximately the first three total rounds.

These self-play summaries do not characterize every tested model dyad. After
combining the 30 nonidentical pilot starts with a 53-start top-up, all 83
nonidentical starts were available for both Sol/DeepSeek orientations. Each
mixed arm matched 249/249 repeated units and averaged 4.49 rounds with Sol in
seat A and 4.40 with DeepSeek in seat A. Mixed minus Sol self-play, averaging
the two mixed orderings within each start, was 2.16 rounds slower (95%
bootstrap interval [1.81, 2.52]); it was slower on 72 starts, equal on 10, and
faster on one. GLM-containing mixed arms matched 98.8% to 100% and averaged
3.71 to 4.44 rounds across 249 repeated units per arm. The tested panels
therefore show high match frequency with heterogeneous timing, rather than a
uniform ordering across model mixtures.

A separate exploratory free-choice comparison supplies corroborating context.
Human games matched in 65/87 cases (74.7%; capped mean 7.64 rounds), whereas
the tested model arms matched 99.2% to 100% with capped means from 1.79 to 4.39
rounds. Free choice makes the first words outcomes rather than controlled
covariates, and the tested model first-word choices were concentrated on a
small set of frequent words. This comparison is therefore vulnerable to a
peaked-prior confound and does not replace the fixed-start result. One
Sol/DeepSeek protocol error is preserved but excluded from the 260 valid units;
treating it as censored adds one unit without changing the matches.

C1 remains exploratory and provisional. The fixed-start analysis supports only
a descriptive difference between the tested self-play panels and the
historical human sample under this protocol. It holds opening words constant
but does not remove differences in interface, instructions, participant
population, player harness, sampling, or repetition. It establishes neither
general LLM superiority nor a universal ranking, and it does not identify a
direction-change mechanism or an internal representational difference.
