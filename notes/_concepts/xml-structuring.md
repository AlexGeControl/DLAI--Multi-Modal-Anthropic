---
concept: xml-structuring
title: XML Structuring
status: complete
aliases: [XML tags, structuring prompts with XML, delimiters]
tags: [concept, prompting]
appears_in: ["[[05-real-world-prompting]]", "[[06-prompt-caching]]"]
related: ["[[prompt-templates]]", "[[chain-of-thought]]"]
---

# XML Structuring

Wrap distinct parts of a prompt (and the requested output) in **XML-style tags** — Claude models are tuned to respond well to them.

```text
<review>
{{ the actual customer review, possibly thousands of characters }}
</review>

Put your reasoning in <breakdown> and your final JSON in <json>.
```

Two jobs it does:
- **demarcation** — clearly mark where a long input begins and ends (a pasted book, a transcript, a review)
- **extraction** — tell the model to emit results inside a known tag, so you can pull them out with a simple regex

It's a convention, not a requirement — but a reliable one. Pairs tightly with [[chain-of-thought]] (reasoning in one tag, answer in another).

> [!tip] In one line
> XML tags fence off inputs and outputs so both the model and your parser know exactly where each piece starts and stops.
