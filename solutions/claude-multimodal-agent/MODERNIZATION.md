# Modernization — deltas vs the course notebooks

This capstone is faithful to the course's *intent* (the manual Messages API, the manual
tool loop) but modern in its mechanics. What changed, and why:

| # | Course original | This capstone | Why |
|---|---|---|---|
| 1 | `claude-3-5-sonnet-20241022` hard-coded everywhere | `DEFAULT_MODEL = "claude-sonnet-4-6"` (env-overridable via `CLAUDE_MODEL`) | The course id was **retired 2025-10-28** and 404s. A single configurable constant means the assignment never rots on a model retirement again. |
| 2 | `helper.get_openai_api_key()` (returns the *Anthropic* key) | `config.get_anthropic_api_key()` | Fix the misleading copy-paste name; same behavior. |
| 3 | Notebook cells, top-to-bottom | A decomposed package (`config`/`messages`/`multimodal`/`prompting`/`caching`/`tools`/`agent`/`client`) | One responsibility per module; testable in isolation. |
| 4 | `anthropic` imported at the top of every cell | `anthropic` imported **lazily** inside `client.make_client()` only | The whole offline autograder imports and runs with just the stdlib + pytest — no SDK, no key. |
| 5 | Prompt caching shown with the era's beta header | `cache_control: {"type": "ephemeral"}` with **no beta header** | Prompt caching is now **GA**. |
| 6 | Sentiment demo parses JSON out of `<json>` tags with regex | Kept (`prompting.extract_tagged`) + noted that modern SDKs offer structured outputs (`messages.parse` / `output_config.format`) for guaranteed-valid JSON | Teaches the original technique; points at the upgrade. |
| 7 | Manual tool-use loop in a notebook cell | Same manual loop in `agent.run_agent`, **client injected** | Keeps the course's teaching goal (you write the loop) while making it unit-testable with a fake client. The SDK's `@beta_tool` tool runner is mentioned as the production shortcut. |
| 8 | Real model calls throughout | Offline autograder mocks the client; live calls live behind `-m integration` + `ANTHROPIC_API_KEY` | Grading is deterministic and free; nobody needs to pay to pass the unit tests. |

## Forward-looking caveats (in the notes, not enforced here)
- `temperature` / `top_p` / `top_k` still work on Sonnet 4.6 / Haiku 4.5 but are **removed (400)** on Opus 4.7 / 4.8 — which steer via prompting + `output_config.effort`. The capstone defaults to Sonnet 4.6, so the parameter lesson stays runnable.
- Computer use (Lesson 8, ungraded): current Claude-4.x tooling is `computer_20250124` + `bash_20250124` + `text_editor_20250728` under beta header `computer-use-2025-11-24`.

See the repo-level `reports/modernization.md` for the full staleness audit and sources.
