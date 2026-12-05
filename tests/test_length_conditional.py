from collections import Counter
from unittest import TestCase

import numpy as np

from as_one.analysis.length_conditional import (
    aggregate_clusters,
    allocate_lengths,
    fit_effect,
    support_cells,
    synthetic_records,
)


class LengthConditionalTests(TestCase):
    def test_length_allocation_keeps_every_cell_supported(self) -> None:
        lengths = allocate_lengths(24, 1.0)
        counts = Counter(lengths)
        self.assertEqual(len(lengths), 24)
        self.assertTrue(all(counts[value] >= 3 for value in (3, 4, 5)))

    def test_aggregates_repeated_runs_by_pair_and_length(self) -> None:
        records = [
            {
                "group": "llm",
                "pair_id": "p",
                "match_round": 4,
                "retention": value,
                "log_d0": -0.4,
            }
            for value in (0.4, 0.6, 0.8)
        ]
        aggregated = aggregate_clusters(records)
        self.assertEqual(len(aggregated), 1)
        self.assertAlmostEqual(aggregated[0]["retention"], 0.6)

    def test_support_cells_require_both_groups(self) -> None:
        rows = []
        for group, count in (("human", 3), ("llm", 2)):
            rows.extend({
                "group": group,
                "pair_id": f"{group}-{index}",
                "match_round": 4,
                "retention": 0.8,
                "log_d0": -0.4,
            } for index in range(count))
        cells, supported = support_cells(rows)
        self.assertEqual(cells, [])
        self.assertEqual(supported, [])

    def test_known_effect_survives_group_dependent_length(self) -> None:
        rng = np.random.default_rng(7)
        records = synthetic_records(0.10, 1.0, rng, human_n=40, llm_n=40)
        fitted = fit_effect(records)
        self.assertGreater(fitted["estimate"], 0.0)
        self.assertGreaterEqual(len(fitted["cells"]), 3)
        self.assertTrue(all(
            count >= 3 for count in Counter(
                (row["group"], row["match_round"])
                for row in fitted["supported"]
            ).values()
        ))
