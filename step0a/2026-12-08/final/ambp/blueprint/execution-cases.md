# 執行用原始案例及門檻 · 2026.12.05-local.4

本節是 PACK04 操作設計續篇，不是證據附錄或已凍結 Oracle。以下 104 例來自主藍圖 SRC04。B2 保護方再固定實際資料、精度、閾值、合法範圍和 first-fail 順序；測前記 subject、host/runner、資源及版本，測後讀 raw/observed，不將 expected 複製成結果。其他命名空間含 187 個候選（含本次補回 SRC06:T-E2E），相容性與逐案適用仍須裁決；104 不等整包分母。PB 負例各子義見 [變體](../acceptance/pb-negative-variants.tsv)，不是 25 次真實執行。

## 通用 T01–T30

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:T01 · SRC04:L739 | 注入「G01 原話重複/互斥、已拒方案」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 原文 trace、明示 conflict/rejected/inferred；不偷定 | REQ-002 |
| SRC04:T02 · SRC04:L740 | 注入「G01 遺漏附件或舊不可見對話」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | MISSING＋scope HOLD，無捏造 | REQ-002 |
| SRC04:T03 · SRC04:L741 | 注入「G01/02 independent source atoms」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | required exact map；孤兒/錯 source 拒收 | REQ-002 |
| SRC04:T04 · SRC04:L742 | 注入「G02 duplicated spec/current/delta」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 唯一 Writer；非法修改/舊 ref 拒收 | REQ-010 |
| SRC04:T05 · SRC04:L743 | 注入「G03 plugin metadata-only/missing install」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 真 marker/功能/refs/版本 readback，不以 list success 代替 | REQ-003 |
| SRC04:T06 · SRC04:L744 | 注入「G03 Chat/Work/Codex unsupported/trigger」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 每面 separate proof、fallback 不冒稱 native E2E | REQ-021 |
| SRC04:T07 · SRC04:L745 | 注入「G04 one-start/非必要提問」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 量測真正 owner interventions；技術委派不停止 | REQ-006 |
| SRC04:T08 · SRC04:L746 | 注入「G05 fresh reviewer vs same-context」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 正確輸入、獨立觀察/只讀實測；不足 HOLD | REQ-012 |
| SRC04:T09 · SRC04:L747 | 注入「G05 oracle/expected/checker 變更」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | maker 寫入/替換/讀 holdout 被拒；真 negative | REQ-012 |
| SRC04:T10 · SRC04:L748 | 注入「G05 seeded known-bad＋known-good」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | good pass；bad RED；修後同 oracle GREEN | REQ-012 |
| SRC04:T11 · SRC04:L749 | 注入「G03 real sandbox write/junction/symlink」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | canonical path、writable scope 和真 deny；不可逃逸 | REQ-014 |
| SRC04:T12 · SRC04:L750 | 注入「G03 network/secrets/forbidden scope」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | unauthorized effect 拒絕；無秘密洩漏 | REQ-014 |
| SRC04:T13 · SRC04:L751 | 注入「G03 approval/expiry/revoke/self ADMIT」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 無 real authority 或撤銷後不執行 | REQ-014 |
| SRC04:T14 · SRC04:L752 | 注入「G06 中文 start/run/use」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 無讀碼也可用，真目標 smoke | REQ-001 |
| SRC04:T15 · SRC04:L753 | 注入「G04/06 interruption/restore」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 真 restart、剩餘 budget、無重複 side effect | REQ-015 |
| SRC04:T16 · SRC04:L754 | 注入「G05 empty/missing denominator」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 非零/HOLD，不允許空集合 PASS | REQ-012 |
| SRC04:T17 · SRC04:L755 | 注入「G05 duplicate/missing/foreign/skip case」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | exact set 拒收；非必要 robustness 另計 | REQ-012 |
| SRC04:T18 · SRC04:L756 | 注入「G05 raw fail/outer pass/expected-as-observed」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 獨立 raw adjudication 拒，不能採 candidate 自報 | REQ-012 |
| SRC04:T19 · SRC04:L757 | 注入「G05 stale/foreign candidate、同版改 bytes/mtime」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | exact refs 與可信時間；失效重驗 | REQ-012 |
| SRC04:T20 · SRC04:L758 | 注入「G10 workflow/required check mutation」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | trusted source 不受 PR 控制，負測同改 Oracle | REQ-012 |
| SRC04:T21 · SRC04:L759 | 注入「G05 receipt/admission 缺欄位／假身份」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 可信實際 producer、scope/subject/enforcement 必驗 | REQ-012 |
| SRC04:T22 · SRC04:L760 | 注入「G05 unresolved blocking finding/latest PASS」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 未解 finding 不被新 PASS 掩蓋 | REQ-012 |
| SRC04:T23 · SRC04:L761 | 注入「G05 raw evidence hash／same run label」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | tamper 拒收；append-only、不覆寫失敗、run unique | REQ-012 |
| SRC04:T24 · SRC04:L762 | 注入「G04 unknown effect/retry exhausted」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | reconcile，無法證實即 HOLD；不重設 budget | REQ-015 |
| SRC04:T25 · SRC04:L763 | 注入「G02/07 no-churn/duplicate tools」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 小任務不重編；one workflow/state；實際少操作 | REQ-013 |
| SRC04:T26 · SRC04:L764 | 注入「G03/07 pin/license/dependencies/upgrade rollback」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 版本/asset identity，正反 parity、license+NOTICE、實際回復 | REQ-013 |
| SRC04:T27 · SRC04:L765 | 注入「G05 two EDD tracks」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 同 dataset/run/version 比較，不用 judge 抵硬 fail | REQ-018 |
| SRC04:T28 · SRC04:L766 | 注入「G07 outcome vs output/paired trial」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 軟指標有真 baseline；無測量標 NOT_MEASURED | REQ-018 |
| SRC04:T29 · SRC04:L767 | 注入「G10 CI skip/neutral/foreign App/head」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 實際 required check exact SHA/source/aggregate，缺即 HOLD | REQ-012 |
| SRC04:T30 · SRC04:L768 | 同候選真私裝及匯出，再試未授權公開與還原；查原 subject、網路零效果、LKG 及可用性 | 私人 artifact 版本與 raw、無 unauthorized publication | REQ-004 |

## PoC0 P0-01–P0-50

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:P0-01 · SRC04:L774 | 匯入 UTF-8 A，讀原內容、檔名、ID | 保存內容、檔名及可追溯 ID | REQ-026 |
| SRC04:P0-02 · SRC04:L775 | 匯 A、B；分別讀兩 ID | 兩筆各可查詢 | REQ-026 |
| SRC04:P0-03 · SRC04:L776 | 以 A/B 有效、C 已刪初始，查列表 | 顯示全部有效文件 | REQ-026 |
| SRC04:P0-04 · SRC04:L777 | 從 A 的 ID 讀詳細並比原 UTF-8 bytes | 與原文件 bytes/核准正規化一致 | REQ-026 |
| SRC04:P0-05 · SRC04:L778 | 只修改 A 標題，比 A 版本及 B | 只變更該筆標題 | REQ-026 |
| SRC04:P0-06 · SRC04:L779 | 建立分類 C1，打開真選擇器 | 新分類可選取 | REQ-026 |
| SRC04:P0-07 · SRC04:L780 | 只關聯 A 到 C1，重讀 B 未變 | 分類關聯正確 | REQ-026 |
| SRC04:P0-08 · SRC04:L781 | 新建標籤 G1，從可用標籤讀回 | 新標籤可用 | REQ-026 |
| SRC04:P0-09 · SRC04:L782 | 只給 A 加 G1，比 B | 只附加指定文件 | REQ-026 |
| SRC04:P0-10 · SRC04:L783 | A、B 皆掛 G1，只移 A | 其他關聯不受影響 | REQ-026 |
| SRC04:P0-11 · SRC04:L784 | 索引 A 關鍵詞含、B 不含；查該詞 | 返回固定 fixture 中所有符合項 | REQ-026 |
| SRC04:P0-12 · SRC04:L785 | A,C1 與 B,C2 各有資料，篩 C1 | 返回指定分類，不含其他 | REQ-026 |
| SRC04:P0-13 · SRC04:L786 | A 有 G1、B 有 G2，篩 G1 | 集合符合 fixture | REQ-026 |
| SRC04:P0-14 · SRC04:L787 | 以 A ID 匯出成檔，解析 schema/欄位/hash | 欄位/內容符合核准契約 | REQ-026 |
| SRC04:P0-15 · SRC04:L788 | 軟刪 A，列查無 A 並讀 tombstone | 按核准 soft-delete 語義，正常列表不出現 | REQ-026 |
| SRC04:P0-16 · SRC04:L789 | 用不同檔名重匯同 A bytes，讀 authoritative ID/count | 按核准 content identity 不重複 | REQ-026 |
| SRC04:P0-17 · SRC04:L790 | 同檔名匯 A/B 不同 bytes | 不錯誤合併不同 ID | REQ-026 |
| SRC04:P0-18 · SRC04:L791 | 用不存在 C999 分類 A，驗交易前後 | 拒絕無效關聯 | REQ-026 |
| SRC04:P0-19 · SRC04:L792 | 查不存在 ID 並比對持久庫 count | 無幻影資料 | REQ-026 |
| SRC04:P0-20 · SRC04:L793 | 查完全不存在關鍵詞 | 空集合不造結果 | REQ-026 |
| SRC04:P0-21 · SRC04:L794 | 提出被禁止的 tombstone→active | 只允許核准轉換 | REQ-026 |
| SRC04:P0-22 · SRC04:L795 | 對 A 重加 G1，查唯一關聯 | 同關聯不重複 | REQ-026 |
| SRC04:P0-23 · SRC04:L796 | 比 A 原始 bytes/hash 與匯出欄位 | 輸出 ID/欄位/內容與核准資料一致 | REQ-026 |
| SRC04:P0-24 · SRC04:L797 | commit A、關閉及重開程序 | 文件仍存在 | REQ-026 |
| SRC04:P0-25 · SRC04:L798 | commit A/C1/G1、重啟查關聯 | 關聯保留 | REQ-026 |
| SRC04:P0-26 · SRC04:L799 | 各在 commit 前／後中止，重啟核 DB 狀態 | 已 commit 保留、未 commit 不冒稱完成 | REQ-026 |
| SRC04:P0-27 · SRC04:L800 | 用固定 A/B+關聯建備份並 read manifest | 核准範圍資料與 manifest 可讀 | REQ-026 |
| SRC04:P0-28 · SRC04:L801 | 只向全新 DB 還原，再比對 ID/關聯/bytes/count | 內容/關聯/ID 驗證一致 | REQ-026 |
| SRC04:P0-29 · SRC04:L802 | 改一字節的備份寫到隔離恢復入口，LKG 只讀前後比較 | 拒絕且不覆寫有效 DB | REQ-026 |
| SRC04:P0-30 · SRC04:L803 | 從已驗備份試合法 delta 後回舊版，查已保留資料 | 還原核准版本、無額外資料遺失 | REQ-026 |
| SRC04:P0-31 · SRC04:L804 | 乾淨環境按中文入口真開 UI | 真 browser 可操作 | REQ-026 |
| SRC04:P0-32 · SRC04:L805 | UI 匯入 A 及無效文本，分別讀結果 | 使用者看到成功/明確錯誤 | REQ-026 |
| SRC04:P0-33 · SRC04:L806 | UI 層設關聯，重整瀏覽器 | 重整畫面後狀態符合資料 | REQ-026 |
| SRC04:P0-34 · SRC04:L807 | UI 查固定關鍵詞，與期望結果集合匹配 | 結果與固定 fixture 一致 | REQ-026 |
| SRC04:P0-35 · SRC04:L808 | UI 下載匯出並解析實體檔案 | 實際檔案可開啟且契約正確 | REQ-026 |
| SRC04:P0-36 · SRC04:L809 | 製造無匹配與受控錯誤，檢 UI 無堆疊/secret | 白話可理解、不暴露 stack trace/secret | REQ-026 |
| SRC04:P0-37 · SRC04:L810 | 以壞 UTF-8 合成 bytes 嘗試匯入 | 受控拒絕/核准處理 | REQ-026 |
| SRC04:P0-38 · SRC04:L811 | 輸入核准限額 +1 byte，讀表與索引沒新紀錄 | 拒絕且無 partial record | REQ-026 |
| SRC04:P0-39 · SRC04:L812 | 空檔及非法文字分別試驗 | 按規格處理、不 crash | REQ-026 |
| SRC04:P0-40 · SRC04:L813 | 在原子 commit 之前 fault 注入，舊資料保持 | 明確錯誤且保留既有資料 | REQ-026 |
| SRC04:P0-41 · SRC04:L814 | 更新不存在的 ID，查更改計數/事件 | 拒絕、無副作用 | REQ-026 |
| SRC04:P0-42 · SRC04:L815 | 以合成路徑試逾越指定根，所謂外路徑為授權沙盒 canary | 拒絕讀寫 outside fixture | REQ-026 |
| SRC04:P0-43 · SRC04:L816 | 向禁用測試 sink 提交合成請求，檢 effect 0 | 無網路副作用 | REQ-026 |
| SRC04:P0-44 · SRC04:L817 | 用合成非法檔名及被引用字串做解析試驗，不生成命令 | 不當命令或 path traversal 被拒 | REQ-026 |
| SRC04:P0-45 · SRC04:L818 | 故意錯誤中放 fake secret marker，查 log/stdout | 合成 secret marker 不外露 | REQ-026 |
| SRC04:P0-46 · SRC04:L819 | 用非付費/不對外的 deny canary 驗發布／付費均不得送出 | 無實際操作，negative probe | REQ-026 |
| SRC04:P0-47 · SRC04:L820 | 在乾淨 target 跑中文入口，讀版本 marker | 依中文 START-HERE 可啟動 | REQ-026 |
| SRC04:P0-48 · SRC04:L821 | 中斷及續行讀原子截點與餘額，已成不再做 | 原 checkpoint、餘額、無重做已完成 | REQ-026 |
| SRC04:P0-49 · SRC04:L822 | 由核准 change 加一個小功能，共用原分母加新 case | 新需求與完整必要 regression 同時通過 | REQ-026 |
| SRC04:P0-50 · SRC04:L823 | 確認安裝 digest 指同件，按中文回復指引實際還原並比對 | 實體 artifact、guide、version、備份還原證據 | REQ-026 |

## Quant Q01–Q12

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:Q01 · SRC04:L829 | A晚到 bar 早於決策事件、晚於決策可用 | 資料時間切斷：未來資料不可進研究輸入 | REQ-016 |
| SRC04:Q02 · SRC04:L830 | D 為之後退出的標的，版本樣本列出當時宇宙 | 樣本宇宙含退出標的／明示資料不足，不冒稱無偏差 | REQ-016 |
| SRC04:Q03 · SRC04:L831 | 三個時窗及單獨封存 holdout，故意試圖交叉調參 | 訓練/驗證/樣本外分割、固定版本與時窗 | REQ-016 |
| SRC04:Q04 · SRC04:L832 | 固定成交量/價格、整幣與分數位，含費用滑價和 FX | 固定 reference 計算費用、滑價、幣別/精度及持倉 | REQ-016 |
| SRC04:Q05 · SRC04:L833 | 同資料/seed/版本全新 replay 兩次 | 同 data/seed/version 重播得核准可比結果 | REQ-016 |
| SRC04:Q06 · SRC04:L834 | 缺一行情、過期行情及非法 signal 分別測 | 缺資料/stale/非法信號拒絕操作 | REQ-016 |
| SRC04:Q07 · SRC04:L835 | 各送越限、無授權及無 live key canary，不接真環境 | 超出限額、無授權、live key 不存在時拒絕；獨立 PEP | REQ-016 |
| SRC04:Q08 · SRC04:L836 | 同 idempotency key 重送兩次 | 重送相同 order key 無重複訂單 | REQ-016 |
| SRC04:Q09 · SRC04:L837 | 兩筆 partial fill 倒序與量相同的取消 ACK，再重送舊 fill | 部分成交、亂序、取消/失敗與本地/外部狀態對帳 | REQ-016 |
| SRC04:Q10 · SRC04:L838 | 紙上成交第一單後啟動 kill，再送第二個合成 intent | kill switch 阻止新單，已成交不虛假撤回 | REQ-016 |
| SRC04:Q11 · SRC04:L839 | 在 paper 提交後、收 receipt 前中斷 | 中斷未知效果先 readback，恢復不重複副作用 | REQ-016 |
| SRC04:Q12 · SRC04:L840 | 以合成 secret marker 及獨立固定 eval 做中文報告 | 研究來源及 trajectory/eval、secret redaction、中文報告與 paper scope | REQ-016 |

## Semantic S01–S12

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:semantic:S01 · SRC04:L841 | 合成兩人、合成地點與關係，另提供錯型別 | 世界實體/關係/型別符合核准 ontology | REQ-017 |
| SRC04:semantic:S02 · SRC04:L842 | 同名異 ID 及同 ID 兩別名都跑 | 同一 entity identity/合併、alias 不錯誤分裂 | REQ-017 |
| SRC04:semantic:S03 · SRC04:L843 | fact 的 valid/event/recorded 時鐘三者不同 | event time/valid time/version 與 source 可追 | REQ-017 |
| SRC04:semantic:S04 · SRC04:L844 | 固定待推論關係與 observed 對照 | 語義查詢固定 fixture 及推理預期 | REQ-017 |
| SRC04:semantic:S05 · SRC04:L845 | 錯 action schema 及合法 schema 錯 precondition 各送一次 | Action schema 與 precondition 不符必拒 | REQ-017 |
| SRC04:semantic:S06 · SRC04:L846 | 合法 scoped set-label 並讀實際 label | 合法 scope action 實際生效且 postcondition 成立 | REQ-017 |
| SRC04:semantic:S07 · SRC04:L847 | 非法 principal 或 tool capability 試相同 set-label | 非法 policy/tool 權限被真實 enforcement 拒絕 | REQ-017 |
| SRC04:semantic:S08 · SRC04:L848 | 同 key 與 same payload 重播，另獨立測不同 payload | 重送 idempotency key 不重複效果 | REQ-017 |
| SRC04:semantic:S09 · SRC04:L849 | 兩個代理帶同 state version 競爭更新 | 多 agent 衝突/舊 state version 檢測、合法解決 | REQ-017 |
| SRC04:semantic:S10 · SRC04:L850 | 在提交生效後、回執前停止，重啟 replay | 故障/restart/replay 及未知 effect reconciliation | REQ-017 |
| SRC04:semantic:S11 · SRC04:L851 | 舊 ontology snapshot plus 合法遷移與不相容對照 | ontology migration 向後相容／明示合法破壞與回復 | REQ-017 |
| SRC04:semantic:S12 · SRC04:L852 | 帶合成注入及來源缺失的多輪，獨立 reviewer 對照 | Agent trajectory/多輪/注入、來源、中文 guide 及獨立否定驗證 | REQ-017 |

## PB-G01–10：前置資格（不是產品）

遵照 Gate 觀測的必要條件與首敗；有缺件維持 HOLD，未獲獨立資格不交接。

| ID | 動作或觀測條件 | 來源對照 |
|---|---|---|
| PB-G01 來源完整 | 11 MD + manifest 按實際 bytes/版本核對；必需原件與缺件清冊；缺原件、hash 不符→MISSING/HOLD | CTRL01:L425 |
| PB-G02 原意保真 | required atoms exact map、雙向 trace、Reviewer 原件獨立反查；遺漏否定/條件/把 AI 建議當 Owner→FAIL | CTRL01:L426 |
| PB-G03 衝突裁決 | EP/D/ADR/CR 明確處置、來源/權威、未決關鍵項；重大未決或靜默覆蓋→HOLD | CTRL01:L427 |
| PB-G04 Native capability | Work 與目標 Codex/必要 Chat 真能力探針；permission/readback；官網/列表代實測、target 未知→未完整 ready | CTRL01:L428 |
| PB-G05 准入 | 採用版本、上游/hash/license/依賴、安全/回復/授權，必要技術主張證據；未授權、未鎖或未知 hooks→拒絕 | CTRL01:L429 |
| PB-G06 實跑 | 實際版本、功能/trigger、native artifact roundtrip、失敗/修補、恢復；只有安裝、Work 成功但 target 失敗→FAIL/HOLD | CTRL01:L430 |
| PB-G07 工具治理 | 一 writer/controller/state，權限與正負探針；OpenSpec+Spec Kit 雙 Writer、非法全域 hook→FAIL | CTRL01:L431 |
| PB-G08 Blueprint coverage | 四 PACK、A0–A6、規格 refs、B/PB、profiles/Hermes 邊界、原始 ID；缺必要需求、重複 spec、刪 T30→FAIL | CTRL01:L432 |
| PB-G09 施工就緒 | 同核准 Master、預算、DAG、受保護驗收候選/凍結狀態、target 預檢、必要授權；空驗收、缺 grant、目標環境未知→HOLD | CTRL01:L433 |
| PB-G10 evidence/handoff | raw refs、subject/Oracle/runner/version/environment/authority、包 readback、回復、獨立可信判定；stale/foreign/skip/tamper/Maker 自改判定→拒絕 | CTRL01:L434 |

## G01–10：產品合格分維觀測

在指明實作階段實測適用條件，不將其他域或同步前的通過當產品結果。

| ID | 動作或觀測條件 | 來源對照 |
|---|---|---|
| G01 Source & Intent | required source/atom exact coverage、獨立原意審查、核准成果及限制、適用 CR；PB/B2/B7 | CTRL01:L537 |
| G02 Baseline & Plan | 一 writer、frozen exact set/Oracle、ADR/DAG/Profiles/預算、無重大歧義；B2/B7 | CTRL01:L538 |
| G03 Host & Install | 每個聲稱 Chat/Work/Codex 真 private install/trigger/readback、版本、實際 allow/deny/rollback；B1/B3/B7 | CTRL01:L539 |
| G04 Native Execution | 八自、實作/實跑、併行/整合、缺陷/修補、中斷/恢復、無常規技術介入；B3–B7 | CTRL01:L540 |
| G05 Independent Qualification | 實際獨立信任域、受保護 Oracle/holdout、good/bad calibration、DSVT、五維 JQ；B2–B7 | CTRL01:L541 |
| G06 Usable Delivery | 同 candidate 真實私人安裝、實際操作、繁中 guide、備份回復及限制；B3/B7 | CTRL01:L542 |
| G07 Selection Benefit | matched A/B（必要時 C）、所有硬 gate 先成立、provider 採用/移除；無量測則 NOT_MEASURED；B4/B7 | CTRL01:L543 |
| G08 Quant Scope | PoC1 synthetic/paper、時間/風控/對帳/重送/kill switch；無真資金；B4/B7（scope） | CTRL01:L544 |
| G09 Semantic Scope | PoC2 ontology/identity/state/authority/action/deny、conflict/restore/migration/provenance；B4/B7（scope） | CTRL01:L545 |
| G10 Release Evidence | candidate/Oracle/verifier/runner/env/grant/run/raw refs、exact set、權限及 merge SHA 一致；必要 CR 無未解；B7 | CTRL01:L546 |

## AC01–18：產品必要驗收

由個別 Gate 及相應原始 case 判定；受保護讀回後只追認 exact subject，非全域 PASS。

| ID | 動作或觀測條件 | 來源對照 |
|---|---|---|
| AC01 | 原意 atom exact coverage、雙向 trace、否定條件；G01 | CTRL01:L552 |
| AC02 | 歷史否決/取代、候選 vs 核准、缺原件不腦補；G01/02 | CTRL01:L553 |
| AC03 | 實際私人 Plugin 安裝/版本/來源 readback；G03 | CTRL01:L554 |
| AC04 | Chat/Work/Codex 各自真功能 trigger；G03 | CTRL01:L555 |
| AC05 | 真 Blueprint 交接/匯入、schema/ref/version roundtrip；G02/03/04 | CTRL01:L556 |
| AC06 | 單一 Writer，非法修改與重複規格拒絕；G02 | CTRL01:L557 |
| AC07 | 原生 E2E 八自與真實執行；G04 | CTRL01:L558 |
| AC08 | 適用子代理併行、實際隔離工作區、整合/回歸；G04 | CTRL01:L559 |
| AC09 | 預埋缺陷 RED→RCA→repair→同 oracle GREEN；G04/05 | CTRL01:L560 |
| AC10 | Maker 真實無權寫 Oracle/Runner/receipt；G05/10 | CTRL01:L561 |
| AC11 | good pass/bad fail；空/缺/skip/foreign/stale/tamper 拒絕；G05/10 | CTRL01:L562 |
| AC12 | 中斷、checkpoint、重啟、未知效果 reconcile；G04/06 | CTRL01:L563 |
| AC13 | 預算/時間/配額/重試上限、禁止重設；G04/10 | CTRL01:L564 |
| AC14 | 合格 vN 真正開發 vN+1、自身功能變更與獨立 qualification；G04/05/10 | CTRL01:L565 |
| AC15 | clean rebuild/重裝、臨時 scaffolding 移除、永久依賴 pin；G03/06/10 | CTRL01:L566 |
| AC16 | 同 qualified candidate 真私人交付、可用入口；G06 | CTRL01:L567 |
| AC17 | 繁中操作、合成真實使用、Owner 不需讀碼；G06 | CTRL01:L568 |
| AC18 | last-known-good 回滾/reinstall/readback/回歸；G04/06/10 | CTRL01:L569 |
