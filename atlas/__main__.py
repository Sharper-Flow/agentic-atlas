"""Command-line interface for the local research collection."""

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys

from atlas.records import load_records


LIBRARY = Path("library")


def positive_int(value: str) -> int:
    try:
        number = int(value)
        if number > 0:
            return number
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("limit must be a positive integer")


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage a research collection")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="create local working directories")
    commands.add_parser("check", help="validate the library")
    listing = commands.add_parser("list", help="list records as JSON, newest first")
    listing.add_argument("--topic", help="filter by exact topic, case-insensitively")
    listing.add_argument("--limit", type=positive_int)
    args = parser.parse_args()

    try:
        if args.command == "init":
            for directory in (Path("inbox"), LIBRARY):
                directory.mkdir(exist_ok=True)
            print("Local directories ready.")
        elif args.command == "check":
            records = load_records(LIBRARY)
            print(f"Valid records: {len(records)}")
        elif args.command == "list":
            records = load_records(LIBRARY)
            if args.topic is not None:
                records = [record for record in records if any(
                    topic.casefold() == args.topic.casefold() for topic in record.topics
                )]
            if args.limit is not None:
                records = records[:args.limit]
            output = []
            for record in records:
                item = asdict(record)
                del item["body"]
                output.append(item)
            print(json.dumps(output, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
