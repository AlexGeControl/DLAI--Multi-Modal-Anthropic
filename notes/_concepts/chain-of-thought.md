---
concept: chain-of-thought
title: Chain of Thought
status: complete
aliases: [chain of thought, letting Claude think, think out loud]
tags: [concept, prompting]
appears_in: ["[[05-real-world-prompting]]"]
related: ["[[prompt-templates]]", "[[xml-structuring]]"]
---

# Chain of Thought

Tell the model to **reason out loud before deciding** — one of the highest-impact, evidence-backed prompting techniques.

Instead of "output the sentiment", you instruct:
> First extract key phrases, weigh arguments for positive/negative/neutral, *then* give the verdict.

Why it helps:
- the model's own analysis improves the final answer's quality
- the written reasoning is a **trace** you can inspect to see *why* it answered that way

The cost:
- it burns extra **output tokens** (all that thinking is generated)
- so reserve it for tasks where accuracy matters more than token spend

Common pattern: have the model put its reasoning in one tag and the final answer in another, so they're easy to separate (see [[xml-structuring]]).

> [!tip] In one line
> Make the model think out loud first — better answers plus an auditable trace, at the cost of more output tokens.
