"""Deterministic test player."""

from __future__ import annotations


class EchoPlayer:
    """Always return the same word; useful for rule tests."""

    def __init__(self, word: str):
        self.word = word

    def __call__(self, snapshot: dict) -> str | None:
        return self.word
