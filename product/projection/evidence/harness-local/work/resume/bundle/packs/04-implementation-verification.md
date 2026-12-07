# PACK04 · 施工、驗收與交付（PA-ASES-NATIVE-CONSTRUCTION）

## 切片 DAG（投影原生 tasks.md，不另立清單）

| 任務 | 依賴 | 退出 |
|---|---|---|
| S01 |  | ledger |
| S02 | S01 | bundle |
| S03 | S02 | import |
| S04 | S03 | hosts |
| S05 | S04 | plan |
| S06 | S05 | poc0 |
| S08 | S06 | repair |
| S09 | S08 | verify |
| S10 | S09 | deliver |
| S11 | S10 | resume |

## 驗收

- `SRC04:P0-01`：保存
