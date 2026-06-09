---
lesson: 3
slug: yldsj
title: Working with the API
type: video_notebook
duration_min: 15.4
video_id: 633
transcript: raw/transcripts/03-working-with-the-api.md
assignment: raw/assignments/L2/Lesson_2.ipynb
status: notes-complete

concepts: ["[[messages-api]]", "[[messages-format]]", "[[model-parameters]]", "[[prefilling]]", "[[tokens-and-usage]]", "[[stop-reason]]", "[[agentic-loop]]"]
prerequisites: ["[[02-overview]]"]
leads_to: ["[[04-multimodal-requests]]"]
related: ["[[system-prompt]]"]
tags: [api, foundations, notebook, module/03]
---

# Lesson 3 — Working with the API

> **One-line:** Instantiate one client, call `messages.create(model, max_tokens, messages)`, read `.content[0].text` — then learn the messages format, prefilling, and the params (`max_tokens`, `stop_sequences`, `temperature`).

## Concept map
```mermaid
graph TD
    C["Anthropic()"] --> CR["[[messages-api]]<br/>messages.create"]
    CR --> RESP["response<br/>.content · .usage · .stop_reason"]
    MF["[[messages-format]]<br/>role/content list"] --> CR
    MF --> PRE["[[prefilling]]"]
    CR --> PARAM["[[model-parameters]]<br/>max_tokens · stop_sequences · temperature"]
    MF --> LOOP["[[agentic-loop]]<br/>chatbot"]
```

## Why this lesson exists

This is the foundation every later lesson sits on.

By the end you can make a real request to Claude, structure messages as a conversation, and control generation with parameters — the primitives that a computer-using agent calls in a loop.

## Key ideas

### Make a request
See [[messages-api]]. Import `anthropic`, create a client (it reads `ANTHROPIC_API_KEY` from the env), call `client.messages.create(model, max_tokens, messages)`, and read `response.content[0].text`.

### The messages format
See [[messages-format]]. A list of `{role, content}` dicts, roles `user`/`assistant`.
- Provide prior turns to give context (e.g. "keep replying in Spanish").
- The API is **stateless** — you resend the whole list each time.

### Prefilling
See [[prefilling]]. End on an `assistant` message and the model continues from it ("put words in its mouth"). *(Now rejected on the newest models — see staleness.)*

### Parameters
See [[model-parameters]].
- `max_tokens` — a cap that **truncates**; doesn't shorten. Cut-off → `stop_reason: "max_tokens"`.
- `stop_sequences` — halt when a given string appears (excluded from output).
- `temperature` — 0 ≈ deterministic, 1 ≈ diverse.

### Response anatomy
See [[tokens-and-usage]] and [[stop-reason]]: `usage` (input/output tokens) and `stop_reason` (`end_turn`, `max_tokens`, `stop_sequence`) are how you read *what happened*.

## Mechanics / walkthrough
The notebook (`raw/assignments/L2/Lesson_2.ipynb`) builds a tiny **chatbot**: empty `messages` → loop → append the user turn, call the API, print and append the assistant turn, repeat. That's the seed of the [[agentic-loop]] — the lesson explicitly ties it to the computer-use quickstart's `while True` loop.

> [!warning] Staleness
> The notebook pins `MODEL_NAME="claude-3-5-sonnet-20241022"` — **retired**, now 404s. Use `claude-sonnet-4-6`. Also: assistant **prefills** and `temperature` are rejected on Opus 4.7/4.8 (use structured outputs / prompting). See `reports/modernization.md`.

## Connections
- ⬅ [[02-overview]]
- ➡ [[04-multimodal-requests]] — content blocks + images
- ➡ [[07-tool-use]] · [[agentic-loop]] — the loop this chatbot foreshadows
- 💻 Capstone: `solutions/claude-multimodal-agent/` (the `client` + chat loop)

> [!tip] Phone takeaway
> `client.messages.create(model, max_tokens, messages)` → `.content[0].text`. Messages are a stateless conversation list; `max_tokens` truncates, `temperature` controls randomness, `stop_reason`/`usage` tell you what happened.
