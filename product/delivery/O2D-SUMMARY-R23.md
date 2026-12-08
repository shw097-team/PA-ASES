# O2D / OVE 首批試驗（R23）

- 協議 digest：`5d5eebb77845d1960dfefee0b40da2288a3d90384ea05dd929b89d08c21764f7`
- fixture：`o2d-fixture-v1`，樹 digest `d8e7cb649a8555b52b3503dedf106908db215f2c27ff9d946d42999f3afd87f9`
- 每組 3 次、12 指標；phase1 修 seeded bug，phase2 由 fresh agent 只讀檔恢復狀態
- 隔離：每個 run 獨立目錄 + git baseline；測試檔 hash 不變；oracle = pytest

## 實測

| lane | runs | 測試 | 十二指標 | 時長（秒） | integration overhead | 恢復 |
|---|---|---|---|---|---|---|
| A native | 3/3 | 8/8 每 run | 12/12 已量 | 119 / 135 / 85 | 0 | 3/3 |
| B-core | 3/3 | 8/8 每 run | 12/12 已量 | 189 / 287 / 287 | 3（exec 狀態檔） | 3/3 |
| B-qualified | 0/3 | — | — | — | — | — |

- false completion：0；intent drift：0；regression：0；human interventions：0
- B-qualified 需 scoped qualification，未執行。

## 判定

依凍結協議，整體 OVE 仍為 **NOT_MEASURED**（B-qualified 0/3）；A 與 B-core 為真實 3 次量測資料，不得當作完整 OVE PASS。registry/report 位於 `evidence/o2d-v1/`（本地），原始 run 在 session 工作區。
