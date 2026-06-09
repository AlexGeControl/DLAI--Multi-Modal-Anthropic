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
    # TODO(lesson 6): start from text_block(text); add a "cache_control" key set to
    #   {"type": "ephemeral"} (include "ttl" only when ttl is not None).
    raise NotImplementedError("TODO(lesson 6): implement cached_block")


def cached_system(text: str, ttl: str | None = None) -> list[Block]:
    """A ``system`` value (list form) whose single block is a cache breakpoint."""
    # TODO(lesson 6): return [cached_block(text, ttl=ttl)].
    raise NotImplementedError("TODO(lesson 6): implement cached_system")


def cache_stats(response: Any) -> dict[str, int]:
    """Pull the token-usage counters from a response (SDK object or dict).

    Returns ``input`` / ``output`` / ``cache_created`` / ``cache_read``. On a repeated
    request with a cached prefix, ``cache_read`` should be large and ``cache_created`` 0.
    """
    # TODO(lesson 6): read `usage` from the response (dict["usage"] or response.usage),
    #   then return the four counts: input_tokens, output_tokens,
    #   cache_creation_input_tokens, cache_read_input_tokens (default missing to 0).
    raise NotImplementedError("TODO(lesson 6): implement cache_stats")
