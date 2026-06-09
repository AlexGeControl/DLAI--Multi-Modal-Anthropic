---
lesson: 4
slug: zrgb6
title: Multimodal Requests
type: video_notebook
duration_min: 12.4
video_id: 634
transcript: raw/transcripts/04-multimodal-requests.md
assignment: raw/assignments/L3/Lesson_3.ipynb
status: notes-complete

concepts: ["[[content-blocks]]", "[[multimodal-image-blocks]]", "[[streaming]]"]
prerequisites: ["[[03-working-with-the-api]]"]
leads_to: ["[[05-real-world-prompting]]"]
related: ["[[computer-use]]"]
tags: [multimodal, vision, streaming, notebook, module/04]
---

# Lesson 4 — Multimodal Requests

> **One-line:** `content` can be a **list of blocks** — drop in an image block (base64 source) next to text to make Claude "see"; and `messages.stream()` returns tokens as they're generated.

## Concept map
```mermaid
graph TD
    STR["content = string<br/>(shortcut)"] --> CB["[[content-blocks]]<br/>content = [blocks]"]
    CB --> IMG["[[multimodal-image-blocks]]<br/>{type:image, source:base64}"]
    CB --> TXT["{type:text}"]
    IMG --> USE["count items · invoice→JSON · screenshots"]
    ST["[[streaming]]<br/>messages.stream()"] --> TTFT["faster time-to-first-token"]
    IMG -.feeds.-> CUSE["[[computer-use]]"]
```

## Why this lesson exists

Computer use depends on the model **seeing** screenshots. This lesson teaches the mechanism — image content blocks — plus streaming for responsive UIs.

## Key ideas

### Content as a list of blocks
See [[content-blocks]]. `content="tell me a joke"` is shorthand for a one-text-block list. To send images you switch to the explicit list form and add an **image block**.

### Image blocks
See [[multimodal-image-blocks]]. Build `{type:"image", source:{type:"base64", media_type, data}}`:
- open file → read bytes → base64-encode → utf-8 string
- specify the right `media_type` (PNG/JPEG/GIF)
- combine the image block with a text block in one user message

A `create_image_message(path)` **helper** is the natural refactor — it does the read/encode/guess-mime/build-block steps once. (This becomes `multimodal.py` in the capstone.)

### Streaming
See [[streaming]]. `with client.messages.stream(...) as stream: for text in stream.text_stream:` prints chunks live. It improves **time-to-first-token**, not total time.

## Mechanics / walkthrough
The notebook (`raw/assignments/L3/Lesson_3.ipynb`) works real examples from `images/`:
- count the to-go containers in **food.png**
- identify the species in **plant.png**
- extract **invoice.png** into a structured JSON object (dates, amounts, addresses)

Then it shows the computer-use quickstart appending **screenshots** as the exact same image-block shape.

> [!warning] Staleness
> Same retired model id as L3 — use `claude-sonnet-4-6`. Image-block syntax itself is unchanged; modern SDKs also accept URL sources and the Files API. See `reports/modernization.md`.

## Connections
- ⬅ [[03-working-with-the-api]]
- ➡ [[05-real-world-prompting]]
- ➡ [[computer-use]] — screenshots are image blocks
- 💻 Capstone: `multimodal.py` (the image-block helper)

> [!tip] Phone takeaway
> Images ride in as `{type:image, source:{base64}}` blocks beside text — the same trick that lets a computer-use agent see the screen. `messages.stream()` shows output as it's typed.
