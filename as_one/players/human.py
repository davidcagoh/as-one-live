"""Interactive human player."""

from __future__ import annotations

from as_one.game import parse_word


class HumanPlayer:
    """Print the state and read one word from stdin."""

    def __init__(self, name: str = "You"):
        self.name = name

    def __call__(self, snapshot: dict) -> str | None:
        a, b = snapshot["words_in_play"]
        used = snapshot["used"]
        if not a and not b:
            prompt = f"{self.name}, pick any first word: "
        else:
            prompt = (f"{self.name}, the words are {a} and {b}. "
                      f"Used: {', '.join(used)}. Your word: ")
        try:
            raw = input(prompt)
        except EOFError:
            return None
        return parse_word(raw)
