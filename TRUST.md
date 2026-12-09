# Trust boundary（2026-12-09 live 讀回）

- Trust root：`refs/heads/trust-root`，ruleset `28907936`（deletion／non-fast-forward／update 限制，**empty bypass**）。
- Main：ruleset `28904758` active（deletion／non-fast-forward／pull_request；目前**沒有** required status check、bypass empty）。直接 PATCH ref 會被拒，升格必須走 PR 合併。
- Environment：`qualification` 只從 `trust-root` 部署；任何新 bypass／權限／環境設定須 Owner 明示批准與實測。
- **Maker 隔離未成立**：2026-12-09 以 `maker_identity_check.py` 對 live API 讀回，Maker token `shw097` 為 `admin=true`、`maintain=true`、`push=true`。因此 Maker **不得**用於 ruleset／environment／secret 變更或正式升格。
- 歷史文件曾記錄 Maker 對 ruleset／workflow 變更得到 403；那是過去時點的量測，**不能**用來證明現在的隔離。現行判定以 live `permissions` 與規則讀回為準。
- `pa-ase/qualified` 尚未部署或列入 required check；部署件與 hardening patch 在 `delivery/workflows/`，須先套用並完成負測。
- 信任證據是平台 attestation certificate（environment binding + workflow ref）與 DSSE 簽章；不以 workflow 內旗標或 receipt 自稱代替。
- 任何缺 attestation、digest 不符或讀回失敗都是 HOLD；保護不降級、不 force-push。

正式 promotion 只能由真正隔離且有權的管理面，使用固定可信程式，對已受保護 PASS 的精確 subject 執行；Maker、子代理、兩個 PAT 或書面預授權都不等於技術隔離。
