---
concept: content-blocks
title: Content Blocks
status: complete
aliases: [content block, text block, image block, content list]
tags: [concept, api, core]
appears_in: ["[[04-multimodal-requests]]", "[[07-tool-use]]", "[[08-computer-use]]"]
related: ["[[messages-format]]", "[[multimodal-image-blocks]]", "[[tool-use]]"]
---

# Content Blocks

A message's `content` can be a **list of typed blocks** instead of a plain string.

```python
{"role": "user", "content": [
    {"type": "text", "text": "What's in this image?"},
    {"type": "image", "source": {...}},
]}
```

`content="tell me a joke"` is just a shortcut for `content=[{"type": "text", "text": "tell me a joke"}]`.

Why it matters:
- all blocks in a message are fused into **one prompt** behind the scenes
- a single user message can mix text + images + more (this is what makes [[multimodal-image-blocks]] possible)
- block types grow as the course does: `text` → `image` → `tool_use` / `tool_result` (see [[tool-use]])

> [!tip] In one line
> `content` is a list of typed blocks (`text`, `image`, `tool_use`, `tool_result`); a bare string is the one-text-block shortcut.
