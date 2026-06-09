---
concept: n-shot-prompting
title: N-Shot Prompting (Examples)
status: complete
aliases: [n-shot, few-shot, examples in the prompt, example-based prompting]
tags: [concept, prompting]
appears_in: ["[[05-real-world-prompting]]"]
related: ["[[prompt-templates]]", "[[chain-of-thought]]"]
---

# N-Shot Prompting (Examples)

Show the model **example input → output pairs** right in the prompt so it learns the exact format and judgment you want.

```text
<examples>
  <example>
    <input>…a sample customer review…</input>
    <output>…the ideal JSON you'd want back…</output>
  </example>
  …more examples…
</examples>
```

When to reach for it:
- the model gets the **format** wrong, or is inaccurate on edge cases
- you want to pin down behavior precisely

Practical notes:
- cover a **spread** of cases (positive / negative / neutral / empty / other-language), not just one
- it's the most **verbose** technique — examples get long fast — so add it when simpler tips fall short

> [!tip] In one line
> A few well-chosen input→output examples in the prompt are the go-to fix when format or accuracy won't hold.
