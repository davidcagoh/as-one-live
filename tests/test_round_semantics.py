from unittest import TestCase

from as_one import Game


class GameRoundSemanticsTests(TestCase):
    def test_identical_fixed_pair_wins_in_round_one_without_moves(self) -> None:
        game = Game(("hot", "hot"), round_cap=16)

        self.assertTrue(game.matched)
        self.assertEqual(game.matching_word, "hot")
        self.assertEqual(game.total_rounds, 1)
        self.assertEqual(game.played_rounds, 0)

    def test_fixed_pair_uses_one_of_sixteen_rounds(self) -> None:
        game = Game(("dog", "cat"), round_cap=16)

        self.assertFalse(game.matched)
        self.assertEqual(game.total_rounds, 1)

        for index in range(15):
            game.record_round(f"a{index}", f"b{index}")

        self.assertEqual(game.played_rounds, 15)
        self.assertEqual(game.total_rounds, 16)
        self.assertFalse(game.matched)

    def test_free_choice_first_submission_is_round_one(self) -> None:
        game = Game(None, round_cap=16)

        self.assertEqual(game.total_rounds, 0)
        game.record_round("dog", "cat")

        self.assertEqual(game.played_rounds, 1)
        self.assertEqual(game.total_rounds, 1)

    def test_free_choice_identical_first_words_win_round_one(self) -> None:
        game = Game(None, round_cap=16)

        round_row = game.record_round("dog", "dog")

        self.assertTrue(round_row.matched)
        self.assertTrue(game.matched)
        self.assertEqual(game.matching_word, "dog")
        self.assertEqual(game.total_rounds, 1)

    def test_markdown_uses_source_compatible_round_number(self) -> None:
        game = Game(("dog", "cat"), round_cap=16)
        game.record_round("pet", "pet")

        markdown = game.to_markdown("test")

        self.assertIn(
            'Matched on "pet" in round 2 (1 played round).',
            markdown,
        )
