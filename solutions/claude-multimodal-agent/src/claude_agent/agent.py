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
    db = db if db is not None else FakeDB()
    messages: list[dict[str, Any]] = [user_message(user_input)]

    for _ in range(max_turns):
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system,
            tools=tools,
            messages=messages,
        )
        content = _content(response)
        messages.append(assistant_message(content))

        if _stop_reason(response) != "tool_use":
            return text_from(content)

        tool_results: list[dict[str, Any]] = []
        for block in content:
            if block_type(block) == "tool_use":
                result = run_tool(db, _attr(block, "name"), _attr(block, "input"))
                tool_results.append(
                    {"type": "tool_result", "tool_use_id": _attr(block, "id"), "content": result}
                )
        messages.append(user_message(tool_results))

    raise RuntimeError(f"agent did not finish within {max_turns} turns")
