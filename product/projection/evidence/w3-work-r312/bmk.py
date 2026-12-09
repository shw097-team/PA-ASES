"""A command-line bookmark manager backed by SQLite."""

import argparse
from contextlib import closing
from pathlib import Path
import sqlite3


DEFAULT_DB = Path.home() / ".bmk.sqlite3"
Bookmark = tuple[str, str]


def _connect(db_path: str | Path) -> sqlite3.Connection:
    connection = sqlite3.connect(db_path, timeout=10)
    try:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS bookmarks (
                    id INTEGER PRIMARY KEY,
                    url TEXT NOT NULL UNIQUE,
                    title TEXT NOT NULL
                )
            """)
    except sqlite3.Error:
        connection.close()
        raise
    return connection


def add_bookmark(db_path: str | Path, url: str, title: str) -> bool:
    """Store a bookmark and return whether it was newly added."""
    url, title = url.strip(), title.strip()
    if not url or not title:
        raise ValueError("URL 和標題不得為空")

    with closing(_connect(db_path)) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO bookmarks (url, title) VALUES (?, ?) "
            "ON CONFLICT(url) DO NOTHING",
            (url, title),
        )
        return cursor.rowcount == 1


def list_bookmarks(db_path: str | Path) -> list[Bookmark]:
    """Return (URL, title) pairs in insertion order."""
    with closing(_connect(db_path)) as connection:
        return connection.execute(
            "SELECT url, title FROM bookmarks ORDER BY id"
        ).fetchall()


def search_bookmarks(db_path: str | Path, keyword: str) -> list[Bookmark]:
    """Find literal, case-insensitive matches in URLs or titles."""
    keyword = keyword.casefold()
    return [
        (url, title)
        for url, title in list_bookmarks(db_path)
        if keyword in url.casefold() or keyword in title.casefold()
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="新增、列出及搜尋書籤")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="SQLite 資料庫路徑")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="新增書籤")
    add.add_argument("url")
    add.add_argument("title")
    commands.add_parser("list", help="列出所有書籤")
    search = commands.add_parser("search", help="依關鍵字搜尋書籤")
    search.add_argument("keyword")
    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            added = add_bookmark(args.db, args.url, args.title)
            print("已新增書籤" if added else "此 URL 已有書籤")
            return 0

        if args.command == "search":
            bookmarks = search_bookmarks(args.db, args.keyword)
        else:
            bookmarks = list_bookmarks(args.db)
    except (sqlite3.Error, ValueError) as error:
        parser.exit(1, f"錯誤：{error}\n")

    for url, title in bookmarks:
        print(f"{title}\t{url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
