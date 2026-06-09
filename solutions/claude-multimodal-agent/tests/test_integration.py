"""Live API tests — skipped unless ANTHROPIC_API_KEY is set. Not part of the autograder.

Run with:  make integration   (or: pytest tests/test_integration.py)
"""

from __future__ import annotations

import os

import pytest

pytestmark = pytest.mark.integration

needs_key = pytest.mark.skipif(
    not os.environ.get("ANTHROPIC_API_KEY"),
    reason="ANTHROPIC_API_KEY not set",
)


@needs_key
def test_complete_live():
    from claude_agent.client import complete, make_client

    out = complete(make_client(), "Reply with exactly the word: pong")
    assert isinstance(out, str) and out.strip()


@needs_key
def test_cache_hit_live():
    from claude_agent import DEFAULT_MODEL
    from claude_agent.caching import cache_stats, cached_system
    from claude_agent.client import make_client
    from claude_agent.messages import user_message

    client = make_client()
    document = "The quick brown fox jumps over the lazy dog. " * 3000  # well over the cache minimum
    system = cached_system(document)
    kwargs = dict(model=DEFAULT_MODEL, max_tokens=16, system=system)

    client.messages.create(messages=[user_message("Acknowledge.")], **kwargs)  # writes
    second = client.messages.create(messages=[user_message("Acknowledge.")], **kwargs)  # reads
    assert cache_stats(second)["cache_read"] > 0


@needs_key
def test_agent_live():
    from claude_agent.agent import run_agent
    from claude_agent.client import make_client
    from claude_agent.tools import FakeDB

    out = run_agent(make_client(), "What's the status of my orders? My username is priya123.", db=FakeDB())
    assert isinstance(out, str) and out.strip()
