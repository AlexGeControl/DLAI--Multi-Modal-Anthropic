# Capstone — Claude Multimodal Agent

Build a **multimodal, prompt-cached, tool-using Claude assistant** that accumulates the
five hands-on capabilities of *Building toward Computer Use with Anthropic* into one
well-engineered package — the offline, graded analog of the course's computer-use demo.

By the end you will have implemented, from the Messages API up:
1. talking to the model (`client`, `messages`)
2. seeing images (`multimodal`)
3. prompting reliably with templates (`prompting`)
4. making long context cheap (`caching`)
5. defining tools and running the agentic loop (`tools`, `agent`)

> This is the `starter/` you fill in. The reference solution lives one level up. A passing
> implementation is graded entirely **offline** — no API key, no network, no cost.

## Background

Every capability the course taught is one module here, and they compose the same way the
computer-use agent does: a request is a list of [[messages]] with typed content blocks;
images ride in as base64 blocks; a prompt is a reusable template; a long prefix gets a
`cache_control` breakpoint; tools are JSON-Schema definitions the model *requests* and
**you** execute, in a loop. (See the vault: `notes/07-tool-use.md`, `notes/08-computer-use.md`.)

The design rule that makes it gradeable offline: **only `client.py` touches the Anthropic
SDK, and it imports it lazily.** Every other module is pure standard library, and the
agent loop takes its `client` as an argument — so tests drive it with a fake client that
replays scripted responses.

## Layout

```
src/claude_agent/
  config.py      # DEFAULT_MODEL + get_anthropic_api_key()
  messages.py    # text_block / user_message / assistant_message / text_from
  multimodal.py  # encode_image / image_block / image_message
  prompting.py   # render / extract_tagged (+ REVIEW_TEMPLATE)
  caching.py     # cached_block / cached_system / cache_stats
  tools.py       # FakeDB + TOOLS (JSON Schema) + run_tool
  agent.py       # run_agent  — the tool-use loop (client injected)
  client.py      # make_client / complete / stream_text  (the only SDK module)
  __main__.py    # CLI: ask | image | cache | chat
tests/           # the offline autograder (+ gated integration tests)
```

## Your tasks

Each `# TODO(lesson NN)` in `src/claude_agent/` marks one thing to implement. The
docstring above it is the contract; the matching test is the spec.

| Module | Implement | Lesson |
|---|---|---|
| `config.py` | `get_anthropic_api_key` (read `ANTHROPIC_API_KEY`, optional `.env`) | 3 |
| `messages.py` | `text_block`, `user_message`, `assistant_message`, `text_from` | 3 / 4 |
| `multimodal.py` | `guess_media_type`, `encode_image`, `image_block`, `image_message` | 4 |
| `prompting.py` | `render`, `remaining_placeholders`, `extract_tagged` | 5 |
| `caching.py` | `cached_block`, `cached_system`, `cache_stats` | 6 |
| `tools.py` | `FakeDB` methods, `run_tool` dispatch | 7 |
| `agent.py` | `run_agent` — the loop: call → append → branch on `stop_reason` → run tools → repeat | 7 / 8 |
| `client.py` | `make_client`, `complete`, `stream_text` (covered by the live integration tests) | 3 / 4 |

You pass when `make test` is green. The starter is wired so the suite **collects and
fails at the stubs** — it never errors on import.

## Run & Explore

```bash
make setup        # uv venv + editable install with dev deps
make test         # the offline autograder (no key, no network) — your grade
make smoke        # prove the offline core wires up, without any API call
make lint         # ruff
make typecheck    # mypy
```

Once the offline suite is green and you have a key (`export ANTHROPIC_API_KEY=…` or a
`.env`), take it live:

```bash
make integration            # the gated live API tests
make ask Q="Write a haiku about Anthropic"
make cache FILE=../../raw/assignments/L5/files/frankenstein.txt   # watch cache_read jump on the 2nd call
make chat                   # the Acme support agent (tool use), interactive
python -m claude_agent image path/to/photo.png "What's in this image?"
```

**Stretch (ungraded):** wire a real computer-use loop — swap `FakeDB`/`TOOLS` for the
`computer`/`bash` tools and feed screenshots back as image blocks. That *is* `run_agent`
with different tools (see `notes/08-computer-use.md` and Anthropic's `anthropic-quickstarts`).
