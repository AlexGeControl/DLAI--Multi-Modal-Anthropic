---
lesson: 9
slug: f1nqq
title: Conclusion
type: video
duration_min: 0.3
video_id: 630
transcript: raw/transcripts/09-conclusion.md
status: notes-complete

concepts: ["[[computer-use]]"]
prerequisites: ["[[08-computer-use]]"]
leads_to: []
related: ["[[00-map-of-content]]"]
tags: [conclusion, recap]
---

# Lesson 9 — Conclusion

> **One-line:** You've learned the individual Anthropic-API features and seen how they combine into applications like computer use — now go build.

## Why this lesson exists
A brief sign-off. The throughline of the whole course, in one sentence: each feature stands alone *and* composes.

## The stack you now have
```mermaid
graph LR
    API["messages API"] --> MM["multimodal"] --> PR["prompting"] --> CA["caching"] --> TU["tool use"] --> CU["[[computer-use]]"]
```
- [[messages-api]] · [[messages-format]] · [[model-parameters]] — talk to the model
- [[multimodal-image-blocks]] · [[streaming]] — see and stream
- [[prompt-templates]] · [[chain-of-thought]] · [[xml-structuring]] · [[n-shot-prompting]] — prompt reliably
- [[prompt-caching]] — make long context cheap
- [[tool-use]] · [[agentic-loop]] — act, in a loop
- [[computer-use]] — all of the above at once

## Connections
- ⬅ [[08-computer-use]]
- 📖 [[00-map-of-content]] — the full map
- 💻 Put it to work: `solutions/claude-multimodal-agent/`

> [!tip] Phone takeaway
> Every feature is useful on its own and composes with the rest — that composition is exactly what computer use (and your next app) is made of.
