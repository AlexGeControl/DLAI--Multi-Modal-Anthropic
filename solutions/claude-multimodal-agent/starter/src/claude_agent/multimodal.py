"""Image content blocks (Lesson 4).

The four steps from the lesson — read bytes, base64-encode, decode to utf-8, wrap in
a block with the right ``media_type`` — folded into reusable helpers. This is the same
mechanism a computer-use agent uses to send screenshots.

Standard library only (``base64``, ``mimetypes``).
"""

from __future__ import annotations

import base64
import mimetypes
from pathlib import Path
from typing import Any

from .messages import Block, Message, text_block, user_message

# Explicit map for the formats Claude accepts; mimetypes can be unreliable for these.
_MEDIA_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
}


def guess_media_type(path: str | Path) -> str:
    """Return the Anthropic ``media_type`` for an image path, or raise if unsupported."""
    # TODO(lesson 4): look up Path(path).suffix.lower() in _MEDIA_TYPES; fall back to
    #   mimetypes.guess_type; raise ValueError if it isn't an image type.
    raise NotImplementedError("TODO(lesson 4): implement guess_media_type")


def encode_image(path: str | Path) -> tuple[str, str]:
    """Read an image file and return ``(base64_utf8_string, media_type)``."""
    # TODO(lesson 4): read the file bytes, base64.standard_b64encode → .decode("utf-8"),
    #   and return that string alongside guess_media_type(path).
    raise NotImplementedError("TODO(lesson 4): implement encode_image")


def image_block(path: str | Path) -> Block:
    """An image content block sourced from a local file (base64)."""
    # TODO(lesson 4): build {"type":"image","source":{"type":"base64","media_type":..,"data":..}}
    #   from encode_image(path).
    raise NotImplementedError("TODO(lesson 4): implement image_block")


def image_message(path: str | Path, prompt: str) -> Message:
    """A user message combining one image block and one text block."""
    # TODO(lesson 4): return user_message([image_block(path), text_block(prompt)]).
    raise NotImplementedError("TODO(lesson 4): implement image_message")
