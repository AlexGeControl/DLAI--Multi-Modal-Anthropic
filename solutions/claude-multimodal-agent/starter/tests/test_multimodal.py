"""Lesson 4 — image content blocks. Offline (uses a real 1x1 PNG fixture)."""

from __future__ import annotations

import base64

import pytest

from claude_agent.multimodal import encode_image, guess_media_type, image_block, image_message


def test_guess_media_type():
    assert guess_media_type("a.png") == "image/png"
    assert guess_media_type("a.JPG") == "image/jpeg"
    assert guess_media_type("a.jpeg") == "image/jpeg"
    with pytest.raises(ValueError):
        guess_media_type("notes.txt")


def test_encode_image_roundtrips(sample_png):
    b64, media_type = encode_image(sample_png)
    assert media_type == "image/png"
    assert base64.b64decode(b64) == sample_png.read_bytes()


def test_image_block_shape(sample_png):
    block = image_block(sample_png)
    assert block["type"] == "image"
    assert block["source"]["type"] == "base64"
    assert block["source"]["media_type"] == "image/png"
    assert isinstance(block["source"]["data"], str)


def test_image_message_combines_image_and_text(sample_png):
    msg = image_message(sample_png, "what is this?")
    assert msg["role"] == "user"
    assert [b["type"] for b in msg["content"]] == ["image", "text"]
    assert msg["content"][1]["text"] == "what is this?"
