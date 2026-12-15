#!/usr/bin/env python3
"""Generate the README collection counts and their accessible visualizations."""

import argparse
import collections
import html
import math
from pathlib import Path
import re
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


def lines_outside_fences(text):
    fence = None
    for line in text.splitlines():
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield line


def section_lines(text, heading):
    active = False
    for line in lines_outside_fences(text):
        if re.match(r"^##\s", line):
            active = line == f"## {heading}"
        elif active:
            yield line


def collect(readme):
    tracked = subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=ROOT
    ).decode().split("\0")
    paths = [Path(p) for p in tracked if p.endswith(".md") and (ROOT / p).is_file()]
    topics = [p for p in paths if p.parent == Path("topics")]
    links = dict(re.findall(r"\[([^\]]+)\]\(topics/([^/)]+)\.md\)", readme))
    names = {slug: name for name, slug in links.items()}
    for p in topics:
        if p.stem not in names:
            heading = next((s[2:] for s in (ROOT / p).read_text().splitlines()
                            if s.startswith("# ")), p.stem)
            names[p.stem] = heading
    topic_counts = collections.Counter()
    claims = sources = 0
    for p in paths:
        if not p.parts or p.parts[0] != "library":
            continue
        content = (ROOT / p).read_text()
        match = re.match(r"\A\+\+\+\s*\n(.*?)\n\+\+\+\s*(?:\n|$)", content, re.S)
        if not match:
            continue
        metadata = tomllib.loads(match.group(1))
        if not metadata.get("id"):
            continue
        sources += 1
        topic_counts.update(set(metadata.get("topics", [])))
        claims += sum(bool(re.match(r"^###\s+", line)) for line in section_lines(content, "Evidence"))
    counts = {}
    for folder in ("syntheses", "experiences", "lessons", "anti-patterns", "patterns", "inbox"):
        counts[folder] = sum(p.parts[0] == folder and p.name != f"{folder}.md"
                             for p in paths)
    # The inbox index is intake.md, not inbox.md.
    counts["inbox"] -= sum(p == Path("inbox/intake.md") for p in paths)
    examples = sum(sum(line.startswith("## Example:") for line in
                       lines_outside_fences((ROOT / p).read_text()))
                   for p in paths if p.parts[0] == "experiences" and p.name != "experiences.md")
    questions = (ROOT / "questions/questions.md").read_text()
    statuses = collections.Counter()
    question_count = 0
    heading = None
    question_statuses = []

    def finish_question():
        nonlocal question_count
        if heading is None or (heading == "Question template" and not question_statuses):
            return
        if len(question_statuses) != 1:
            raise ValueError(f"{heading}: expected exactly one status line, found {len(question_statuses)}")
        match = re.fullmatch(r"- Status: (open|investigating|resolved)\.", question_statuses[0])
        if not match:
            raise ValueError(f"{heading}: invalid status line: {question_statuses[0]}")
        statuses[match.group(1)] += 1
        question_count += 1

    for line in lines_outside_fences(questions):
        match = re.match(r"^##[ \t]+(.+?)\s*$", line)
        if match:
            finish_question()
            heading = match.group(1)
            question_statuses = []
        elif heading is not None and line.startswith("- Status:"):
            question_statuses.append(line)
    finish_question()
    glossary = sum(line.startswith("## ") for line in lines_outside_fences(
        (ROOT / "concepts/glossary.md").read_text()))
    hypotheses = sum(line.startswith("- ") for line in section_lines(readme, "Working hypotheses"))
    ranked = sorted(((names[p.stem], topic_counts[p.stem]) for p in topics),
                    key=lambda item: (-item[1], item[0]))
    return dict(counts, topics=len(topics), sources=sources, claims=claims,
                 questions=question_count, statuses=statuses, glossary=glossary,
                hypotheses=hypotheses, examples=examples, ranked=ranked)


def esc(value):
    return html.escape(str(value), quote=False)


def text(x, y, value, size=26, cls="l", anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" '
            f'text-anchor="{anchor}">{esc(value)}</text>\n')


def squares(points, size=8, opacity=1, outline=False):
    if not points:
        return ""
    if outline:
        d = "".join(f"M{x+1} {y+1}h{size-2}v{size-2}h-{size-2}z" for x, y in points)
        return f'<path fill="none" stroke="white" stroke-opacity=".72" stroke-width="2" d="{d}"/>\n'
    d = "".join(f"M{x} {y}h{size}v{size}h-{size}z" for x, y in points)
    return f'<path fill="white" fill-opacity="{opacity}" d="{d}"/>\n'


def grid(x, y, n, cols, pitch=12):
    return [(x + i % cols * pitch, y + i // cols * pitch) for i in range(n)]


def svg(height, title, description, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 {height}" '
            f'width="1600" height="{height}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{esc(title)}</title>\n<desc id="d">{esc(description)}</desc>\n'
            f"<style>text{{font-family:{FONT};fill:white}}"
            ".n{font-weight:600;font-variant-numeric:tabular-nums}.l{fill-opacity:.72}"
            ".k{fill-opacity:.88}</style>\n"
            f'<rect width="1600" height="{height}" fill="black"/>\n{body}</svg>\n')


def status_text(c):
    names = ("open", "investigating")
    if c["statuses"]["resolved"]:
        names += ("resolved",)
    return ", ".join(f"{c['statuses'][name]} {name}" for name in names)


def collection_map(c):
    dots, heads, out = [], [], []
    def node(x, y, n, label, cols, extra=None):
        out.append(text(x, y-48, n, 52, "n") + text(x, y-16, label))
        out.append(squares(grid(x, y, n, cols)))
        if extra:
            out.append(text(x, y + 12 * math.ceil(n / cols) + 28, extra))
    def arrow(x1, y1, x2, y2, label=None, lx=None, ly=None):
        length = math.hypot(x2-x1, y2-y1)
        for i in range(int(length // 5)):
            t = i * 5 / length
            dots.append((round(x1+(x2-x1)*t, 1), round(y1+(y2-y1)*t, 1)))
        for k in range(4):
            if y1 == y2:
                heads.extend([(x2-k*3, y2-k*3), (x2-k*3, y2+k*3)])
            else:
                heads.extend([(x2-k*3, y2-k*3), (x2+k*3, y2-k*3)])
        if label:
            out.append(text(lx, ly, label, anchor="middle"))
    # Fixed column widths retain the preview's flow; grids grow vertically.
    top = 330
    topic_rows = math.ceil(c["topics"] / 12)
    top += max(0, topic_rows-1)*20
    node(320, 120, c["topics"], "Research topics", 12)
    node(40, top, c["inbox"], "Intake notes", 5)
    node(320, top, c["sources"], "Source records", 12)
    node(630, top, c["claims"], "Claims", 23)
    node(1030, top, c["syntheses"], "Syntheses", 4)
    q = c["statuses"]
    out.append(text(1266, top-48, c["questions"], 52, "n"))
    out.append(text(1266, top-16, "Research questions"))
    out.append(squares(grid(1266, top, q["open"], 20)))
    out.append(squares([(1266+(q["open"]+i)%20*12, top+(q["open"]+i)//20*12)
                        for i in range(q["investigating"])], outline=True))
    out.append(squares([(1266+(q["open"]+q["investigating"]+i)%20*12,
                         top+(q["open"]+q["investigating"]+i)//20*12)
                        for i in range(q["resolved"])], opacity=.72))
    status_y = top + math.ceil(c["questions"]/20)*12 + 28
    out.append(text(1266, status_y, f"{q['open']} open, {q['investigating']} investigating", 22))
    if q["resolved"]:
        out.append(text(1266, status_y + 28, f"{q['resolved']} resolved", 22))
    for a, b, label in ((222, 306, "feed"), (536, 616, "contain"),
                        (918, 1016, "compare"), (1172, 1252, "raise")):
        arrow(a, top+4, b, top+4, label, (a+b)//2, top-14)
    arrow(326, 120+topic_rows*12+14, 326, top-96, "organise", 390, (top+120)//2)
    max_rows = max(math.ceil(c["claims"]/23), math.ceil(c["sources"]/12),
                   math.ceil(c["inbox"]/5), math.ceil(c["syntheses"]/4),
                   math.ceil(c["questions"]/20)+3)
    second = max(690, top + max_rows*12 + 170)
    node(40, second, c["experiences"], "Experience records", 13)
    node(440, second, c["lessons"], "Lessons", 6)
    node(740, second, c["patterns"], "Pattern proposals", 3)
    arrow(306, second+4, 424, second+4, "lead to", 365, second-14)
    arrow(556, second+4, 724, second+4, "inform", 640, second-14)
    arrow(752, top+math.ceil(c["claims"]/23)*12+16, 752, second-96,
          "inform", 800, second-120)
    third = max(second+140, second+math.ceil(c["experiences"]/13)*12+100,
                second+math.ceil(c["lessons"]/6)*12+100,
                second+math.ceil(c["patterns"]/3)*12+100)
    node(440, third, c["anti-patterns"], "Anti-patterns", 6)
    arrow(360, second+20, 360, third+4)
    arrow(360, third+4, 424, third+4)
    height = third + max(50, math.ceil(c["anti-patterns"]/6)*12+30)
    out.append(text(1544, height-110, "Each square is one item.", anchor="end"))
    out.append(text(1544, height-72, "Counts show size, not evidence strength.", anchor="end"))
    out.append(squares(dots, 2, .42) + squares(heads, 3, .72))
    description = (f"{c['topics']} research topics organise {c['sources']} source records. "
                   f"{c['inbox']} intake notes feed source records, which contain {c['claims']} claims. "
                   f"{c['syntheses']} syntheses compare claims and raise {c['questions']} research questions: "
                   f"{status_text(c)}. {c['experiences']} experience records lead to {c['lessons']} lessons "
                   f"and {c['anti-patterns']} anti-patterns. {c['patterns']} pattern proposals draw on "
                   "claims and lessons. Each square is one item. Counts show size, not evidence strength.")
    return svg(height, "How the Agentic Atlas collection is organised", description, "".join(out))


def topic_chart(c):
    out = [text(56, 66, "Source records per topic", 32, "n"),
           text(56, 106, f"A record can carry several topics, so counts do not sum to {c['sources']}. "
                "Counts show size, not evidence strength.")]
    y = 172
    points = []
    # Wrap each bar in groups of ten to preserve the 1600-wide canvas as counts grow.
    for name, count in c["ranked"]:
        out.append(text(520, y, name, 28, "k", "end"))
        out.append(text(604, y, count, 28, "n", "end"))
        for j in range(count):
            group, within = divmod(j, 10)
            points.append((636 + (group % 9)*92 + (within//2)*16,
                           y-24 + (group//9)*36 + (within%2)*16))
        y += max(50, math.ceil(max(count, 1)/90)*36 + 14)
    out.append(squares(points, 13))
    desc = ("Source records per topic: " + ", ".join(f"{name} {n}" for name, n in c["ranked"])
            + f". A record can carry several topics, so counts do not sum to {c['sources']}. "
            "Each square is one source record. Counts show size, not evidence strength.")
    return svg(y+10, "Agentic Atlas: source records per topic", desc, "".join(out))


def readme_blocks(c):
    top = ", ".join(f"{name} {n}" for name, n in c["ranked"][:3])
    topic = (f"![Source records per topic; most: {top}.](assets/topic-breadth.svg)")
    table = f"""![Collection map: {c['topics']} topics, {c['sources']} source records, {c['claims']} claims, {c['syntheses']} syntheses, {c['questions']} questions ({status_text(c)}), {c['experiences']} experience records, {c['lessons']} lessons, {c['anti-patterns']} anti-patterns, {c['patterns']} pattern proposals and {c['inbox']} intake notes.](assets/collection-map.svg)

Counts are generated by `scripts/collection_stats.py` from the files in this revision and describe size, not [evidence strength](docs/evidence.md).

| What | Count | Index |
| --- | --- | --- |
| Research topics | {c['topics']} | One reading guide each; [subject map](TOPICS.md) |
| Source records | {c['sources']} | Curated notes in the [library](library/) |
| Claims with their own heading | {c['claims']} | **Evidence** sections in the [library](library/) |
| Syntheses comparing sources | {c['syntheses']} | [Synthesis index](syntheses/syntheses.md) |
| Research questions | {c['questions']} | {status_text(c)}; [question register](questions/questions.md) |
| Glossary terms | {c['glossary']} | [Glossary](concepts/glossary.md) |
| Working hypotheses | {c['hypotheses']} | [Listed below](#working-hypotheses) |
| First-hand experience records | {c['experiences']} | {c['examples']} documented examples; [experience index](experiences/experiences.md) |
| Lessons from experience cases | {c['lessons']} | [Lesson index](lessons/lessons.md) |
| Anti-patterns | {c['anti-patterns']} | [Anti-pattern index](anti-patterns/anti-patterns.md) |
| Pattern proposals | {c['patterns']} | [Pattern index](patterns/patterns.md) |
| Intake notes | {c['inbox']} | [Inbox](inbox/) |"""
    return topic, table


def update_readme(original, c):
    topic, table = readme_blocks(c)
    for name, body in (("topic-breadth", topic), ("collection-stats", table)):
        start = f"<!-- BEGIN GENERATED {name} -->"
        end = f"<!-- END GENERATED {name} -->"
        block = f"{start}\n{body}\n{end}"
        if start in original and end in original:
            original = re.sub(re.escape(start) + r".*?" + re.escape(end),
                              lambda _: block, original, count=1, flags=re.S)
        elif name == "topic-breadth":
            needle = "Browse the [subject map](TOPICS.md) for related topics and fast paths."
            if original.count(needle) != 1:
                raise ValueError("README topic insertion point is missing or ambiguous")
            original = original.replace(needle, needle + "\n\n" + block)
        else:
            pattern = r"(?<=## What the collection holds\n\n).*?(?=Source records are not independent studies\.)"
            original, n = re.subn(pattern, lambda _: block + "\n\n", original, count=1, flags=re.S)
            if n != 1:
                raise ValueError("README collection insertion point is missing")
    return original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale generated files without writing")
    args = parser.parse_args()
    original = README.read_text()
    counts = collect(original)
    outputs = {README: update_readme(original, counts),
               ROOT / "assets/collection-map.svg": collection_map(counts),
               ROOT / "assets/topic-breadth.svg": topic_chart(counts)}
    stale = []
    for path, content in outputs.items():
        if path.suffix == ".svg" and len(content.encode()) >= 60000:
            raise ValueError(f"{path.relative_to(ROOT)} exceeds SVG size limit")
        if not path.exists() or path.read_text() != content:
            stale.append(path)
            if not args.check:
                path.write_text(content)
    for path in stale:
        print(f"{'stale' if args.check else 'updated'}: {path.relative_to(ROOT)}")
    print(f"topics={counts['topics']} sources={counts['sources']} claims={counts['claims']} "
          f"questions={counts['questions']} ({status_text(counts)}) examples={counts['examples']}")
    return int(args.check and bool(stale))


if __name__ == "__main__":
    raise SystemExit(main())
