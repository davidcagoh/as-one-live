from unittest import TestCase

import numpy as np

from as_one.analysis.reduction_timing_qualification import (
    approximate_power,
    observed_distances,
    rank_auc,
)


class ReductionTimingQualificationTests(TestCase):
    def test_observed_shapes_preserve_terminal_match(self) -> None:
        rng = np.random.default_rng(5)
        for shape in ("late", "uniform", "exponential", "wandering"):
            values = observed_distances(8, shape, 0.1, rng)
            self.assertEqual(len(values), 9)
            self.assertEqual(float(values[-1]), 0.0)

    def test_rank_auc_and_power(self) -> None:
        self.assertEqual(rank_auc([0.1, 0.2], [0.8, 0.9]), 1.0)
        self.assertGreater(
            approximate_power(0.10, 0.15, 64),
            approximate_power(0.10, 0.15, 16),
        )
