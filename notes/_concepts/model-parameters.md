---
concept: model-parameters
title: Model Parameters
status: complete
aliases: [max_tokens, stop_sequences, temperature, generation parameters]
tags: [concept, api]
appears_in: ["[[03-working-with-the-api]]"]
related: ["[[messages-api]]", "[[tokens-and-usage]]", "[[stop-reason]]"]
---

# Model Parameters

Three knobs on `messages.create` that shape *how* the model generates.

### `max_tokens` (required)
An **upper bound** on output tokens — not a target.
- The model generates normally and gets **cut off** when it hits the limit.
- When cut off, `stop_reason` is `"max_tokens"` (see [[stop-reason]]).
- Lower it to cap cost and latency; it does **not** make the model "be concise."

### `stop_sequences`
A list of strings; the model stops the moment it would generate one.
```python
stop_sequences=["4."]   # stops right before producing "4."
```
- The matched string is **not** included in the output.
- `stop_reason` becomes `"stop_sequence"`.

### `temperature` (0–1)
Randomness / creativity of phrasing.
- `0` → near-deterministic (same prompt tends to give the same answer)
- `1` → more diverse, more varied wording

> [!warning] Staleness
> `temperature` (and `top_p`/`top_k`) still work on Sonnet 4.6 / Haiku 4.5 but are **removed (400) on Opus 4.7 / 4.8**, which steer via prompting + `effort` instead. See `reports/modernization.md`.

> [!tip] In one line
> `max_tokens` truncates (it doesn't shorten); `stop_sequences` halts on a string; `temperature` 0→deterministic, 1→diverse.
