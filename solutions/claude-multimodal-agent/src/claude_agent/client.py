"""The Anthropic client and thin request wrappers (Lesson 3 / Lesson 4).

This is the ONLY module that touches the ``anthropic`` SDK, and it imports it **lazily**
inside ``make_client`` — so every other module (and the whole offline autograder) imports
without the SDK installed. ``complete`` and ``stream_text`` are thin wrappers over
``messages.create`` / ``messages.stream`` that the CLI and integration tests use.
"""

from __future__ import annotations

from typing import Any, Iterator

from .config import DEFAULT_MODEL, get_anthropic_api_key
from .messages import text_from, user_message


def make_client(api_key: str | None = None) -> Any:
    """Construct an ``anthropic.Anthropic`` client (SDK imported lazily)."""
    import anthropic  # lazy import: keeps the rest of the package SDK-free

    return anthropic.Anthropic(api_key=api_key or get_anthropic_api_key())


def complete(
    client: Any,
    prompt: str,
    *,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1024,
    system: str | None = None,
) -> str:
    """Single-shot request → the model's text reply."""
    kwargs: dict[str, Any] = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [user_message(prompt)],
    }
    if system is not None:
        kwargs["system"] = system
    response = client.messages.create(**kwargs)
    return text_from(response.content)


def stream_text(
    client: Any,
    prompt: str,
    *,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1024,
) -> Iterator[str]:
    """Yield text chunks as they stream in (better time-to-first-token)."""
    with client.messages.stream(
        model=model, max_tokens=max_tokens, messages=[user_message(prompt)]
    ) as stream:
        yield from stream.text_stream
