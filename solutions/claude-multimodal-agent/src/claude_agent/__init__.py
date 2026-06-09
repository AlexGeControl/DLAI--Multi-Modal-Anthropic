"""claude_agent — a multimodal, prompt-cached, tool-using Claude assistant.

A capstone that accumulates the five notebook capabilities of *Building toward
Computer Use with Anthropic*:

- ``client``     — the Anthropic client + ``complete`` / ``stream_text`` (L3, L4)
- ``messages``   — message / content-block builders (L3, L4)
- ``multimodal`` — image content blocks (L4)
- ``prompting``  — prompt templates + tagged extraction (L5)
- ``caching``    — ``cache_control`` breakpoints + usage stats (L6)
- ``tools``      — tool schemas, a fake DB, and a dispatcher (L7)
- ``agent``      — the tool-use loop (L7 → L8)

Everything except ``client`` imports with only the standard library.
"""

from __future__ import annotations

from .agent import SUPPORT_SYSTEM, run_agent
from .caching import cache_stats, cached_block, cached_system
from .config import DEFAULT_MODEL, get_anthropic_api_key
from .messages import assistant_message, text_block, text_from, user_message
from .multimodal import encode_image, image_block, image_message
from .prompting import REVIEW_TEMPLATE, extract_tagged, render
from .tools import TOOLS, FakeDB, run_tool

__all__ = [
    "DEFAULT_MODEL",
    "get_anthropic_api_key",
    "text_block",
    "user_message",
    "assistant_message",
    "text_from",
    "image_block",
    "image_message",
    "encode_image",
    "render",
    "extract_tagged",
    "REVIEW_TEMPLATE",
    "cached_block",
    "cached_system",
    "cache_stats",
    "FakeDB",
    "TOOLS",
    "run_tool",
    "run_agent",
    "SUPPORT_SYSTEM",
]
