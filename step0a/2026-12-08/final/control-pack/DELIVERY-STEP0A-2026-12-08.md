# PA-ASES STEP 0A 正式落盤交付摘要

日期：2026-12-08（Asia/Taipei）｜Mission：`PA-ASES-NATIVE-CONSTRUCTION`

## 1. 完成狀態

T1–T6 已執行；本次修補不再把 AMBP 正式落盤延後至 W0。

| 任務 | 狀態 |
|---|---|
| T1 修正修補方案／執行包 | DONE |
| T2 保全 AMBP 並完成 A01–A08 | DONE |
| T3 新版 AMBP 正式落盤／主用更新 | DONE |
| T4 同步施工控制文件 | DONE（r3／GOAL／薄 PROMPT） |
| T5 實際核驗施工讀取與恢復 | DONE（READPATH-VERIFICATION all_pass） |
| T6 交付／公開上推／接續準備 | 進行中（本地 DONE；公開上推見 §7） |

## 2. 新主用 AMBP

| 項目 | 值 |
|---|---|
| revision | `2026.12.08-local.5-step0a` |
| root pointer | `PA-ASES_AMBP\ACTIVE-TARGET.json` |
| canonical spec | `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`（未變） |
| 分母 | 27 REQ／156 scenarios／291 cases／291 bindings／12 slices |
| manifest | 158／158 members；payload hash 已重算；OpenSpec strict PASS |
| manifest SHA-256 | `1eb4066d13171472c2d44f8366bcf46d7956e2efaf8573473d28d6472c8321e6` |
| 舊主用 | `revisions\_archive\2026.12.05-local.4` |
| 全量備份 | `_backups\PA-ASES_AMBP_pre-2026.12.08-step0a-2001` |
| 舊 root 投影 | `PA-ASES_AMBP\_archive\root-pre-local.5-2026.12.08` |

## 3. 控制文件

| 文件 | 狀態 | SHA-256 |
|---|---|---|
| 施工控制包 r3 | active | `bbbde6b99f2290a6ce99257e0136de4b985c41566db46f3f25a8a58f91538425` |
| GOAL | 原文充分，保留 | `099ba035c86140951e1d2855fcd71e03e9474c67a07a1c9185b18e5227b0cb7b` |
| 薄 PROMPT | 已同步 r3／local.5 | `a7158229b12d4e5456be537aa84d29eb01aba37b76a78dba4e878264f6a851d9` |

## 4. 讀取路徑核驗

`READPATH-VERIFICATION.json`：`all_pass=true`。

已驗證：

- root `ACTIVE-TARGET.json` → `2026.12.08-local.5-step0a`
- root 投影 `design.md`／PACK03／PACK04／manifest 與 revision 同 hash
- 舊 `2026.12.05-local.4` 只在 `revisions\_archive`
- manifest 158／158、payload hash、canonical spec、27／156／291
- 薄 PROMPT → r3；GOAL → active 薄 PROMPT；ACTIVE-CONTROL-PACK → r3

## 5. 回復

- 指標備份：`_backups\PA-ASES_AMBP_pre-local.5-2026.12.08\ACTIVE-TARGET.json`
- 舊 revision：`revisions\_archive\2026.12.05-local.4`
- 全量備份：`_backups\PA-ASES_AMBP_pre-2026.12.08-step0a-2001`
- 控制文件備份：`_backups\PA-ASES_control-pre-strategy-2026.12.08`、`_backups\PA-ASES_control-pre-r3-2026.12.08`

## 6. 邊界

- 未改 canonical spec、原 ZIP、approval 歷史、Ruleset 或 trust-root。
- 未啟動 W1–W5 產品施工。
- 產品仍 `PRODUCT_HOLD`；未宣告 `PRODUCT_QUALIFIED / DELIVERED / CLOSED`。

## 7. 公開上推

已推送至 `https://github.com/shw097-team/PA-ASES` 的 `step0a/repair-2026-12-08`。功能包 commit `612e4d5`；遠端 clone 逐檔核對 AMBP manifest **158／158**，無 MISSING／hash mismatch。`main`／`trust-root` 未變。後續 docs-only 狀態 commit 可能使 head 前進，以 `git log -1` 為準。
