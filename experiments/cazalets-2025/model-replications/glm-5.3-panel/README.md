# GLM-5.3 Cross-Pairing Panel

Status: complete exploratory panel. No confirmatory claim is made.

- Provider and model: Ollama Cloud `glm-5.3`
- Decoding: temperature `1.0`, reasoning `low`, `max_tokens` 2048
- Protocol: 16 total rounds including starting words; 15 submitted moves
- Arms: five GLM-containing dyads, free choice and fixed start
- Size: 87 units x 3 repetitions x 10 arms = 2,610 games
- Spend: `$4.006513` across 16,343 calls and 2,398,903 tokens

## Results

Free-choice match rates were 99.2% or higher. GLM self-play matched
261/261 in a capped mean of 2.59 total rounds; mixed GLM arms took
3.42-4.01 rounds. One Sol/GLM game is preserved as a protocol error
after Sol repeated an already-used normalized word.

Among the 83 nonidentical fixed starts, GLM self-play averaged 2.98
total rounds. GLM mixed arms averaged 3.71-4.44 rounds. These results
are exploratory and remain separate from the free-choice comparison.

## Artifacts

- [Frozen panel definition](panel.json)
- [Execution and gate runbook](RUNBOOK.md)
- [Consolidated analysis](../../analysis/glm-5.3-panel/report.md)
- [Machine-readable panel summary](../../analysis/glm-5.3-panel/summary.json)
- [Token and cost table](../../analysis/glm-5.3-panel/token_spend.csv)

Regenerate the consolidated report without model calls:

```bash
python3 -m as_one.analysis.glm_panel
```
