"""Prompt rendering for language-model players."""

from __future__ import annotations

ROLE_PROMPTS = {
    "bridge": (
        "Your role is BRIDGE.\n"
        'Your current word is "{own}". '
        'Your partner\'s current word is "{partner}".\n'
        "Choose one new word that is the clearest shared semantic bridge "
        "between both current words. Reply with the word only."
    ),
    "mirror": (
        "Your role is MIRROR.\n"
        'Your current word is "{own}". '
        'Your partner\'s current word is "{partner}".\n'
        "Choose one new word primarily as a response to your partner's "
        "current word while keeping the game's shared-matching goal. "
        "Reply with the word only."
    ),
}


def build_user_message(
    snapshot: dict,
    *,
    role: str | None = None,
    policy: str = "default",
) -> str:
    """Render the current state and any validation feedback."""
    a, b = snapshot["words_in_play"]
    used = snapshot["used"]
    if policy != "default":
        if role not in {"A", "B"}:
            raise ValueError("A role policy requires role A or B")
        if policy not in ROLE_PROMPTS:
            raise ValueError(f"Unknown role policy: {policy}")
        own, partner = (a, b) if role == "A" else (b, a)
        used_text = ", ".join(used) if used else "none yet"
        message = ROLE_PROMPTS[policy].format(own=own, partner=partner)
        message = (
            f"{message} Words already used: {used_text}. "
            "Do not repeat any of them."
        )
        if snapshot.get("retry_hint"):
            message = f"{message} {snapshot['retry_hint']}"
        return message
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
