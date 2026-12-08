# B2 施工前置包（正式凍結）

**狀態：`FROZEN`（`ATTESTED_STRUCTURAL`）。** 驗收基線（exact set、oracle、fixtures、runner、mutants）由 bypass-free 的 `refs/heads/trust-root` 執行並以平台 attestation 凍結；不是產品實作，也不是 B3 PASS。

| 工件 | 用途 |
|---|---|
| [exact-set.tsv](exact-set.tsv) | 291 個原始 case 的 B2 exact set；全數 `NOT_EXECUTED` |
| [oracle/expected.json](oracle/expected.json) | 逐 case expected；由 attestation 綁定凍結 |
| [fixtures/fixture-manifest.json](fixtures/fixture-manifest.json) | 291 個 fixture plan；只有 9 個薄鏈 case 已物化 |
| [fixtures/materialized/](fixtures/materialized/) | B3 薄鏈的 9 個實體 fixture（`SRC06:T-RAW` 為 holdout） |
| [runner/run_acceptance.py](runner/run_acceptance.py) | structural/self-check runner；不能發產品 PASS |
| [CALIBRATION.json](CALIBRATION.json) | 歷史自檢（保留原樣） |
| [CALIBRATION-ATTESTED.json](CALIBRATION-ATTESTED.json) | run `47748606029` 的受保護執行記錄 |
| [CALIBRATION-EXTENDED.json](CALIBRATION-EXTENDED.json) | 13/13 擴充負例與寫入拒絕 |
| [b2-freeze.json](b2-freeze.json) | `FROZEN`（含 schema v2 的頂層 digest） |
| [ATTESTATION-BINDING.json](ATTESTATION-BINDING.json) | 私有工件→公開投影的可重算綁定 |
| [verify-attestation-binding.py](verify-attestation-binding.py) | 重算並比對 attested digest |
| [calibrate-extended.py](calibrate-extended.py) | 重跑擴充校準 |
| [B3-ENTRY-BINDING.json](B3-ENTRY-BINDING.json) | 薄鏈案例、fixture digest、holdout 與階段責任 |
| [receipts/](receipts/) | 受保護 receipt 與完整 attestation bundle |
| [skeleton/](skeleton/) | 兩入口/四 Skills 最小責任骨架（`fde-assure` 含 bootstrap mode） |
| [trust/README.md](trust/README.md) | 信任邊界、Maker 隔離與已否決做法 |

## 讀法

`exact-set.tsv` 直接對應 `../acceptance/cases.tsv` 與 `../acceptance/phase-case-bindings.tsv`；不得新增/刪除/改 ID 或縮分母。凍結只表示驗收基線固定，不代表任何 case 已執行。

## 已知邊界

- 291 案全部 `NOT_EXECUTED`；`product_claim = null`。
- 薄鏈 fixture 只覆蓋 9 案，其餘仍是 plan-only。
- 正式 qualification 由 Owner 觸發；Maker 對 Actions 唯讀。
