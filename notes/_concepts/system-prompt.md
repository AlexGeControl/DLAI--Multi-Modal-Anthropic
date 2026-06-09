---
concept: system-prompt
title: System Prompt
status: complete
aliases: [system prompt, system parameter]
tags: [concept, api, prompting]
appears_in: ["[[05-real-world-prompting]]", "[[07-tool-use]]", "[[08-computer-use]]"]
related: ["[[messages-api]]", "[[prompt-templates]]", "[[prompt-caching]]"]
---

# System Prompt

A top-level `system` string that sets the model's role and standing instructions, separate from the turn-by-turn `messages`.

```python
client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1000,
    system="You are a customer-support chatbot for Acme Co. Help users look up and cancel orders.",
    messages=[{"role": "user", "content": "hello"}],
)
```

Use it for:
- **role / persona** — "you are an AI assistant specialized in…"
- **repeated instructions** that apply to every turn (output format, tone, guardrails)

It pairs naturally with [[prompt-templates]] (the stable scaffold) and is a prime target for [[prompt-caching]] when it's large and reused.

> [!tip] In one line
> `system=` carries the model's role and standing rules; `messages` carry the conversation.
