# Public Beads Snapshot

Snapshot date: **2026-12-09**

The canonical working tracker is the embedded Beads/Dolt database in the
maintainer's local checkout. This directory publishes a sanitized,
read-only snapshot so collaborators can inspect the complete issue graph
without access to the live database.

- [Machine-readable issue graph](issues.jsonl)
- [Issue summary table](issues.csv)
- 133 issues: 93 closed, 2 in progress, 38 open
- Personal email addresses are replaced with the GitHub handle

The JSONL file is generated from `bd export --scrub`, sorted by issue ID,
and sanitized. It includes titles, status, priority, descriptions,
acceptance criteria, notes, labels, dependencies, and close reasons.

## Current Focus

| ID | Status | Work |
|---|---|---|
| `aso-o32` | open | Cross-policy research program epic |
| `aso-o32.2.4` | in progress | Specify statistical units, repetitions, power, and holdouts |
| `aso-o32.2.4.7` | ready | Integrate the model panel into the statistical plan and claim register |
| `aso-o32.9` | open | Paper task graph; inspection paper complete, external release pending |
| `aso-o32.9.27` | ready | Final submission and release gate |

## Latest Evidence

- Corrected fixed-start Sol self-play: 249/249 matches, mean 2.28
  total rounds after excluding identical starts.
- Corrected fixed-start mixed pairings now cover all 83 nonidentical
  starts: 4.49 total rounds with Sol in seat A and 4.40 with
  DeepSeek in seat A. The mixed-minus-Sol-self effect is 2.16 rounds
  [1.81, 2.52], slower on 72 starts, equal on 10, and faster on one.
- Human free choice matched within 16 rounds in 65/87 games (74.7%).
- Free-choice model arms matched at or above 99.2%, with means from
  1.79 to 4.39 total rounds.
- Mixed Sol/DeepSeek took 2.60 more capped rounds than Sol self-play;
  DeepSeek/Sol took 1.74 more than DeepSeek self-play.
- Four-arm free-choice panel spend: `$1.032166` under the USD 8 guard.
- One Sol/DeepSeek unit is preserved as a protocol stop after repeated
  invalid responses.
- The GLM-5.3 panel completed 2,610 games across five GLM-containing
  dyads and two initialization regimes. Nine arms passed strict gates;
  one Sol/GLM protocol stop is preserved.
- GLM self-play matched 261/261 under free choice in 2.59 capped rounds;
  mixed GLM arms took 3.42-4.01. The corrected fixed-start means were
  2.98 for GLM self-play and 3.71-4.44 for mixed arms.
- The GLM panel used 16,343 calls, 2,398,903 tokens, and `$4.006513`.
  GLM accounted for `$2.845922` of that spend.
- Exact distances-only trajectories are available for all three
  preregistered embeddings. Coverage starts from 261 GLM input games;
  exact OOV lookup leaves 249 analyzable Word2Vec units, 252 GloVe
  units, and 261 MiniLM units. OOV words are recorded per manifest.
- The eight-arm embedding trajectory artifact now covers all 83
  nonidentical starts for both Sol/DeepSeek orientations. Updated
  MiniLM qualifying path efficiency is 0.644 [0.608, 0.679] for
  Sol/DeepSeek and 0.636 [0.601, 0.672] for DeepSeek/Sol. WordNet
  trajectories remain unchanged and retain 851 games per measure.
- The figure pipeline has been rebuilt and verified: corrected
  cumulative round accounting, a three-embedding path-efficiency dot
  plot, and the 27-row paired comparison table. All supplied
  checkpoint tables reproduce.
- Path efficiency is the sole preregistered trajectory-shape primary
  and is narrowly supported for GLM-5.3 fixed-start self-play against
  the human baseline.
- The paper workspace now builds canonical Markdown with tracked
  citations, footnotes, assets, bibliography, generated LaTeX, PDF
  verification, and stale-source rejection.
- The 13-page inspection paper is assembled at
  `paper/latex/as-one-paper.pdf`. All claims, citations, figures, and pages
  passed the final verification workflow.
- Four reviewer perspectives have current dispositions. No
  inspection-paper blocker remains.
- A clean clone passed 105 tests, paper build and verification, the three
  archived analysis regenerations, and byte-identical figure reproduction.

The model-panel result remains exploratory. Confirmatory held-out work is
still required before promoting the main policy-pairing claim.

## Next Decision

`aso-o32.9.27` remains open. External release needs venue formatting,
anonymity, disclosure and checklist work, service-contributor readiness,
and explicit author approval. The inspection paper itself is ready for
author review.

## Refresh

From the local repository with the live Beads database:

```bash
bd export --scrub -o /tmp/as-one-live-beads-current.jsonl
jq -s -c \
  'sort_by(.id)[] | walk(if type == "string" then gsub("[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}"; "davidcagoh") else . end)' \
  /tmp/as-one-live-beads-current.jsonl > docs/beads/issues.jsonl
jq -r -s \
  '(["id","title","status","priority","issue_type","parent","dependency_count","dependent_count","labels"] | @csv), (.[] | [.id,.title,.status,.priority,.issue_type,(.parent // ""),(.dependency_count // 0),(.dependent_count // 0),((.labels // []) | join(";"))] | @csv)' \
  docs/beads/issues.jsonl > docs/beads/issues.csv
```

Commit and push the refreshed snapshot after reviewing that no private
metadata entered the export.
