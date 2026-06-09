---
concept: multimodal-image-blocks
title: Multimodal Image Blocks
status: complete
aliases: [image block, multimodal, vision, base64 image]
tags: [concept, api, multimodal]
appears_in: ["[[04-multimodal-requests]]", "[[08-computer-use]]"]
related: ["[[content-blocks]]", "[[messages-format]]"]
---

# Multimodal Image Blocks

Claude accepts images as **image content blocks** inside a user message.

```python
{"type": "image", "source": {
    "type": "base64",
    "media_type": "image/png",        # or image/jpeg, image/gif, image/webp
    "data": base64_string,            # raw bytes → base64 → utf-8 string
}}
```

The four steps to build one:
1. open the file in binary
2. `base64.standard_b64encode(...)` the bytes
3. `.decode("utf-8")` to a string
4. drop it into the block above, with the right `media_type`

Then combine it with a text block in the same message (see [[content-blocks]]):
```python
{"role": "user", "content": [image_block, {"type": "text", "text": "What species is this?"}]}
```

Use cases from the lesson: counting items in a photo, extracting an invoice to JSON, and — crucially — feeding **screenshots** to a [[computer-use]] agent. Multiple images per message are allowed.

> [!tip] In one line
> An image is a `{"type":"image","source":{base64…}}` block dropped alongside text — the same mechanism that lets a computer-use agent "see" screenshots.
