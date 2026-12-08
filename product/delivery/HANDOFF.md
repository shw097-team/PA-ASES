# HANDOFF — 下一 SESSION 續行（R20）

## 1. 權威現況

| 項 | 值 |
|---|---|
| 正式 verdict | 226/291（run 47958454241，228 checks = 226 + 2） |
| trust-root | `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd` |
| 產品候選 | `79850e1ecb96fc270e0a7a1943a74a8954001c34`（session-2026-12-07-flat-v33） |
| 交付分支 | `session-2026-12-07-product` |
| 主線 | `main` @ `4652d8d`（tasks 9/12 勾選，**與工作副本 0/12 不一致**） |
| ruleset | 28907936 `active`、bypass `[]` |
| JQ | 五維合取 NOT_PASS |
| tasks.md | 0/12；slice audit 0/12 EXIT_READY |

## 2. 檔案位置

- 施工根：`C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION`
- 本 session 工作區：`C:\Users\user\Documents\Codex\2026-12-08\pa-ases-session-prompt\work`
  - `repro-226-r20/`（本次 226 案 raw + summary）
  - `delivery-tools/`（v2 工具與 18 個測試）
- 受保護樹 clone：`C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo`

## 3. 先跑這三個（唯讀）

```powershell
python delivery/tools/guard_public.py --repo shw097-team/PA-ASES `
  --expect-sha fb7c1a6c18c3cd5935067404e375d32cc0eecdbd --run 47958454241 --expect-attempt 1
python delivery/tools/status_consistency.py --root delivery `
  --adjudication ../evidence/REMAINING-ADJUDICATION.json `
  --qualification ../evidence/QUALIFICATION-B7-FORMAL-226-R2.json `
  --receipt ../evidence/PROMOTION-RECEIPT-226-R2.json `
  --manifest ../evidence/promotion-226-r2/RESULT-MANIFEST.json
python -m pytest -q delivery/tools/tests
```

## 4. 下一批 READY（不需管理憑證）

1. **artifact 補鏈**：取得 run artifact 的 zip（Owner 授權下載或公開上傳），
   讓 `promotion_bindings.py --artifact-zip` 完成 31/31。
2. **main tasks.md 對齊**：以交付分支的 0/12 為真實狀態，準備 doc-only PR；
   或在補齊 slice 退出證據後再勾。
3. **HUMAN_REQUIRED 分離**：15 案中可機械化者（PB-G01 bytes/version、
   PB-G03 處置、PB-G05 provenance）先產出審計包，裁決仍留給獨立身分。
4. **Codex 宿主**：install/trigger 已證；Chat/Work 需 Owner 實機。

## 5. 升格

見 `ACTION-REQUIRED-promotion.md`；Owner 完成一次性管理面後，主控只做
dispatch、guard、bindings、status 與文件更新。

## 6. 紅線

- 不縮 291 分母、不放寬 expected、不以案例數代替 slice 退出。
- 不用 admin PAT、不宣稱 F1 已解、不把 PARTIAL 寫成 PASS。

## 發佈狀態（R20）
- 本輪已在本機 checkpoint commit（product repo 與公開 clone 的 branch session-2026-12-07-product；以 `git log -1` 讀回）。
- `git push` 未完成：本機 git 無已存憑證（`fatal: unable to get password from user`）；
  依政策未讀取 Maker 憑證檔。Owner 可用既有 Maker 流程推送 PR #8，或授權後由主控推送。
- 推送前已掃描：無 token/secret 字串。

## 7. R21 交付物
- JQ-J5-PACKET.md：修正 215→226、錯誤 manifest/trust-root 值、workflow hash 與簽署模板；加入 R20/R21 驗證與 artifact bytes 限制。
- CHANGE-REQUEST-determinism-r21.md：digest 可重建 CR（本地以修正 harness 驗證 226/226，未套用）。

## 8. R22 驗證工具
- delivery/tools/jq_packet_check.py：JQ 簽署包 17 項綁定（已 PASS）。
- delivery/tools/dossier_check.py：65 案 dossier 與裁決/manifest/引用檔案一致（已 PASS 10/10）。
- 交付工具測試合計 36 passed。

- delivery/tools/provenance_check.py：runtime stdlib-only 與 LICENSE/NOTICE 綁定（已 PASS 7/7）。
