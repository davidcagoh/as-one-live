# Review: Semantic Interpretation and PRH Framing

Scope: current abstract, Introduction, Related Work, Results, Discussion,
Conclusion, and rendered figures.

## Blocking

None.

## High-risk findings

1. **Behavioral evidence to semantic-world inference.** Path efficiency is an
   external embedding summary. The manuscript states that internal
   representation, semantic understanding, causal mechanism, and semantic-world
   difference remain outside scope. This boundary appears in the Introduction,
   Methods, Results, Discussion, and Conclusion.
2. **Same-model output correlation.** Self-play shares prompt, model snapshot,
   temperature, and decoding conditions. The Discussion names correlated output
   as a leading alternative explanation. No claim attributes directness to a
   shared semantic geometry.
3. **PRH and JEPA.** The paper treats both as future work and motivation. It
   states that PRH is untested, JEPA does not yet play this game, and alignment
   between internal representations is not measured.
4. **Exploratory population display.** Figure 3 shows unequal denominators and
   protocol differences. Its title and caption now describe an exploratory
   display across tested populations rather than a general model-human ranking.

## Optional improvements

- A future representation study could link common-stimulus alignment measures
  prospectively to trajectory behavior.
- A JEPA player would need a fixed predictor, latent target, action rule,
  vocabulary, prompt, and search budget before comparison.

## Strengths

- The title identifies a behavioral probe, not proof of a semantic world.
- Figure titles and annotations no longer make untested general comparisons.
- The paper separates lexical agreement from partner-specific grounding.
- It reports the behavioral result without assigning an internal mechanism.

## Disposition

No blocking or unresolved high-severity issue remains. PRH, JEPA, and
semantic-world questions are correctly retained as future work.
