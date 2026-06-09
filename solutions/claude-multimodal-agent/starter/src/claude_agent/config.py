"""Model id and API-key configuration.

Standard-library only at import time. ``python-dotenv`` is imported lazily inside
``get_anthropic_api_key`` so the rest of the package stays importable (and unit-
testable) in a vanilla environment.
"""

from __future__ import annotations

import os

# The course pinned ``claude-3-5-sonnet-20241022`` everywhere — it was retired on
# 2025-10-28 and now 404s. Default to a current model instead; override via the
# ``CLAUDE_MODEL`` env var or the ``model=`` argument on any call.
DEFAULT_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-6")


def get_anthropic_api_key() -> str | None:
    """Return ``ANTHROPIC_API_KEY`` from the environment (loading a ``.env`` if present).

    Renamed from the course's mislabeled ``get_openai_api_key`` helper, which always
    read the *Anthropic* key despite its name. Loading dotenv is best-effort.
    """
    # TODO(lesson 3): best-effort load a .env (lazy `from dotenv import ...`, swallow
    #   any error since dotenv is optional), then return os.environ.get("ANTHROPIC_API_KEY").
    raise NotImplementedError("TODO(lesson 3): implement get_anthropic_api_key")
