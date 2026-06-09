"""Prompt-caching helpers (Lesson 6).

A ``cache_control: {"type": "ephemeral"}`` marker on a content block tells the API to
cache the prefix up to that point (write the first time, read on repeats). ``cache_stats``
reads the four usage counters that prove a cache hit happened.

Standard library only. Caching is GA — no beta header required (see MODERNIZATION.md).
"""

from __future__ import annotations

from typing import Any

from .messages import Block, text_block


def cached_block(text: str, ttl: str | None = None) -> Block:
    """A text block marked as an ephemeral cache breakpoint.

    Pass ``ttl="1h"`` for the one-hour cache; the default is the 5-minute ephemeral cache.
    """
    cache_control: dict[str, str] = {"type": "ephemeral"}
    if ttl is not None:
        cache_control["ttl"] = ttl
    block = text_block(text)
    block["cache_control"] = cache_control
    return block


def cached_system(text: str, ttl: str | None = None) -> list[Block]:
    """A ``system`` value (list form) whose single block is a cache breakpoint."""
    return [cached_block(text, ttl=ttl)]


def cache_stats(response: Any) -> dict[str, int]:
    """Pull the token-usage counters from a response (SDK object or dict).

    Returns ``input`` / ``output`` / ``cache_created`` / ``cache_read``. On a repeated
    request with a cached prefix, ``cache_read`` should be large and ``cache_created`` 0.
    """
    usage = response["usage"] if isinstance(response, dict) else response.usage

    def field(name: str) -> int:
        value = usage.get(name) if isinstance(usage, dict) else getattr(usage, name, None)
        return int(value or 0)

    return {
        "input": field("input_tokens"),
        "output": field("output_tokens"),
        "cache_created": field("cache_creation_input_tokens"),
        "cache_read": field("cache_read_input_tokens"),
    }
