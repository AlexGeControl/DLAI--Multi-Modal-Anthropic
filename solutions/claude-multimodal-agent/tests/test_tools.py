"""Lesson 7 — tool schemas, the fake DB, and dispatch. Offline."""

from __future__ import annotations

import json

from claude_agent.tools import TOOL_NAMES, TOOLS, FakeDB, run_tool


def test_tool_schemas_well_formed():
    for tool in TOOLS:
        assert {"name", "description", "input_schema"} <= tool.keys()
        assert tool["input_schema"]["type"] == "object"
        assert "properties" in tool["input_schema"]
        assert tool["description"].strip()
    assert TOOL_NAMES == {"get_user", "get_customer_orders", "get_order", "cancel_order"}


def test_get_user():
    db = FakeDB()
    assert db.get_user("username", "priya123")["id"] == "1"
    assert db.get_user("email", "nobody@example.com") is None


def test_get_customer_orders():
    assert {o["id"] for o in FakeDB().get_customer_orders("1")} == {"A100", "A101"}


def test_cancel_processing_order_succeeds():
    db = FakeDB()
    result = db.cancel_order("A100")
    assert result["ok"] is True
    assert db.orders["A100"]["status"] == "cancelled"


def test_cancel_shipped_order_fails():
    db = FakeDB()
    result = db.cancel_order("A101")
    assert result["ok"] is False
    assert db.orders["A101"]["status"] == "shipped"


def test_run_tool_dispatch_returns_json():
    out = json.loads(run_tool(FakeDB(), "get_user", {"key": "username", "value": "priya123"}))
    assert out["id"] == "1"


def test_run_tool_unknown_tool():
    assert "error" in json.loads(run_tool(FakeDB(), "frobnicate", {}))


def test_run_tool_bad_input_does_not_raise():
    assert "error" in json.loads(run_tool(FakeDB(), "get_user", {}))
