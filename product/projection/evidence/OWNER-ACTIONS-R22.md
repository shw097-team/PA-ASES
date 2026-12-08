# OWNER ACTIONS（R22 現況）

Maker 已完成所有可在本機、無管理憑證下成立的工程與證據。以下每一項都需要 Owner／獨立權威或平台狀態改變；未完成前不得宣稱 PRODUCT_QUALIFIED → DELIVERED → CLOSED。

| # | 動作 | 為何只有 Owner 能做 | 完成判準 |
|---|---|---|---|
| 1 | 受保護升格（independent admin） | ruleset 28907936 無 bypass；Maker 不得停用或持有 admin secret | 新 trust-root、run success、`guard_public` PASS、`promotion_bindings` PASS（含 artifact bytes） |
| 2 | 下載 run 47958454241 的 `candidate-result` | artifact 下載需認證；本 session 未取得 | zip 放入 `evidence/promotion-226-r2/`；`promotion_bindings --artifact-zip` 31/31 |
| 3 | 推送交付分支 | 本機 git 無已存憑證（push 失敗） | `session-2026-12-07-product` 前進；PR #8 更新 |
| 4 | Chat／Work 私裝＋真功能觸發 | 只有 Owner 能登入該兩面 | 各面一次會產生實際輸出（PACK／read-only 執行），記 URL/回覆；`CHAT-WORK-INSTALL.json` 該筆加 `functional_evidence: true` |
| 5 | JQ 五維簽署（IV&V/Owner，非 Maker） | Maker 不得自核 | 依 `JQ-J5-PACKET.md` 簽 §5；`jq_packet_check` PASS 後提交 |
| 6 | OVE 配對試驗 | 需真人使用與固定授權觀察 | A／B-core／B-qualified 各 3 次、AMBP 12 指標；未量即 NOT_MEASURED |
| 7 | GACA environment reviewers | GitHub environment 設定屬管理面 | `promotion` environment 有指定 reviewers；升格路徑不再同帳號 |
| 8 | determinism CR 決策 | 需同時改受保護 harness 與產品 | 核准後依 `CHANGE-REQUEST-determinism-r21.md` 套用並重新資格 |

## 現況錨點

- 正式：226/291，run `47958454241`，trust-root `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd`
- tasks：0/12；slice audit 0/12 EXIT_READY
- JQ：NOT_PASS（OVE NOT_MEASURED；RCV/IAQA/GACA/EIFS PARTIAL）
- 工作副本已含未升格的新候選（啟動器修正、工具與文件）；本地 226/226 PASS，但不構成正式資格

## 完成第 1 項後 Maker 會做的事

dispatch、`guard_public`、`promotion_bindings`、`status_consistency`、更新 QUALIFICATION/PROMOTION 證據與交付文件；不重跑已有效案例、不改 expected、不自簽。
