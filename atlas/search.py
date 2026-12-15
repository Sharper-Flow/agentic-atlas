"""Rebuildable local hybrid search index over caller-supplied records."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import struct
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Iterable, Protocol


MODEL = "minishlab/potion-base-8M"
REVISION = "bf8b056651a2c21b8d2565580b8569da283cab23"
INDEX_VERSION = "1"


class Record(Protocol):
    id: str
    title: str
    source: str
    kind: str
    date: str
    topics: tuple[str, ...]
    related: tuple[str, ...]
    body: str
    path: str


@dataclass(frozen=True)
class SearchResult:
    id: str
    title: str
    source: str
    kind: str
    date: str
    topics: tuple[str, ...]
    related: tuple[str, ...]
    path: str
    snippet: str
    score: float


class SearchIndexError(RuntimeError):
    """An index is missing, incompatible, or cannot be read or written."""


_TEXT_FIELDS = ("id", "title", "source", "kind", "date", "body", "path")
_LIST_FIELDS = ("topics", "related")


def _validate(record: Record) -> None:
    identity = getattr(record, "id", None)
    for name in _TEXT_FIELDS:
        if not isinstance(getattr(record, name, None), str):
            raise ValueError(f"Record {identity!r}: {name} must be a string")
    for name in _LIST_FIELDS:
        value = getattr(record, name, None)
        if not isinstance(value, (tuple, list)) or not all(isinstance(v, str) for v in value):
            raise ValueError(f"Record {identity!r}: {name} must be a sequence of strings")


@lru_cache(maxsize=1)
def _model():
    try:
        from huggingface_hub import snapshot_download
        from model2vec import StaticModel

        directory = snapshot_download(
            MODEL, revision=REVISION, token=False,
            allow_patterns=["config.json", "model.safetensors", "tokenizer.json"],
        )
        return StaticModel.from_pretrained(directory, normalize=True)
    except Exception as exc:
        raise RuntimeError(
            f"Cannot load local embedding model {MODEL}@{REVISION}; "
            "check the network on first use and the model cache"
        ) from exc


def _chunks(body: str) -> list[str]:
    words = body.split()
    if not words:
        return [""]
    # 120-word windows overlap by 20; a window starts only if it adds unseen words.
    return [" ".join(words[start:start + 120]) for start in range(0, max(len(words) - 20, 1), 100)]


def _encode(texts: list[str]) -> list[bytes]:
    vectors = _model().encode(texts, max_length=None)
    return [struct.pack(f"<{len(v)}f", *v) for v in vectors]


def build_index(records: Iterable[Record], index_path: str | Path) -> int:
    """Replace the collection atomically and return its record count.

    Pass the complete current collection on every call; absent IDs are removed.
    Unchanged chunks reuse vectors. An exception leaves the previous index intact.
    """
    path = Path(index_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        db = sqlite3.connect(path)
        try:
            return _replace_collection(db, records)
        finally:
            db.close()
    except sqlite3.DatabaseError as exc:
        raise SearchIndexError(
            f"Cannot update index at {path} ({exc}); if it is corrupt, delete and rebuild it"
        ) from exc


def _replace_collection(db: sqlite3.Connection, records: Iterable[Record]) -> int:
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
        db.execute("""CREATE TABLE IF NOT EXISTS chunks (
            record_id TEXT NOT NULL, ordinal INTEGER NOT NULL, fingerprint TEXT NOT NULL,
            metadata TEXT NOT NULL, snippet TEXT NOT NULL, vector BLOB NOT NULL,
            PRIMARY KEY (record_id, ordinal))""")
        version = db.execute("SELECT value FROM meta WHERE key='version'").fetchone()
        if version and version[0] != INDEX_VERSION:
            raise SearchIndexError("Incompatible index version; delete and rebuild the index")
        model = db.execute("SELECT value FROM meta WHERE key='model'").fetchone()
        if model and model[0] != f"{MODEL}@{REVISION}":
            raise SearchIndexError("Incompatible index model; delete and rebuild the index")
        db.execute("""CREATE TEMP TABLE old_chunks AS
            SELECT record_id, ordinal, fingerprint, vector FROM chunks""")
        db.execute("CREATE INDEX old_lookup ON old_chunks (record_id, ordinal, fingerprint)")
        db.execute("DELETE FROM chunks")
        seen: set[str] = set()
        pending: list[tuple[str, int, str, str, str, str]] = []

        def flush() -> None:
            if not pending:
                return
            vectors = _encode([item[5] for item in pending])
            db.executemany(
                "INSERT INTO chunks VALUES (?, ?, ?, ?, ?, ?)",
                [(a, b, c, d, e, v) for (a, b, c, d, e, _), v in zip(pending, vectors)],
            )
            pending.clear()

        for record in records:
            _validate(record)
            if not record.id or record.id in seen:
                raise ValueError(f"Record IDs must be nonempty and unique: {record.id!r}")
            seen.add(record.id)
            metadata = json.dumps({
                "id": record.id, "title": record.title, "source": record.source,
                "kind": record.kind, "date": record.date, "topics": list(record.topics),
                "related": list(record.related), "path": record.path,
            }, ensure_ascii=False)
            for ordinal, snippet in enumerate(_chunks(record.body)):
                text = f"{record.title}\n{snippet}"
                fingerprint = hashlib.sha256(text.encode()).hexdigest()
                old = db.execute(
                    "SELECT vector FROM old_chunks WHERE record_id=? AND ordinal=? AND fingerprint=?",
                    (record.id, ordinal, fingerprint),
                ).fetchone()
                if old:
                    db.execute("INSERT INTO chunks VALUES (?, ?, ?, ?, ?, ?)",
                               (record.id, ordinal, fingerprint, metadata, snippet, old[0]))
                else:
                    pending.append((record.id, ordinal, fingerprint, metadata, snippet, text))
                    if len(pending) >= 64:
                        flush()
        flush()
        db.execute("INSERT OR REPLACE INTO meta VALUES ('version', ?)", (INDEX_VERSION,))
        db.execute("INSERT OR REPLACE INTO meta VALUES ('model', ?)", (f"{MODEL}@{REVISION}",))
    return len(seen)


def search(index_path: str | Path, query: str, *, top_k: int = 10,
           topic: str | None = None) -> list[SearchResult]:
    """Return the best matching chunk per record, ordered by score then ID."""
    if not query.strip():
        raise ValueError("Query must not be empty")
    if top_k < 1:
        raise ValueError("top_k must be at least 1")
    path = Path(index_path)
    if not path.is_file():
        raise SearchIndexError(f"Index not found at {path}; build the index first")
    try:
        db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        try:
            meta = dict(db.execute("SELECT key, value FROM meta"))
            if meta.get("version") != INDEX_VERSION or meta.get("model") != f"{MODEL}@{REVISION}":
                raise SearchIndexError("Index is incompatible; delete and rebuild the index")
            rows = db.execute("SELECT metadata, snippet, vector FROM chunks ORDER BY record_id, ordinal")
            best: dict[str, SearchResult] = {}
            query_vector = None
            terms = set(re.findall(r"\w+", query.casefold()))
            wanted = topic.casefold() if topic is not None else None
            for metadata, snippet, vector in rows:
                record = json.loads(metadata)
                if wanted is not None and wanted not in (t.casefold() for t in record["topics"]):
                    continue
                if query_vector is None:
                    encoded = _encode([query])[0]
                    query_vector = struct.unpack(f"<{len(encoded) // 4}f", encoded)
                if len(vector) != len(query_vector) * 4:
                    raise SearchIndexError("Index vector dimensions do not match the model; rebuild the index")
                values = struct.unpack(f"<{len(query_vector)}f", vector)
                semantic = sum(a * b for a, b in zip(query_vector, values))
                words = set(re.findall(r"\w+", (record["title"] + " " + snippet).casefold()))
                lexical = len(terms & words) / len(terms) if terms else 0.0
                score = semantic + lexical
                result = SearchResult(
                    **{**record, "topics": tuple(record["topics"]), "related": tuple(record["related"])},
                    snippet=snippet, score=score,
                )
                previous = best.get(result.id)
                if previous is None or score > previous.score:
                    best[result.id] = result
            return sorted(best.values(), key=lambda r: (-r.score, r.id))[:top_k]
        finally:
            db.close()
    except (sqlite3.DatabaseError, ValueError, KeyError, TypeError, struct.error) as exc:
        raise SearchIndexError(f"Cannot read index at {path} ({exc}); rebuild it") from exc
