---
concept: tokens-and-usage
title: Tokens & Usage
status: complete
aliases: [tokens, token usage, usage object, tokenization]
tags: [concept, api, cost]
appears_in: ["[[03-working-with-the-api]]", "[[06-prompt-caching]]"]
related: ["[[model-parameters]]", "[[prompt-caching]]"]
---

# Tokens & Usage

Models read and write **tokens** — word fragments, not whole words (~3.5 English characters each, varying by language). Billing is per token.

Every response carries a `usage` object:
```python
response.usage.input_tokens          # tokens in your prompt
response.usage.output_tokens         # tokens generated
response.usage.cache_creation_input_tokens   # written to cache (see prompt-caching)
response.usage.cache_read_input_tokens       # served from cache
```

Why you watch these:
- **cost** scales with input + output tokens
- **latency** scales with output tokens (more to generate = slower)
- the cache fields are how you *prove* [[prompt-caching]] is working

> [!tip] In one line
> Everything is billed in tokens (~3.5 chars each); `response.usage` is your meter for cost, latency, and cache hits.
