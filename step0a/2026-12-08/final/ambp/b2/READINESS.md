# B2 Readiness

**狀態：`FROZEN`（`ATTESTED_STRUCTURAL`）。** 凍結對象是 local.4 exact set／cases／fixtures 的**決定性公開投影**，加上逐位元相同的 oracle 與 synthetic mutants；由 GitHub-hosted 受保護 qualification（run `47739564906`、commit `2949d492…`、`qualification` environment、main ruleset `28904758`）執行，並以 build provenance attestation 綁定環境。

| 項目 | 狀態 | 證據 |
|---|---|---|
| PB/B1 local | `PASS`（Codex Local 施工宿主） | [B1-RECEIPT](../bootstrap/B1-RECEIPT.json)＋[B1-DELTA](../bootstrap/B1-DELTA-2026-12-07.json)：OpenSpec／Git／寫入邊界實測 |
| Work／Chat 宿主 | Work `PASS_WITH_LIMITS`；Chat `PASS_WITH_LIMITS` | [HOST-PROBE-RESULTS](../bootstrap/HOST-PROBE-RESULTS.json)：十欄實測；Work 與 Codex Local 同身分；Chat 無網路、容器內 root |
| 291 exact set | `FROZEN_ATTESTED` | [exact-set.tsv](exact-set.tsv) → 公開投影 digest `759138f1…`（attested） |
| Oracle | `FROZEN_ATTESTED` | [oracle/expected.json](oracle/expected.json) 與受測檔逐位元相同 `12739865…` |
| Fixtures | `PLAN_ONLY`＋`FROZEN_PLAN` | [fixture-manifest](fixtures/fixture-manifest.json) → 公開投影 `61228db0…`（attested）；只有 public-poc0 有實體 |
| Runner interface | `FROZEN_ATTESTED` | [run_acceptance.py](runner/run_acceptance.py) 內容與受測 runner 相同（僅 CRLF/LF），attested `ca7d5b42…` |
| Calibration（歷史自檢） | `UNTRUSTED_SELF_CHECK` | [CALIBRATION.json](CALIBRATION.json)：2026-12-07 00:25 同使用者自檢，原樣保留 |
| Calibration（attested） | `ATTESTED_STRUCTURAL` | [CALIBRATION-ATTESTED.json](CALIBRATION-ATTESTED.json)、[receipt](receipts/47759314085.json)、[驗證](ATTESTATION-VERIFICATION.json) |
| Calibration（extended） | `13/13 PASS`（受保護入口內執行） | [CALIBRATION-EXTENDED.json](CALIBRATION-EXTENDED.json)：空/缺/重複/未知/假狀態/改 expected/oracle 同改/錯 digest/tamper/stale/foreign/寫入拒絕 |
| 薄鏈 fixture | `9 MATERIALIZED`（1 holdout） | [materialized/MANIFEST.json](fixtures/materialized/MANIFEST.json) |
| Formal freeze | **`FROZEN`**（`ATTESTED_STRUCTURAL`） | [b2-freeze.json](b2-freeze.json)、[ATTESTATION-BINDING.json](ATTESTATION-BINDING.json)、[RESULT-MANIFEST](receipts/result-manifest-47762244680.json) |
| Trust root | `TRUST_ROOT_REF` | bypass-free ruleset `28907936`（`refs/heads/trust-root`）＋environment `qualification`（trust-root only）＋已驗簽章 attestation |

## 可重算

```text
python -B b2/verify-attestation-binding.py
```

本程式以固定規則把 local 私有工件投影成公開形狀（exact-set 只把 `source` 換成 `public-derived:<case_id>`；cases 只留 `case_id,expected`；fixtures 只留 id/status），再與 attestation 記錄的 digest 逐位元比對。輸出 `b2/ATTESTATION-BINDING.json` 不含時間戳，可重複執行且位元相同。

## 判定

`FROZEN`：驗收基線已凍結（`ATTESTED_STRUCTURAL`），具下一次 B3 的資料與判定入口。**這不是產品 verdict**：291 案全數 `NOT_EXECUTED`，B3–B7 未開始，`product_claim` 為 null。

**為何 `governance/target-snapshot.json` 的 `exact_set_freeze` 仍為 null：** 候選不得自我宣告凍結。凍結只存在於外部受保護證據（本檔、`b2-freeze.json`、公開 Repo 的 `qualification/FREEZE.json` 與平台 attestation）；snapshot 保持建置時狀態，避免自我認證。

**B3 入場：** 已達成 `BOOTSTRAP_READY`（施工宿主＝Codex Local）；薄鏈與 holdout 綁定見 [B3-ENTRY-BINDING](B3-ENTRY-BINDING.json)。本次不啟動 B3–B7。
