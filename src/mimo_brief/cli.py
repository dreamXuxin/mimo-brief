from __future__ import annotations

import argparse
import sys

from .brief import BriefInput, build_messages, render_dry_run
from .client import ChatClient, ChatCompletionError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mimo-brief",
        description="Generate a Chinese project brief with an OpenAI-compatible LLM.",
    )
    parser.add_argument("--title", default="AI 项目进展简报", help="brief title")
    parser.add_argument("--audience", default="项目负责人", help="target reader")
    parser.add_argument("--tone", default="简洁、专业、偏行动导向", help="writing tone")
    parser.add_argument("--item", action="append", default=[], help="raw work item; repeatable")
    parser.add_argument("--temperature", type=float, default=0.3, help="model temperature")
    parser.add_argument("--dry-run", action="store_true", help="print prompt without calling the API")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    brief = BriefInput(
        title=args.title,
        audience=args.audience,
        tone=args.tone,
        items=tuple(args.item),
    )

    try:
        messages = build_messages(brief)
    except ValueError as exc:
        parser.error(str(exc))

    if args.dry_run:
        print(render_dry_run(messages))
        return 0

    try:
        client = ChatClient.from_env()
        print(client.complete(messages, temperature=args.temperature))
    except ChatCompletionError as exc:
        print(f"mimo-brief: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

