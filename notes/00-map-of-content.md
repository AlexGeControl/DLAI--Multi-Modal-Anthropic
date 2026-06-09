---
title: Building toward Computer Use — Map of Content
type: moc
tags: [moc, anthropic, computer-use]
status: notes-complete
---

# 🗺️ Building toward Computer Use with Anthropic — Map of Content

A DeepLearning.AI short course on the **raw Anthropic Messages API**, taught feature
by feature and assembled, at the end, into a **computer-using agent**.

The whole course is one progressive build:
- talk to the model → add images → prompt reliably → make context cheap → add tools → loop it into computer use.

These notes distill all nine video lessons into an Obsidian knowledge graph: read on
your phone, refine on desktop. Start at [[messages-api]] and [[agentic-loop]].

## Lesson flow
```mermaid
graph TD
    L1[1 · Introduction] --> L2[2 · Overview]
    L2 --> L3[3 · Working with the API]
    L3 --> L4[4 · Multimodal Requests]
    L4 --> L5[5 · Real World Prompting]
    L5 --> L6[6 · Prompt Caching]
    L6 --> L7[7 · Tool Use]
    L7 --> L8[8 · Computer Use 🎯]
    L8 --> L9[9 · Conclusion]
```

## Lessons
| # | Note | Theme | Notebook |
|---|------|-------|----------|
| 1 | [[01-introduction]] | Computer use = vision + tools + a loop | — |
| 2 | [[02-overview]] | Anthropic, the model family, the course arc | — |
| 3 | [[03-working-with-the-api]] | `messages.create`, params, the chatbot seed | `L2` |
| 4 | [[04-multimodal-requests]] | image content blocks + streaming | `L3` |
| 5 | [[05-real-world-prompting]] | templates, CoT, XML, examples | `L4` |
| 6 | [[06-prompt-caching]] | `cache_control` ephemeral, cost/latency | `L5` |
| 7 | [[07-tool-use]] | tool schemas, the `tool_use`/`tool_result` loop | `L6` |
| 8 | [[08-computer-use]] 🎯 | the capstone: everything composed | — |
| 9 | [[09-conclusion]] | recap | — |

_(Lesson 10 is an ungraded quiz — no video, no note. Sandbox lab folders are offset by one: lesson `NN` ↔ folder `L(NN-1)`.)_

## Concept atoms
**Core API:** [[messages-api]] · [[messages-format]] · [[content-blocks]] · [[model-parameters]] · [[tokens-and-usage]] · [[stop-reason]]
**Talking to the model:** [[system-prompt]] · [[prefilling]] · [[streaming]]
**Multimodal:** [[multimodal-image-blocks]]
**Prompting:** [[prompt-templates]] · [[chain-of-thought]] · [[xml-structuring]] · [[n-shot-prompting]]
**Efficiency:** [[prompt-caching]]
**Tools & agents:** [[tool-use]] · [[json-schema-tools]] · [[agentic-loop]] · [[computer-use]]

## Companion artifacts (outside the vault)
- 🧪 **Modernization report** — `reports/modernization.md` (retired model id, GA caching, computer-use beta versions)
- 💻 **Capstone assignment** — `solutions/claude-multimodal-agent/` (CMU/Stanford-style package + offline autograder)
- 📄 **Source** — transcripts in `raw/transcripts/`, original notebooks in `raw/assignments/`

> [!tip] Phone takeaway
> The course is a ladder: **messages → images → prompting → caching → tools → computer use.** Each rung is a tool you'll reuse; the top rung is just all of them at once.
