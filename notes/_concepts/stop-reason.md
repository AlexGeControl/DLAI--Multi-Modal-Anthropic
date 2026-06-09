---
concept: stop-reason
title: Stop Reason
status: complete
aliases: [stop_reason, end_turn, why the model stopped]
tags: [concept, api]
appears_in: ["[[03-working-with-the-api]]", "[[07-tool-use]]"]
related: ["[[model-parameters]]", "[[tool-use]]", "[[agentic-loop]]"]
---

# Stop Reason

`response.stop_reason` tells you **why** generation ended — the signal your control loop branches on.

| `stop_reason` | Meaning |
|---|---|
| `end_turn` | Finished naturally |
| `max_tokens` | Hit the `max_tokens` cap (cut off — see [[model-parameters]]) |
| `stop_sequence` | Generated one of your `stop_sequences` |
| `tool_use` | Wants to call a tool — go run it (see [[tool-use]]) |

This is the hinge of the [[agentic-loop]]: when `stop_reason == "tool_use"`, you execute the tool and send a result back; otherwise you're done.

> [!tip] In one line
> `stop_reason` is the model's "why I stopped" — `tool_use` means *run a tool and continue*; `end_turn` means *done*.
