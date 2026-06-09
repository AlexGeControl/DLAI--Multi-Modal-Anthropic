---
concept: tool-use
title: Tool Use
status: complete
aliases: [tool use, function calling, tools, tool_use, tool_result]
tags: [concept, api, tools]
appears_in: ["[[07-tool-use]]", "[[08-computer-use]]"]
related: ["[[json-schema-tools]]", "[[agentic-loop]]", "[[stop-reason]]", "[[content-blocks]]"]
---

# Tool Use

Give the model functions it can **request to call**. The key idea: the model never runs anything — it asks, **you** execute, you report back.

The round trip:
1. send a prompt **plus** a `tools=[...]` list (schemas — see [[json-schema-tools]])
2. the model may stop with `stop_reason == "tool_use"` and emit a **`tool_use`** block: tool `name`, `input` args, and a `tool_use_id`
3. **you** run the real function with those args
4. you append a **`tool_result`** block (role `user`) carrying the result and the **matching** `tool_use_id`
5. the model continues, now knowing the result

```python
# the model's request (in response.content):
{"type": "tool_use", "id": "toolu_…", "name": "get_user", "input": {"key": "username", "value": "priya123"}}

# your reply (next user message):
{"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": "toolu_…", "content": result}
]}
```

The `tool_use_id` is the thread that links request ↔ result — it **must** match.

This is what extends Claude beyond text: DB lookups, API calls, code execution, web search — and ultimately controlling a computer (see [[computer-use]]). Wrap it in a loop and you have the [[agentic-loop]].

> [!tip] In one line
> The model emits a `tool_use` block (name + input + id); you execute and return a `tool_result` with the same id — Claude requests, you run.
