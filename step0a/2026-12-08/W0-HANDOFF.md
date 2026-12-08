# PA-ASES STEP 0A → W0 接管手冊

日期：2026-12-08（Asia/Taipei）｜Mission：`PA-ASES-NATIVE-CONSTRUCTION`｜階段：STEP 0B／W0

## 0. 目前狀態

- STEP 0A：**PARTIAL**。四類工件、核驗、獨立反查與本地候選 commit 已完成；公開推送待 Owner 明示核准，尚未發生遠端寫入。
- 原產品 Goal：**未完成**；`PRODUCT_HOLD` 保留，本次不宣告 `PRODUCT_QUALIFIED → DELIVERED → CLOSED`。
- AMBP 候選：`PROPOSED`；canonical spec、`ACTIVE-TARGET`、原 ZIP／manifest／approval／grant 均未修改。
- 施工控制包 r2.1、GOAL、薄 PROMPT：候選，尚未覆寫 active。

## 1. W0 必讀（按順序）

1. `R\PA-ASES_AMBP\ACTIVE-TARGET.json`、`ACTIVE-TARGET.md`、`governance\approval.json`、`grant.json`。
2. `R\PA-ASES_AMBP\revisions\2026.12.05-local.4\BOOTSTRAP-START.md`、`MASTER-BLUEPRINT.md`、`openspec\changes\build-private-ase-stack\`。
3. `M\RESUME.md`、`M\evidence\SESSION-REPORT-R24.md`、`M\delivery\HANDOFF.md`、`M\evidence\CLOSEOUT-R24.md`。
4. 本 STEP 0A 交付：`M\STEP0A-REPAIR-2026-12-08\delivery\ADOPTION-SUMMARY.md`、`W0-HANDOFF.md`、`VERIFICATION.json`。
5. AMBP 候選：`R\PA-ASES_AMBP\candidates\2026.12.08-STEP0A-r1\governance\CR-2026-12-08-STEP0A-r1.md`、`STEP0A-DELTA.json`、`candidate.diff`。

## 2. W0 執行順序

1. **停舊 Writer**：確認沒有第二個主控在寫共享 spec／tasks；未停前只讀。
2. **保全**：記錄 `git status --short --branch`、HEAD、tree、dirty／untracked、未推 commit；先 copy／hash／讀回，不 `reset`、不 `clean`、不刪原始 raw。
3. **資源與授權**：核實際 grant、期限、剩餘、可強制性、平台上限、同 RCA 已用策略數；不重置帳戶配額。
4. **UNKNOWN 對帳**：已可能發生外部效果者先向權威 receiver 查 key／receipt，不盲重送。
5. **讀真權威**：ACTIVE-TARGET → 核准 revision → approval／grant → 唯一 working change。
6. **處理已知不一致**：
   - `ACTIVE-TARGET.json` `pb=BOOTSTRAP_READY` vs `ACTIVE-TARGET.md` `PRE_BOOTSTRAP_HOLD`：以 approval／grant／實際證據為準，記 finding，不直接改指標。
   - `b2/manifest.json` 51／52；`b2/READINESS.md` 實際 3658／`b305fcff…` vs 宣告 3595／`b0790608…`：先查真差量、原凍結、批准與受影響簽證，不重算 hash 宣告閉合。
7. **AMBP 差量落盤**：Owner／原 CR 流程核准後，由唯一 OpenSpec Writer 將 A01–A08 候選整合進 working change 的 `design.md`、PACK03、PACK04；不改 canonical `spec.md`、不改原 REQ／scenario／expected／cases。若發現真行為矛盾，停該項並另開實質 CR。
8. **重驗受影響責任**：OpenSpec `validate --strict`、原 291 exact set、phase-case bindings、manifest／引用、受影響 cases；原分母與 expected 不變。
9. **更新既有 RESUME／HANDOFF**：只記實際狀態、grant、writer、raw／run／attempt、UNKNOWN、LKG、下一 READY；不建第二 tracker。
10. **進 W1–W5**：W0 不要求 B7、JQ 或全部 65 案先閉合；局部 HOLD 不阻無相依 READY。

## 3. 本次 HOLD

| ID | 內容 | 解除條件 |
|---|---|---|
| PUSH | 公開推送未發生 | Owner 明示核准本次具體去敏 payload；見 `ACTION-REQUIRED-public-push.md` |
| A05 | 正式升格／`pa-ase/qualified` required check／獨立管理面 | 隔離有權管理面、精確 subject/run/attestation、保護持續 |
| A08 | `b2/READINESS.md` manifest mismatch | 真差量語義、原凍結、批准、受影響簽證 |
| TARGET | ACTIVE-TARGET pb 指標不一致 | W0 以 approval／grant／實證校正並記錄 |

## 4. 禁止事項

- 不以本候選文件直接改 `ACTIVE-TARGET`、canonical spec、原 ZIP、approval／grant、Ruleset 或 trust-root。
- 不以 Maker 身份讀取／代用管理憑證；不執行舊 `OWNER-ACTIONS-R24` 或 `promote.py` 停保護路徑。
- 不把 `product-thin PASS`、CI SUCCESS、本地重跑或本 STEP 0A 核驗當產品資格。
- 不降低 291 分母、JQ 五維、D01–D18、BX01–10 或原 expected。
- 不在未經 Owner 明示核准前公開推送本 payload，也不以繞道方式重試已被拒絕的推送。

## 5. 關鍵位置與 hash

| 工件 | 位置 | SHA-256 |
|---|---|---|
| 控制包 r2.1 | `M\STEP0A-REPAIR-2026-12-08\delivery\PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.1.md` | `51675bc7…` |
| GOAL | 同 `delivery\PA-ASES_新SESSION_GOAL.md` | `2acaa4b5…` |
| 薄 PROMPT | 同 `delivery\PA-ASES_新SESSION_啟動薄PROMPT.md` | `07ff336c…` |
| AMBP 候選 | `R\PA-ASES_AMBP\candidates\2026.12.08-STEP0A-r1\` | 見 `STEP0A-DELTA.json` |
| 本地分支 | `step0a/repair-2026-12-08` @ `f021acc4b645fc5aa7c75620da1581323157591c` | bundle／patch 於 `delivery\` |

完整證據：`delivery\VERIFICATION.json`、`delivery\ADOPTION-SUMMARY.md`、`delivery\PUBLIC-PUSH-STATUS.md`。
