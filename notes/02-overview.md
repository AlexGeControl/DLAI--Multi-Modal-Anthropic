---
lesson: 2
slug: gi7jq
title: Overview
type: video
duration_min: 7.6
video_id: 632
transcript: raw/transcripts/02-overview.md
status: notes-complete

concepts: ["[[computer-use]]"]
prerequisites: ["[[01-introduction]]"]
leads_to: ["[[03-working-with-the-api]]"]
related: ["[[messages-api]]"]
tags: [overview, anthropic, models]
---

# Lesson 2 — Overview

> **One-line:** Anthropic is a safety-focused frontier lab; pick a current model from the docs (the course's Claude 3.5 line is retired), and the whole course builds toward one computer-using-agent capstone.

## Concept map
```mermaid
graph TD
    A["Anthropic<br/>safety · alignment · interpretability"] --> M["Model family<br/>(choose current id)"]
    M --> ARC["Course arc → [[computer-use]] capstone"]
    ARC --> T1["API basics"] --> T2["multimodal"] --> T3["prompting"] --> T4["caching"] --> T5["tool use"] --> T6["computer use"]
```

## Why this lesson exists

Sets the stage before any code:
- **who Anthropic is** — a frontier research lab that puts safety first, doing cutting-edge research (alignment, interpretability, societal impact) alongside building top models
- **which model to use** — and where to find the current list
- **the course shape** — every topic feeds the computer-use capstone

## Key ideas

### Safety research themes
- **Alignment** — making AI reliably pursue intended human goals as it gets more capable
- **Interpretability** — reverse-engineering how models work internally ("an MRI for the model"); the *Scaling Monosemanticity* paper is the approachable entry point

### Choosing a model
Anthropic's docs carry the **up-to-date** model list and a comparison table (intelligence, speed, vision, context window). The lesson's advice that generalizes: **check the docs for the current model** rather than memorizing one — the lineup changes often.

### The capstone is the through-line
The computer-using agent shown (e.g. "what roles is Anthropic hiring for in Dublin?") uses every topic: messages, screenshots, prompting, caching, tools, looped together.

> [!warning] Staleness
> The lesson presents **Claude 3.5 Sonnet/Haiku** as current with a 200K context and 8,192 max output. Those are superseded: current models include `claude-opus-4-8`, `claude-sonnet-4-6`, `claude-haiku-4-5`, with far larger context/output. Take the *method* ("check the docs"), not the specific table. See `reports/modernization.md`.

## Connections
- ⬅ [[01-introduction]]
- ➡ [[03-working-with-the-api]] — first real requests
- 📖 [[computer-use]] · [[messages-api]]

> [!tip] Phone takeaway
> Anthropic = frontier models + safety research. Don't memorize a model id — **look up the current one in the docs**; everything here builds toward the computer-use capstone.
