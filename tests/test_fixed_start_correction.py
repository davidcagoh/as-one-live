import hashlib
import json
import tempfile
from pathlib import Path
from unittest import TestCase

from as_one.analysis.fixed_start_correction import (
    SOL_A_RUN,
    _load_arm,
    build_corrected_analysis,
    build_corrected_packet,
    write_corrected_analysis,
)


class CorrectedDatasetTests(TestCase):
    def test_derived_packet_removes_exactly_four_identical_starts(self) -> None:
        derived, manifest = build_corrected_packet()
        pairs = derived["pairs"]
        excluded = manifest["excluded_identical_starts"]

        self.assertEqual(len(pairs), 83)
        self.assertEqual(derived["n_games"], 83)
        self.assertEqual(derived["n_matched"], 74)
        self.assertEqual(len(excluded), 4)
        self.assertEqual(
            {row["starting_pair"] for row in excluded},
            {"bumble|bumble", "hot|hot"},
        )
        self.assertTrue(all(
            game["player1_first"].strip().lower()
            != game["player2_first"].strip().lower()
            for game in pairs
        ))
        self.assertEqual(len(manifest["source_sha256"]), 64)
        self.assertEqual(len(manifest["derived_sha256"]), 64)

    def test_topup_packet_completes_the_83_start_sample(self) -> None:
        experiment = (
            Path("experiments/cazalets-2025/model-replications")
            / "gpt-6.2-sol-vs-deepseek-v4.1-flash"
        )
        topup = json.loads(
            (experiment / "sol-deepseek-topup-53-pairs.json").read_text()
        )
        manifest = json.loads(
            (
                experiment / "sol-deepseek-topup-53-pairs.manifest.json"
            ).read_text()
        )
        derived, _ = build_corrected_packet()
        pilot = json.loads(
            (
                experiment
                / "runs/cazalets-gpt-6-2-sol-vs-deepseek-v4-1-flash-r16-"
                "89ba163a-a5a28921/manifest.json"
            ).read_text()
        )

        topup_ids = {pair["gameId"] for pair in topup["pairs"]}
        pilot_ids = set(pilot["ranked_game_ids"][:32])
        nonidentical_ids = {pair["gameId"] for pair in derived["pairs"]}
        topup_bytes = (
            experiment / "sol-deepseek-topup-53-pairs.json"
        ).read_bytes()

        self.assertEqual(topup["n_games"], 53)
        self.assertEqual(len(topup_ids), 53)
        self.assertEqual(
            hashlib.sha256(topup_bytes).hexdigest(),
            manifest["derived_sha256"],
        )
        self.assertFalse(topup_ids & pilot_ids)
        self.assertEqual(
            topup_ids | (pilot_ids & nonidentical_ids),
            nonidentical_ids,
        )
        self.assertEqual(len(nonidentical_ids), 83)


class CorrectedArchivedAnalysisTests(TestCase):
    def test_archived_panel_is_recomputed_without_model_calls(self) -> None:
        analysis = build_corrected_analysis()
        arms = analysis["arms"]
        paired = analysis["paired"]

        self.assertEqual(arms["sol_self"]["units"], 249)
        self.assertEqual(arms["sol_self"]["games"], 83)
        self.assertAlmostEqual(
            arms["sol_self"]["compatible_mean_rounds"], 2.2811, places=4,
        )
        self.assertEqual(arms["sol_self"]["compatible_matches"], 249)
        self.assertEqual(arms["sol_a_mixed"]["games"], 83)
        self.assertEqual(arms["sol_a_mixed"]["units"], 249)
        self.assertAlmostEqual(
            arms["sol_a_mixed"]["compatible_mean_rounds"], 4.4859, places=4,
        )
        self.assertEqual(arms["deepseek_a_mixed"]["units"], 249)
        self.assertAlmostEqual(
            arms["deepseek_a_mixed"]["compatible_mean_rounds"],
            4.4016,
            places=4,
        )
        self.assertEqual(paired["mixed_minus_self"]["pairs"], 83)
        self.assertAlmostEqual(
            paired["mixed_minus_self"]["mean_difference"], 2.1627, places=4,
        )
        self.assertAlmostEqual(
            paired["mixed_minus_self"]["ci_low"], 1.8112, places=4,
        )
        self.assertAlmostEqual(
            paired["mixed_minus_self"]["ci_high"], 2.5201, places=4,
        )
        self.assertEqual(
            paired["mixed_minus_self"]["direction"],
            {"slower": 72, "equal": 10, "faster": 1},
        )
        self.assertAlmostEqual(
            paired["sol_a_minus_deepseek_a"]["mean_difference"],
            0.0843,
            places=4,
        )
        self.assertAlmostEqual(
            paired["sol_a_minus_deepseek_a"]["ci_low"], -0.3655, places=4,
        )
        self.assertAlmostEqual(
            paired["sol_a_minus_deepseek_a"]["ci_high"], 0.5462, places=4,
        )
        self.assertEqual(analysis["human"]["nonidentical_games"], 83)
        self.assertEqual(analysis["human"]["won_within_16"], 61)
        self.assertEqual(analysis["model_calls"], 0)

    def test_combined_analysis_rejects_duplicate_shards(self) -> None:
        with self.assertRaisesRegex(ValueError, "Duplicate game/repetition"):
            _load_arm((SOL_A_RUN, SOL_A_RUN), set())

    def test_report_files_regenerate_deterministically_offline(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            first = write_corrected_analysis(output)
            first_bytes = {path.name: path.read_bytes() for path in first}
            second = write_corrected_analysis(output)
            second_bytes = {path.name: path.read_bytes() for path in second}

        self.assertEqual(first_bytes, second_bytes)
        self.assertIn(b"makes no model calls", first_bytes["report.md"])
