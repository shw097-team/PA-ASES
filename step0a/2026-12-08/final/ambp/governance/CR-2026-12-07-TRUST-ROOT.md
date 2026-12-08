# CR-2026-12-07-01｜受保護信任根與 B2 正式凍結

- 狀態：APPROVED（Owner 於本次續工委派預授權，同 scope 不另簽）
- 影響範圍：GitHub 信任邊界、B2 凍結記錄、B3 入場契約
- 不改：產品範圍、驗收分母（291）、既有 expected、歷史核准與失敗紀錄

## 1. 問題

1. `main` 的 ruleset 只要求 PR 且 required approvals = 0；Maker 具 Pull requests write，可自行開 PR 並合併，因此可改寫 workflow／exact set／oracle／runner。僅「需 PR」不構成保護。
2. `qualification.yml` 把 `inputs.candidate_sha` 直接插進 shell（`git fetch origin "${{ inputs.candidate_sha }}"`），屬輸入注入面。
3. Actions 依賴使用浮動 tag；候選執行與簽證權限在同一 job。
4. Maker PAT 具 Actions write，可觸發、取消、刪除 run 與 artifact。
5. `qualification` environment 內殘留 `AMBP_ENVIRONMENT_PROTECTED=true` 的假信任旗標，且 deployment 僅允許 `main`。
6. B2 freeze schema 改版後缺少頂層 `exact_set_sha256`，本地 self-check 產生 `DIGEST_MISMATCH_EXACT`；`b2/manifest.json` 中 `READINESS.md` 指紋過期。

## 2. 變更

| 項目 | 變更 |
|---|---|
| 信任根 | 新增受保護分支 `refs/heads/trust-root`（commit `dea70749…`），workflow、runner、exact set、oracle、fixtures 由該 ref 執行 |
| Ruleset | 新增 `PA-ASES trust root`（`28907936`）：restrict updates／deletions、block force pushes；**bypass 清單為空** |
| Environment | `qualification` deployment branch 由 `main` 改為 `trust-root`；刪除假旗標 `AMBP_ENVIRONMENT_PROTECTED` |
| Workflow | 候選 SHA 以 env 傳入並以 40-hex＋`git cat-file` 驗證；Actions 全部 pin 到 commit SHA；拆成 `evaluate`（無 OIDC）與 `attest`（`id-token`／`attestations` write）兩個 job |
| Maker | Actions 由 Read and write 降為 **Read-only**；Contents／Pull requests 維持 RW（正常施工） |
| Freeze | schema v2：新增頂層 `exact_set_sha256`／`oracle_sha256`，`state = FROZEN`、`freeze_class = ATTESTED_STRUCTURAL` |
| 校準 | 新增 `CALIBRATION-EXTENDED.json`（13 項）與 9 個薄鏈 fixture（含 1 個 holdout） |

## 3. 實測（Maker 憑證）

| 測試 | 結果 |
|---|---|
| 更新 `trust-root`（真實移動到新 commit） | **DENIED 422**「Cannot update this protected ref.」 |
| 刪除 `trust-root` | **DENIED 422**「Cannot delete this branch」 |
| 修改 workflow 檔 | **DENIED 403**（無 Workflows 權限） |
| 建立 ruleset／改 environment | **DENIED 403** |
| 觸發 workflow_dispatch／刪除 run | **DENIED 403**（Actions 已唯讀） |
| 建立一般分支／commit | ALLOWED（正常施工仍可用） |

### 3.1 過程中發現並修正的設計缺陷

初次 ruleset 的 bypass 清單放入 Owner 使用者 `shw097`。因 Maker PAT 屬同一使用者，**Maker 同樣取得 bypass**：實測可更新與刪除 `trust-root`。修正為**空 bypass**後，更新與刪除皆被拒（上表）。此為本次最重要的實證教訓：單人環境下不可用「使用者層」bypass 隔離同一人的第二把權杖。

## 4. 新增受保護證據

- run `47748606029`（`workflow_dispatch`，ref `trust-root`，environment `qualification`，success）
- receipt SHA-256 `58a0ccde41a953de74cc542f8b8dcdb0f14673c606add437fc7b7824a6d00cb7`
- attestation：DSSE 簽章以憑證公鑰驗證通過；SAN 為 `…qualification.yml@refs/heads/trust-root`；憑證擴充含 `repo:shw097-team@261346351/PA-ASES@1486440514:environment:qualification`；invocation 指向該 run
- 另一成功 run `47748202874`（Maker 觸發，權限移除前）保留為歷史

## 5. 回復

- 需更新 `trust-root` 時：由 Owner 在 UI 暫時停用 ruleset `28907936`，推送後立即恢復；此動作可由 ruleset 稽核紀錄追溯。
- 需回退本次變更：把 environment 分支規則改回 `main`、停用 `28907936`、刪除 `trust-root`，並以舊 freeze 取代；不得刪除既有 run／attestation 紀錄。
