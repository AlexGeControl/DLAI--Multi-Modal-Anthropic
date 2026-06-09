#!/usr/bin/env python3
"""Offline smoke test: prove the package's core wires up without calling the API.

Imports every gradeable module, builds a request payload (text + image-less message),
renders a template, marks a cache breakpoint, and lists the tools — all with no network
and no API key. If this prints a clean summary, the offline core is sound.
"""

from __future__ import annotations

from claude_agent import DEFAULT_MODEL, TOOLS, render, REVIEW_TEMPLATE
from claude_agent.caching import cached_block
from claude_agent.messages import text_from, user_message
from claude_agent.tools import FakeDB, run_tool


def main() -> None:
    print(f"model default      : {DEFAULT_MODEL}")
    print(f"tools registered   : {[t['name'] for t in TOOLS]}")

    rendered = render(REVIEW_TEMPLATE, review="Great phone, a bit pricey.")
    print(f"template rendered  : {'{{review}}' not in rendered} (placeholder filled)")

    block = cached_block("a long shared prefix")
    print(f"cache breakpoint   : {block['cache_control']}")

    msg = user_message("hello")
    print(f"message payload    : {msg}")

    db = FakeDB()
    result = run_tool(db, "get_user", {"key": "username", "value": "priya123"})
    print(f"tool dispatch      : get_user -> {result}")

    # text_from over a fake content list
    print(f"text_from          : {text_from([{'type': 'text', 'text': 'ok'}])!r}")

    print("\nOK — offline core imports and wires up cleanly.")


if __name__ == "__main__":
    main()
