"""The agentic loop (Lesson 7 → Lesson 8).

``run_agent`` drives the tool-use loop: call the model, append its reply, and while it
asks for tools, execute them and feed ``tool_result`` blocks back — until it stops with
a non-``tool_use`` reason. This is the same skeleton the computer-use capstone runs.

The ``client`` is **injected**, so the loop is fully unit-testable with a fake client
that returns scripted responses — no network and no API key. Block access is duck-typed
to work with both real SDK objects and fakes.

Standard library only.
"""

from __future__ import annotations

from typing import Any

from .config import DEFAULT_MODEL
from .messages import assistant_message, block_type, text_from, user_message
from .tools import TOOLS, FakeDB, run_tool

SUPPORT_SYSTEM = (
    "You are a customer-support assistant for Acme Co. Use the provided tools to look "
    "up users and orders before answering. Never cancel an order unless the customer "
    "has confirmed exactly which order to cancel."
)


def _content(response: Any) -> list[Any]:
    return response["content"] if isinstance(response, dict) else response.content


def _stop_reason(response: Any) -> str | None:
    return response["stop_reason"] if isinstance(response, dict) else response.stop_reason


def _attr(block: Any, name: str) -> Any:
    return block.get(name) if isinstance(block, dict) else getattr(block, name)


def run_agent(
    client: Any,
    user_input: str,
    *,
    db: FakeDB | None = None,
    tools: list[dict[str, Any]] = TOOLS,
    model: str = DEFAULT_MODEL,
    system: str = SUPPORT_SYSTEM,
    max_tokens: int = 1024,
    max_turns: int = 10,
) -> str:
    """Run the tool-use loop until the model finishes; return its final text.

    Raises ``RuntimeError`` if the model is still requesting tools after ``max_turns``.
    """
    # TODO(lesson 7/8): implement the loop:
    #   1. db = db or FakeDB(); messages = [user_message(user_input)]
    #   2. up to max_turns times:
    #        response = client.messages.create(model=, max_tokens=, system=, tools=, messages=)
    #        append assistant_message(_content(response)) to messages
    #        if _stop_reason(response) != "tool_use": return text_from(_content(response))
    #        else: for each tool_use block (block_type(b) == "tool_use"), run_tool(db,
    #              _attr(b,"name"), _attr(b,"input")) and collect a
    #              {"type":"tool_result","tool_use_id":_attr(b,"id"),"content":result} block;
    #              append user_message(tool_results)
    #   3. if the loop exhausts max_turns, raise RuntimeError(...)
    raise NotImplementedError("TODO(lesson 7/8): implement run_agent")
