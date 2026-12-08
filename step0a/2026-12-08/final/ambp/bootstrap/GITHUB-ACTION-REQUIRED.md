# GitHub 保護與 Maker 身份｜已解除（2026-12-07）

## 已完成

| 項目 | 實際結果 |
|---|---|
| 公開 Repo | <https://github.com/shw097-team/PA-ASES> |
| main ruleset | `28904758` active：禁刪除、禁 force-push、需 PR，bypass 空 |
| `qualification` environment | `29804955229`：只允許 `main`，required reviewers 0 |
| 受保護 qualification | run `47739564906` success；receipt SHA-256 `a3a822cf…`；291 cases、known-bad 被拒、7 mutants 全拒 |
| 平台 attestation | 讀回 200；憑證綁 `environment:qualification`＋`refs/heads/main`＋commit `2949d492…`＋`github-hosted` |
| Maker 受限身份 | fine-grained PAT，只 `PA-ASES`、Contents/PR/Actions；admin 端點實測 403 |
| 隔離探針 | Maker 可 push/開 PR；探針分支已刪、PR 已關閉；管理員身分只在初始化使用 |

## 已否決

workflow 自填 `AMBP_ENVIRONMENT_PROTECTED`、以變數或同名 check 冒充保護、以 environment 存在或普通 CI 綠勾當 PASS。信任只認平台 attestation 憑證。

## 剩餘（非 GitHub）

B1 宿主面：Work/Chat 真能力探針尚未取得，見 [ACTION-REQUIRED](ACTION-REQUIRED.md)。GitHub 端已無待辦。

管理員螢幕控制授權已隨初始化完成終止；本次未撤銷任何共用憑證。
