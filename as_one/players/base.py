"""Stable player boundary used by the game and batch runner."""

from __future__ import annotations

from typing import Protocol


class Player(Protocol):
    """Return one word from a pre-round game snapshot."""

    def __call__(self, snapshot: dict) -> str | None: ...
