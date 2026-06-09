---
concept: prompt-caching
title: Prompt Caching
status: complete
aliases: [prompt caching, cache_control, ephemeral cache, cache hit]
tags: [concept, api, cost]
appears_in: ["[[06-prompt-caching]]", "[[08-computer-use]]"]
related: ["[[tokens-and-usage]]", "[[messages-api]]", "[[agentic-loop]]"]
---

# Prompt Caching

Reuse the processing of a **stable prompt prefix** across calls — up to ~90% cheaper and ~85% faster on long, repeated context.

Mark the cut point with `cache_control` on a content block:
```python
{"type": "text", "text": book_content,
 "cache_control": {"type": "ephemeral"}}
```

The breakpoint is **dual-purpose**:
- on first request → **write**: everything up to here is stored
- on later requests with the same prefix → **read**: a cache hit, no reprocessing

Prove it with [[tokens-and-usage]]:
- first call: `cache_creation_input_tokens` large, `cache_read_input_tokens` 0
- repeat call: `cache_creation` 0, `cache_read` large (e.g. 108k tokens served from cache)

Pricing & lifetime:
- cache **writes** cost ~25% more than base input; cache **reads** ~90% less
- so cache only a prefix you'll **reuse**, not every message
- ephemeral cache has a **5-minute TTL**, reset on each read

**Multi-turn pattern:** keep two `cache_control` points and slide them down — one on the last user message (write), one on the second-to-last (read) — so a growing conversation keeps hitting the cache.

> [!warning] Staleness
> `cache_control: {"type": "ephemeral"}` is now **GA** — no `anthropic-beta` header needed (the course-era header is droppable). See `reports/modernization.md`.

> [!tip] In one line
> Put `cache_control: ephemeral` after a big stable prefix — first call writes it, repeats read it for ~90% less; verify via `usage.cache_read_input_tokens`.
