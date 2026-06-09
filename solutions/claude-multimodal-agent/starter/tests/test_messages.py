"""Lesson 3/4 — message & content-block builders. Offline."""

from __future__ import annotations

from types import SimpleNamespace

from claude_agent.messages import (
    assistant_message,
    block_type,
    text_block,
    text_from,
    user_message,
)


def test_text_block():
    assert text_block("hi") == {"type": "text", "text": "hi"}


def test_user_message_string_shortcut():
    assert user_message("hi") == {"role": "user", "content": "hi"}


def test_user_message_list():
    block = text_block("hi")
    assert user_message([block]) == {"role": "user", "content": [block]}


def test_assistant_message():
    assert assistant_message("ok") == {"role": "assistant", "content": "ok"}


def test_text_from_dict_blocks():
    content = [{"type": "text", "text": "a"}, {"type": "text", "text": "b"}]
    assert text_from(content) == "ab"


def test_text_from_objects_skips_non_text():
    content = [SimpleNamespace(type="text", text="x"), SimpleNamespace(type="tool_use")]
    assert text_from(content) == "x"


def test_block_type_dict_and_object():
    assert block_type({"type": "image"}) == "image"
    assert block_type(SimpleNamespace(type="tool_use")) == "tool_use"
