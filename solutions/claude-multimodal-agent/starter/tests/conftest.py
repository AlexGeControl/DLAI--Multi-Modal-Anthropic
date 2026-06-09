"""Shared fixtures. ``src`` and ``tests`` are on the path via pyproject ``pythonpath``."""

from __future__ import annotations

import base64

import pytest

# A real, minimal 1x1 PNG so multimodal tests exercise actual bytes → base64.
_PIXEL_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)


@pytest.fixture
def sample_png(tmp_path):
    path = tmp_path / "pixel.png"
    path.write_bytes(_PIXEL_PNG)
    return path
