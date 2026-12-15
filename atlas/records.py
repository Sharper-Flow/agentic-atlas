"""Read and validate a collection of Markdown records."""

from dataclasses import dataclass
from datetime import date
import os
from pathlib import Path
import re
import tomllib


@dataclass(frozen=True)
class Record:
    id: str
    title: str
    source: str
    kind: str
    date: str
    topics: tuple[str, ...]
    related: tuple[str, ...]
    body: str
    path: str


def _read_record(file: Path, root: Path) -> Record:
    try:
        text = file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        raise ValueError(f"{file}: cannot read record: {exc}") from exc
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "+++":
        raise ValueError(f"{file}: expected opening +++ frontmatter delimiter")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "+++"), None)
    if end is None:
        raise ValueError(f"{file}: missing closing +++ frontmatter delimiter")
    try:
        metadata = tomllib.loads("".join(lines[1:end]))
    except tomllib.TOMLDecodeError as exc:
        raise ValueError(f"{file}: invalid TOML frontmatter: {exc}") from exc

    for field in ("id", "title", "source", "kind", "date"):
        value = metadata.get(field)
        if not isinstance(value, str) or (field != "date" and not value.strip()):
            raise ValueError(f"{file}: {field} must be a {'string' if field == 'date' else 'nonempty string'}")
        if value != value.strip():
            raise ValueError(f"{file}: {field} must not have surrounding whitespace")
    value = metadata["date"]
    if value:
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError("expected YYYY-MM-DD")
            date.fromisoformat(value)
        except ValueError as exc:
            raise ValueError(f"{file}: date must be a valid ISO YYYY-MM-DD or empty") from exc

    for field in ("topics", "related"):
        values = metadata.get(field)
        if not isinstance(values, list) or any(
            not isinstance(item, str) or not item.strip() or item != item.strip()
            for item in values
        ):
            raise ValueError(f"{file}: {field} must be an array of nonempty strings without surrounding whitespace")

    return Record(
        id=metadata["id"], title=metadata["title"], source=metadata["source"],
        kind=metadata["kind"], date=value, topics=tuple(metadata["topics"]),
        related=tuple(metadata["related"]), body="".join(lines[end + 1:]),
        path=file.relative_to(root).as_posix(),
    )


def load_records(root: Path) -> list[Record]:
    """Load Markdown records, rejecting ambiguous identities and broken links."""
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"{root}: collection root must be an existing non-symlink directory")

    errors: list[str] = []

    def walk_error(exc: OSError) -> None:
        errors.append(f"{exc.filename or root}: cannot browse collection: {exc}")

    files = []
    for directory, dirs, names in os.walk(root, followlinks=False, onerror=walk_error):
        base = Path(directory)
        dirs[:] = sorted(name for name in dirs if not (base / name).is_symlink())
        files.extend(base / name for name in sorted(names)
                     if name.lower().endswith(".md") and not (base / name).is_symlink()
                     and (base / name).is_file())
    records = []
    for file in files:
        try:
            records.append(_read_record(file, root))
        except ValueError as exc:
            errors.append(str(exc))
    ids: dict[str, Record] = {}
    sources: dict[str, Record] = {}
    for record in records:
        for label, value, seen in (("id", record.id, ids), ("source", record.source, sources)):
            if value in seen:
                errors.append(f"{root / record.path}: duplicate {label} {value!r}; also in {root / seen[value].path}")
            else:
                seen[value] = record
    for record in records:
        for target in record.related:
            if target not in ids:
                errors.append(f"{root / record.path}: related ID {target!r} does not exist among valid records")
    if errors:
        raise ValueError("\n".join(errors))
    records.sort(key=lambda record: record.id)
    records.sort(key=lambda record: record.date, reverse=True)
    return records
