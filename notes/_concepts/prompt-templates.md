---
concept: prompt-templates
title: Prompt Templates
status: complete
aliases: [prompt template, enterprise prompt, repeatable prompt]
tags: [concept, prompting]
appears_in: ["[[05-real-world-prompting]]"]
related: ["[[system-prompt]]", "[[xml-structuring]]", "[[chain-of-thought]]", "[[n-shot-prompting]]"]
---

# Prompt Templates

The core mental shift of real-world prompting: a prompt is a **reusable template**, not a one-off chat message.

- **Consumer prompt** (Claude.ai): short, conversational, lots of room to follow up and fix.
- **Enterprise prompt** (API): long, structured, run **thousands of times** — it must be reliable on the first try.

A template = a large fixed scaffold + **placeholders** for the dynamic parts:
```python
prompt = PROMPT_TEMPLATE.replace("{{review}}", actual_review)
```
- placeholder syntax is your choice (`{{double braces}}` is just a convention)
- you swap in a new value per call and fire it at scale

The techniques that actually move the needle — and stack on top of templates — are [[chain-of-thought]], [[xml-structuring]], and [[n-shot-prompting]].

> [!tip] In one line
> Treat the prompt as a fixed template with swappable placeholders — built once, run reliably ten-thousand times.
