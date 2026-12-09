import importlib.util
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "experiments/cazalets-2025/analysis/figures"


def load_figure_module(name: str):
    path = FIGURES / name
    spec = importlib.util.spec_from_file_location(name.removesuffix(".py"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ConvergenceFigureInputTests(TestCase):
    def test_combined_cross_play_shards_cover_all_83_starts(self) -> None:
        figure = load_figure_module("make_act1_cumulative_convergence.py")
        ids83, pairs = figure.load_83_ids()
        series = figure.load_series(ids83, pairs)

        sol_deepseek = series["Sol/DeepSeek cross-play"]
        deepseek_sol = series["DeepSeek/Sol cross-play"]

        self.assertEqual(sol_deepseek[1], 249)
        self.assertEqual(deepseek_sol[1], 249)
        self.assertAlmostEqual(
            sum(sol_deepseek[0]) / len(sol_deepseek[0]), 4.4859, places=4,
        )
        self.assertAlmostEqual(
            sum(deepseek_sol[0]) / len(deepseek_sol[0]), 4.4016, places=4,
        )
        self.assertEqual(sum(value <= 13 for value in sol_deepseek[0]), 246)
        self.assertEqual(sum(value <= 14 for value in sol_deepseek[0]), 249)
        self.assertEqual(sum(value <= 14 for value in deepseek_sol[0]), 248)
        self.assertEqual(sum(value <= 15 for value in deepseek_sol[0]), 249)

    def test_three_embedding_dotplot_checkpoints(self) -> None:
        figure = load_figure_module("make_path_efficiency_dotplot_three.py")
        stats = figure.stats_by_embedding()

        figure.verify_stats(stats)
        self.assertEqual(stats["MiniLM"]["sol-deepseek"][0], 130)
        self.assertEqual(stats["GloVe"]["deepseek-deepseek"][0], 9)

    def test_paired_path_efficiency_checkpoints(self) -> None:
        analysis = load_figure_module("paired_path_efficiency_all.py")
        results = {
            name: analysis.comparison_rows(
                analysis.pair_games(analysis.load_units(key))
            )
            for name, key in analysis.EMBEDDINGS
        }

        analysis.verify(results)
        count, mean, low, high = results["MiniLM"]["sol-deepseek"]
        self.assertEqual(
            (count, round(mean, 3), round(low, 3), round(high, 3)),
            (23, 0.105, -0.001, 0.207),
        )
