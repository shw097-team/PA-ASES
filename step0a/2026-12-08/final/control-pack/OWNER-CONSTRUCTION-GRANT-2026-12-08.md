# OWNER CONSTRUCTION GRANT · 2026-12-08

Owner 已明示採用 STEP 0A 四類工件，並授權同一 `PA-ASES-NATIVE-CONSTRUCTION` 進入 W0–W5 施工。

| 欄位 | 值 |
|---|---|
| 授權事件 | 2026-12-08T20:01:15+08:00（Asia/Taipei） |
| Mission | `PA-ASES-NATIVE-CONSTRUCTION` |
| 階段 | STEP 0A 已採用；STEP 0B／W0 可開始 |
| 施工根 | `<R>`（`R`） |
| 施工根 | `R\_construction\PA-ASES-NATIVE-CONSTRUCTION`（`M`） |
| 控制包 | `PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.1.md` |
| 時限 | 最長 12 小時，至 2026-12-09T08:01:15+08:00，或較早平台上限／撤回 |
| 額外費用 | NT$0 |
| 活動子代理 | 最多 3 個 Native subagents |
| 同根因策略 | 最多 2 種不同修補策略，保留歷史消耗 |
| 配額 | 不重置帳戶配額 |

## 授權範圍

- W0：停舊 Writer、保全、grant／餘額／UNKNOWN 對帳、讀 ACTIVE-TARGET、由唯一 Writer 合法落盤 A01–A08、重驗受影響責任、更新 RESUME。
- W1–W5：按 r2.1 與原 AMBP 契約施工、測試、研究、修補、恢復、驗收、交付。
- 只使用既有工具鏈、OpenSpec 唯一 Writer、既有 Git／Python／Node／PowerShell 與已准入 Skills。
- 公開協作限 `https://github.com/shw097-team/PA-ASES`；不 force、不改 main／trust-root。

## 不在授權內

- 不讀取或代用管理憑證；不由 Maker 執行正式升格。
- 不改 `ACTIVE-TARGET` 指標、canonical spec、原 ZIP、approval／grant、Ruleset 或 trust-root。
- 不把 `product-thin PASS`、CI SUCCESS 或本 STEP 0A 核驗當產品資格。
- 不降低 291 分母、JQ 五維、D01–D18、BX01–10 或原 expected。
- 不宣告 `PRODUCT_QUALIFIED → DELIVERED → CLOSED`，除非原契約全部成立。

## W0 第一入口

`<R>\_construction\PA-ASES-NATIVE-CONSTRUCTION\STEP0A-REPAIR-2026-12-08\delivery\W0-HANDOFF.md`
