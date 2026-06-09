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
    ext = Path(path).suffix.lower()
    if ext in _MEDIA_TYPES:
        return _MEDIA_TYPES[ext]
    guessed, _ = mimetypes.guess_type(str(path))
    if guessed and guessed.startswith("image/"):
        return guessed
    raise ValueError(f"Unsupported image type for {path!r} (need png/jpeg/gif/webp)")


def encode_image(path: str | Path) -> tuple[str, str]:
    """Read an image file and return ``(base64_utf8_string, media_type)``."""
    data = Path(path).read_bytes()
    return base64.standard_b64encode(data).decode("utf-8"), guess_media_type(path)


def image_block(path: str | Path) -> Block:
    """An image content block sourced from a local file (base64)."""
    b64, media_type = encode_image(path)
    return {
        "type": "image",
        "source": {"type": "base64", "media_type": media_type, "data": b64},
    }


def image_message(path: str | Path, prompt: str) -> Message:
    """A user message combining one image block and one text block."""
    return user_message([image_block(path), text_block(prompt)])
