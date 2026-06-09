---
concept: prefilling
title: Prefilling the Assistant Response
status: complete
aliases: [prefill, putting words in the model's mouth]
tags: [concept, prompting]
appears_in: ["[[03-working-with-the-api]]"]
related: ["[[messages-format]]", "[[xml-structuring]]"]
---

# Prefilling the Assistant Response

End your `messages` list with an **`assistant`** message, and the model continues *from* those words rather than starting fresh.

```python
messages=[
    {"role": "user", "content": "Write a short poem about pigs"},
    {"role": "assistant", "content": "Oink"},   # the model continues after "Oink"
]
```

Uses:
- force a starting token / skip a preamble ("Here's a poem:…")
- nudge format (start the reply with `{` to push toward JSON)

Note: the prefilled text is **yours**, not generated — the response object contains only what the model added after it.

> [!warning] Staleness
> Last-turn assistant **prefills return a 400** on Opus 4.6 / 4.7 / 4.8 and Sonnet 4.6. For format control, prefer structured outputs (`output_config.format`) or a system-prompt instruction. See `reports/modernization.md`.

> [!tip] In one line
> A trailing `assistant` message makes the model continue from your words — handy on older models, but newer ones reject it; use structured outputs instead.
