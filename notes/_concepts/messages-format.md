---
concept: messages-format
title: Messages Format
status: complete
aliases: [the messages list, conversation format, role/content]
tags: [concept, api, core]
appears_in: ["[[03-working-with-the-api]]", "[[04-multimodal-requests]]", "[[07-tool-use]]", "[[08-computer-use]]"]
related: ["[[messages-api]]", "[[content-blocks]]", "[[prefilling]]", "[[agentic-loop]]"]
---

# Messages Format

The API models a conversation as a **list of messages**, each with a `role` and `content`.

```python
messages = [
    {"role": "user", "content": "Hello, only speak to me in Spanish"},
    {"role": "assistant", "content": "¡Hola!"},
    {"role": "user", "content": "How are you?"},
]
```

Two rules are all you need to start:
- every message has a `role`, either `"user"` or `"assistant"`
- the whole list **is** the prompt — the model reads all of it each call

The API is **stateless**.
- It remembers nothing between calls.
- To hold a conversation, you resend the full history every time, growing the list turn by turn (this is the [[agentic-loop]]).

`content` can be a plain string *or* a list of [[content-blocks]] — the string form is just a shortcut for a single text block.

> [!tip] In one line
> A prompt is a list of `{role, content}` messages; the model is stateless, so you keep appending and resending the whole list.
