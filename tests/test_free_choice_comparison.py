import tempfile
from pathlib import Path
from unittest import TestCase

from as_one.analysis.free_choice_comparison import (
    build_family_comparison,
    wilson_interval,
    write_family_comparison,
)


class WilsonTests(TestCase):
    def test_wilson_interval_stays_bounded(self) -> None:
        low, high = wilson_interval(65, 87)

        self.assertLess(low, 65 / 87)
        self.assertGreater(high, 65 / 87)
        self.assertGreaterEqual(low, 0.0)
        self.assertLessEqual(high, 1.0)


class FamilyComparisonTests(TestCase):
    def test_human_and_free_choice_outcomes_are_reproducible(self) -> None:
        analysis = build_family_comparison()
        human = analysis["human"]
        arms = analysis["free_choice_arms"]
        paired = analysis["paired_free_choice"]

        self.assertEqual(human["games"], 87)
        self.assertEqual(human["matches_within_16"], 65)
        self.assertAlmostEqual(human["capped_mean_rounds"], 7.6437, places=4)
        self.assertEqual(arms["sol_self"]["valid_units"], 261)
        self.assertAlmostEqual(
            arms["sol_self"]["capped_mean_rounds"], 1.7931, places=4,
        )
        self.assertEqual(arms["deepseek_self"]["valid_units"], 261)
        self.assertEqual(arms["sol_deepseek"]["valid_units"], 260)
        self.assertEqual(arms["sol_deepseek"]["errors"], 1)
        self.assertEqual(arms["sol_deepseek"]["matches_within_16"], 258)
        self.assertEqual(arms["deepseek_sol"]["valid_units"], 261)
        self.assertAlmostEqual(
            paired["sol_deepseek_minus_sol_self"]["mean_difference"],
            2.5977,
            places=4,
        )
        self.assertLess(
            paired["sol_deepseek_minus_sol_self"]["ci_low"], 2.1571,
        )
        self.assertGreater(
            paired["sol_deepseek_minus_sol_self"]["ci_high"], 3.0574,
        )
        self.assertAlmostEqual(
            paired["sol_a_minus_deepseek_a"]["mean_difference"],
            0.7931,
            places=4,
        )

    def test_protocol_aligned_human_contrast_and_error_sensitivity(self) -> None:
        analysis = build_family_comparison()
        contrast = analysis["human_contrasts"]["sol_self"]
        sensitivity = analysis["free_choice_arms"]["sol_deepseek"][
            "error_as_censored"
        ]

        self.assertAlmostEqual(contrast["mean_difference"], -5.8506, places=4)
        self.assertLess(contrast["ci_high"], 0)
        self.assertEqual(sensitivity["units"], 261)
        self.assertEqual(sensitivity["matches_within_16"], 258)

    def test_fixed_start_is_reported_as_context_only(self) -> None:
        analysis = build_family_comparison()
        fixed = analysis["fixed_start_context"]

        self.assertEqual(analysis["status"], "exploratory")
        self.assertEqual(fixed["sol_self"]["units"], 249)
        self.assertAlmostEqual(
            fixed["sol_self"]["compatible_mean_rounds"], 2.2811, places=4,
        )
        self.assertEqual(fixed["sol_a_mixed"]["units"], 249)
        self.assertEqual(fixed["sol_a_mixed"]["games"], 83)
        self.assertEqual(fixed["comparison_role"], "context_only")

    def test_report_regenerates_deterministically_offline(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            first = write_family_comparison(output)
            first_bytes = {path.name: path.read_bytes() for path in first}
            second = write_family_comparison(output)
            second_bytes = {path.name: path.read_bytes() for path in second}

        self.assertEqual(first_bytes, second_bytes)
        self.assertIn(b"not evidence of general LLM superiority", first_bytes["report.md"])
