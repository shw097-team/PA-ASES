#!/usr/bin/env python3
"""bmk - a private local bookmark CLI (stdlib only, SQLite)."""
from __future__ import annotations
import argparse
import json
import sqlite3
import sys
from pathlib import Path

DEFAULT_DB = "bmk.db"


def connect(db: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS bookmarks ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "url TEXT NOT NULL UNIQUE,"
        "title TEXT NOT NULL,"
        "created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))"
        ")"
    )
    return conn


def add(db: str, url: str, title: str) -> int:
    conn = connect(db)
    try:
        conn.execute("INSERT INTO bookmarks(url, title) VALUES(?, ?) ON CONFLICT(url) DO NOTHING", (url, title))
        conn.commit()
        row = conn.execute("SELECT id FROM bookmarks WHERE url = ?", (url,)).fetchone()
        if row is None:
            raise RuntimeError("bookmark insert failed")
        return int(row[0])
    finally:
        conn.close()


def list_bookmarks(db: str) -> list[dict]:
    conn = connect(db)
    try:
        rows = conn.execute("SELECT id, title, url FROM bookmarks ORDER BY id").fetchall()
        return [{"id": r[0], "title": r[1], "url": r[2]} for r in rows]
    finally:
        conn.close()


def export_json(db: str) -> str:
    return json.dumps(list_bookmarks(db), ensure_ascii=False)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="bmk")
    ap.add_argument("--db", default=DEFAULT_DB)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_add = sub.add_parser("add")
    p_add.add_argument("url")
    p_add.add_argument("title")
    sub.add_parser("list")
    p_exp = sub.add_parser("export")
    p_exp.add_argument("--json", action="store_true", required=True)
    args = ap.parse_args(argv)
    if args.cmd == "add":
        print(add(args.db, args.url, args.title))
    elif args.cmd == "list":
        for row in list_bookmarks(args.db):
            print(f"{row['id']}\t{row['title']}\t{row['url']}")
    elif args.cmd == "export":
        print(export_json(args.db))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
