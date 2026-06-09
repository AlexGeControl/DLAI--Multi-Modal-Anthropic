---
concept: computer-use
title: Computer Use
status: complete
aliases: [computer use, computer-using agent, computer tool]
tags: [concept, agents, capstone]
appears_in: ["[[08-computer-use]]"]
related: ["[[agentic-loop]]", "[[tool-use]]", "[[multimodal-image-blocks]]", "[[prompt-caching]]"]
---

# Computer Use

The course's namesake: an agent that **operates a real computer** by looking at screenshots and issuing mouse/keyboard actions, in a loop.

It is not a new primitive — it is the whole course composed:
- **[[multimodal-image-blocks]]** — the model "sees" by receiving screenshots as image blocks
- **[[tool-use]]** — a `computer` tool (click, type, move, screenshot) plus `bash`, etc.; the model emits `tool_use`, you execute and return `tool_result`
- **[[agentic-loop]]** — screenshot → decide → act → screenshot, over ~10–15 turns until done
- **[[prompt-caching]]** — caches the long, screenshot-heavy history to cut cost/latency

As always, the model only **requests** actions; your code performs the click/type/screenshot. Screenshots are scaled to a model-friendly resolution before sending.

Running it is a **local Docker** demo (Anthropic's `anthropic-quickstarts` computer-use repo), not part of the graded notebooks.

> [!warning] Staleness
> Current self-hosted tooling for Claude 4.x: tool `computer_20250124` (with `bash_20250124`, `text_editor_20250728`) under beta header **`computer-use-2025-11-24`**. See `reports/modernization.md`.

> [!tip] In one line
> Computer use = screenshots (vision) + a click/type/screenshot tool (tool use) + a loop (agentic), with caching for the long history — every course concept at once.
