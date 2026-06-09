"""Lesson 6 — cache_control blocks & usage stats. Offline."""

from __future__ import annotations

from _fakes import response

from claude_agent.caching import cache_stats, cached_block, cached_system


def test_cached_block_default_ttl():
    block = cached_block("big text")
    assert block["type"] == "text"
    assert block["text"] == "big text"
    assert block["cache_control"] == {"type": "ephemeral"}


def test_cached_block_explicit_ttl():
    assert cached_block("x", ttl="1h")["cache_control"] == {"type": "ephemeral", "ttl": "1h"}


def test_cached_system_is_single_block_list():
    system = cached_system("doc")
    assert isinstance(system, list)
    assert len(system) == 1
    assert "cache_control" in system[0]


def test_cache_stats_from_object():
    resp = response([], cache_read_input_tokens=108000, input_tokens=11, output_tokens=20)
    stats = cache_stats(resp)
    assert stats == {"input": 11, "output": 20, "cache_created": 0, "cache_read": 108000}


def test_cache_stats_from_dict():
    resp = {
        "usage": {
            "input_tokens": 5,
            "output_tokens": 3,
            "cache_creation_input_tokens": 100,
            "cache_read_input_tokens": 0,
        }
    }
    assert cache_stats(resp)["cache_created"] == 100
