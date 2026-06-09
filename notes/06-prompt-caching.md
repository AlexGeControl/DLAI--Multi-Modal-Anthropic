---
lesson: 6
slug: oh95z
title: Prompt Caching
type: video_notebook
duration_min: 12.9
video_id: 636
transcript: raw/transcripts/06-prompt-caching.md
assignment: raw/assignments/L5/Lesson_5.ipynb
status: notes-complete

concepts: ["[[prompt-caching]]", "[[tokens-and-usage]]"]
prerequisites: ["[[05-real-world-prompting]]"]
leads_to: ["[[07-tool-use]]"]
related: ["[[xml-structuring]]", "[[messages-api]]"]
tags: [caching, cost, notebook, module/06]
---

# Lesson 6 — Prompt Caching

> **One-line:** Put `cache_control: ephemeral` after a big stable prefix — the first call writes it, repeats read it for ~90% less cost and ~85% less latency; prove it via `usage.cache_read_input_tokens`.

## Concept map
```mermaid
graph TD
    LONG["Long stable prefix<br/>(e.g. a whole book)"] --> CC["[[prompt-caching]]<br/>cache_control: ephemeral"]
    CC -->|1st call| WRITE["cache_creation_input_tokens ↑"]
    CC -->|repeat| READ["cache_read_input_tokens ↑<br/>~90% cheaper, faster"]
    READ --> USAGE["[[tokens-and-usage]]<br/>verify the hit"]
    CC --> MT["multi-turn: slide 2 breakpoints"]
```

## Why this lesson exists

Long prompts (and long agent histories full of screenshots) are slow and expensive to reprocess every turn. Caching lets you **resume from a common prefix** instead — a core efficiency lever for the computer-use capstone.

## Key ideas

### What caching does
See [[prompt-caching]]. Cache a prefix that stays constant across calls; later requests with the same prefix get a **cache hit** and skip reprocessing.

### The breakpoint is dual-purpose
One `cache_control: {"type": "ephemeral"}` mark on a content block acts as both:
- a **write** point (first time: store everything up to here)
- a **read** point (later: reuse it)

### Prove it with usage
See [[tokens-and-usage]]. The course's measured run, sending all of *Frankenstein* (~108K tokens):
- uncached: ~108K `input_tokens`, ~17.8 s
- first cached call: `cache_creation_input_tokens` ≈ 108K
- repeat: `cache_read_input_tokens` ≈ 108K, `input_tokens` ≈ 11, ~6.2 s

### Pricing & lifetime
- writes ≈ 1.25× base input; reads ≈ 0.1× → only cache a **reused** prefix
- ephemeral TTL is **5 minutes**, reset on each read

### Multi-turn gotcha
Keep **two** breakpoints and slide them down the conversation — one on the last user message (write), one on the second-to-last (read) — so a long chat keeps hitting cache.

## Mechanics / walkthrough
The notebook (`raw/assignments/L5/Lesson_5.ipynb`) reads `files/frankenstein.txt` (public domain), wraps it in `<book>…</book>` ([[xml-structuring]]), and compares `make_non_cached_api_call` vs `make_cached_api_call` — the only difference being the `cache_control` key — printing the timing and `usage` deltas. It ends by showing the computer-use quickstart caching its screenshot-heavy history.

> [!warning] Staleness
> Caching is now **GA** — `cache_control: {"type": "ephemeral"}` needs **no beta header** (the course-era `prompt-caching-2024-07-31` is droppable). Retired model id → use `claude-sonnet-4-6`. See `reports/modernization.md`.

## Connections
- ⬅ [[05-real-world-prompting]]
- ➡ [[07-tool-use]]
- ➡ [[computer-use]] — caches the long screenshot history
- 💻 Capstone: `caching.py` + a test asserting a cache hit via `usage`

> [!tip] Phone takeaway
> Mark a big reused prefix with `cache_control: ephemeral`: first call writes, repeats read at ~10% the cost. Confirm with `usage.cache_read_input_tokens`; remember the 5-min TTL.
