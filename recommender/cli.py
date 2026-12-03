"""Command-line interface.

Examples:
    python -m recommender.cli parse data/sample_logs.txt
    python -m recommender.cli favorite data/sample_logs.txt --user alice
    cat data/sample_logs.txt | python -m recommender.cli top-liked -n 3
"""
import argparse
import json
import sys

from . import engine
from .parser import parse_logs


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="recommender", description="Rule-based recommendation engine")
    p.add_argument("command", choices=["parse", "views", "favorite", "top-liked", "category", "recommend"])
    p.add_argument("file", nargs="?", help="Log file (defaults to stdin)")
    p.add_argument("--user", help="Restrict to / recommend for this user")
    p.add_argument("-n", type=int, default=3, help="Number of results for rankings")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    text = open(args.file).read() if args.file else sys.stdin.read()
    events = parse_logs(text)

    if args.command == "parse":
        out = [e.to_dict() for e in events]
    elif args.command == "views":
        out = engine.view_counts(events, args.user)
    elif args.command == "favorite":
        fav = engine.favorite_category(events, args.user)
        out = {"favorite_category": fav[0], "score": fav[1]} if fav else {}
    elif args.command == "top-liked":
        out = engine.top_liked(events, args.n, args.user)
    elif args.command == "category":
        out = {"recommend_from": engine.recommend_category(events, args.user)}
    else:  # recommend
        if not args.user:
            print("--user is required for 'recommend'", file=sys.stderr)
            return 2
        out = engine.recommend_items(events, args.user, args.n)

    print(json.dumps(out, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
