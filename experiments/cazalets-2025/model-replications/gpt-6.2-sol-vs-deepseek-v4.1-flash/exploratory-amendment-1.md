# Exploratory Amendment 1: Sol–DeepSeek Full Panel

## Status and rationale

This amendment was fixed after the original dry run and before canary.
The original behavioral eligibility screen is retained as historical
evidence but no longer governs progression.

The original dry runs passed every technical requirement. They failed
the self-play-derived convergence thresholds because mixed-model play
was slower and produced one valid 16-round draw. Treating those
behavioural outcomes as eligibility failures would prevent measurement
of the symmetry-breaking question. This amended run is therefore
**exploratory**, not confirmatory.

## Frozen design

- Reuse the technically validated three-game dry records under both
  existing orientation run IDs.
- Run the first 32 SHA-ranked starting pairs.
- Run three repetitions per starting pair.
- Run both seat orientations independently.
- Stage sizes per orientation: canary 15 games, half 48 games, full 96
  games.
- Spend cap: USD 5 per orientation and USD 10 combined.
- Model configurations and prompts remain unchanged from the dry run.

## Progression gates

Every stage must satisfy:

- exact expected result count;
- complete schema-v2 decision traces;
- zero result errors;
- 100% provider token-usage coverage;
- at most 5% unparseable successful responses;
- at most 20% both-invalid played rounds;
- exact cost reconciliation;
- manual review of 3–5 full raw records;
- advancing logs with no traceback, killed process, or spend overrun.

Match rate, draws, played rounds, latency, and token spend are outcomes,
not progression gates. A slow or drawn game is valid evidence unless a
technical check fails or traces show a repetition/transport defect.

## Concurrency

- Canary: two orientations sequentially, two workers each.
- Half: both orientations concurrently, two workers each.
- Full: both orientations concurrently, two workers each.

The half stage is the first simultaneous variant run. If progress stalls
or shared rate-limit contention appears, inspect the logs before
changing worker count.

## Inferential status

This run supplies an exploratory empirical description of how breaking
identical-model symmetry changes match probability and convergence
time. It does not confirm a population effect and cannot be reported as
preregistered confirmatory evidence.
