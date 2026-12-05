"""Runtime configuration and secret loading."""

from __future__ import annotations

import os
import sys
from pathlib import Path

DEFAULT_BASE_URL = "https://ollama.com/v1"
DEFAULT_MODEL = "deepseek-v4.1-flash"


def load_env_file(path: Path) -> None:
    """Load simple KEY=VALUE lines without replacing existing env vars."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line.removeprefix("export ").lstrip()
        name, separator, value = line.partition("=")
        name = name.strip()
        if not separator or not name.isidentifier():
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        os.environ.setdefault(name, value)


def resolve_api_key(api_key: str | None, base_url: str) -> str:
    if api_key:
        return api_key
    if "ollama.com" in base_url.lower():
        names = ("OLLAMA_API_KEY",)
    elif "deepseek.com" in base_url.lower():
        names = ("DEEPSEEK_API_KEY", "OPENAI_API_KEY")
    else:
        names = ("OPENAI_API_KEY", "DEEPSEEK_API_KEY", "OLLAMA_API_KEY")
    for name in names:
        value = os.environ.get(name)
        if value:
            return value
    sys.exit(
        f"No API key for {base_url}. Set {names[0]}, put it in "
        ".env, or pass --api-key."
    )
