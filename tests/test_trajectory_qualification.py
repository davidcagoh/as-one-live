from unittest import TestCase

import numpy as np

from as_one.analysis.trajectory_qualification import (
    approximate_power,
    rank_auc,
    synthetic_game,
)


class TrajectoryQualificationTests(TestCase):
    def test_synthetic_shapes_have_exact_terminal_match(self) -> None:
        rng = np.random.default_rng(7)
        for shape in ("abrupt", "linear", "exponential", "wandering"):
            pairs, distances = synthetic_game(8, shape, 0.1, rng)
            self.assertEqual(pairs[-1][0], pairs[-1][1])
            self.assertEqual(float(distances[-1]), 0.0)
            self.assertEqual(len(pairs), 9)

    def test_rank_auc_handles_separation_and_ties(self) -> None:
        self.assertEqual(rank_auc([0.1, 0.2], [0.8, 0.9]), 1.0)
        self.assertEqual(rank_auc([0.5, 0.5], [0.5, 0.5]), 0.5)

    def test_approximate_power_increases_with_sample_size(self) -> None:
        self.assertGreater(
            approximate_power(0.10, 0.15, 64),
            approximate_power(0.10, 0.15, 16),
        )
