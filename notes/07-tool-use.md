---
lesson: 7
slug: mshe8
title: Tool Use
type: video_notebook
duration_min: 17.6
video_id: 637
transcript: raw/transcripts/07-tool-use.md
assignment: raw/assignments/L6/Lesson_6.ipynb
status: notes-complete

concepts: ["[[tool-use]]", "[[json-schema-tools]]", "[[agentic-loop]]", "[[stop-reason]]", "[[system-prompt]]"]
prerequisites: ["[[06-prompt-caching]]"]
leads_to: ["[[08-computer-use]]"]
related: ["[[content-blocks]]"]
tags: [tools, function-calling, agents, notebook, module/07]
---

# Lesson 7 — Tool Use

> **One-line:** Pass `tools=[schemas]`; the model emits a `tool_use` block (name + input + id), **you** run the function and return a `tool_result` with the matching id — wrap it in a loop and you have an agent.

## Concept map
```mermaid
graph TD
    DEF["[[json-schema-tools]]<br/>tools=[{name,description,input_schema}]"] --> CALL["messages.create(tools=…)"]
    CALL --> SR{"[[stop-reason]] == tool_use?"}
    SR -->|yes| TU["tool_use block<br/>name · input · id"]
    TU --> EXEC["you run the function"]
    EXEC --> TR["tool_result block<br/>(same id)"]
    TR --> CALL
    SR -->|no| DONE["final reply"]
    CALL -.looped.-> LOOP["[[agentic-loop]]"]
```

## Why this lesson exists

Tool use is what lets Claude do things it can't on its own — query a DB, hit an API, run code, search the web, and ultimately **control a computer**. It's the direct prerequisite for [[computer-use]].

## Key ideas

### The model requests; you execute
See [[tool-use]]. The model never runs code — it emits a request; your code does the work and reports back. Three steps: define tools → model emits `tool_use` → you return `tool_result`.

### Defining tools
See [[json-schema-tools]]. Each tool is a JSON-Schema object (`name`, `description`, `input_schema` with `properties`/`enum`/`required`). The **description** is what the model reads to decide when to call it. Collect them in a list, pass `tools=[...]`.

### The round-trip shape
- model stops with `stop_reason == "tool_use"` (see [[stop-reason]]) and a `tool_use` block: `name`, `input`, `tool_use_id`
- you execute, then send a user message with a `tool_result` block carrying the result + the **matching** `tool_use_id`

### The loop
See [[agentic-loop]]. A `simple_chat` wraps this in `while True`, appending each assistant reply and each tool result to a growing `messages` list. A [[system-prompt]] sets the support-agent role and asks it to think, then put the user-facing reply in `<reply>` tags.

## Mechanics / walkthrough
The notebook (`raw/assignments/L6/Lesson_6.ipynb`) builds an **Acme Co support chatbot** over a `FakeDatabase` with four tools — `get_user`, `get_order_by_id`, `get_customer_orders`, `cancel_order`. Watching it serve "check my orders, username priya123", the model **chains** tools: `get_user` → then `get_customer_orders` with the returned id → then answers. This is the capstone's `tools.py` + `agent.py`.

> [!warning] Staleness
> Retired model id → `claude-sonnet-4-6`. The `tools` / `input_schema` / `tool_use` / `tool_result` shapes are unchanged; modern SDKs add a **`@beta_tool` tool runner** that runs the loop for you (the capstone keeps the manual loop on purpose, and notes the runner). See `reports/modernization.md`.

## Connections
- ⬅ [[06-prompt-caching]]
- ➡ [[08-computer-use]] — the computer tool is just another tool
- 📖 [[agentic-loop]] · [[json-schema-tools]]
- 💻 Capstone: `tools.py` (schemas + dispatch) and `agent.py` (the loop)

> [!tip] Phone takeaway
> Tools = JSON-Schema definitions you pass in; the model returns a `tool_use` block, you run it and return a `tool_result` with the same id. Loop that and the chatbot becomes an agent.
