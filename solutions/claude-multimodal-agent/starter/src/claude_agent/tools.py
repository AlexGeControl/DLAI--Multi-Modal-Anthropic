"""Tool schemas, a fake database, and a dispatcher (Lesson 7).

The model only *requests* a tool; this module is what actually runs it. ``TOOLS`` holds
the JSON-Schema definitions you pass as ``tools=``; ``run_tool`` maps a requested tool
name + input onto the ``FakeDB``. Everything here is offline and deterministic.

Standard library only (``json``).
"""

from __future__ import annotations

import json
from typing import Any


class FakeDB:
    """A tiny in-memory stand-in for a real customer/orders database."""

    def __init__(self) -> None:
        # Fixture data is given — the tests depend on these exact ids/statuses.
        self.customers: dict[str, dict[str, Any]] = {
            "1": {"id": "1", "name": "Priya Patel", "email": "priya@example.com", "username": "priya123"},
            "2": {"id": "2", "name": "John Doe", "email": "john@example.com", "username": "johndoe"},
        }
        self.orders: dict[str, dict[str, Any]] = {
            "A100": {"id": "A100", "customer_id": "1", "product": "Bluetooth speaker", "status": "processing", "price": 59.99},
            "A101": {"id": "A101", "customer_id": "1", "product": "Wireless headphones", "status": "shipped", "price": 129.99},
            "A102": {"id": "A102", "customer_id": "2", "product": "Smartphone case", "status": "processing", "price": 19.99},
        }

    def get_user(self, key: str, value: str) -> dict[str, Any] | None:
        # TODO(lesson 7): return the customer whose `key` field equals `value`, else None.
        raise NotImplementedError("TODO(lesson 7): implement FakeDB.get_user")

    def get_customer_orders(self, customer_id: str) -> list[dict[str, Any]]:
        # TODO(lesson 7): return all orders whose customer_id matches.
        raise NotImplementedError("TODO(lesson 7): implement FakeDB.get_customer_orders")

    def get_order(self, order_id: str) -> dict[str, Any] | None:
        # TODO(lesson 7): return the order with this id, or None.
        raise NotImplementedError("TODO(lesson 7): implement FakeDB.get_order")

    def cancel_order(self, order_id: str) -> dict[str, Any]:
        # TODO(lesson 7): {"ok": False, "error": ...} if missing or already shipped;
        #   otherwise set status "cancelled" and return {"ok": True, "order": ...}.
        raise NotImplementedError("TODO(lesson 7): implement FakeDB.cancel_order")


# JSON-Schema tool definitions. The `description` is what Claude reads to decide when
# to call each tool — keep it prescriptive. (Given — your job is run_tool + the methods.)
TOOLS: list[dict[str, Any]] = [
    {
        "name": "get_user",
        "description": "Look up a customer by one identifier. Call this first when a user "
        "gives their email, phone, or username so you can find their customer id.",
        "input_schema": {
            "type": "object",
            "properties": {
                "key": {"type": "string", "enum": ["email", "phone", "username"]},
                "value": {"type": "string", "description": "the actual email / phone / username"},
            },
            "required": ["key", "value"],
        },
    },
    {
        "name": "get_customer_orders",
        "description": "List all orders for a customer id (from get_user). Use to find an "
        "order before answering questions about a customer's orders.",
        "input_schema": {
            "type": "object",
            "properties": {"customer_id": {"type": "string"}},
            "required": ["customer_id"],
        },
    },
    {
        "name": "get_order",
        "description": "Fetch a single order by its order id.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
    {
        "name": "cancel_order",
        "description": "Cancel an order by id. Fails if the order has already shipped. "
        "Only call after the customer confirms which order to cancel.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]

#: Tool names the dispatcher knows about (handy for tests/validation).
TOOL_NAMES = {t["name"] for t in TOOLS}


def run_tool(db: FakeDB, name: str, tool_input: dict[str, Any]) -> str:
    """Execute the requested tool against ``db`` and return a JSON string result.

    Returns a JSON ``{"error": ...}`` payload (never raises) for unknown tools or
    malformed input, so the agent can hand the error back to the model gracefully.
    """
    # TODO(lesson 7): dispatch on `name` to the matching FakeDB method using tool_input;
    #   return json.dumps(result). Return json.dumps({"error": ...}) for an unknown tool,
    #   and catch (KeyError, TypeError) from bad input to return an error payload too.
    raise NotImplementedError("TODO(lesson 7): implement run_tool")
