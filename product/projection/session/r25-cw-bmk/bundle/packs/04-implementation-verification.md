# PACK04 · 施工、驗收與交付（bmk-local-cli）

## 切片 DAG（投影原生 tasks.md，不另立清單）

| 任務 | 依賴 | 退出 |
|---|---|---|
| T01 |  | sqlite schema and unique URL store |
| T02 | T01 | add/list commands |
| T03 | T02 | export --json and tests |

## 驗收

- `A1`：first add returns an id; duplicate add returns the same id and row count stays 1
- `A2`：list shows id/title/url in creation order
- `A3`：empty database export is []; populated export is a JSON array
