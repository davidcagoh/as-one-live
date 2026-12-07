# Review: Experimental Design and Statistics

Scope: current canonical manuscript, evidence map, frozen analysis summaries,
GLM decision record, claim ledger, and rendered inspection PDF.

## Blocking

None.

## High-risk findings

1. **Historical human comparison.** C1 compares API model panels with historical
   human games from a different interface and population. The manuscript labels
   C1 exploratory, keeps the baseline mismatch visible, and avoids general
   superiority language. No further prose change is required for the inspection
   paper.
2. **Small paired sample for C2.** The confirmatory contrast uses 10, 10, and 13
   paired starts. Word2Vec crosses zero. The paper reports these facts in the
   Abstract, Results, Discussion, and Conclusion. The promoted claim is limited
   to GLM-5.3 fixed-start self-play.
3. **Selection on success and duration.** C2 requires matched games with at least
   four total rounds. The manuscript states that this conditions on success and
   duration and may confound path efficiency with game length. It does not treat
   the metric as selection-free.
4. **Frozen decision dependence.** The C2 promotion calculation is preserved in
   a frozen decision record, while an end-to-end generator remains gap `G1`.
   The paper identifies the record as canonical and the verification report
   marks the missing generator as open.

## Optional improvements

- A later submission could include an exact-length sensitivity analysis and a
  discrete-time hazard or joint longitudinal model.
- A contemporaneous, interface-matched human replication would reduce the main
  C1 and C2 identification risk.

## Strengths

- Statistical units distinguish starts or slots from repeated games.
- Repetitions are averaged before pair-level resampling.
- The paper reports all three embeddings and the Word2Vec zero crossing.
- C1 and C2 have separate evidential status.
- The claim ledger covers all 20 claims with valid anchors.

## Disposition

No blocking or unresolved high-severity issue remains. The current limitations
are disclosed and appropriate for an inspection paper.
