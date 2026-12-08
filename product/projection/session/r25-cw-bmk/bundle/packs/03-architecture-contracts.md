# PACK03 · 架構、契約與宿主（bmk-local-cli）

## 組件

- **bmk CLI**：argument parsing for add/list/export
- **SQLite store**：durable local storage with unique URL constraint

## 契約

- `add`：INSERT OR IGNORE on URL; return the existing or new row id
- `list`：ORDER BY created_at, id ascending
- `export`：stdout contains exactly one JSON array, UTF-8

## 宿主角色

- Codex：builder（VERIFIED）
- Chat：compiler（LIMITED）
- Work：builder（LIMITED）
