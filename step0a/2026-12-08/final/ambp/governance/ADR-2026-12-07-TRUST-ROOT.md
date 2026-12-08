# ADR-2026-12-07-01｜以「無 bypass 的受保護 ref＋平台 attestation」作唯一信任錨

- 狀態：Accepted
- 取代：以 `main` PR 規則＋environment required reviewer 作保護的構想

## 決策

1. 信任根是 **`refs/heads/trust-root`**；qualification workflow、runner、exact set、oracle、fixtures 均由該 ref 執行。
2. 該 ref 的 ruleset **bypass 清單為空**：任何人都不能推送、合併或刪除；變更只能由 Owner 暫時停用 ruleset 完成。
3. `qualification` environment 只接受 `trust-root` 的部署；required reviewers = 0（不建立每輪簽核）。
4. 信任證據只認 **GitHub build provenance attestation**：簽章、SAN（workflow ref）、憑證內的 environment 綁定、subject digest、run invocation。receipt 內的自填旗標不構成證據。
5. Maker 為受限 PAT：Contents／PR 可寫，Actions 唯讀，無 Workflows／Administration。

## 理由

- 單人環境下，任何「使用者層」bypass 都會同時授權同一人的第二把權杖（已實測）；只有空 bypass 能真正隔離。
- required reviewer 會退化成每輪 Owner 簽核，違反「不建立每輪等待簽核」的約束。
- 第二真人、第二 repo、獨立驗收平台都超出「最薄合法替代」。
- 平台 attestation 由 GitHub 簽發，Maker 無法偽造；即使 Maker 刪除 run，attestation 仍可讀回。

## 後果

- 更新信任根是「停用 ruleset → 推送 → 恢復」的罕見、可稽核操作，不是日常流程。
- 每次候選 qualification 需由 Owner 觸發（dispatch 或推送觸發）；這是執行觸發，不是內容審批。
- 若未來需要 Maker 自助觸發，必須另建 GitHub App 身分（非使用者層），並保持 App 不在 bypass 清單。
