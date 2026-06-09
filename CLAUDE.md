# Building toward Computer Use with Anthropic — Working Context

**Status:** Active courseware compilation repo.
**Course:** DeepLearning.AI short course *"Building toward Computer Use with
Anthropic"* (slug `building-toward-computer-use-with-anthropic`, courseId 1039,
10 lessons, ~98 min).
**Last updated:** 2026-06-09

This file is the working context for future Claude Code sessions in **this** repo.
It explains what the repo is, the pipeline that produces it, the hard rules, and the
conventions every artifact follows.

---

## What this repo is

A graduate-course-style compilation of a DeepLearning.AI short course on the **raw
Anthropic Messages API** — building up from basic requests through multimodal inputs,
real-world prompting, prompt caching, and tool use, toward **computer use**.

It is the 5th in a series (`01-MCP`, `02-Claude-Code`, `03-MCP-Advanced`, `04-Neo4J`)
and follows the **Gen-A flat-notes** convention of the sibling DLAI courses (01/02/03),
not the Neo4J folder-vault. Deliverables:

- an Obsidian knowledge-graph vault in `notes/` (flat: one note per lesson + `_concepts/`),
- one **cumulative capstone** programming assignment in `solutions/`,
- `manifest.json` (the resolved lesson skeleton + provenance),
- `reports/modernization.md` (staleness audit).

The single source of truth is the DeepLearning.AI platform, fetched **read-only** via
the user's local Chrome session. We never modify course state; we compile and synthesize.

---

## The five-phase pipeline and where artifacts live

| Phase | What it does | Artifacts | Skill |
|---|---|---|---|
| 0 — Adapt | Scaffold repo, port skills, resolve course skeleton | `CLAUDE.md`, `.claude/skills/` | — |
| 1 — Compile | Auth via Chrome, fetch transcripts + boot one sandbox, mirror all notebooks | `manifest.json`, `raw/transcripts/`, `raw/assignments/` | `courseware-compile` |
| 2 — Staleness | Scan notebook deps, diff vs current, prescribe modernization | `reports/` | `staleness-eval` |
| 3 — Notes | Compiled transcripts → flat Obsidian vault | `notes/` | `course-notes` |
| 4 — Assignment | Notebook demos → one autograded capstone package | `solutions/` | `assignment-refactor` |

---

## Course shape (from the portal)

Notebook lessons (the assignment substrate), each with a `programId`:

| # | Lesson | programId | Capability |
|---|--------|-----------|------------|
| 03 | Working with the API | 46001 | client setup, Messages API, params, streaming |
| 04 | Multimodal Requests | 46002 | image / document content blocks |
| 05 | Real World Prompting | 46003 | prompt structure & technique |
| 06 | Prompt Caching | 46004 | `cache_control` breakpoints |
| 07 | Tool Use | 46005 | tool schemas + tool_use/tool_result loop |

Video-only lessons: 01 Introduction, 02 Overview, 08 **Computer Use** (the namesake
capstone topic — notes-only, optional stretch exercise), 09 Conclusion, 10 Quiz.

---

## Hard rules

1. **`raw/` and `reports/` are read-only sources once compiled.** Synthesis (notes,
   assignment) reads from them and must never rewrite them. `raw/` is gitignored
   (course IP — never published). If the source is wrong, re-run compile/staleness.
2. **Use current Claude model ids.** Default to the latest models when writing code or
   notes: Opus `claude-opus-4-8`, Sonnet `claude-sonnet-4-6`, Haiku
   `claude-haiku-4-5-20251001`. The course's original notebooks pin retired ids —
   flag those in `reports/modernization.md` and modernize in the solution.
3. **Capstone autograder must be offline-gradeable.** Never require a paid Anthropic
   API call to pass the unit tests — mock the client so grading is deterministic and
   free. Integration tests that hit the real API are clearly gated behind
   `ANTHROPIC_API_KEY` and skipped without it.
4. **Notes are scannable.** Draft airy: sentence-per-line, bullet out any "A, B, and C"
   sequence, blank line between distinct ideas (matches the user's hand-refinement
   style). Valid Obsidian markdown that also renders on GitHub.

---

## Conventions

### Notes (Phase 3 vault — flat Gen-A)

- `notes/00-map-of-content.md` — MOC: one-paragraph overview, ordered lesson links,
  concept index, top-level mermaid of lesson flow.
- `notes/NN-<lesson-slug>.md` — one per lesson (template:
  `.claude/skills/course-notes/templates/lesson-note.md`). Frontmatter graph metadata
  (`concepts`, `prerequisites`, `leads_to`, `related`) as `[[wikilinks]]`.
- `notes/_concepts/<slug>.md` — atomic concept notes (one idea each; lessons link, not
  redefine). Build the concept spine FIRST so wikilinks don't drift.
- `notes/_attachments/` — images copied from `raw/assignments/` when embedded.

### Assignment (Phase 4 — one cumulative capstone)

- `solutions/claude-multimodal-agent/` — decomposed package (`client`, `messages`,
  `multimodal`, `caching`, `tools`, `agent`), `tests/` (offline autograder),
  `starter/` (stubbed bodies + `# TODO(lesson NN)` breadcrumbs + docstring contracts),
  `README.md` (handout), `MODERNIZATION.md` (deltas vs course original).
- Both the assignment root AND `starter/` need a `README.md` (pyproject `readme=`).

### Slugs

Kebab-case. Lesson notes are `NN-<slug>.md` with zero-padded `NN` (`01`..`10`).

---

## Attribution

Unofficial personal study compilation of DeepLearning.AI content for the enrolled
user's own use; **not** affiliated with or endorsed by DeepLearning.AI or Anthropic.
Course: <https://learn.deeplearning.ai/courses/building-toward-computer-use-with-anthropic>.
