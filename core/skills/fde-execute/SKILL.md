---
name: fde-execute
description: 在 Work/Codex 以原生 Goal/Plan 執行已匯入的 blueprint bundle：選 READY 切片、實作、真跑、checkpoint、限次修補。當使用者要在本機自主施工、續跑或恢復中斷任務時使用。
---

# fde-execute（Builder 端，唯一施工 Writer）

## 先讀
1. `current.json`（已匯入 bundle digest）
2. `imports/<digest>/dag.tsv`（依賴與 write scope）
3. `state/task-*.json`（上次 checkpoint、attempt、input digest）
4. `core/policies/effects.md`（授權、副作用、失敗處理）

## 迴圈
選 READY → 讀該切片 expected/rollback → 實作 → 真跑 → 保留 raw → 成敗記 checkpoint → 下一項。

```text
python -m pa_ases execute --root <root> --sources <sources.json> --max-tasks 12
python -m pa_ases status  --root <root>
```

## 邊界
- 同時間只有一個 Writer；不得開第二 active change。
- 預埋缺陷先 RED，修補後同 Oracle GREEN；同一根因最多兩種策略。
- 寫入前核 effect key；`UNKNOWN` 不重送，先 reconcile。
- 不得修改 expected、Oracle、holdout、受保護 runner 或 receipt。
- 授權到期或資源用盡：停止新效果、保存 checkpoint 與剩餘額度。
