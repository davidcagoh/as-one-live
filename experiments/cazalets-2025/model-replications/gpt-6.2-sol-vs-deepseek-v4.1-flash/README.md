# GPT-6.2 Sol versus DeepSeek Pilot

This study breaks identical-model symmetry using the first 32 pairs in
the frozen SHA-256 `gameId` ordering.

- Arms: `gpt-6.2-sol`/`deepseek-v4.1-flash` and the reverse seat order
- Repetitions: three per starting pair and orientation
- Combined stage targets: 6, 30, 96, and 192 games
- Spend cap: USD 10 total

Each orientation has its own run ID because player order is part of run
identity. Use `players-gpt-deepseek.json` and
`players-deepseek-gpt.json`; do not merge the run directories.

For each orientation, run these pair limits and repetition limits:

| Stage | `--limit` | `--repetition-limit` | Games this orientation |
|---|---:|---:|---:|
| Dry | 3 | 1 | 3 |
| Canary | 5 | 3 | 15 |
| Half | 16 | 3 | 48 |
| Full | 32 | 3 | 96 |

Use a USD 5 cap on each orientation run; the combined two-orientation
cap is USD 10. The harness cap applies per run, so the operator must
check both run summaries before advancing. Every invocation must
include `--max-estimated-cost-usd 5`.

The analysis compares paired starting-pair outcomes by orientation and
asks whether fast convergence survives breaking identical-model
symmetry. GLM is not run until the post-pilot human decision.

## Dry Gate Outcome

The pre-registered screen failed for both seat orientations, so canary,
half, and full stages were not started.

| Orientation | Games | Matches | Mean rounds | Median | Calls | Cost (USD) | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| Sol A / DeepSeek B | 3 | 3 | 6.000 | 4 | 36 | 0.006565 | FAIL: rounds |
| DeepSeek A / Sol B | 3 | 2 | 7.333 | 5 | 46 | 0.008530 | FAIL: match rate, rounds |

The reverse orientation included a valid 16-round draw on `hot`/`hot`.
All 82 calls had complete usage, zero API errors, and reconciled cost;
two invalid repeats were correctly rejected and retried. The failure is
therefore behavioral eligibility under the original screen, not a
harness defect.

The dry result is consistent with symmetry-breaking: introducing
different player policies materially reduced rapid convergence in these
three exploratory pairs. Changing the threshold after observing this
result would be post-hoc. Any larger exploratory run needs a separately
recorded protocol amendment and decision about its inferential status.

See the [dry decision memo](cross-model-dry-decision.md) for paired
outcomes, trace interpretation, token ownership, and the human decision
options.

The director approved an exploratory full-panel run. Its technical-only
progression rules and inferential status are frozen in
[Exploratory Amendment 1](exploratory-amendment-1.md).

## Full Exploratory Result

Both orientations completed all 96 games and passed every technical
gate. Mixed-model play matched 191/192 games with mean 3.50 rounds.
For the same 32 starting pairs, Sol self-play averaged 1.30 rounds.
The paired mixed-model increase was 2.20 rounds with a bootstrap 95%
interval of 1.64 to 2.77 rounds.

See [exploratory results](exploratory-results.md) for arm comparisons,
seat-orientation analysis, token ownership, and limitations.

## Top-Up and Combined 83-Start Result

A 53-pair top-up completed the nonidentical fixed-start sample without
changing the pilot records or player settings. Each orientation ran 53
starts times three repetitions: 159 top-up games, 318 combined games,
zero errors, and 1,090 metered calls per orientation.

| Orientation | Starts | Valid units | Matches | Mean total rounds | Cost (USD) |
|---|---:|---:|---:|---:|---:|
| Sol A / DeepSeek B | 83 | 249 | 249 | 4.4859 | 0.3043191 |
| DeepSeek A / Sol B | 83 | 249 | 249 | 4.4016 | 0.2979370 |

The combined mixed-minus-Sol-self comparison contains 83 pairs. Mixed
play was 2.1627 rounds slower with a 95% bootstrap interval of 1.8112
to 2.5201; it was slower on 72 starts, equal on 10, and faster on one.
Seat orientation averaged 0.0843 rounds with interval -0.3655 to
0.5462. These results remain exploratory.
