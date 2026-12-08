# 驗收設計與證據界線
[cases.tsv](cases.tsv) 每行是一個命名空間內的案例或 gate 的候選責任。查條件及預期請讀該行；不是 291 次測試，也不是已凍結的分母。SRC05 的 REQ-016/017 對 AC-Q／AC-S，而非虛構 AC-016／017。原 Gate 與上位同號不同義。大型 fixture、舊範本負測另見 [設計原表](../governance/design-evidence.tsv)，未把範本曾經 PASS 標成本機證據。

**可公開給 Maker 的合成 fixture 規劃（非 holdout）：** PoC0 有 A/B 同名異文、C 與 A 相同 bytes，各有穩定 ID；分類、標籤與搜尋關鍵字有正反對；刪除為 soft-delete。重啟時比較 committed 行；還原另庫對 ID/關聯/內容，再讓損毀備份嘗試覆蓋好庫並讀回未變。PoC0 有 15 功能、8 不變量、7 備份、6 UI、5 錯誤、5 隱私、4 交付恢復，合計 50，最後一項不可漏。

PoC1 固定 dataset/version 與 t0/t1，分別注入退出標的、未來才可用報價、partial fill 及重複 key；核對只用當時可得資料，費用後帳與合成成交對齊。PoC2 包含同名不同人、一人兩別名、兩個互斥版本事件、過期 grant 與未知回執；先檢查合法 action 實際效果，再驗 deny 無副作用，以 as-of 查詢判歷史及重播。僅在隔離且有後續施工授權時跑；不接交易系統或真實個資。

**B2 待補：** 逐案例精確輸入 bytes、expected 作者、scope/threshold、正反控制和適用性裁決，凍結後記摘要。獨立方持有 Oracle、holdout、runner 與結果來源；Maker 僅見允許公開的 BDD。未凍結前可共用 fixture 設計，不得把不同 source ID 去重掉。PB 負測於 PB4 另有可信根才可定案。

**舊資產**：SRC07 與 SRC06 對 A01–14 / TST-01–36 / U-T01–12 / P01–03 的轉述不是原始 manifest 或 receipts。SRC08:L17611 允許 Greenfield，故不主張 legacy migration/closure；一般測試與恢復義務保留。整合藍圖引用 SRC05「附錄 B.4」，實檔為「附錄 B」表格，定位用實際行號，不補造不存在的小節。

## 真正續做入口

[階段與案例施工定位](phase-case-bindings.tsv) 指向既有 tasks；補攜 [公用 PoC0 合成 fixture](poc0-public-fixture.json) 的可觀測 byte 例，**不是 holdout、產品 runner 或批准**。B2 入口仍依 [BOOTSTRAP-START](../BOOTSTRAP-START.md)，不能先跑產品。合法進 B2 之後，由受保護方對各必要 source ID 建逐案 fixtures/expected/精確 thresholds，綁 host/scope/runner/version/identity/run，再以 known-good/known-bad 及真保護否證校準；只有此時才填 freeze，保存 first-fail 與原始輸出。

[PB 負測子例](pb-negative-variants.tsv) 的 26 個子例與 [十族跨來源 alias](pb-negative-alias.tsv) 保留各獨立首次拒絕點。N08 合法獨立 CR 用另一組正控制：保持舊失敗、事前批准新 scope/digest、重驗 affected set；不因有 CR 取消原要件。受保護隔離不存在時持續 `NOT_EXECUTED`，不以路徑或備份技術替代 actual deny。

## local.4 的逐案設計

[階段案例綁定](phase-case-bindings.tsv) 逐一保留 291 個候選，原 case/expected 不改。讀法：`source_expected` 對原 `cases.tsv`；`fixture_precondition`、`procedure`、`negative_control`、`authoritative_observation` 是施工前的公開設計，不是凍結答案或已執行收據；`scenario_ref` 對唯一規格，`task` 對既有 slice 消費關係而非新增 gate；按 `phase/applicability/oracle_entry` 決定何時及由誰做。PB4 與 B2／產品的判決不互借，PB 路由的 slice 不是執行 PB 的先決。legacy pilot 不授 Greenfield 歷史資格；合成不授 paper；真 live 不執行。可共享已知 fixture，但應各自保留 source ID、負例首次拒絕點、權威讀回及同件證據。

測試設計仍保 `NOT_EXECUTED`。B2 實際 freeze 尚缺；應先把每個必要 compound 測項展成帶固定 input bytes／expected／first-fail 的子例，然後校準真正受保護 runner，不能用此表字數或存在證明替代。


**單件傳輸讀回**：自 [單一正文](../PA-ASES_AMBP_MASTER_單一版.md) 抽取八節中的第 8 節，確認具體 Workflow／Script／Config／三表，不用另外開連結才能取得其內容。依法直接用 `python -B acceptance/check-transport-projection.py PA-ASES_AMBP_MASTER_單一版.md` 讀回語法與引用；僅驗傳輸，沒有 product runner/發佈或啟用。
