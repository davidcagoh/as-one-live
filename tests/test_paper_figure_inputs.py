import importlib.util
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
FIGURE = (
    ROOT
    / "experiments/cazalets-2025/analysis/figures/"
    "make_act1_cumulative_convergence.py"
)


def load_figure_module():
    spec = importlib.util.spec_from_file_location("convergence_figure", FIGURE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ConvergenceFigureInputTests(TestCase):
    def test_combined_cross_play_shards_cover_all_83_starts(self) -> None:
        figure = load_figure_module()
        ids83, _ = figure.load_83_ids()

        _, denominator = figure.model_totals(
            (figure.SOL_DEEPSEEK_CSV, figure.TOPUP_SOL_DEEPSEEK_CSV),
            ids83,
            total_is_played=True,
        )

        self.assertEqual(denominator, 249)
