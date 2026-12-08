# PACK02 · 領域與需求索引（bmk-local-cli）

本檔只索引唯一 OpenSpec delta；不另立行為規格。

- A1 — bmk add <url> <title> adds a bookmark and returns its id; a duplicate URL returns the existing id and adds no second row.
- A2 — bmk list lists bookmarks by creation time with id, title and url.
- A3 — bmk export --json writes one JSON array to stdout; an empty database writes [].

## 領域概念

- **bookmark**：a unique URL with a human title and a creation order
