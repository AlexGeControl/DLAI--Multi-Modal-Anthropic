"""Prompt-template helpers (Lesson 5).

A real-world prompt is a reusable template with ``{{placeholder}}`` slots, plus a way
to pull a structured answer back out of a tagged response. These two pure functions —
``render`` and ``extract_tagged`` — are the offline core of that lesson.

Standard library only (``re``).
"""

from __future__ import annotations

import re

# A small example template showing the techniques that matter: a role, an XML-fenced
# input slot, chain-of-thought, and a tagged JSON output the caller can extract.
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
    out = template
    for key, value in values.items():
        out = out.replace("{{" + key + "}}", str(value))
    return out


def remaining_placeholders(text: str) -> list[str]:
    """Names of any ``{{placeholder}}`` slots left unfilled (useful as a guard)."""
    return re.findall(r"\{\{(\w+)\}\}", text)


def extract_tagged(text: str, tag: str) -> str | None:
    """Return the content between ``<tag>`` and ``</tag>`` (stripped), or ``None``."""
    match = re.search(rf"<{tag}>(.*?)</{tag}>", text, re.DOTALL)
    return match.group(1).strip() if match else None
