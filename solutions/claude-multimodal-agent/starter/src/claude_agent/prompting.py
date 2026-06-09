"""Prompt-template helpers (Lesson 5).

A real-world prompt is a reusable template with ``{{placeholder}}`` slots, plus a way
to pull a structured answer back out of a tagged response. These two pure functions —
``render`` and ``extract_tagged`` — are the offline core of that lesson.

Standard library only (``re``).
"""

from __future__ import annotations

import re

# A small example template showing the techniques that matter: a role, an XML-fenced
# input slot, chain-of-thought, and a tagged JSON output the caller can extract. (Given.)
REVIEW_TEMPLATE = """You are an assistant that analyzes customer reviews.

<review>
{{review}}
</review>

Think step by step inside <breakdown> tags: extract key phrases, weigh positive vs
negative vs neutral, then decide. Finally, output JSON inside <json> tags with keys
"sentiment" (positive|negative|neutral) and "complaints" (a list of strings; [] if none).
"""


def render(template: str, /, **values: object) -> str:
    """Substitute ``{{name}}`` placeholders in ``template`` with the given values."""
    # TODO(lesson 5): for each key/value, replace "{{key}}" with str(value).
    raise NotImplementedError("TODO(lesson 5): implement render")


def remaining_placeholders(text: str) -> list[str]:
    """Names of any ``{{placeholder}}`` slots left unfilled (useful as a guard)."""
    # TODO(lesson 5): regex-find every {{name}} and return the names.
    raise NotImplementedError("TODO(lesson 5): implement remaining_placeholders")


def extract_tagged(text: str, tag: str) -> str | None:
    """Return the content between ``<tag>`` and ``</tag>`` (stripped), or ``None``."""
    # TODO(lesson 5): re.search(rf"<{tag}>(.*?)</{tag}>", text, re.DOTALL); return the
    #   stripped group, or None if there's no match.
    raise NotImplementedError("TODO(lesson 5): implement extract_tagged")
