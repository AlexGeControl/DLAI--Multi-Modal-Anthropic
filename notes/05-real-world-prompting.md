---
lesson: 5
slug: kmnd5
title: Real World Prompting
type: video_notebook
duration_min: 17.3
video_id: 635
transcript: raw/transcripts/05-real-world-prompting.md
assignment: raw/assignments/L4/Lesson_4.ipynb
status: notes-complete

concepts: ["[[prompt-templates]]", "[[system-prompt]]", "[[chain-of-thought]]", "[[xml-structuring]]", "[[n-shot-prompting]]"]
prerequisites: ["[[04-multimodal-requests]]"]
leads_to: ["[[06-prompt-caching]]"]
related: ["[[messages-api]]"]
tags: [prompting, templates, notebook, module/05]
---

# Lesson 5 — Real World Prompting

> **One-line:** API prompts are **reusable templates**, not chat messages — and the techniques that actually matter are templates, letting Claude think, XML structuring, and examples.

## Concept map
```mermaid
graph TD
    CONS["Consumer prompt<br/>(Claude.ai, forgiving)"] -.contrast.-> ENT["Enterprise prompt<br/>(API, run 10k×)"]
    ENT --> PT["[[prompt-templates]]<br/>scaffold + {{placeholders}}"]
    PT --> COT["[[chain-of-thought]]"]
    PT --> XML["[[xml-structuring]]"]
    PT --> NSHOT["[[n-shot-prompting]]"]
    PT --> ROLE["[[system-prompt]] / role"]
    COT & XML --> OUT["reliable JSON output"]
```

## Why this lesson exists

There's a real gap between chatting with Claude.ai and writing a prompt you'll run thousands of times. This lesson teaches the **repeatable** kind, focusing on the empirically-backed techniques.

## Key ideas

### Consumer vs enterprise prompts
- **Consumer**: short, conversational, you iterate by following up.
- **Enterprise**: long, structured, must be **reliable first time** because it runs at scale.

### Prompt templates
See [[prompt-templates]]. A fixed scaffold + `{{placeholder}}` you swap per call. The worked example: a customer-review → sentiment-JSON classifier run over thousands of reviews.

### The techniques that matter
- **Role** (see [[system-prompt]]) — set the model's job up front. (Useful, but the lowest-impact of the set.)
- **Chain of thought** ([[chain-of-thought]]) — have it reason before deciding; better answers + a trace, at the cost of output tokens.
- **XML structuring** ([[xml-structuring]]) — fence inputs (`<review>…</review>`) and outputs (`<json>…</json>`) so both model and parser stay oriented.
- **N-shot examples** ([[n-shot-prompting]]) — input→output pairs; the go-to when format/accuracy won't hold (and the most verbose).

## Mechanics / walkthrough
The notebook (`raw/assignments/L4/Lesson_4.ipynb`) assembles the prompt in parts (role → instructions 1/2/3) into one f-string template, then `get_review_sentiment(review)`:
- replaces the `{{review}}` placeholder
- calls the model (which thinks out loud in one tag, emits JSON in `<json>`)
- **regex-extracts** the JSON from the tagged output

It closes with the Anthropic Console **prompt generator** — gets you ~75% to a production prompt. *(In the capstone this lesson sharpens into structured output via `messages.parse()`.)*

> [!warning] Staleness
> Retired model id (use `claude-sonnet-4-6`). The manual "JSON in XML tags + regex extract" pattern still works, but modern SDKs offer **structured outputs** (`output_config.format` / `messages.parse()`) for guaranteed-valid JSON. See `reports/modernization.md`.

## Connections
- ⬅ [[04-multimodal-requests]]
- ➡ [[06-prompt-caching]]
- ➡ [[07-tool-use]] — tool descriptions are prompts too
- 💻 Capstone: `prompting.py` (template + structured extraction)

> [!tip] Phone takeaway
> Write prompts as **templates**, not chats. The four techniques that pay off: templates, chain-of-thought, XML tags, and examples — in that rough order of bang-for-buck.
