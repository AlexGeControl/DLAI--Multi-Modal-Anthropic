---
lesson: 8
slug: ljun5
title: Computer Use
type: video
duration_min: 10.3
video_id: 638
transcript: raw/transcripts/08-computer-use.md
status: notes-complete

concepts: ["[[computer-use]]", "[[agentic-loop]]", "[[tool-use]]", "[[multimodal-image-blocks]]", "[[prompt-caching]]"]
prerequisites: ["[[07-tool-use]]"]
leads_to: ["[[09-conclusion]]"]
related: ["[[stop-reason]]"]
tags: [computer-use, agents, capstone, module/08]
---

# Lesson 8 — Computer Use

> **One-line:** The capstone is just everything composed — screenshots (vision) + a click/type/screenshot tool (tool use) + a loop (agentic) + caching — driving a real Linux VM; you run it locally in Docker.

## Concept map
```mermaid
graph TD
    GOAL["User goal"] --> LOOP["[[agentic-loop]]<br/>~10–15 turns"]
    LOOP --> SHOT["screenshot<br/>[[multimodal-image-blocks]]"]
    SHOT --> DECIDE["model decides next action"]
    DECIDE --> ACT["[[tool-use]]<br/>computer/bash tool: click·type·move"]
    ACT --> SHOT
    LOOP --> CACHE["[[prompt-caching]]<br/>cache the long history"]
    LOOP --> DONE["goal reached → stop"]
```

## Why this lesson exists

It closes the loop the whole course set up: nothing here is new — it's the **assembly** of every prior concept into a computer-using agent.

## Key ideas

### It's a composition, not a new primitive
- **sees** via screenshots = image blocks ([[multimodal-image-blocks]])
- **acts** via a `computer` tool (click, type, move, screenshot) plus `bash` — ordinary [[tool-use]]
- **iterates** in an [[agentic-loop]]: screenshot → decide → act → screenshot, until the goal is met (~10–15 turns)
- **caches** the long, screenshot-heavy history ([[prompt-caching]])

### The model only requests actions
Exactly as in L7: the model emits a `tool_use` block ("left-click", "screenshot"); **your code** performs the click and returns a `tool_result`. Screenshots get scaled to a model-friendly resolution.

### Reading the HTTP exchange log
The demo's raw log is reassuringly familiar: user turn → assistant text + `tool_use` → user `tool_result` (often a base64 PNG screenshot) → repeat. Every shape was taught earlier in the course.

## Mechanics / walkthrough
Not graded, and **not run in the notebook**. It's Anthropic's `anthropic-quickstarts` **computer-use demo**, run locally:
- clone the repo, `cd` to the computer-use demo, run the one-line Docker command (needs `ANTHROPIC_API_KEY`)
- open `localhost:8080`: chat on the left, a containerized Linux desktop on the right
- example task: "find Anthropic's recent alignment paper and summarize it" → the agent opens Firefox, searches, downloads via `curl`, reads via `bash`, summarizes

> [!warning] Staleness
> Concepts are evergreen; specifics moved. Current self-hosted tooling for Claude 4.x: tool `computer_20250124` (with `bash_20250124`, `text_editor_20250728`) under beta header **`computer-use-2025-11-24`**. See `reports/modernization.md` and the current docs.

## Connections
- ⬅ [[07-tool-use]] — the computer tool is just another tool
- ➡ [[09-conclusion]]
- 📖 [[agentic-loop]] · [[multimodal-image-blocks]] · [[prompt-caching]]
- 💻 The capstone (`solutions/claude-multimodal-agent/`) is a graded, offline analog of this composition — minus the live desktop.

> [!tip] Phone takeaway
> Computer use is the course in one program: **vision + tool use + a loop + caching**. The model says "click here / screenshot"; your code does it and sends back the result.
