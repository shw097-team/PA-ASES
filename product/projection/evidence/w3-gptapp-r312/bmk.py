"""bmk - a tiny bookmark manager.

Storage is SQLite. The ``url`` column has a UNIQUE constraint, so the same URL
is stored at most once even when several threads add it at the same time.

Usage:
    python bmk.py add https://example.com "Example"
    python bmk.py list
    python bmk.py search example
"""

from __future__ import annotations

import argparse
import sqlite3
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple

DEFAULT_DB = Path(__file__).with_name("bookmarks.sqlite3")


@dataclass(frozen=True)
class Bookmark:
    id: int
    url: str
    title: str


class BookmarkStore:
    """Thread-safe-by-construction bookmark store backed by SQLite.

    Every operation opens its own short-lived connection, so the store can be
    shared between threads (and processes). Writes retry briefly when the
    database is busy.
    """

    def __init__(self, path: str | Path = DEFAULT_DB) -> None:
        self.path = str(path)
        self._init_db()

    # -- internals ---------------------------------------------------------
    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path, timeout=30.0)
        conn.execute("PRAGMA busy_timeout = 30000")
        return conn

    def _init_db(self) -> None:
        last_error: Optional[Exception] = None
        for attempt in range(10):
            try:
                with self._connect() as conn:
                    conn.execute("PRAGMA journal_mode = WAL")
                    conn.execute(
                        """
                        CREATE TABLE IF NOT EXISTS bookmarks (
                            id    INTEGER PRIMARY KEY AUTOINCREMENT,
                            url   TEXT NOT NULL UNIQUE,
                            title TEXT NOT NULL DEFAULT ''
                        )
                        """
                    )
                return
            except sqlite3.OperationalError as exc:  # e.g. "database is locked"
                last_error = exc
                time.sleep(0.02 * (attempt + 1))
        assert last_error is not None
        raise last_error

    def _write_with_retry(self, sql: str, params: Tuple[object, ...]) -> int:
        last_error: Optional[Exception] = None
        for attempt in range(10):
            try:
                with self._connect() as conn:
                    cursor = conn.execute(sql, params)
                    return cursor.rowcount
            except sqlite3.OperationalError as exc:  # e.g. "database is locked"
                last_error = exc
                time.sleep(0.01 * (attempt + 1))
        assert last_error is not None
        raise last_error

    # -- public API --------------------------------------------------------
    def add(self, url: str, title: str = "") -> Tuple[Bookmark, bool]:
        """Add a bookmark. Returns ``(bookmark, created)``.

        ``created`` is False when the URL already existed; the existing row is
        left untouched and returned instead.
        """
        url = (url or "").strip()
        if not url:
            raise ValueError("url must not be empty")
        title = (title or "").strip()

        changed = self._write_with_retry(
            "INSERT INTO bookmarks (url, title) VALUES (?, ?) "
            "ON CONFLICT(url) DO NOTHING",
            (url, title),
        )
        with self._connect() as conn:
            row = conn.execute(
                "SELECT id, url, title FROM bookmarks WHERE url = ?", (url,)
            ).fetchone()
        if row is None:  # pragma: no cover - defensive
            raise RuntimeError(f"bookmark vanished after insert: {url}")
        bookmark = Bookmark(id=row[0], url=row[1], title=row[2])
        return bookmark, changed > 0

    def list(self) -> List[Bookmark]:
        """Return every bookmark, oldest first."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, url, title FROM bookmarks ORDER BY id"
            ).fetchall()
        return [Bookmark(*row) for row in rows]

    def search(self, query: str) -> List[Bookmark]:
        """Case-insensitive substring search over URL and title."""
        query = (query or "").strip()
        if not query:
            return self.list()
        pattern = f"%{query}%"
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, url, title FROM bookmarks "
                "WHERE url LIKE ? COLLATE NOCASE OR title LIKE ? COLLATE NOCASE "
                "ORDER BY id",
                (pattern, pattern),
            ).fetchall()
        return [Bookmark(*row) for row in rows]

    def count(self) -> int:
        with self._connect() as conn:
            return int(conn.execute("SELECT COUNT(*) FROM bookmarks").fetchone()[0])


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bmk", description="Tiny bookmark manager")
    parser.add_argument("--db", default=str(DEFAULT_DB), help="SQLite database path")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="add a bookmark (deduplicated by URL)")
    add_p.add_argument("url")
    add_p.add_argument("title", nargs="?", default="")

    sub.add_parser("list", help="list all bookmarks")

    search_p = sub.add_parser("search", help="search URL and title")
    search_p.add_argument("query")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = _build_parser().parse_args(argv)
    store = BookmarkStore(args.db)

    if args.command == "add":
        bookmark, created = store.add(args.url, args.title)
        status = "added" if created else "already exists"
        print(f"{status}: #{bookmark.id} {bookmark.url} {bookmark.title}".rstrip())
    elif args.command == "list":
        for bookmark in store.list():
            print(f"#{bookmark.id}\t{bookmark.url}\t{bookmark.title}".rstrip())
    elif args.command == "search":
        for bookmark in store.search(args.query):
            print(f"#{bookmark.id}\t{bookmark.url}\t{bookmark.title}".rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
