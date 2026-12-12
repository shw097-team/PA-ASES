# Trust boundary（2026-12-12 live 讀回）

## Refs 與 rulesets

- `main`：ruleset `28904758` active（deletion、non-fast-forward、
  pull_request；0 required approvals；allowed merge methods：
  merge／squash／rebase；另有
  `require_extra_approval_for_unattributed_changes=true`）。
- `trust-root`：ruleset `28907936` active（deletion、non-fast-forward、
  update；empty bypass）。
- 直接 PATCH `main` 會被拒；變更必須走 PR。

## 本次 main 升格

- Owner 2026-12-12 明示授權：把本 session（R57–R60）完成的新版升格為主用，
  並整理 main 與分支。
- 升格以 PR 完成，不 force-push、不改 ruleset、不改 trust-root。
- 這是 **main-use 工程交付**，不是 `PRODUCT_QUALIFIED`；J5 與正式
  promotion 仍是外部未取得項。

## 身分與隔離

- Maker token（`shw097`）仍具 `admin=true`、`maintain=true`、`push=true`；
  不是技術隔離。
- 因此：Maker 不得用於 ruleset／environment／secret 變更，也不得自簽
  正式資格。本次 main 合併是 Owner 明示授權的 repo 衛生／主用升格，
  不是獨立 promotion。
- 受保護 workflow 的 `trust_state=GITHUB_HOSTED_UNPROTECTED`、
  `protected_context=false` 照實保留。

## 證據與拒絕

- 信任證據是平台 attestation certificate（environment binding + workflow
  ref）與 DSSE；不以 workflow 旗標或 receipt 自稱代替。
- 缺 attestation、digest 不符、readback 失敗一律 HOLD。
- 保護不降級、不 force-push、不繞過平台拒絕。
- 歷史 FAIL／HOLD 不改判。

## 正式 promotion

正式 promotion 仍只能由真正隔離、有權的管理面，對已受保護 PASS 的精確
subject 執行；Owner 本次授權不改變這一點。
