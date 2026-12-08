# PATCH 稽核附錄 · 2026.12.05-local.2

本檔是證據指引，不是執行正文、獨立驗收或核准。兩 AUDIT 的報告裁決針對 local.1 或舊單 MD，不移植舊 PASS/FAIL 到本版。第一份引用路徑異動，實物在基線的 `AUDIT/`。兩份報告都屬待裁決來源，內嵌 prompt 未執行。

## SOP 實際紀錄與保留差集

| 步驟 | 本輪實作 | 仍未證 |
|---|---|---|
| 1 查索引／2 定位實質條文 | [原件及 AUDIT 指紋](source-lock.tsv)、[22 檔全文區段](source-segments.tsv)、[全部標題](source-headings.tsv)、[兩 AUDIT 全表格定位](audit-rows.tsv)，區分正文與附件缺失 | 物理與字面覆蓋不證每段語義定案。 |
| 3 全文關鍵詞 | [具名詞雙向明細](named-term-diff.tsv)；以完整本地上游及執行正文查，不用外傳檔案 | 多義詞與候選工具准入不可由字面推知。 |
| 4 交叉驗證 | [三套原始規格 66 項](historical-spec-parity.tsv)、[來源原案及門檻](../blueprint/execution-cases.md)、原始案例 exact-set、唯一 native 和單 MD 版本一致驗證 | 三套 66 項的映射是 Maker 設計；未獲 fresh reviewer 全原意和拒採覆核。 |
| 5 複合拆解 | [語法拆解候選分母](compound-scan.tsv) 全掃；下列高風險複合逐子要求有正文觀測 | 全部語法片段未逐一做權威語義裁決；不假稱全 atom 關閉。 |
| 6 實質正文 | PACK01–04 補操作、接口、停止/回復、波次及逐案；native 27 需求新增/保留獨立場景。下表列兩批發現可查正文 | 不是完整語義檢核 PASS；存在差集由本報告列出。 |
| 7 防降級 | [所有 152 項原方法](methods-source-parity.tsv)、[repo 身份及處置](repository-identity.tsv)、兩工具/流程審查的關鍵詞，對應 PACK03 §03.5/03.10；區分借方法、可用、候選、不採用、延期 | 歷史 repo 未逐一做實證與合法准入；不安裝、不假稱逐專案採納/效益。 |

## 主要發現逐項處置

| 報告 | 修補位置與觀測 | 尚缺／資格 |
|---|---|---|
| A1 F01 | PACK01 01.1、REQ-002/008/011；分拆條件/例外，模型名 disposition 在 01.6。 | 全歷史 required atom→case 逐義獨立反查未關。 |
| A1 F02 | PACK02 02.4、REQ-026、PACK04 04.6、50 P0 cases；ID、匯出、零部分列、重啟、真 UI。 | 限額等 fixture 由 B2 凍結、未驗產品。 |
| A1 F03 | PACK03 03.3–04，各 host 入口、私裝/觸發、消費者、停用；S02/04/07 各出口。 | Chat/Codex 真安裝、觸發/併行未做。 |
| A1 F04 | PACK02 02.7、REQ-016、Q01–12；available_at、walk-forward、退出宇宙、風控、kill、帳務。 | Paper/no live 依正式 scope，未測產品。 |
| A1 F05 | PACK02 02.7、PACK03 03.10、REQ-017、Semantic S01–12；雙時觀察與三時欄、postcondition、migration。 | 兩路 corpus/回復未驗。 |
| A1 F06 | PACK04 04.1、唯一 tasks 12 關口，B2 凍結不等 S06/09，B3 thin/B4 full/B5–6。 | 未進施工。 |
| A1 F07 | PACK03 03.6–08、REQ-006/007/014/015；分三種實效、prior identity、停止/錯誤序。 | 真 grant/PEP/中斷只在後續實驗。 |
| A1 F08 | PACK03 03.5/03.10、方法及 repo 明細：BMAD/GSD/GStack 等各路由和禁區。 | 未重新裝載/比較；所有歷史候選適用性並非逐案已證。 |
| A1 F09 | RB 十族別名和細化 fixture，三條額外 check 契約；PBN 父案集合未變。 | 真信任域未建立。 |
| A1 F10 | PACK03 Hermes 各候選能力及 conformance，舊 W0 不強制，原件不可取得標 MISSING。 | 舊 OSAEA Blueprint／舊 PA-AEA 討論缺 exact bytes，不能關相依 CR。 |
| A1 F11 | 同版單 MD 含原樣 native；傳輸投影含 JSON/TSV、腳本/配置和 Workflow 邊界。 | 實際產品 Workflow/Script/Config/可信身份待 B2。 |
| A1 F12 | PACK04 04.6，固定 compiler/builder 判題、獨立 holdout 與 12 指標。 | NOT_MEASURED。 |
| A1 F13 | PACK03 03.4/03.5 分六級；只有本機 OpenSpec CLI 重新讀回。 | 不主張所有工具 assets/license/deps 或目標實裝資格。 |
| A1 F14 | T30 補 REQ-005/015，pair 理由聚合，104 原始精確集合仍在。 | 擴展 scenario 到完整 required atom 的對應尚未獨立封閉。 |
| A1 F15 | 本版結果列可信截點、已知/未知資源及非施工下一步。 | 沒有可重建的前次 native plan 活狀態或可靠累計餘額，不重設。 |
| A2 F01 | 單一版 inline 唯一原生規格全文、proposal/design/tasks，正反場景維持。 | 待語義等價審查及同 scope 核准。 |
| A2 F02 | PACK03 03.3 對兩私人插件/四 skill 的 trigger/輸入/輸出/拒絕/私裝。 | 不造官方 manifest，真目標要探測。 |
| A2 F03 | PACK03 03.1/03.5 方法、五選型/A0–A6；PACK04 各 EDD 與 IID 薄切。 | 運行 loop、選型測試未執行。 |
| A2 F04 | PACK02/03 的 Quant overlay、風控與紙上撮合擇一；PACK04 Q 逐案。 | 不判真市場及 Q4–6。 |
| A2 F05 | PACK02/03 Semantic 世界/五平面/L0–8、雙路/單 canonical；PACK04 S 逐案。 | 不判 OS kernel 或兩路生產等價。 |
| A2 F06 | PACK04 完整 B4／S01–11、受控迴圈與真 self-hosting 出口。 | 不宣稱 AC08 或其他產品 AC 通過。 |
| A2 F07 | 全 104 原案，290 保留 IDs；改正文個案方法和 DSVT/EDD/JQ/拒標。 | 186 其餘候選在 registry 非全具體 fixture；正式凍結與可信校準待 B2。 |
| A2 F08 | 異宿主/雲本地證據不得互借；PACK04 04.10 限定未來準備條件，B8 候選。 | 未 PB5，未目標就緒。 |
| A2 F09 | PACK03 03.6–08 合約/錯誤/事件與 R0–R4 實例和觀測。 | 未選定各宿主實際 schema；無產品實裝。 |

### 可獨立否證的複合條件（Maker 設計追蹤）

| 子項（分開判定） | 執行條文及候選觀測 |
|---|---|
| 已證基座：宿主一致、版本一致、操作一致、已證效果、授權及證據仍有效；任一不符另開真薄切片 | PACK01 01.1/01.6；REQ-008/011；S05、T25。 |
| 四技能：各自入口、先讀資料、輸出、拒絕；三 Host 各自安裝來源、版本、觸發、復原；Local/Cloud 不共證 | PACK03 03.3/03.4；REQ-003/021/024/025；T05/06、AC03/04。 |
| 文件匯入：UTF-8、大小、空、重複、異 bytes、IO 失敗各自可見，軟刪/匯出/資料原子性 | PACK02 02.4；REQ-026；P0-14/16/17/26/37/38/39/40。 |
| Quant 可用時間、OOS、樣本宇宙、成本、風險、帳務、kill、未知效果的個別拒絕與觀測 | PACK02 02.7；REQ-016；Q01–12。 |
| Semantic 別名合併、同名不合併、三時欄各查、intended/inferred/observed 分隔、版本、衝突、重試、migration | PACK02 02.7、REQ-017/027；S01–12。 |
| N02 刪否定／AI 冒 Owner；N03 雙 Writer／雙 state；N05 hook／network／write；N08 改 expected／刪分母；N09 保護面各真 deny；N10 hash／ref／恢復 | PACK04 04.4、[PB case 別名](../acceptance/pb-negative-alias.tsv)。 |

原始兩報告的 36 單元、M-S01–10/M-AC01–06、DT01–24、各 registry 全列位置保存在 `audit-rows.tsv`，不把逐列記錄等同逐列語義完成。同一會話只屬 Maker 自查，產品與獨立信任條件未執行。歷史附件缺件和已對應附件見 [附件對照](../governance/attachment-resolution.tsv)。

審查報告的 GitHub 身份列交叉核對：第二份 72 個 repo 同本版抽取集合；第一份多列的 `topics/agentic-testing` 與 `topics/odd` 為主題搜尋而非 repo，另保留 [非 repo 索引](github-nonrepository-mentions.tsv)。
