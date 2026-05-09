from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


class ChatCompletionError(RuntimeError):
    """Raised when the chat completion request fails."""


@dataclass(frozen=True)
class ChatClient:
    api_key: str
    base_url: str = "https://api.openai.com/v1"
    model: str = "gpt-4o-mini"
    timeout: int = 60

    @classmethod
    def from_env(cls) -> "ChatClient":
        api_key = os.getenv("MIMO_API_KEY")
        if not api_key:
            raise ChatCompletionError("MIMO_API_KEY is required")

        return cls(
            api_key=api_key,
            base_url=os.getenv("MIMO_BASE_URL", cls.base_url).rstrip("/"),
            model=os.getenv("MIMO_MODEL", cls.model),
        )

    def complete(self, messages: list[dict[str, str]], temperature: float = 0.3) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }
        request = urllib.request.Request(
            url=f"{self.base_url.rstrip('/')}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise ChatCompletionError(f"HTTP {exc.code}: {detail}") from exc
        except urllib.error.URLError as exc:
            raise ChatCompletionError(f"request failed: {exc.reason}") from exc

        return _extract_content(data)


def _extract_content(data: dict[str, Any]) -> str:
    try:
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise ChatCompletionError("unexpected response format") from exc

    if not isinstance(content, str) or not content.strip():
        raise ChatCompletionError("empty model response")
    return content.strip()

