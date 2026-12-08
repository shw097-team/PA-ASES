# PA-ASES STEP 0A 修補交付 · 採用／核驗摘要

日期：2026-12-08（Asia/Taipei）｜Mission：`PA-ASES-NATIVE-CONSTRUCTION`｜階段：STEP 0A（修補編制，非產品施工）

## 0. 判定

- 本次 STEP 0A：**PARTIAL** — 四類工件、核驗及本地候選 commit 已完成；公開上推待 Owner 對本次具體 payload 明示核准（自動審查已拒絕一次，未發生遠端寫入）。
- 原產品 Goal：**未完成**，保留 `PRODUCT_HOLD`；本次不宣告 `PRODUCT_QUALIFIED → DELIVERED → CLOSED`。
- 工件狀態：`PROPOSED`／待 Owner 明示採用；未核准的 AMBP 差量不啟用 `ACTIVE-TARGET`。
- 未開始 W1–W5 產品施工、未升格 trust-root、未改 Ruleset、未配置管理秘密。

## 1. 四類交付（候選位置）

| # | 工件 | 候選位置 | bytes | SHA-256 |
|---|---|---|---|---|
| ① | AMBP 必要原生差量候選 | `PA-ASES_AMBP\candidates\2026.12.08-STEP0A-r1\` | — | 見 §2 |
| ② | 施工控制包完整替換版 | `_construction\PA-ASES-NATIVE-CONSTRUCTION\STEP0A-REPAIR-2026-12-08\delivery\PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.1.md` | 28586 | `51675bc7aa7701cb4929531e3470dc3e946c248987fc6b55d28d962c1fe80520` |
| ③ | 唯一 GOAL | `_construction\PA-ASES-NATIVE-CONSTRUCTION\STEP0A-REPAIR-2026-12-08\delivery\PA-ASES_新SESSION_GOAL.md` | 1358 | `2acaa4b56a4961e2398986eafb1cffa5bb0de7c73c8d93604db137246d602703` |
| ④ | 續工薄 PROMPT | `_construction\PA-ASES-NATIVE-CONSTRUCTION\STEP0A-REPAIR-2026-12-08\delivery\PA-ASES_新SESSION_啟動薄PROMPT.md` | 2829 | `07ff336c66e06cb092cd280c83ed276295f821094f85ed3222a29e46c9b6d368` |

以上②–④本次先存於 `_construction\PA-ASES-NATIVE-CONSTRUCTION\STEP0A-REPAIR-2026-12-08\delivery\`；Owner 採用後建議放置於 `控制包 ＋ 薄 PROMPT\`（r2.1、GOAL、薄 PROMPT 同名）。本次未覆寫 active GOAL／薄 PROMPT／r2，r2.1 仍標 `待採用`。GOAL／薄 PROMPT 內的執行路徑已指向本 `delivery` 候選，故未搬移前也可安全試跑；搬移後以實際唯一 active 路徑為準。

**hash 範圍**：§1／§2 的 hash 是**私有交付原件**（含本機路徑，未去敏）。公開投影 `delivery\public\step0a-2026-12-08\` 已去敏，hash 不同且以該目錄 `SHA256SUMS.txt` 為準；Git bundle／patch 對應去敏 commit series（以 `git log -1` 為準）。兩者不是 byte-identical，這是「本地原件 vs 公開投影」的刻意分離，不是漂移。

## 2. AMBP 差量候選（PROPOSED，不啟用）

候選根：`PA-ASES_AMBP\candidates\2026.12.08-STEP0A-r1\`。內含：

- `openspec/changes/build-private-ase-stack/design.md`（A01–A08 設計索引）
- `blueprint/03-architecture-contracts.md`（A01／A02／A04／A05／A06／A08 展開）
- `blueprint/04-implementation-verification.md`（A03／A04／A06／A07 展開）
- `governance/CR-2026-12-08-STEP0A-r1.md`（候選 CR 與裁決表）
- `governance/STEP0A-DELTA.json`（原／新 hash、原分母、HOLD）
- `candidate.diff`（三檔 unified diff）

| 檔 | 原 bytes | 原 SHA-256 | 新 bytes | 新 SHA-256 |
|---|---:|---|---:|---|
| `openspec/changes/build-private-ase-stack/design.md` | 3635 | `9646c14ddf0293abe768d1bf2b8f94d0bb6746345a342cd2c9c23acef499226f` | 5674 | `a34e14557d8ea045fb7c1dbbac194705a945a67dd904d94d200a60be293de021` |
| `blueprint/03-architecture-contracts.md` | 32989 | `f15605ebd7c40cdfe0300d62bca4f2e66ab929230c6c6d8909e1dd74c6b272bf` | 39638 | `2cba3afce00bd029f6a33ef1b3b25b22f9188c81269f2a695e12960a729141a0` |
| `blueprint/04-implementation-verification.md` | 28349 | `b30ced4582137277418fad09ad4e25d19bcb720c2784b17be8b55a4b40bfdbd7` | 31205 | `3837fe4fcc5cf48f0e64ceeff59ba9b55a4e9f6f1bc8f766e5d1d9ad8846566a` |

候選 CR：`04b25624e7cc1ecfc8ab62fd20dfd8d074ad63b66d515f52622ac3621371ecb2`。

| ID | 裁決 | 受影響 REQ | 後續 |
|---|---|---|---|
| A01 | D：兩個生命週期／Native-first | REQ-003／006／009／011／024／025 | W2／W3 |
| A02 | D/I：Bundle 單一契約 | REQ-004／010／024／025 | W2／W3 |
| A03 | D/I：Native task route／真併行 | REQ-003／006／007／009／011／021／025 | W3 |
| A04 | I/D：input identity／effect state／資源 | REQ-006／007／009／014／015／025 | W2／W3 |
| A05 | E/I：信任、升格、required check | REQ-012／013／014／019／021／025 | W1；部署／升格 HOLD |
| A06 | D/I/E：同件 identity／226／65 | REQ-004／012／019／020／023／025 | W2／W4 |
| A07 | D/I/E：OVE／JQ／真自舉 | REQ-018／022／023／025／026；016／017 依適用 | W4／W5 |
| A08 | E：封裝／清冊／恢復權威 | REQ-020／019／012 | W0／W1；B2 READINESS HOLD |

**canonical spec 未改**：`7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`；27 REQ／156 scenarios／291 cases／291 bindings／12 slices 不變。若 W0 發現真行為矛盾，另開 CR。

## 3. 施工控制包 r2.1（CP01–CP08）

| CP | 套用位置 | 實際變更 |
|---|---|---|
| CP-R24-01 | 版本行、§2 | 版本 r2.1；R24 交接；W0 先對齊 STEP 0A 候選、停舊 Writer、保全、UNKNOWN 對帳；local.4 非強制回退 |
| CP-R24-02 | §3 W2／W3 | 真 Chat Compiler→Bundle→Native receiver；候選唯讀、施工 import 嚴格驗證；真新專案 native 任務 |
| CP-R24-03 | §3 表後、§4.1 | Sxx 不是通用 Builder；真 native 併行／worktree／整合回歸；子代理路由 Alpha/Beta/Gamma |
| CP-R24-04 | §4.1、§6 checkpoint | input identity／durable checkpoint／UNKNOWN reconcile／資源不擴權／同 RCA 兩策略 |
| CP-R24-05 | §3 W1、§4.3 | 28907936 是保護 `refs/heads/trust-root` 的 ruleset；main 歷史 ruleset 28904758；舊 promote.py 禁正式使用；可信 required check |
| CP-R24-06 | §5 | 65 案逐案消費；291 exact set；公開 manifest 逐 member 讀回；ADJUDICATION-BINDINGS 留本地 |
| CP-R24-07 | §3 W4／W5 | 原 O2D 9 runs／五段／12 指標；合格 vN 真入口 vN+1；BX01–10；S09/S10 分期 |
| CP-R24-08 | §6、附錄 | 先做解除真接縫的 READY；Owner 停點；R24 錨點；本次編制來源與限制 |

完整檔保留原六章、W0–W5、原安全／資源／退出條款；不是補丁拼貼。

## 4. 核驗（本次實際執行）

| 項目 | 結果 |
|---|---|
| 來源 hash | S `e9fd0b54…`、r2 `cb8e70b8…`、GOAL `98497cec…`、本次修補啟動薄 PROMPT（`PA-ASES_啟動修補薄PROMPT.md`）`a7b0d952…` 均與 S 附錄 A／原件相符 |
| AMBP canonical spec | `7e647814…`；27 REQ、156 scenarios、291 cases、291 bindings、12 slices |
| cases exact set | 291／291；`cases.tsv` 與 `b2/exact-set.tsv` case_id 集合相等 |
| OpenSpec | 2.0.0；local.4 完整 change PASS；將候選 `design.md` 套入完整 change 副本後亦 PASS（候選目錄單獨不是完整 change） |
| b2 manifest | 51／52 members 相符；`b2/READINESS.md` 實際 3658 bytes／`b305fcff…`，manifest 宣告 3595 bytes／`b0790608…` |
| ACTIVE-TARGET | `pb=BOOTSTRAP_READY` 與 `ACTIVE-TARGET.md` `PRE_BOOTSTRAP_HOLD` 不一致；已記錄，未改 |
| diff／placeholder／secret scan | 三檔 diff 已產；未見 TODO／TBD／PLACEHOLDER；未見 token pattern |
| 產品測試 | **未執行**；本階段只做文件／結構核驗，不報產品 PASS |

## 5. 未決／HOLD（需 W0／W1 或 Owner）

1. **A05 正式治理**：獨立管理面、`pa-ase/qualified` Required Check、精確 subject/run/attestation、正式升格；Maker 不自核、不讀管理秘密。
2. **A08 B2 清冊**：`b2/READINESS.md` 3595→3658 的真差量語義、原凍結、批准與受影響簽證；未證前正式相依 HOLD。
3. **ACTIVE-TARGET 指標不一致**：`pb=BOOTSTRAP_READY` vs `PRE_BOOTSTRAP_HOLD`；以 approval／grant／實證為準，於 W0 校正。
4. **AMBP 正式落盤**：候選 CR 尚未核准；W0 由唯一 Writer 按原 CR／ADR 合法落盤及再准入，不直接改 canonical spec。
5. **Owner 採用**：本摘要與四類工件需 Owner 明示採用；未採用前不啟動 W0 後產品效果。

## 6. 回復

- 原件備份：`_construction\PA-ASES-NATIVE-CONSTRUCTION\STEP0A-REPAIR-2026-12-08\originals\`（r2、舊 GOAL、舊薄 PROMPT，byte-exact）。
- AMBP 原件：`PA-ASES_AMBP\revisions\2026.12.05-local.4\` 未修改；候選另存 `PA-ASES_AMBP\candidates\2026.12.08-STEP0A-r1\`。
- 本次未覆寫 active GOAL／薄 PROMPT／r2，故無需回復；若 Owner 採用後要退回，以 `originals\` 的 byte-exact 備份覆回 `控制包 ＋ 薄 PROMPT\` 三個檔名即可。不影響 local.4、ACTIVE-TARGET 或 Git 歷史。
- 若已正式落盤 AMBP 差量，依原 CR／rollback 回復，不直接覆寫 `ACTIVE-TARGET`。

## 7. Git／公開上推

| 項目 | 實際值 |
|---|---|
| 本地候選分支 | `step0a/repair-2026-12-08` |
| 本地 deliverable commit | `7d87efa`（`STEP0A: AMBP contract delta candidates, r2.1 control pack, GOAL and thin prompt`） |
| 本地分支 head | 以本地 `git log -1` 為準（deliverable commit `7d87efa`；其後為 push HOLD 與 review 修正） |
| 分支基礎 | `origin/main` `4652d8dd7031fcf6ce9c62fa814868107aa91444` |
| 遠端狀態 | **未推送**；本次 push 被執行環境自動審查拒絕（敏感外部上傳需 Owner 對本次具體 payload 明示核准），未建立遠端分支、未改 main／trust-root |
| 可推送備份 | `delivery\step0a-2026-12-08.bundle`、`delivery\public-patch\0001-step0a.patch` |

公開範圍：本次文件、diff、核驗摘要及可公開證據；不含管理秘密、私料、holdout、`ADJUDICATION-BINDINGS-R24.json` 或原 ZIP bytes。公開投影已將本機憑證路徑去敏為 `<R>`／`<LOCAL-CREDENTIAL-STORE>`。

下一合法動作：Owner 明示核准本次公開 payload 後，以 Maker 認證執行
`git push origin step0a/repair-2026-12-08`，再讀回 branch head、commit 與檔案 hash；未完成前不報 `PUSHED`。

## 8. 下一步

1. Owner 核閱本摘要、四類工件及實際 hash；必要時指定檔案位置／命名。
2. Owner 明示核准公開推送（或自行以 bundle／patch 推送）並明示採用 STEP 0A 成果及限域續工委派。
3. 新 Native Session 使用 `PA-ASES_新SESSION_GOAL.md` 與新版薄 PROMPT 進 W0（STEP 0B）：停舊 Writer、保全、真權威／grant／UNKNOWN 對帳、AMBP 差量合法落盤。
4. W0 完成後才按 r2.1 W1–W5 續工；未達原產品條件前不宣告 CLOSED。

---

來源 SHA-256：S `e9fd0b54e96279f6936469f25afe793df4976041567910f121ec6ce5e4c6503d`、r2 `cb8e70b8b877156a1d39421845333fcfbd9637d63bff9cf4b8c029ca0f23b2fb`、舊 GOAL `98497cecbe1d8eaa7880a0d1822e2140a2786126a52165400d7b5e2e570d459c`、舊薄 PROMPT `a96dd1de454e28677aab5a57939bf02f33e59ae13ea6d269a2e23b81302dfad1`。
