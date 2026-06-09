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
    # TODO(lesson 3): lazily `import anthropic` HERE (not at module top) and return
    #   anthropic.Anthropic(api_key=api_key or get_anthropic_api_key()).
    raise NotImplementedError("TODO(lesson 3): implement make_client")


def complete(
    client: Any,
    prompt: str,
    *,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1024,
    system: str | None = None,
) -> str:
    """Single-shot request → the model's text reply."""
    # TODO(lesson 3): call client.messages.create with model/max_tokens/messages
    #   (=[user_message(prompt)]), include system only when given, and return
    #   text_from(response.content).
    raise NotImplementedError("TODO(lesson 3): implement complete")


def stream_text(
    client: Any,
    prompt: str,
    *,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1024,
) -> Iterator[str]:
    """Yield text chunks as they stream in (better time-to-first-token)."""
    # TODO(lesson 4): use `with client.messages.stream(...) as stream:` and
    #   `yield from stream.text_stream`.
    raise NotImplementedError("TODO(lesson 4): implement stream_text")
