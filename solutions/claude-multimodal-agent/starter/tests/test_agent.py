"""Lesson 7→8 — the agentic loop, driven by a fake client. Offline."""

from __future__ import annotations

import json

import pytest
from _fakes import FakeClient, response, text_block, tool_use

from claude_agent.agent import run_agent
from claude_agent.tools import FakeDB


def test_no_tool_returns_text():
    client = FakeClient(response([text_block("hello there")], stop_reason="end_turn"))
    assert run_agent(client, "hi", db=FakeDB()) == "hello there"


def test_single_tool_then_answer_wires_result_back():
    client = FakeClient(
        response([tool_use("get_user", {"key": "username", "value": "priya123"}, id="t1")],
                 stop_reason="tool_use"),
        response([text_block("You're customer 1, Priya.")], stop_reason="end_turn"),
    )
    out = run_agent(client, "look me up, priya123", db=FakeDB())
    assert out == "You're customer 1, Priya."

    # The second model call must carry a tool_result with the matching id + real data.
    second_call_messages = client.messages.calls[1]["messages"]
    last = second_call_messages[-1]
    assert last["role"] == "user"
    result_block = last["content"][0]
    assert result_block["type"] == "tool_result"
    assert result_block["tool_use_id"] == "t1"
    assert json.loads(result_block["content"])["id"] == "1"


def test_tool_chaining_runs_to_completion():
    client = FakeClient(
        response([tool_use("get_user", {"key": "username", "value": "priya123"}, id="a")],
                 stop_reason="tool_use"),
        response([tool_use("get_customer_orders", {"customer_id": "1"}, id="b")],
                 stop_reason="tool_use"),
        response([text_block("You have two orders.")], stop_reason="end_turn"),
    )
    assert run_agent(client, "my orders? priya123", db=FakeDB()) == "You have two orders."
    assert len(client.messages.calls) == 3


def test_max_turns_guard_raises():
    looping = [
        response([tool_use("get_order", {"order_id": "A100"}, id="x")], stop_reason="tool_use")
        for _ in range(5)
    ]
    client = FakeClient(*looping)
    with pytest.raises(RuntimeError):
        run_agent(client, "loop forever", db=FakeDB(), max_turns=3)
