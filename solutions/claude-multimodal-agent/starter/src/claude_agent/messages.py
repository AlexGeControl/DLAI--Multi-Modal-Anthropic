"""Builders for the Messages format and content blocks (Lesson 3 / Lesson 4).

A message is ``{"role": ..., "content": ...}`` where ``content`` is either a string
(shortcut) or a list of typed blocks. These helpers keep that shape in one place so
every other module composes messages the same way.

Pure standard library — no Anthropic SDK needed to build a request payload.
"""

from __future__ import annotations

from typing import Any

Block = dict[str, Any]
Message = dict[str, Any]


def text_block(text: str) -> Block:
    """A single text content block."""
    # TODO(lesson 3): return a {"type": "text", "text": text} dict.
    raise NotImplementedError("TODO(lesson 3): implement text_block")


def user_message(content: str | list[Block]) -> Message:
    """A user-role message. ``content`` may be a string or a list of blocks."""
    # TODO(lesson 3): return {"role": "user", "content": content}.
    raise NotImplementedError("TODO(lesson 3): implement user_message")


def assistant_message(content: str | list[Block]) -> Message:
    """An assistant-role message (used to echo a model reply back into history)."""
    # TODO(lesson 3): return {"role": "assistant", "content": content}.
    raise NotImplementedError("TODO(lesson 3): implement assistant_message")


def block_type(block: Any) -> str | None:
    """The ``type`` of a block, whether it's a dict or an SDK object. (Given.)"""
    if isinstance(block, dict):
        return block.get("type")
    return getattr(block, "type", None)


def text_from(content: list[Any]) -> str:
    """Concatenate the text of every text block in a response's ``content``.

    Works on both dict blocks and SDK ``TextBlock`` objects, so it can read a real
    ``response.content`` or a hand-built fake.
    """
    # TODO(lesson 3): walk `content`; for each block whose block_type(...) == "text",
    #   pull its text (block["text"] for a dict, block.text for an object) and join them.
    raise NotImplementedError("TODO(lesson 3): implement text_from")
