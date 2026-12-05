"""OpenAI-compatible language-model player."""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

from as_one.game import DEFAULT_RULES, parse_word
from as_one.players.prompts import build_user_message

DEFAULT_MAX_TOKENS = 2048


class LLMPlayer:
    """Call an OpenAI-compatible chat-completions endpoint."""

    def __init__(self, base_url: str, api_key: str, model: str,
                 extra_system: str = "", temperature: float = 0.0,
                 max_tokens: int = DEFAULT_MAX_TOKENS,
                 reasoning_effort: str | None = None,
                 role: str | None = None,
                 policy: str = "default"):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.reasoning_effort = reasoning_effort
        self.role = role
        self.policy = policy
        self.system = DEFAULT_RULES
        self.call_history: list[dict] = []
        if extra_system:
            self.system = f"{DEFAULT_RULES}\n{extra_system}"

    def __call__(self, snapshot: dict) -> str | None:
        started = time.perf_counter()
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.system},
                {"role": "user", "content": build_user_message(
                    snapshot, role=self.role, policy=self.policy,
                )},
            ],
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }
        if self.reasoning_effort is not None:
            payload["reasoning_effort"] = self.reasoning_effort
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                body = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", "replace")
            self.call_history.append(self._call_record(
                started, error=f"HTTP {error.code}: {detail}"
            ))
            raise RuntimeError(
                f"LLM API error {error.code} for model {self.model}: {detail}"
            ) from error
        except Exception as error:
            self.call_history.append(self._call_record(
                started, error=f"{type(error).__name__}: {error}"
            ))
            raise
        choice = body["choices"][0]
        text = choice["message"].get("content") or ""
        usage = body.get("usage") or {}
        cached = (usage.get("prompt_tokens_details") or {}).get(
            "cached_tokens", 0
        )
        word = parse_word(text)
        self.call_history.append(self._call_record(
            started,
            word=word,
            content=text,
            finish_reason=choice.get("finish_reason"),
            prompt_tokens=usage.get("prompt_tokens", 0),
            completion_tokens=usage.get("completion_tokens", 0),
            cached_tokens=cached,
            usage_present=bool(usage),
            usage_complete=(
                "prompt_tokens" in usage and "completion_tokens" in usage
            ),
        ))
        return word

    def _call_record(self, started: float, **fields) -> dict:
        return {
            "model": self.model,
            "latency_ms": round((time.perf_counter() - started) * 1000, 3),
            **fields,
        }
