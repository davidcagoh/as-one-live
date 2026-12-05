from unittest import TestCase

from as_one.analysis.semantic_pilot import (
    build_dataset,
    deduplicate_records,
    select_pairs,
)


def record(game_id: str, pair: tuple[str, str], visibility: str) -> dict:
    return {
        "game_id": game_id,
        "player_a_words": [pair[0], "next"],
        "player_b_words": [pair[1], "match"],
        "visibility": visibility,
        "sequence_length": 2,
    }


class AllocationTests(TestCase):
    def test_duplicate_pair_uses_minimum_game_id(self) -> None:
        records = [
            record("b", ("dog", "cat"), "bot_shown"),
            record("a", ("dog", "cat"), "human_shown"),
        ]
        self.assertEqual(
            deduplicate_records(records)[0]["game_id"], "a",
        )

    def test_selection_is_unique_stratified_and_deterministic(self) -> None:
        records = []
        for index in range(20):
            records.append(record(
                f"b-{index:02d}", (f"bot{index}", "cat"), "bot_shown",
            ))
            records.append(record(
                f"h-{index:02d}", (f"human{index}", "dog"), "human_shown",
            ))
        first, summary = select_pairs(records, set(), per_stratum=5)
        second, _ = select_pairs(list(reversed(records)), set(), per_stratum=5)
        self.assertEqual(
            [row["game_id"] for row in first],
            [row["game_id"] for row in second],
        )
        self.assertEqual(summary["selected_pairs"], 10)
        self.assertEqual(summary["selected_unique_pairs"], 10)
        self.assertEqual(summary["visibility_counts"]["bot_shown"], 5)

    def test_dataset_preserves_pair_order_and_caps_rounds(self) -> None:
        dataset = build_dataset([
            record("a", ("dog", "cat"), "bot_shown"),
        ])
        self.assertEqual(dataset["roundCount"], 16)
        self.assertEqual(dataset["pairs"][0]["player1_first"], "dog")
        self.assertEqual(dataset["pairs"][0]["player2_first"], "cat")
