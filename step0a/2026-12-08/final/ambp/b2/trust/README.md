# 最小信任邊界：GitHub-hosted 受保護 qualification

## 目前狀態：BOUND

信任根是 GitHub 平台簽發的 **build provenance attestation**，不是任何本機或 workflow 自填旗標。

- Repo `shw097-team/PA-ASES`（public）；main ruleset `28904758`：禁刪除、禁 force-push、需 PR；bypass 清單為空。
- `qualification` environment `29804955229`：deployment 只允許 `main`；required reviewer 0（Owner 指示不建立每輪簽核）；只有 Owner 帳號是 admin。
- Workflow 從 `refs/heads/main` 執行；candidate 只以 commit SHA 作資料輸入（`git archive`），不執行 candidate 提供的腳本。
- attestation 憑證 SAN 含 `repo:shw097-team@261346351/PA-ASES@1486440514:environment:qualification`，workflow ref `refs/heads/main`、commit `2949d492…`、event `workflow_dispatch`、runner `github-hosted`。

## Maker 隔離（實測）

- 受限身分：fine-grained PAT，只開 `PA-ASES` 一個 repo，權限 Contents／Pull requests／Actions，無 Administration。
- 可 push 分支、可開 PR；對 `DELETE /environments/...`、`DELETE /rulesets/...` 實測 **403**。
- 探針分支已刪、探針 PR 已關閉未合併；管理員憑證只在初始化時使用，日常 Maker 不持有。
- 憑證只存 Owner 指定路徑，未進入模型上下文、子代理、日誌或 Git。

## 已否決的假信任做法

- 在 workflow 寫死 `AMBP_ENVIRONMENT_PROTECTED=true`：屬自我宣告，無平台憑證 → 否決。
- 以 repo/environment 變數或同名 check 當 protected 證明 → 否決。
- 以普通 CI 綠勾、`HOSTED_STRUCTURAL_CHECK` 字樣或 environment 存在本身冒充 PASS → 否決。

## 不變式

receipt 內的 `trust_state`／`protected_context` 由受測 workflow 產生，仍誠實標示未自證保護；**信任判斷只看平台 attestation 憑證**。任何缺漏、digest 不符或無法讀回憑證即 HOLD，不得改判。
