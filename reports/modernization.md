# Modernization Report — *Building toward Computer Use with Anthropic*

**Verdict:** Modernize the **model id** before anything else — the course pins a
**retired** model that 404s today, so the notebooks do not run as written. Everything
else is low-urgency: the core API patterns the course teaches (Messages API, image
blocks, prompt caching, tool loop) are **still current** on the modern SDK.

**Course vintage:** late 2024 (Claude 3.5 Sonnet era). Pinned `anthropic==0.42.0`
(Dec 2024) and `claude-3-5-sonnet-20241022` throughout all five notebooks.

**Compiled stack** (from `reports/dependency-scan.json`): `anthropic==0.42.0`,
`python-dotenv==1.0.1`; notebooks import `anthropic`, `dotenv`, `mimetypes` (stdlib),
`IPython` (display only), and a shared `helper.py`.

---

## Severity-ranked findings

| # | Item | Baseline | Current | Status | Learner impact |
|---|------|----------|---------|--------|----------------|
| 1 | **Model id** `claude-3-5-sonnet-20241022` | 3.5 Sonnet | **retired 2025-10-28** | 🔴 deprecated/removed | **Blocking** — every notebook 404s. Teaches a dead id. |
| 2 | `anthropic` SDK | `0.42.0` | `0.107.1` | 🟡 major-drift | Core calls unchanged; misses modern conveniences (`messages.parse`, tool runner, adaptive thinking). Not blocking. |
| 3 | Prompt-caching beta header | `anthropic-beta: prompt-caching-2024-07-31` | **GA, no header** | 🟢 minor-drift | If the L6 notebook sends the header, it's now unnecessary. |
| 4 | `helper.py` `get_openai_api_key()` | misnamed (returns Anthropic key) | — | 🟢 cosmetic | Confusing copy-paste artifact; reads like an OpenAI course. |
| 5 | Sampling params (`temperature`/`top_p`) | taught in L3 "Model Parameters" | **removed on Opus 4.7/4.8** | 🟡 forward-looking | Still valid on Sonnet 4.6 / Haiku 4.5; 400s on newest Opus. |
| 6 | `python-dotenv` | `1.0.1` | `1.1.x` | 🟢 current | No breaking changes; leave as-is. |

Stable, no action (the course got these right and they're still current): the
Messages format + multi-turn loop (L2), image content blocks + `messages.stream()` /
`text_stream` (L3), `cache_control: {"type": "ephemeral"}` (L6), and the
`tools=` / `input_schema` / `tool_use` → `tool_result` loop (L7).

---

## Migration notes (old → new)

### 1. Model id (the one that matters)
```python
# Course (retired — 404s):
MODEL_NAME = "claude-3-5-sonnet-20241022"

# Direct lineage replacement:
MODEL_NAME = "claude-sonnet-4-6"     # best speed/intelligence balance, 1M context
# Default for new code (per Anthropic): "claude-opus-4-8"
# Cheapest/fastest:                     "claude-haiku-4-5"
```
The capstone exposes this as a single configurable `model` (env-overridable) defaulting
to a current id, so the assignment never rots on a model retirement again.

### 2. SDK 0.42 → 0.107 (patterns held; conveniences added)
The course's calls (`client = Anthropic()`, `client.messages.create(...)`,
`client.messages.stream(...)`) are unchanged. Modern additions worth teaching in the
capstone where they sharpen a lesson:
- **Structured output** (sharpens L5 "Desired Output"): `client.messages.parse(..., output_format=PydanticModel)` → validated object, instead of hand-parsing JSON from a prefill.
- **Top-level auto-caching** (L6): `cache_control={"type": "ephemeral"}` on the request caches the last cacheable block — no need to annotate each block.
- **Tool runner** (L7, beta): `@beta_tool` + `client.beta.messages.tool_runner(...)` runs the tool loop for you. The capstone keeps a **manual** loop (the course's teaching goal) and mentions the runner as the production shortcut.

### 3. Prompt caching is GA
Drop any `anthropic-beta: prompt-caching-2024-07-31` header. `cache_control` is a
first-class field on `messages.create()`. Verify hits via
`usage.cache_read_input_tokens` (the L6 pricing lesson still applies).

### 4. Rename the key helper
`get_openai_api_key()` → `get_anthropic_api_key()` (it reads `ANTHROPIC_API_KEY`).

### 5. Sampling params caveat (notes + capstone defaults)
`temperature`, `top_p`, `top_k` still work on **Sonnet 4.6 / Haiku 4.5** but are
**removed (400)** on **Opus 4.7 / 4.8**, which steer via prompting + `output_config.effort`.
Capstone defaults to Sonnet 4.6 so the L3 parameter lesson stays runnable; notes flag
the Opus caveat.

### 6. Computer Use (Lesson 08 — video-only, notes topic)
Current self-hosted/loop tooling for Claude 4.x: tool type `computer_20250124`
alongside `bash_20250124` and `text_editor_20250728` (`str_replace_based_edit_tool`),
under beta header **`computer-use-2025-11-24`** (the original `computer-use-2025-01-24`
is for older models). Notes cover the screenshot→action loop conceptually and link to
current docs; an optional stretch exercise can wire a self-hosted loop.

---

## Modernization plan (for Phase 4 capstone)
1. Single configurable `model` constant, current default (`claude-sonnet-4-6`).
2. `get_anthropic_api_key()` helper; `.env` / `python-dotenv`.
3. Teach the **manual** Messages/tool loop (course intent); note the tool runner as the prod shortcut.
4. Use `cache_control` without a beta header; assert cache hits via `usage` in a test.
5. Keep `temperature`/params runnable (Sonnet 4.6 default) + an inline note on the Opus removal.
6. Offline autograder: mock the Anthropic client — never call the real API to pass unit tests.

---

## Sources
- Model status, current ids, SDK API surface: bundled `claude-api` skill reference (cached 2026-05-26) — `claude-3-5-sonnet-20241022` retired 2025-10-28; current `claude-opus-4-8` / `claude-sonnet-4-6` / `claude-haiku-4-5`.
- `anthropic` latest version `0.107.1` (2026-06-07): [PyPI](https://pypi.org/project/anthropic/).
- Computer use tool/beta versions: [Computer use tool — Claude API Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool); [Anthropic computer use announcement](https://www.anthropic.com/news/3-5-models-and-computer-use).
