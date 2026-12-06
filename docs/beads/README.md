# Public Beads Snapshot

Snapshot date: **2026-12-06**

The canonical working tracker is the embedded Beads/Dolt database in the
maintainer's local checkout. This directory publishes a sanitized,
read-only snapshot so collaborators can inspect the complete issue graph
without access to the live database.

- [Machine-readable issue graph](issues.jsonl)
- [Issue summary table](issues.csv)
- 89 issues: 48 closed, 3 in progress, 38 open
- Personal email addresses are replaced with the GitHub handle

The JSONL file is generated from `bd export --scrub`, sorted by issue ID,
and sanitized. It includes titles, status, priority, descriptions,
acceptance criteria, notes, labels, dependencies, and close reasons.

## Current Focus

| ID | Status | Work |
|---|---|---|
| `aso-o32.2.4.6` | human decision, in progress | Decide whether GLM becomes an exploratory generalization arm |
| `aso-o32.2.4.9` | blocked | Freeze Sol-GLM configs if the decision is GO |
| `aso-o32.2.4.10` | blocked | Run the staged Sol-GLM panel after configuration |
| `aso-o32.2.4.7` | blocked | Integrate the model panel into the statistical plan and claim register |
| `aso-o32.7.1` | open | Write the research report and audit claims |
| `aso-o32.7.2` | open | Package the final reproducible artifact and data documentation |
| `aso-o32.7.3` | open | Conduct full program completion review |

## Latest Evidence

- Sol self-play: 261/261 matches, mean 1.28 rounds.
- Sol versus DeepSeek: 191/192 matches across both orientations.
- Mixed play averaged 3.50 rounds versus 1.30 for Sol self-play on the
  same 32 pairs.
- Paired increase: 2.20 rounds, bootstrap 95% interval `[1.64, 2.77]`.
- Seat orientation showed no reliable aggregate advantage.
- Public artifact and clean-clone verification completed on 2026-12-06.

The model-panel result remains exploratory. Confirmatory held-out work is
still required before promoting the main policy-pairing claim.

## Next Decision

`aso-o32.2.4.6` asks whether to authorize GLM as a third exploratory
model-family arm.

- **GO:** `aso-o32.2.4.9` freezes the GLM configuration, then
  `aso-o32.2.4.10` runs the same 32-pair, three-repetition,
  both-orientation design with technical gates only.
- **NO-GO:** `.9` and `.10` close with the decision rationale; the
  current finding remains limited to Sol versus DeepSeek.

The recorded recommendation is GO only if cross-model-family
generalization is the immediate research goal.

## Refresh

From the local repository with the live Beads database:

```bash
bd export --scrub -o /tmp/as-one-live-beads-current.jsonl
jq -s -c \
  'sort_by(.id)[] | walk(if type == "string" then gsub("[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}"; "davidcagoh") else . end)' \
  /tmp/as-one-live-beads-current.jsonl > docs/beads/issues.jsonl
jq -r -s \
  '(["id","title","status","priority","issue_type","parent","dependency_count","dependent_count","labels"] | @csv), (.[] | [.id,.title,.status,.priority,.issue_type,(.parent // ""),(.dependency_count // 0),(.dependent_count // 0),(.labels | join(";"))] | @csv)' \
  docs/beads/issues.jsonl > docs/beads/issues.csv
```

Commit and push the refreshed snapshot after reviewing that no private
metadata entered the export.
