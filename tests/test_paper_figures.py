from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from as_one.analysis.paper_figures import (
    FIGURE_FILENAMES,
    build_figure1_data,
    build_figure2_data,
    build_figure3_data,
    generate,
)


ROOT = Path(__file__).resolve().parents[1]


class FigureDataTests(TestCase):
    def test_figure1_reproduces_contract(self) -> None:
        data = build_figure1_data(ROOT)
        by_name = {row.name: row for row in data.rows}

        self.assertEqual(len(data.game_ids), 83)
        self.assertEqual(by_name["Human-human"].matched_units, 61)
        self.assertAlmostEqual(
            by_name["Human-human"].curve[-1], 61 / 83 * 100,
        )
        self.assertAlmostEqual(
            by_name["Human-human"].mean, 7.9638554217, places=10,
        )
        self.assertAlmostEqual(
            by_name["Sol self-play"].mean, 2.2811244980, places=10,
        )
        self.assertAlmostEqual(
            by_name["DeepSeek self-play"].mean, 2.6746987952, places=10,
        )
        self.assertAlmostEqual(
            by_name["GLM-5.3 self-play"].mean, 2.9759036145, places=10,
        )
        for name in ("Sol self-play", "DeepSeek self-play", "GLM-5.3 self-play"):
            self.assertAlmostEqual(by_name[name].curve[-1], 100.0)

    def test_figure2_uses_deterministic_examples(self) -> None:
        data = build_figure2_data(ROOT)

        self.assertEqual(
            data["game_id"], "08637c26-01ec-4bdc-b3fe-f3c8465fd900",
        )
        self.assertEqual(data["starting_pair"], "robot|star")
        self.assertEqual(data["human"]["terminal_pair"], "mars|mars")
        self.assertEqual(data["glm"]["terminal_pair"], "empire|empire")
        self.assertAlmostEqual(
            data["human"]["path_efficiency"], 0.5170991179, places=10,
        )
        self.assertAlmostEqual(
            data["glm"]["path_efficiency"], 0.9526071586, places=10,
        )

    def test_figure3_reproduces_contract_counts(self) -> None:
        data = build_figure3_data(ROOT)
        rows = {row["population"]: row for row in data["rows"]}

        expected = {
            "human-human": (33, 87, 0.5619, 0.5346),
            "deepseek-glm": (63, 87, 0.6834, 0.6977),
            "deepseek-sol": (22, 32, 0.6464, 0.6779),
            "glm-deepseek": (66, 87, 0.6345, 0.6426),
            "glm-sol": (59, 87, 0.6754, 0.6690),
            "sol-deepseek": (21, 32, 0.6221, 0.5860),
            "sol-glm": (52, 87, 0.6458, 0.6551),
            "deepseek-deepseek": (10, 87, 0.7500, 0.7590),
            "glm-glm": (36, 87, 0.7210, 0.7547),
            "sol-sol": (11, 87, 0.7235, 0.7243),
        }
        self.assertEqual(tuple(rows), tuple(expected))
        for population, (eligible, observed, mean, median) in expected.items():
            self.assertEqual(rows[population]["eligible"], eligible)
            self.assertEqual(rows[population]["observed"], observed)
            self.assertAlmostEqual(rows[population]["mean"], mean, places=4)
            self.assertAlmostEqual(rows[population]["median"], median, places=4)


class FigureGenerationTests(TestCase):
    def test_all_writes_exactly_three_deterministic_svgs(self) -> None:
        with TemporaryDirectory() as directory:
            output = Path(directory)
            first = generate(ROOT, output, "all")
            first_bytes = {
                path.name: path.read_bytes()
                for path in output.iterdir()
                if path.is_file()
            }
            second = generate(ROOT, output, "all")
            second_bytes = {
                path.name: path.read_bytes()
                for path in output.iterdir()
                if path.is_file()
            }

        self.assertEqual(set(first_bytes), set(FIGURE_FILENAMES.values()))
        self.assertEqual(first_bytes, second_bytes)
        self.assertEqual(first["outputs"], second["outputs"])
        self.assertEqual(first["model_calls"], 0)
        self.assertEqual(len(first["inputs"]), 14)
        self.assertEqual(
            first["figures"]["fig3"]["eligibility"],
            "matched terminal pair, 4-16 total rounds",
        )
