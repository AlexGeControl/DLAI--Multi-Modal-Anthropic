"""Lesson 3 — config & the renamed key helper. Offline."""

from __future__ import annotations

from claude_agent.config import DEFAULT_MODEL, get_anthropic_api_key


def test_default_model_is_current():
    assert DEFAULT_MODEL.startswith("claude-")
    # the course pinned this retired id; the capstone must not
    assert DEFAULT_MODEL != "claude-3-5-sonnet-20241022"


def test_get_key_reads_env(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-test-123")
    assert get_anthropic_api_key() == "sk-test-123"


def test_get_key_returns_str_or_none(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    value = get_anthropic_api_key()
    assert value is None or isinstance(value, str)
