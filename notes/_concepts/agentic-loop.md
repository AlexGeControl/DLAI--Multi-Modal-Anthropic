---
concept: agentic-loop
title: The Agentic Loop
status: complete
aliases: [agentic loop, tool-use loop, while-true loop, chatbot loop]
tags: [concept, api, agents]
appears_in: ["[[03-working-with-the-api]]", "[[07-tool-use]]", "[[08-computer-use]]"]
related: ["[[messages-format]]", "[[tool-use]]", "[[stop-reason]]"]
---

# The Agentic Loop

The pattern that turns single API calls into an agent: **loop, growing the `messages` list, until the model is done.**

```python
messages = [{"role": "user", "content": user_input}]
while True:
    resp = client.messages.create(model=MODEL, max_tokens=1000,
                                   tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": resp.content})

    if resp.stop_reason != "tool_use":
        break                                   # natural finish

    tool_results = [run_tool(b) for b in resp.content if b.type == "tool_use"]
    messages.append({"role": "user", "content": tool_results})
```

The shape is the same from the simplest chatbot to computer use:
- start with a user message
- call the model, **append its reply** to the history
- branch on [[stop-reason]]: `tool_use` → run tools, append [[tool-use]] results, loop; otherwise stop
- resend the whole growing list each time (the API is stateless — see [[messages-format]])

[[computer-use]] is exactly this loop with screenshot-and-click tools; only the tools and length differ.

> [!tip] In one line
> Loop `create` → append reply → if `tool_use` run tools and append results → repeat; the same skeleton scales from chatbot to computer-use agent.
