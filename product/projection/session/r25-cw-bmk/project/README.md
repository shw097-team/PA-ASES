# bmk

A private local bookmark CLI built from the PA-ASES Chat Workflow fixture (A1-A3).

- Python standard library only.
- SQLite database (`--db`, default `bmk.db`).
- `bmk add <url> <title>` prints the bookmark id; duplicate URLs return the existing id.
- `bmk list` prints `id<TAB>title<TAB>url` in creation order.
- `bmk export --json` prints one JSON array; an empty database prints `[]`.
