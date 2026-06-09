---
concept: streaming
title: Streaming Responses
status: complete
aliases: [streaming, messages.stream, text_stream, time to first token]
tags: [concept, api]
appears_in: ["[[04-multimodal-requests]]"]
related: ["[[messages-api]]"]
---

# Streaming Responses

`client.messages.stream(...)` returns content **as it is generated**, instead of waiting for the whole reply.

```python
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Write a poem"}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```

What it changes — and what it doesn't:
- it improves **time to first token** (the user sees output sooner)
- it does **not** make total generation faster
- great for any user-facing UI; you render chunks live

Use `stream.get_final_message()` to get the complete assembled response after the loop.

> [!tip] In one line
> `messages.stream()` + `stream.text_stream` shows tokens as they arrive — better perceived latency, same total time.
