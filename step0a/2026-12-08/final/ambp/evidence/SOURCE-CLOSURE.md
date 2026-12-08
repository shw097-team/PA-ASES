# R01 來源適用閉合索引｜2026.12.05-local.4

本索引只記「本候選的適用來源義務、可見原文與可判定落點」，不是產品 PASS，也不是把助理候選升成 Owner 批准。母體與版本以 [sources.json](../governance/sources.json)、[intent-trace.tsv](../governance/intent-trace.tsv)、[repair-atom-delta.tsv](repair-atom-delta.tsv)、[source-lock.tsv](source-lock.tsv) 為準。原始 9 源與控制/審查 bytes 逐一核 SHA；動態產品仍 `PRODUCT_HOLD`。

## 審查邊界與最終結果

| 來源群 | 實際母體／範圍 | 獨立反查結果 | 剩餘限制 |
|---|---|---|---|
| SRC01／SRC07／SRC08／SRC09／SRC10 | 279/279 個 Owner 行都有 trace；問題句 0 個被升為批准；否定/例外抽樣均有非歷史承接 | 最終 fresh reviewer：指定 anchors 與 279 行母體內 no residual semantic blocker | 不是對每個助理長段逐字重述；歷史背景仍按 `NOT_PRODUCT` 保存 |
| SRC04 | 全份 A0–A6、四 PACK、雙域、事件/降級、工具路由、§8；36 單元與 105 個 bound SRC04 case | 最終 fresh reviewer：B01–B11、G01–G06 無 residual semantic blocker；156 scenarios 全部 1 WHEN/1 THEN、0 錯置 | 「非 SRC04 全源逐句閉合」的聲明不擴大 |
| SRC05 | 全份 22 REQ、42 AC、11 gates、22 T；B1–B9 | 最終 fresh reviewer：B2–B9 無語義 blocker；11 類拒絕、VER、T15/T01 路由已補；B1 屬重封 | 兩個歷史附件缺失只限制其獨有 legacy 語義 |
| SRC06 | 全份 128 table-level 原列、Core 30；profile、Quant、Semantic、host、event、durable work | 最終 fresh reviewer：指定 SRC06 範圍 no residual semantic blocker | synthetic/paper 仍 NOT_EXECUTED；不是真 live |
| SRC11 | 7 節／296 行研究報告；只作 SUPPORT | 指定 L47/49/53/71/207/209/228/238/240 等已落到既有規格/案例；未升批准 | 外部引用與平台能力未重新查網，保持 SUPPORT/NOT_MEASURED |
| CTRL01–04、IB、兩 AUDIT | 控制/來源/AUDIT 只作權威與 finding 路由 | 36 單元守門、22 指紋、55 文件變異、14 路由變異、8 ZIP 變異均實跑 | 歷史 registry 不是本次 PASS；舊環境結果不移植 |

## 可逆與不可偽造

- **Owner 行**：279/279 有 trace；109 個問題 atom 全 `approval=NONE`；57 個 `DESIGN_CANDIDATE` 全不明示批准。問題句型但非 `QUESTION` 者為 0。
- **來源差量**：`repair-atom-delta.tsv` 108 條逐字原話、檔 SHA、REQ/case/slice；機械覆蓋率不代表語義變綠。
- **反向**：156 個 scenario 皆有唯一 REQ 前綴；102 個具名 scenario/case 可反查，26 組 base 正常/拒絕共用 requirement 級綁定（既有設計）。291 個 case / 291 個 binding 一對一，0 unresolved；`cases.tsv` 全 `NOT_EXECUTED`。
- **歷史缺件**：[attachment-resolution.tsv](../governance/attachment-resolution.tsv) 兩個舊資產只記預期 SHA 與相依 HOLD；不以轉述補件，不重啟 W0。
- **熱度/外部研究**：SRC08 L12111/L12114/L12117 與 SRC11 外部 citation 只作 SUPPORT；未授權查網，`NOT_MEASURED`，不造假評論量或平台能力。

## 本輪判定

本版在九源**適用**義務、36 單元、雙 AUDIT finding 路由、產品 case 設計與來源反查上，已達本輪 fresh review 的「無 residual semantic blocker」；仍不能把這句延伸為：

1. 產品 B2/B3–B7 已實作或已驗；
2. PB4 已有可信 runner/身份或 Maker 不可寫保護；
3. 兩個歷史缺件的獨有 legacy 語義已承接；
4. 可公開、交易、真部署或對外發布。

因此交付狀態仍是 `AMBP_PARTIAL / PROPOSED`、`PRE_BOOTSTRAP_HOLD`、`PRODUCT_HOLD`；若後續同版重封與 §6.1 記錄成立，才可按 Owner 既有委派處理主用/接續，不另開產品範圍。
