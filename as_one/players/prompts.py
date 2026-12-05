"""Prompt rendering for language-model players."""

from __future__ import annotations


def build_user_message(snapshot: dict) -> str:
    """Render the current state and any validation feedback."""
    a, b = snapshot["words_in_play"]
    used = snapshot["used"]
    if not a and not b:
        return ("There is no starting pair. Pick any first word at "
                "all, any word you like, just as a human player "
                "would when the game starts. Reply with the word only.")
    used_text = ", ".join(used) if used else "none yet"
    message = (f"The two words in play are {a} and {b}. "
               f"Words already used: {used_text}. "
               f"Say one word that links {a} and {b}. "
               f"Reply with the word only.")
    if snapshot.get("retry_hint"):
        message = f"{message} {snapshot['retry_hint']}"
    return message
