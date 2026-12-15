#!/usr/bin/env python3
"""Check structural source metadata; report guide coverage for manual review."""

import argparse
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
import sys
import tomllib
from urllib.parse import unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parent.parent


class MarkdownLinks(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.paragraphs = []
        self.paragraph = None
        self.in_code = False
        self.feed(markdown.markdown(text, extensions=["fenced_code"]))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "p":
            self.paragraph = {"codes": [], "links": []}
        if tag == "code":
            self.in_code = True
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
            if self.paragraph is not None:
                self.paragraph["links"].append(attrs["href"])

    def handle_data(self, data):
        if self.in_code and self.paragraph is not None:
            self.paragraph["codes"].append(data)

    def handle_endtag(self, tag):
        if tag == "code":
            self.in_code = False
        if tag == "p" and self.paragraph is not None:
            self.paragraphs.append(self.paragraph)
            self.paragraph = None


def check(root):
    errors, warnings = [], []
    map_doc = MarkdownLinks((root / "TOPICS.md").read_text(encoding="utf-8"))
    topics = {}
    for paragraph in map_doc.paragraphs:
        for slug in paragraph["codes"]:
            target = f"topics/{slug}.md"
            if target in paragraph["links"]:
                topics[slug] = root / target
    if not topics:
        errors.append("TOPICS.md: no topic slug and guide pairs found")
    records = []
    values = {"id": defaultdict(list), "source": defaultdict(list)}
    for path in sorted((root / "library").rglob("*.md")):
        if path.name == "record-template.md":
            continue
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        fences = [i for i, line in enumerate(lines) if line.rstrip() == "+++"]
        if len(fences) < 2 or fences[0] != 0:
            errors.append(f"{rel}: missing TOML metadata")
            continue
        try:
            metadata = tomllib.loads("\n".join(lines[1:fences[1]]))
        except tomllib.TOMLDecodeError as exc:
            errors.append(f"{rel}: invalid TOML metadata: {exc}")
            continue
        for field in ("id", "source"):
            value = metadata.get(field)
            if not isinstance(value, str) or not value or value != value.strip():
                errors.append(f"{rel}: invalid {field}")
            else:
                values[field][value].append(rel)
        for field in ("topics", "related"):
            value = metadata.get(field)
            if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
                errors.append(f"{rel}: {field} must be an array of strings")
        records.append((path, metadata))
    for field, entries in values.items():
        for value, paths in entries.items():
            if len(paths) > 1:
                errors.append(f"duplicate {field} {value!r}: {', '.join(map(str, paths))}")
    guide_destinations = {}
    for path, metadata in records:
        rel = path.relative_to(root)
        related_values = metadata.get("related")
        for related in related_values if isinstance(related_values, list) else []:
            if isinstance(related, str) and related not in values["id"]:
                errors.append(f"{rel}: unknown related ID {related!r}")
        topic_values = metadata.get("topics")
        for slug in topic_values if isinstance(topic_values, list) else []:
            if not isinstance(slug, str):
                continue
            if slug not in topics:
                errors.append(f"{rel}: unknown topic slug {slug!r}")
                continue
            guide = topics[slug]
            if not guide.is_file():
                errors.append(f"{rel}: missing topic guide {guide.relative_to(root)}")
                continue
            if guide not in guide_destinations:
                links = MarkdownLinks(guide.read_text(encoding="utf-8")).links
                urls = [urlsplit(link) for link in links]
                guide_destinations[guide] = {
                    (guide.parent / unquote(url.path)).resolve()
                    for url in urls if not url.scheme and not url.netloc and url.path
                }
            if path.resolve() not in guide_destinations[guide]:
                warnings.append(f"{rel}: {guide.relative_to(root)} has no direct link to record")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors, warnings = check(args.root.resolve())
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    for warning in warnings:
        print(f"advisory: {warning}", file=sys.stderr)
    print(f"collection integrity: {len(errors)} errors, {len(warnings)} advisories")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
