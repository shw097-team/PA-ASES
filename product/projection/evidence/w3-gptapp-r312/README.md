# bmk — tiny bookmark manager

A small, dependency-free bookmark store with **add**, **list** and **search**.
The same URL is stored at most once, enforced by a `UNIQUE` constraint on the
`url` column of a SQLite database, so concurrent writers (threads or
processes) cannot create duplicates.

## Files

| File | Purpose |
| --- | --- |
| `bmk.py` | Library + command line interface |
| `test_bmk.py` | pytest suite (7 tests, including an 8-thread race) |
| `README.md` | This document |

## Requirements

- Python 3.10+
- `pytest` (only for the tests)

## Usage

```console
$ python bmk.py add https://example.com "Example"
added: #1 https://example.com Example

$ python bmk.py add https://example.com "Duplicate"
already exists: #1 https://example.com Example

$ python bmk.py list
#1	https://example.com	Example

$ python bmk.py search example
#1	https://example.com	Example
```

Use `--db PATH` before the subcommand to pick a different database file:

```console
$ python bmk.py --db C:\tmp\my.sqlite3 list
```

## Library API

```python
from bmk import BookmarkStore

store = BookmarkStore("bookmarks.sqlite3")
bookmark, created = store.add("https://example.com", "Example")  # created=False if present
store.list()            # [Bookmark(id=1, url='...', title='...')]
store.search("example") # substring match on url/title, case-insensitive
store.count()           # number of bookmarks
```

`add()` raises `ValueError` for a blank URL and returns the existing row when
the URL was already stored (the original title is preserved).

## Behaviour details

- URLs are compared after trimming surrounding whitespace; comparison is
  case-sensitive, so `https://A.example` and `https://a.example` are different
  bookmarks.
- Duplicate inserts use `INSERT ... ON CONFLICT(url) DO NOTHING`, so check-then-
  insert races resolve to a single row instead of an error.
- Each operation uses its own SQLite connection with `busy_timeout=30s` and WAL
  mode; writes retry briefly when the database is locked.

## Running the tests

```console
$ python -m pytest -q
.......                                                                  [100%]
7 passed
```

The suite covers add/list, duplicate suppression, distinct URLs, search,
persistence across store reloads, blank-URL validation, and 8 threads adding
the same URL at once — asserting exactly one row remains.
