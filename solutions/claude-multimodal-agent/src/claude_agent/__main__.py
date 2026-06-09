"""Command-line entry point — a small driver for the live agent (needs an API key).

    python -m claude_agent ask "Write a haiku about Anthropic"
    python -m claude_agent image path/to/photo.png "What's in this image?"
    python -m claude_agent cache path/to/big.txt           # caching demo (2 calls)
    python -m claude_agent chat                             # support-agent REPL

These commands hit the real API and so live outside the offline autograder.
"""

from __future__ import annotations

import argparse
import sys

from .caching import cache_stats, cached_system
from .client import complete, make_client
from .config import DEFAULT_MODEL, get_anthropic_api_key
from .messages import text_from, user_message
from .multimodal import image_message
from .agent import run_agent


def _require_key() -> None:
    if not get_anthropic_api_key():
        sys.exit("ANTHROPIC_API_KEY is not set (put it in your environment or a .env file).")


def _cmd_ask(args: argparse.Namespace) -> None:
    _require_key()
    print(complete(make_client(), args.prompt, model=args.model))


def _cmd_image(args: argparse.Namespace) -> None:
    _require_key()
    client = make_client()
    response = client.messages.create(
        model=args.model, max_tokens=1024, messages=[image_message(args.path, args.prompt)]
    )
    print(text_from(response.content))


def _cmd_cache(args: argparse.Namespace) -> None:
    _require_key()
    client = make_client()
    document = open(args.file, encoding="utf-8").read()
    system = cached_system(document)
    for label in ("first (writes cache)", "second (reads cache)"):
        resp = client.messages.create(
            model=args.model,
            max_tokens=256,
            system=system,
            messages=[user_message("Summarize the document in one sentence.")],
        )
        print(f"[{label}] usage = {cache_stats(resp)}")
        print(text_from(resp.content), "\n")


def _cmd_chat(args: argparse.Namespace) -> None:
    _require_key()
    client = make_client()
    print("Acme support agent. Type 'quit' to exit.")
    while True:
        try:
            user_input = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if user_input.lower() == "quit":
            break
        if user_input:
            print("bot>", run_agent(client, user_input, model=args.model))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="claude_agent")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    sub = parser.add_subparsers(dest="command", required=True)

    p_ask = sub.add_parser("ask", help="single-shot text prompt")
    p_ask.add_argument("prompt")
    p_ask.set_defaults(func=_cmd_ask)

    p_img = sub.add_parser("image", help="ask about a local image")
    p_img.add_argument("path")
    p_img.add_argument("prompt")
    p_img.set_defaults(func=_cmd_image)

    p_cache = sub.add_parser("cache", help="prompt-caching demo over a text file")
    p_cache.add_argument("file")
    p_cache.set_defaults(func=_cmd_cache)

    p_chat = sub.add_parser("chat", help="support-agent REPL (tool use)")
    p_chat.set_defaults(func=_cmd_chat)

    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
