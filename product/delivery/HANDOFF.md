# HANDOFF — 下一 SESSION 續行

## 1. 權威現況
| 項 | 值 |
|---|---|
| 正式 verdict | 226/291（run `47958454241`，228/228 checks） |
| trust-root | `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd` |
| 產品候選 | `79850e1ecb96fc270e0a7a1943a74a8954001c34`（session-2026-12-07-flat-v33） |
| 交付分支 | `session-2026-12-07-product` |
| 主線 | `main` @ `4652d8d` |
| ruleset | 28907936，須維持 `active` |
| JQ | 五維合取 NOT_PASS |

## 2. 檔案位置
- 施工根：`C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION`
  - `product/`（產品源，與候選一致）、`evidence/`（promotion-*、QUALIFICATION、receipt、GUARD、BINDINGS、JQ-5D、D10、AUDIT）
  - `_archive/session-2026-12-07-local-runs/`（legacy 執行樹，已移出 active evidence）
- 本 session 工作區：`C:\Users\user\Documents\Codex\2026-12-07\56\work`
  - `trustroot/repo`（受保護樹 clone）、`pub-b5`（交付分支 clone）、`product/`（鏡像）、`probe/`（腳本＋session-scripts）、`cand-tree-v33-lf`＋`repro-v33`（最後一次本機重現）

## 3. 續行檢查（先跑再動手）
1. `python b2/promotion/guard.py --repo shw097-team/PA-ASES --expect-sha fb7c1a6c18c3cd5935067404e375d32cc0eecdbd --run 47958454241` → PASS
2. `python product/delivery/tools/promotion_bindings.py --repo shw097-team/PA-ASES --run 47958454241 --trust-root fb7c1a6c18c3cd5935067404e375d32cc0eecdbd --target-tree <trust-root checkout>` → PASS（18 項）
3. `python product/delivery/tools/status_consistency.py ...` → CONSISTENT
4. 本機重現：`python trustroot/repo/qualification/product/harness.py --subject cand-tree-v33-lf --out repro-x --oracle trustroot/repo/qualification/product/oracle.json`（需 LF 正規化、loopback 權限）

## 4. 續行工作（依阻斷別）
- **真宿主**：SRC05:T10、SRC06:T-SURFACE、CTRL01:PB-G04、G03、G06、AC04。
- **Owner 見證**：SRC04:T07/T22/T27?（T27 已收）— 見 CLOSED-CHECKLIST §2。
- **獨立裁決**：SRC06:G-INDEPENDENCE、G-EVIDENCE、T-INDEP、CTRL01:PB-G02、G-INTENT、G05… 見 §4。
- **聚合**：SRC05:G3／G8（需全部 domain AC）。
- **OVE**：B0 baseline 與 A/B/C 三回合十二指標；A 組需真人使用。
- **GACA**：獨立 admin 身分＋environment reviewers；令牌輪替。

## 5. 升格流程（若需再升格）
`promote.py`（已強化：bootstrap gate、run/event 綁定、post-run 讀回）或手動：
1. 在 `tr-*` 分支建 commit（CR＋MANIFEST）
2. `promote-manual.ps1 -Target <sha> -Candidate <sha>`（停 ruleset→push→恢復→dispatch）
3. 等 run 全 success → 下載 candidate-result → 驗 226+N／228+2N checks
4. `guard.py` → receipt → 更新 evidence／docs → 推交付分支

## 6. 紅線
- 不得縮 291 分母、放寬 expected、偽造證據、Maker 自核正式 Oracle、長期停用 ruleset。
- 不得把 Maker 與 admin 同一帳號宣稱為獨立信任邊界（F1）。
- 秘密不得上傳；`promotion` environment secret 仍未配置（僅影響未來全自動升格）。
