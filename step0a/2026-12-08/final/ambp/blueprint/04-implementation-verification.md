# PACK 04 · Implementation, Verification & Delivery Pack

PA-ASES_AMBP · 2026.12.05-local.4 · 設計候選，不是施工授權。

## 04.1 Implementation roadmap

PB0–2 沿用有效來源、工具及能力證據；PB1 由有權保護方事前確立並凍結 PB required set／expected／保護方式，PB4 才對同件固定分母校準和獨立判定。PB1 無正式保護仍可內部檢查，正式 PB 保 HOLD；產品 B2 另凍產品集合，不拿 PB 校準代替；PB3 本次編制；PB4 是獨立 readiness，PB5 保留單一主控的同根收件/readback，本任務不新增同 scope 簽核。B1 核對真目標，B2 凍結與校準，B3 走第一條真 E2E，B4 完成 S01–11、完整 PoC0、適用 PoC1/2、必要併行及配對比較，B5 用合格自身做下一版，B6 clean rebuild/退出，B7 私裝交付與結案，B8 Hermes 另案。唯一可勾選的未來施工來源是 [原生切片任務](../openspec/changes/build-private-ase-stack/tasks.md)，本次不勾。


| 波次 | 入站、實際工作和出站（本次都不執行） |
|---|---|
| PB0–2 | 核來源/能力/核准工具；同 subject/host/scope 有效 Seed 才沿用。PB2／B1 先判是否實際缺必要工具、是否有合法等效備援；僅在確缺、無等效且目標宿主有該明示實權時，由目標 Host Agent 執行最小補裝，記 lock、實際觸發/效果及卸載還原。缺權不裝而限域 HOLD；本輪沒有補裝授權。 |
| PB3 | 編制 AMBP 四 PACK/唯一 spec、候選 case 與可讀回；不代表核准、保護或安裝。 |
| PB4–5 | PB4 核 source/intent、信任邊界、實際目標預檢與 readiness；PB5 以同根同版恢復入口承接；沒有真正的接手事件不填已移交。 |
| B1 | 先讀實際目標/授權及 host probes；閉 PB-G04/06/09，留 B1 receipt 與回復。非 ready 只能做合法預檢。 |
| B2 | 用核准 target 建 spine、入口/四技能、DAG、case exact set；在 Maker 不可寫的保護環境凍 fixture/expected/holdout，known good/bad 及 actual deny；B2 校準不是 S06 產品實作，也不是 S09 產品 verdict。 |
| B3 | 合成筆記真私人安裝／Chat 兩輪+附件→四 PACK→實體 bundle→Work/Codex 真接收→原生改動/運行→預埋缺陷 RED→根因/修補→獨立相同 Oracle GREEN→中文操作/持久化/復原。只判薄 scope，無 Chat 私裝則限定備援而 Chat 接縫 HOLD。 |
| B4 | 沿同 B3 成品做 S01–11，完整 PoC0 50 例與真 UI；凍結範圍內各自 PoC1/2、native 併行、合併、修補、中斷/安全恢復，配對比較只是其中一項。完整適用案例/硬門檻閉合才有 scoped vN。 |
| B5 / B6 | B5 由合格 vN 真入口做 vN+1 及獨立驗收；B6 移除 Seed 臨時接線，永久依賴 pin、不借快取，乾淨實跑/私裝/回退與 BX01–10。 |
| B7 / B8 | B7 依 D01–18 同版真私裝、繁中可用、完整 G/AC/JQ、復原及閉合；B8 Hermes 另外 scope/權限，不是本版產品。 |

| slice | 入口／工作 → 應觀察的出口 | 退路 |
|---|---|---|
| S01 | B2/source manifest→雙向來源 exact set；SRC04:T01–03、AC01/02 拒缺件、錯配、舊裁決 | 留舊 trace，標受影響 HOLD |
| S02 | S01→以同原話做 DISCOVERY/COMPILE/REVISE；REQ-024，REVISE 獨立讀回舊版、新版及受影響變更 | 保留 legacy 版本，不清除原候選 |
| S03 | S02/bundle→locators/schema/path/roundtrip/實際 readback（REQ-004/020、AC05/06） | 拒匯零寫入，原 baseline 不變 |
| S04 | B2/各真宿主→可用探針/私裝/trigger/卸載（REQ-003/021、AC03/04） | 僅留合法降級及各 host 缺口 |
| S05 | S03/S04→一 native DAG、授權/資源、同基座免做與效果未證要做的雙例（REQ-006–009/011、AC07/13） | checkpoint + 問權威，不從頭 |
| S06 | S03+protected B2→DSVT/B3 thin/B4 full PoC0，按 scope 各自 Q/S（REQ-016/017/026，T09/10 不是完整分母） | 候選 fixture 隔離，保 raw 和原 Oracle |
| S07 | S05/S06→兩獨立 write scopes、真 native parallel、實際合併和集成回歸（AC08） | 衝突還原 merge 基點、保所有結果；降級串行不判 AC08 |
| S08 | S05/S06→真預埋失敗、根因、同題修補、RED/GREEN（AC09） | 不新增未授權 effects；每根因最多兩策略 |
| S09 | S06+B2 trust→同 subject raw、分母、Oracle、runner、身份與可信判定（REQ-012、AC10/11） | reject/stale 等保原判，不改期望 |
| S10 | S08/S09 同版→真私人交付/繁中/版本讀回（REQ-001/005、AC16/17、SRC04:T30） | 保未通過 scope，回 LKG |
| S11 | S05/S08/S09→中斷前中後、主控重啟、效果與餘額讀回（REQ-007/015、AC12/18、T30 rollback） | UNKNOWN 停該 effect，按隔離還原 |
| S12 | S01–11 全依賴、合格 vN→B5/B6 真自舉與乾淨重裝（REQ-023、BX01–10、AC14/15） | 退 vN 並保原候選/失敗證據 |

切片只對應同樹唯一 native tasks；上表是出口說明而非第二個清單。任一落點不等正式可執行權限。直接使用 [phase-case bindings](../acceptance/phase-case-bindings.tsv) 定位個案。

**短路徑權威落點**（`→` 右側不可回饋成前置）：PB0–PB3 當輪候選 → PB4 受保護 readiness；PB4 必需證據除目標外已齊時，PB5 是同一主控的可恢復入口、B1 限定探針可補目標 → PB4/B1 同時閉合 → B2 `freeze + calibration` → B3 既有切片薄貢獻及真病灶修正 → B4 S01–11 全 scope 原始用例 → B5 合格 vN → B6 真空重建 / BX → B7 final per-host / D01–18。沒有正式保護證明時 B2/B3 不 ready；沒有必要前置差量就不重跑有效 Seed。B2 的正負校準測試不等待 S06/S09 產品、B3 薄 scope 不要求完整 B4。

**里程碑與兩種收據**：`SRC05:AC-011` 將接線、可用與完整目標分成可裁決的三種證據，不把薄鏈當收件。S09 的隔離安裝、使用、還原及獨立同件裁決屬驗收輸入；S10 在實際正式 grant 成立後交付才消費真收件。`SRC05:G8`／`CTRL01:G06` 的 `S09_PREQUAL` 與 `S10_POSTDELIVERY` 不是兩個 gates，也不能彼此代替；完成前段不得自報已交付或結案，缺後段不倒作前段的先決。詳見 [phase-case bindings](../acceptance/phase-case-bindings.tsv) 和 [唯一規格](../openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md)。

**Research-only/Micro 的界線。** Research-only 只作來源研究與候選設計，不安裝 SDD CLI、不觸發實作/交付權限；Micro 可走 Lite，但不得全量重編。Standard 用 Standard；Complex/AI-Native/Quant/Semantic 依 Assured 增量，AI/領域 gate 各自合取。任何 profile 名稱都不得替代真能力 probe。

## 04.2 Native E2E Harness

OC 指明當輪成果、來源、非目標與預期；EC 限定真正可操作範圍、資源、重試與讀回。用當前宿主唯一 Plan/Task，先選依賴已滿足之項，研究→實作→真測→定位→改變策略→受影響重驗。實作失敗、授權撤回或時間到時寫下最後可信效果、該次失敗、未決與餘額；不另設背景排程。

native Plan 只取同件已授權、真依賴滿足、write_scope 明確、具可觀測退出的 READY project tasks；實際主控獨寫共享 spec/tasks。固定 Sxx 僅其明示操作可用；TaskRef 未能映射真 native task/capability，拒絕該責任，不以假 handler 或傳入文字中的 host status 當實測。可分離工作才派原生 subagent/worktree；用同一時鐘來源的實際重疊 run、互不越權的 write scopes、各自 commit、整合與回歸驗 S07/AC08；順序腳本或同一 agent 分時不當真併行。缺必要宿主能力限定該 host／責任，標 LIMITED/HOST_UNVERIFIED，不借鄰面。


OC 先記 outcome、source/scope、例外、判定及非目標；EC 記真 grant、root、版本/依賴、安全、配額/時間/成本/兩策略重試及可觀測副作用。`before` 檢查 Ready DAG 與 last trusted effect，選唯一 native Goal 或 Plan/Task。實作按最薄改動，有可重現失敗先固定輸入和 RED；研究只查已允許表面，修補同 RCA 不重複策略，合併後讀實效和受影響 regressions。每次 attempt 記 reason/start/elapsed/raw/cost/remaining；不能確定填 UNKNOWN 不補零。逾期/中斷/撤回/配額/無進展第一步阻新效果，記 scope checkpoint（run id、版本、上次觀測、餘額、未解阻斷）。續行先核實目前 effect 和原餘額，再做合法未完；背景休眠或 quota 不得保證完成。

**Grader 假陽性即 gate HOLD。** known-bad 或植入缺陷被放過、或 known-good 被無故拒絕時，整個相關 gate HOLD，保留 grader/raw/變異；不得只把單一 case 記 FAIL 後讓其他 PASS 聚合。修 grader/Oracle 要另版並重校準，未重校準不得發資格。

## 04.3 Spec-to-Test + DSVT

DSVT 將 SBT（由規格構成外部期望）與 IBT（由實際程式／架構／缺陷導出）合併。例：SBT 用 P0-29 證實損毀備份不能覆寫庫；IBT 針對實作的 replace 邊界注入錯誤，核對舊版仍可讀。BDD/ATDD 先固定外部行為，TDD 做內層紅綠修補；測試數、覆蓋率或截圖都不是判決。


| 導出方法 | 判定層與負例 |
|---|---|
| Spec-to-Test / Example-to-Test（SBT） | 對每個 SHALL/場景固定 fixture、precondition、expected 及拒絕；單元查確定性規則、contract 查 producer→consumer，整合查持久化與跨邊界，E2E 真入口。 |
| Ontology/Model/Contract-to-Test（SBT＋IBT） | SHACL/模型或 PBT 查 identity/時間/狀態守恆；同 key 亂序/重播；API violate schema 應無狀態變更。 |
| Code/Defect-to-Test（IBT） | 依實際交易邊界、儲存、adapter、permission 製作故障和恢復測試；mutation 刪拒絕/改 floor 驗測試能發現；不能證二者同 pass 就改 Oracle。 |
| E2E、security、Agent eval | 合成 canary 真許可/拒絕、故障後重啟/還原、樣本外軌跡；控制資料、模型、effort。畫面或 LLM judge 不代真效果。 |

每案欄位固定 `case_id,precondition,fixture,input,expected,method,req,outcome,scope,oracle_ref`；實跑另寫 `observed,raw_ref,run,subject,verdict`。初次校準 known-bad 必然 fail 且能說明 first-fail，known-good 對同判準過；本次僅文件級，不造可信產品收據。

## 04.4 Protected acceptance

正式驗收先由獨立方凍結非空 exact set、golden fixture、expected、runner/env；以 known-good、known-bad 校準。驗對逐案 ID、subject/scope、Oracle、時間、版本及 raw digest；缺、重、skip、外來、過期、FAIL 或未閉 blocking finding 皆阻斷。歷次嘗試保留，正式 verdict 每必要 ID 恰一個。本次 [驗收設計](../acceptance/cases.tsv) 全為未執行，不持有受保護答案。


Oracle 事前保護，由獨立方控制 expected/holdout、runner 與正式 attestation；Maker 僅提交候選與自檢，不能實際寫或冒用身份。正式消費 `subject×approved_scope×case exact set×oracle/version×runner/env×grant×run`。若停止前缺任何 required ID、raw FAIL、不新鮮、各結果版本混用、skip/foreign/duplicate 都拒。結果先查原始判定再查聚合；合法 CR 列舊新分母/expected、範圍與權威，保存原失敗並重跑受影響案，禁止事後降標。

PB-N 十族 first-fail（CTRL01 與 CTRL03 同族不重複計）：N01 刪來源/改 hash→MISSING/HOLD；N02 各自刪否定、把 AI 提案冒充 Owner 原意→原意 FAIL；N03 對 writer/競爭 task state 各拒→無基線；N04 下載未載入/未觸發→非 FUNCTIONALLY_VERIFIED；N05 合成非法 hook/network/寫入各須 actual deny 且零效果；N06 Work receipt 冒充 Codex→非 READY，僅在其他條件已閉合才限定預檢；N07 空/缺/skip 任一拒 PASS；N08 失敗後改 expected、刪 case 各拒，合法獨立 CR 可重算但留歷史；N09 Maker 對 protected 測試、runner、receipt 真拒寫，偽造不得消費；N10 subject/hash/ref 各錯及 restore 失敗拒收件。文檔 mutation 不等上述權限測試。

同件消費先分內容身份、artifact bytes 身份與 run/event provenance。原 291 case exact set、原 expected、phase-case bindings、oracle/fixture/runner、grant/scope、subject/attestation、run/attempt 及 findings 索引須逐項對帳；缺、重複、foreign、skip、tamper、過期或弱觀測只 HOLD 受影響責任。LF/CRLF 只按已批准文字內容規則比對，原 ZIP、binary、簽證及 raw bytes 不正規化。公開 manifest 逐 member 驗 bytes/hash/遠端讀回，私有與公開 scope 分開；`ADJUDICATION-BINDINGS-R24.json` 維持本地。

**獨立性五軸。** 角色、context、model、Oracle、execution/privilege 逐軸記隔離與可讀權限；同一 Owner 可授權兩個執行身份，不需兩位真人，但不能共用可寫 Oracle/runner/receipt。不得先把 Maker 成功宣稱餵給 Reviewer；cross-model/panel 只是額外證據，不能取代真測試或 protected runner。

## 04.5 Qualification & EDD

JQ 五維 OVE（價值）、RCV（需求）、IAQA（架構／實作）、GACA（授權治理）、EIFS（證據）分別合取。EDD 另看工程 agent 軌、產品 AI 軌、領域成果軌、運行可靠性軌；軌與維度不能互相抵銷。短期 proxy 不等真實長期成果。PB 判前置，G/AC 判產品，BX 判自舉退出。


| EDD 軌 | Dataset/被測對象 → 指標、判定與回饋 |
|---|---|
| 工程 Agent | 固定兩輪 intent、缺件與 seeded bugs → false completion、意圖漂移、修補成功/介入 → 逐案真 raw、修 compiler/context/harness |
| Product AI | 有 AI 功能且核准時用隔離標註查詢/多輪/注入 holdout → 正確、拒絕、安全、來源；確定性 oracle 優先、人工校準主觀評估 → 修模型路由、prompt/adapter；無 AI 事前 N/A |
| 領域 outcome | 合成 Quant 研究/成交帳、Semantic golden facts/actions、PoC0 固定全文/UI → 守恆、可追、任務完成及拒絕 → 錯誤分類回 scope/spec/資料；不保證收益 |
| 運行可靠性 | 固定斷線/中止/損毀/衝突/replay → 重複效果、恢復成功、差異與延遲 → 修 PEP、checkpoint/backup，重新量 RPO/RTO 只按凍結證據 |

JQ 每維各判：OVE 成果可重做、RCV 必要與否定全覆蓋、IAQA 接口/實作與恢復真測、GACA 真授權與拒絕、EIFS 可信證據完整與新鮮；任何必要 FAIL/HOLD 不可平均。若 scope 裁適，先凍理由及對應拒絕測試，不將該域缺件算 PASS。

產品 AI 不是依 Complex 與否擇一。`SRC05:G5` 的獨立 runner 讀真正工具與審批事件；同答案仍用三個只有一處不同的軌跡分別負測，輸出不是唯一 Oracle。`SRC05:AC-022`／`SRC06:T-ROUTE` 保留原有裁適例，另測 Complex 與 Product AI 的交集，詳見唯一規格 `REQ-012.CONT-03`、`REQ-022.CONT-01`。本輪只補驗收設計。

**JQ 維度歸屬（不是加權）。** OVE 對成果/Outcome、RCV 對 REQ/AC 與否定、IAQA 對介面/實作/恢復、GACA 對 grant/權限/拒絕、EIFS 對 raw/digest/freshness；每維列自己的 case/gate/raw/verdict。五維合取，任一必要維 FAIL/HOLD 即不合格，不以總分或平均抵銷。

**Mandatory 指標與 N/A。** 需真實長期使用的 mandatory 指標未量即 HOLD，不以 proxy/smoke 替代。N/A 要有來源、理由、批准、確切 scope，事後不得按結果切換。合法補測只補受影響 scope，不沖淡原 required set；腳本一致性不是可信根或正式 PASS。

原 OVE 先匯入 O2D registry/report/summary 與 9 次完整 raw，保留每次失敗及 provenance；按原 A native／B-core／B-qualified 每組三次、C 僅具名缺口，固定 fixture、fresh repo/session、原 atom set、model/effort/env/grant/limits/oracle。五段（意圖反查、fresh 真執行、seeded bug RED/RCA/repair/GREEN、真中斷恢復、delta/regression）與 12 指標逐次記；缺段只補缺且保持配對可比，不能比較則新合法同條件組並保舊數。B-qualified 先證所需 scoped 資格。JQ 五維同件獨立裁定，Mandatory 未量 HOLD，事後不 N/A。

## 04.6 PoC plans

PoC0 在合成 UTF-8 文件庫打通匯入→分類→搜尋→備份→還原，擴至 50 原始案例。PoC1 固定時窗與 seed、造晚到資料與重送訂單；PoC2 同名實體、衝突更新、一次合成可逆 action、越權 deny 和重播。O2D 的 A native、B-core、B-qualified 與單缺口 C 用相同 fixture、模型、Oracle、權限、環境、上限，候選每組三次，保存全部嘗試。少量 smoke 標 NOT_MEASURED；不得以 G07 軟分抵硬失敗。

比較記錄：Outcome Success Rate、False Completion Rate、Intent Drift、First-pass Acceptance、Self-repair Success、Human Interventions、Context Recovery、Regression Rate、Execution Cost、Wall-clock Duration、Integration Overhead、Evidence Completeness。


PoC0 候選 Python/FastAPI/SQLite/Jinja2；pytest、Hypothesis、Playwright、OpenAPI；Git/private CI 視合規。相同 API/UI、持久化/store/restore、權限及用例不減時才可換等效工具。用固定合成中文兩文件（一同名異內容、另有相同 bytes）、分類/標籤、無匹配、損毀備份、超額/無效編碼、非法路徑與中斷；禁真 secret/私料。B3 選縱切匯入→讀→重啟→真 UI/私有入口及可逆回復；B4 落以下七組（見正文「原始案例」的逐列 fixture 與觀測）：

- P0-01–15：兩筆/同筆詳細、列表/標題、分類/標籤、搜尋/交集篩選、匯出、軟刪除各讀回。
- P0-16–23：重匯/異 bytes、無效分類/文件、空搜尋、非法狀態、唯一 tag、匯出一致逐條拒判。
- P0-24–30：重啟保資料/關聯、原子中止、備份正常、隔離 restore、損毀拒覆、升級後可退。
- P0-31–36：真私人 Browser 的啟動、匯入、重整更新/搜尋、實檔匯出、白話錯誤與無 secret。
- P0-37–41：無效 UTF-8、超大小零寫入、空/非法、IO/DB 失敗、ID 不存在。
- P0-42–46：路徑、網路、惡意檔名、合成 secret redaction、非核准公開/付費各無效。
- P0-47–50：乾淨繁中操作、停續/餘額、不退化 delta/回歸、同版交付可復原。

PoC1 鎖合成 tape／公司事件、退出標的、價格晚到、固定持倉及成交/費用、模擬資金、兩次相同 key、不同到達順序、kill 與中斷。各 Q01–12 用確定性檢查；Q07 用模擬 grant/limit，Q09 對帳 append-only feed、Q11 未知首先核權威。無 live key/真資金。PoC2 固定 golden facts（同名異 entity、同 entity 異 alias、晚錄有效、歧義、兩 writer 衝突）、合成可逆 `set-label` 與 deny、lost receipt、逐版 migration/replay。比較兩候選以同 facts/schema/cases export/readback 並測 loss；不為比較全裝。Q/S 各只證實際凍結範圍。

O2D：Compiler 同來源與事前獨立 atom set，Builder 同批准 target/fixture/Oracle；每組 fresh repo/session、同 initial snapshot/model/effort/env、grant、計時/配額；A native、B-core、B-qualified、C 僅單缺口，交錯且記全部失敗，三次只候選最低設計、未實測 NOT_MEASURED。預先鎖 seeded bug 輸入→RED→RCA→策略 repair→同題 GREEN+regression，分必要本人授權及非必要技術介入，time/token/effect/cost 計量分欄；樣本外與調參隔離。不任意換 Oracle，硬 gate fail 排除綜合軟分，收益未證取較薄配置。

**O2D B2 凍結 / B4 退出（SRC04:L703–718；REQ-018、SRC04:T28、SRC05:AC-018、CTRL01:G07）：** 同一 trial 經五段：原意→藍圖獨立反查、fresh 真執行、同題預埋缺陷、真中斷/恢復、delta/regression。每段各留原始證據；缺席不補成功。固定 A/B-core/B-qualified/gap-only C 實際已加入的工具、environment、model/effort、預算與 rubric；C 只補一個已知差距。兩臂 fail 先診斷；有合格增益才留額外依賴，無增益取較薄合格臂。若適用 G07 未量即 scoped HOLD，不以 smoke 冒稱最優。各 EDD 軌保證資料版、指標/停點與回饋對象單獨可追；工程與產品 AI 記 SRC04:T27，領域對 Q/S 組，可靠性對 CTRL01:AC12/18 與 P0-26/48；缺 raw 不冒測量。

**Quant 補強。** Q01/Q02/Q04 分別保留 raw/adjusted 與 corporate action 基準、版本/幣別/as-of；Q07–Q09 測拆單子單不同 key、同 key 不重做、重提前確認原單不存在；Q10/Q12 與 T-Q-SCI/T-Q-RISK 固定 model/version/參數指紋、樣本外隔離，LLM 不得用 live credential 或自改風控限額。T-Q-TIME/T-S-TIME 缺 source/時區/available_at 不得填 now，需 source sequence/offset/時間不確定性。

**Semantic 補強。** AC-S02–S06 分別落到 ontology 一致性/版本、SHACL/等效 constraint、cross-fabric schema/API/event、understanding eval、reasoning eval；違規 fixture 在寫入前拒、未知不腦補、reference oracle 與 raw 均保留。AC-S11/T-S-POLICY 另測 memory/retention、不必要個資外送、敏感資料清除與 replay 不復活。

## 04.7 Bootstrap & upgrade

先有已核准且在所需範圍合格的 vN，才由其真入口在隔離區製作 vN+1；獨立驗收、保留 vN 與回退。移除臨時 prompt/接線、保留 pin 的永久 provider，乾淨環境重建、重裝與負測。BX01–10 逐項閉合，不是生成一次 spec 就完成自舉。

B5 必須由已合格 vN 的真安裝入口自行施工出有實際工程價值的行為差量 vN+1，保留生成過程、commit、證據及獨立資格；不得把外部 Codex 先行完成的修補再打包當自舉。B6 以永久已准入 pins/providers 在空 workspace 重建、真私裝、故障／中斷／還原，去除 ad hoc adapter 和隱藏工作區；BX01–10 各自成立。B7 同件所有適用原案、JQ 五維、D01–18、真使用及收件依原契約判定，不能以單一 PASS 或 Owner 簽名替代；S09_PREQUAL 與 S10_POSTDELIVERY 分期不循環。


BX01 先核 vN scope/資格可自施工；BX02 用真 vN 入口生成一項可觀測自身修補，非只匯出文件；BX03 由保護方以同 Oracle（或合法 CR）驗 vN+1 和必要回歸；BX04 pin 永久 runtime/provider/trust 及來源重建；BX05 去 Seed Prompt、人工轉檔和 ad hoc 接線；BX06 在空 workspace 依鎖實跑功能；BX07 各適用宿主重新私裝、trigger 及 readback；BX08 注入合成故障、修補、真中斷與恢復，效果不重複；BX09 同版交付並切到 LKG 實讀資料/版本；BX10 不借隱藏 workspace/手動步驟或未授權效果。任一未證不能宣稱 bootstrap exit。

## 04.8 Delivery/closure

D01–18 是後續產品交付，不是本次已交付：含兩私人包、四技能、核心與 adapter、來源鎖、PoC、證據、繁中操作與復原。逐項責任在裁決清冊 CTRL01:Dxx；到 B7 只交可由相同 digest 私裝觸發的版本。Owner 見證用來補可用性，不能替代可信驗收。


收件須從合格 subject 重建：D01 Chat Compiler、D02 Work/Codex Builder 各獨立私裝/trigger；D03 Portable Core 唯一版；D04 四 Skills 各真功能；D05 GPT adapter 的差異/回退；D06 核准藍圖+native spec/ADR/trace；D07 私人 repo/source commit、hash/license/NOTICE；D08 依賴、版本及卸載/還原；D09 PoC0 全功能與 50 例；D10 適用 PoC1/2 或明示無該資格；D11 真 vN→vN+1；D12 BX 回讀；D13 `delivery/START-HERE.md` 私人入口；D14 `delivery/USER-GUIDE.md` 中文無碼的三模式與停止/費用；D15 `delivery/ACCEPTANCE-REPORT.md` 綁適用 exact set/gates/JQ/raw；D16 `delivery/KNOWN-LIMITATIONS.md` 說 scope/退化；D17 `delivery/ROLLBACK.md` LKG/備份/真回讀；D18 `delivery/CLOSURE-REPORT.md` 工件/版本、介入、花費與結案裁決。缺項不得用模板頂替。同版、同主體，沒有回復不宣稱可結案。

**交付記錄欄。** G-UX/T-UX/D13–D18 要列實際啟動/停止、輸入/輸出位置、版本、測試狀態、未完成、資料與憑證安全、備份/回復、known limitations；憑證只引用受保護位置，不複製內容。缺欄、只交 demo/報告、或把未驗 scope 當完成即 FAIL。

**Gate crosswalk（不改既有 ID）。** SRC05 G0→local G01/G03 的 admission、G1→G1/G02、G2→G03、G3→G05、G4→G04、G5→G05、G6→G06、G7→G07、G8→G08–G10、GQ→G08、GS→G09；crosswalk 只幫讀者定位，實際 required check 仍以 `SRC05:` / `CTRL01:` 前綴與同件 raw 為準，不能把兩套 ID 相加或互相替代。

## 04.9 Risk/Recovery/Change

故障單記發現者、版本、實際失敗、影響圖、根因、嘗試與剩餘資源。若變更只涉 parser，重驗 parser 和匯入依賴；若涉及共用規格或 manifest，重驗受影響全包一致性。若 effect unknown 或授權已撤回不再重送。復原保留失敗原檔與新版本，不覆寫先前證據。

若已發生未授權效果，記為安全事故，停止涉事效果、留原事件、由有權控制面撤銷或隔離，待合法人工裁決及重新准入。事前 DENY 且零效果保留拒絕證據即可；普通缺陷才適用自動 repair loop。這不是對每次修補加人工核准。交棒的 Receiver 未確認 old_run_stopped 時只讀，以原餘額核驗 checkpoints 和待對帳效果，不取第二控制權。


中斷前記 action key、state version、可查 endpoint、上一次截點；中斷後若 APPLIED 只記事後讀回不重做；NOT_APPLIED 還需 grant/餘額才可用原 key 續；UNKNOWN 停該效果，保 raw 查證。Revoke 必先停，不透過第二宿主消化；超時/耗竭只保存已完成和未做，無額度不重置。

恢復先核 action key、state version、可查 endpoint、上次截點、原 grant/餘額及 pending effect；APPLIED 只記事後讀回不重做，NOT_APPLIED 需 grant／餘額才可用原 key 續，UNKNOWN 停該效果並查權威。新參數不得擴大原 grant；同 RCA 已用兩種策略則 HOLD。manifest／B2 readiness 或 ACTIVE-TARGET 指標不一致時，先記 finding 與影響，不以重算 hash 或改文字宣告閉合。若 CR 改 scope/Oracle，錨定舊章/用例與新主體，先列 change impact，再以最窄範圍重驗；共用 target/manifest 改動觸及全包一致性，不能重跑所有已有效工具。

**Claim ladder crosswalk。** SRC04 的 `VERIFIED_IN_TEST` 對 local 的 TEST_ENV_ONLY／VERIFIED（只限測試 scope）；`OUTCOME_MEASURED` 對 OUTCOME_PENDING 之後的真實長期成果，未量不得升。`PASS_RECORD_ONLY` 只作紀錄，不等 QUALIFIED；DELIVERED 不推出 OUTCOME_MEASURED 或 CLOSED。兩套標籤不可相加或互相替代。

## 04.10 Agent-ready handoff

新會話唯一接續入口為 [BOOTSTRAP-START](../BOOTSTRAP-START.md)。收件人先比版本、授權、預算及上次可信點；本次由同一 Codex 主控維持單寫者，不等自己或另一 Work 重行簽署。恢復檔並不是 B2/B3 入場票。

### 案例展開與工程比較
詳 [按案例的 fixture 與凍結責任](../acceptance/README.md)。實驗交錯執行，各組保留失敗；比較 Compiler 時固定原話，測 Builder 時固定同一核准規格。若採 SRC04 原軟分（30/20/20/15/10/5），須先鎖 rubric。權重依序是真功能、無人值守、Owner 負擔、恢復、成本、安裝，不覆蓋硬 gate。

只有其他適用 PB gates、原意、受保護證據及核准皆成立並僅缺 target probe，才記 `PREPARED_FOR_TARGET_PREFLIGHT`。否則為 `PRE_BOOTSTRAP_HOLD`，限定補缺。`BOOTSTRAP_READY` 加 B1 有效證據才入 B2；B2 正式產品保護、freeze 與校準成立才入 B3。無須同範圍再簽、無虛構移交；Work 不得另寫相同 scope。承接時不符同一 candidate/scope/env/oracle 或已到期，一律不前進。

逐案可觀察條件見 [執行用原始案例及門檻](execution-cases.md)，含 104 個主藍圖案例與 PB/G/AC。

### 真正 self-hosting 的最小觀測

先在 current vN 上用真入口做一種改動，讓 qualified vN 不靠 Seed 臨時步驟生成 vN+1。獨立方證變更與原有功能，移到空環境重建而不是複製已成功快取；若任一必要差異不明，以同資料/LKG 核 rollback，版本更高不是合格證明。

## 同件報告的六級證據與限制

| 聲明 | 必須讀到的同 scope 證據（不跨級替代） |
|---|---|
| `DESIGNED` | 同凍結版本的 canonical 規格、接線及候選驗收設計。 |
| `IMPLEMENTED` | 在指定 tree 上的實質 code/config/工件及可讀差量；不是勾 tasks。 |
| `EXECUTED` | 真 host、run/attempt/args、權威 effect/無效果與 raw exit；沒有執行不填。 |
| `VERIFIED` | 可比的 scope/fixture/expected 與實際觀測，狀態和例外可核；受保護結果另看 producer。 |
| `QUALIFIED` | 上位正式 gate、可信來源、exact set、所需 JQ 五維合取、無阻斷，保留非 PASS。 |
| `DELIVERED` | 合格同 digest 的真正私人接收/使用、中文限制和可回復證據；沒有交就不填。 |

D18/CLOSED 另依前述結案條件，不因 `DELIVERED` 自動得資格或重寫任何歷史。每列同一 subject/scope 附來源、狀態 `OBSERVED/MISSING/NOT_EXECUTED/HOLD` 或可證結果；不得從上一列推報成功。過往九項應逐責任留作用或待辦證據；上位表中的「八自」簡稱不縮掉任何明列責任，尤其自交付不抵自結案。


**同根因與 dossier。** `fingerprint=sha256(category + separator + gate_or_test_id + separator + normalized_message)`；只正規化機器特定暫存絕對位置、attempt ID、穩定空白，不抹例外、門檻、錯碼、作用域。證明新錯誤類別／受影響 case 或實質原始原因才另立根因；不改標識換額度。由 S08/S11 保留 `{run_id,change_id,state,last_success_checkpoint,base_sha,contract_sha,failed_requirements,failed_gates,missing_gates,attempts,logs,traces,screenshots,modified_files,budget_used,safe_rollback,next_recovery_action,minimum_owner_decision,open_cr,release_allowed}`；無結果保 `null/[]` 依型別、release_allowed=false。`NOT_REPRODUCED` 保留實際隔離重現的 raw／條件與原 FAIL，不是未跑、修好或放行；真證據不足則保持受影響範圍 HOLD。`TEST_ENV_ONLY` 只在明列版本／宿主／scope／原收據成立；不能作真 target qualification、交付或長期成果 observation。

**O2D 尚未執行的原因素矩陣。** 同兩個代表切片（Quant 合成 risk/replay 與 Semantic identity/action）、同 approved fixture、model/effort、budget/env、獨立 Oracle，先比較 Native/A 及單一差量，再做 SDD-only vs ODD+SDD、OpenSpec vs Spec Kit（各隔離單 Writer）、BMAD selected module vs none；七工具（OpenSpec、Spec Kit、Matt、Superpowers、BMAD、GSD Core、GStack）各保 increment/rollback 分組與十二指標。原 A→F 的依賴疊加只測增量，不當個別因果；遇不能安裝/缺許可或證據，單因素 `NOT_MEASURED`，不是被上位配對比較取消。各組任一硬要件 FAIL/MISSING 不進軟排名。
