"""As One game engine.

Two players, one shared markdown file as the board. Simultaneous
moves, no leakage: both players are called with the same pre-round
state, so neither sees the other's current word or reasoning.

No network and no model calls in this module. Players implement the
callable boundary in as_one.players; the engine only enforces the rules
and writes the log.
"""

from __future__ import annotations

import os
import re
import tempfile
from dataclasses import dataclass, field

DEFAULT_RULES = (
    "You are playing As One, a word game. Each round, you and the "
    "other player each say one word at the same time. Your word must "
    "link the two words currently in play. Use a NEW word that has "
    "not been said yet in this game. Do not repeat any word already "
    "used. The goal is for both players to say the SAME word. "
    "Reply with the word only."
)

WORD_RE = re.compile(r"[a-zA-Z]+")


def parse_word(text: str) -> str | None:
    """First alphabetic token, lowercased. Anything else is ignored."""
    if not text:
        return None
    m = WORD_RE.search(text)
    return m.group(0).lower() if m else None


def is_valid_word(word: str | None, used: set[str],
                  vocab: set[str] | None = None) -> bool:
    """A move is valid if it is a word, it is new, and (when a vocab is
    given) it is in that vocab. For prompted-vs-prompted play, leave
    vocab unset: any alphabetic word is allowed. The single-token
    vocab restriction is a tokenizer artifact, not a fact about the
    model; it rejects 'feline' and 'kitten', the word the humans
    actually matched on."""
    if not word:
        return False
    if word in used:
        return False
    if vocab is not None and word not in vocab:
        return False
    return True


@dataclass
class Round:
    """One played round (row 2+ in the log). Row 1 is the starting pair."""

    number: int
    a_word: str
    b_word: str
    a_valid: bool = True
    b_valid: bool = True

    @property
    def matched(self) -> bool:
        return (
            self.a_valid and self.b_valid
            and self.a_word == self.b_word
        )


@dataclass
class Game:
    """One game of As One.

    starting_pair: (a, b) for a fixed game, or None for free choice.
    For free choice, the first round asks each player to pick any
    first word, and those two words become the starting pair.
    """

    starting_pair: tuple[str, str] | None
    round_cap: int = 10
    vocab: set[str] | None = None
    rules: str = DEFAULT_RULES
    log: list[Round] = field(default_factory=list)

    @property
    def words_in_play(self) -> tuple[str, str]:
        if not self.log:
            # Before the first round, the words in play are the
            # starting pair (fixed game) or nothing (free choice).
            return self.starting_pair or ("", "")
        last = self.log[-1]
        return (last.a_word, last.b_word)

    @property
    def used_words(self) -> list[str]:
        used: list[str] = []
        if self.starting_pair:
            used.extend(self.starting_pair)
        for r in self.log:
            for w in (r.a_word, r.b_word):
                if w not in used:
                    used.append(w)
        return used

    @property
    def used_set(self) -> set[str]:
        return set(self.used_words)

    @property
    def played_rounds(self) -> int:
        # Every round in the log is a played round: the players
        # submitted a word. The starting pair is not in the log, it
        # is stored separately, so for a fixed-pair game the first
        # played round is row 2. For a free-choice game the players'
        # first words ARE a played round, so the first round counts.
        return len(self.log)

    @property
    def total_rounds(self) -> int:
        """Cazalets round number, including a fixed starting pair."""
        return len(self.log) + (1 if self.starting_pair else 0)

    @property
    def matched(self) -> bool:
        if self.starting_pair and self.starting_pair[0] == self.starting_pair[1]:
            return True
        return bool(self.log) and self.log[-1].matched

    @property
    def matching_word(self) -> str | None:
        if not self.matched:
            return None
        if self.starting_pair and self.starting_pair[0] == self.starting_pair[1]:
            return self.starting_pair[0]
        return self.log[-1].a_word

    def snapshot(self) -> dict:
        """Pre-round state. Both players get this same snapshot, so
        neither sees the other's current move. This is the no-leakage
        guarantee."""
        a, b = self.words_in_play
        return {
            "words_in_play": (a, b),
            "used": list(self.used_words),
            "played_rounds": self.played_rounds,
            "total_rounds": self.total_rounds,
            "round_cap": self.round_cap,
            "rules": self.rules,
        }

    def record_round(self, a_word: str | None, b_word: str | None) -> Round:
        """Record one round. An invalid move does not advance that
        player's word: the previous word stays in play for that side.
        (Note the fixed-point trap: if a greedy model is given the
        same prompt again it repeats the same invalid word forever.
        Put the used list in the prompt so it can see what is taken.)"""
        a, b = self.words_in_play
        a_ok = is_valid_word(a_word, self.used_set, self.vocab)
        b_ok = is_valid_word(b_word, self.used_set, self.vocab)
        # An invalid move leaves that side's word unchanged.
        new_a = a_word if a_ok else a
        new_b = b_word if b_ok else b
        rnd = Round(
            number=self.total_rounds + 1,
            a_word=new_a,
            b_word=new_b,
            a_valid=a_ok,
            b_valid=b_ok,
        )
        self.log.append(rnd)
        return rnd

    # -- markdown ----------------------------------------------------

    def to_markdown(self, title: str) -> str:
        lines = [f"# {title}", ""]
        lines.append(
            "Two LLM players, one shared file. Both move at the same "
            "time each round, from the same two words.")
        lines.append("")
        lines.append("## Rules")
        lines.append("")
        lines.append("- Each round, both players say one word at the same time.")
        lines.append("- The word must link the two words currently in play.")
        lines.append("- Use a NEW word that has not been said yet in this game. "
                     "Do not repeat any word already in the log below.")
        lines.append("- The goal is for both players to say the SAME word. When "
                     "both say the same word in the same round, the game ends "
                     "and they win.")
        lines.append("- Reply with one word only.")
        lines.append("")
        lines.append("## Starting pair")
        lines.append("")
        if self.starting_pair:
            lines.append(f"- Player A opens with: {self.starting_pair[0]}")
            lines.append(f"- Player B opens with: {self.starting_pair[1]}")
        else:
            lines.append("Free choice. There is no fixed starting pair. "
                         "Each player picks their own first word, any "
                         "word at all, simultaneously, just like the humans do.")
        lines.append("")
        lines.append("## Log")
        lines.append("")
        lines.append("| Round | Player A | Player B | Match? |")
        lines.append("|-------|----------|----------|--------|")
        if self.starting_pair:
            a, b = self.starting_pair
            note = (
                "MATCH, starting pair"
                if a == b else "starting pair"
            )
            lines.append(f"| 1 | {a} | {b} | {note} |")
        for r in self.log:
            if r.matched:
                note = (f"MATCH, game over in "
                        f"{self.total_rounds} round"
                        f"{'s' if self.total_rounds != 1 else ''}")
            elif not r.a_valid and not r.b_valid:
                note = "no (both invalid)"
            elif not r.a_valid:
                note = "no (A invalid)"
            elif not r.b_valid:
                note = "no (B invalid)"
            else:
                note = "no"
            lines.append(f"| {r.number} | {r.a_word} | {r.b_word} | {note} |")
        lines.append("")
        if self.matched:
            word = self.matching_word
            lines.append("## Result")
            lines.append("")
            lines.append(
                f"Matched on \"{word}\" in round {self.total_rounds} "
                f"({self.played_rounds} played round"
                f"{'s' if self.played_rounds != 1 else ''}).")
            lines.append("")
        elif self.total_rounds >= self.round_cap:
            lines.append("## Result")
            lines.append("")
            lines.append(
                f"No match in {self.round_cap} total rounds. Draw.")
            lines.append("")
        return "\n".join(lines)

    def write_markdown(self, path: str, title: str) -> None:
        """Atomic rewrite: write to a temp file in the same directory,
        then rename, so a watcher never sees a half-written file."""
        text = self.to_markdown(title)
        directory = os.path.dirname(os.path.abspath(path))
        fd, tmp = tempfile.mkstemp(dir=directory, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(text)
            os.replace(tmp, path)
        except BaseException:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
