"""Fakes for offline testing — no Anthropic SDK, no network.

These mimic the shape of the SDK's response (``.content`` list of blocks with ``.type``,
plus ``.stop_reason`` and ``.usage``) and client (``client.messages.create(**kwargs)``)
closely enough that the agent loop can't tell the difference.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any


def text_block(text: str) -> SimpleNamespace:
    return SimpleNamespace(type="text", text=text)


def tool_use(name: str, tool_input: dict[str, Any], id: str = "toolu_1") -> SimpleNamespace:
    return SimpleNamespace(type="tool_use", name=name, input=tool_input, id=id)


def _usage(**kw: int) -> SimpleNamespace:
    base = {
        "input_tokens": 0,
        "output_tokens": 0,
        "cache_creation_input_tokens": 0,
        "cache_read_input_tokens": 0,
    }
    base.update(kw)
    return SimpleNamespace(**base)


def response(content: list[Any], stop_reason: str = "end_turn", **usage: int) -> SimpleNamespace:
    return SimpleNamespace(content=content, stop_reason=stop_reason, usage=_usage(**usage))


class _Messages:
    def __init__(self, scripted: list[Any]) -> None:
        self._scripted = list(scripted)
        self.calls: list[dict[str, Any]] = []

    def create(self, **kwargs: Any) -> Any:
        # Snapshot `messages` so a later append by the agent loop doesn't mutate what
        # we recorded for this call (the real SDK serializes the payload at call time).
        if "messages" in kwargs:
            kwargs = {**kwargs, "messages": list(kwargs["messages"])}
        self.calls.append(kwargs)
        if not self._scripted:
            raise AssertionError("FakeClient ran out of scripted responses")
        return self._scripted.pop(0)


class FakeClient:
    """A stand-in for ``anthropic.Anthropic`` that replays scripted responses."""

    def __init__(self, *responses: Any) -> None:
        self.messages = _Messages(list(responses))
