---
concept: messages-api
title: Messages API
status: complete
aliases: [messages.create, client.messages.create, the Messages endpoint]
tags: [concept, api, core]
appears_in: ["[[03-working-with-the-api]]", "[[04-multimodal-requests]]", "[[05-real-world-prompting]]", "[[06-prompt-caching]]", "[[07-tool-use]]", "[[08-computer-use]]"]
related: ["[[messages-format]]", "[[model-parameters]]", "[[tokens-and-usage]]", "[[stop-reason]]"]
---

# Messages API

The single endpoint behind everything in this course.

You instantiate one client and call **`client.messages.create(...)`** for every request — text, images, caching, tools, and ultimately computer use all flow through this one method.

```python
import anthropic

client = anthropic.Anthropic()          # reads ANTHROPIC_API_KEY from the env
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Write a haiku about Anthropic"}],
)
print(response.content[0].text)
```

Three arguments are **required**:
- `model` — the model id string
- `max_tokens` — upper bound on generated tokens (see [[model-parameters]])
- `messages` — the conversation, a list (see [[messages-format]])

The response is a structured object, not a bare string:
- `response.content` — a **list** of content blocks; `content[0].text` is the first text block
- `response.role` — always `"assistant"` on a reply
- `response.stop_reason` — why generation ended (see [[stop-reason]])
- `response.usage` — input / output token counts (see [[tokens-and-usage]])

> [!warning] Staleness
> The course hard-codes `claude-3-5-sonnet-20241022`, which was **retired 2025-10-28** and now 404s. Use a current id: `claude-sonnet-4-6` (balanced) or `claude-opus-4-8` (most capable). See `reports/modernization.md`.

> [!tip] In one line
> One client, one method — `client.messages.create(model, max_tokens, messages)` — returns an object whose `.content[0].text` holds the reply.
