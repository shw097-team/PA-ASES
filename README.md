# PA-ASES｜私人優先的自主建置產品（公開工程基線）

本 repo 同時包含可私人安裝的產品與公開驗收基線：

- **產品**：`src/`、`core/`、`delivery/`、`packages/`、`plugin-dist/`、`scripts/`、`tests/`
- **驗收基線**：`b2/`、`acceptance/`、`qualification/`、`openspec/`
- **信任根**：`refs/heads/trust-root`（ruleset `28907936`，empty bypass）；main 受 ruleset `28904758` 保護

## 現況（2026-12-09）

- 正式產品判定仍為 **226/291**、JQ 五維 **NOT_PASS**（J1–J4 true、J5 待獨立簽署）、tasks **0/12**、`PARTIAL_HOLD`。
- 最近受保護 PASS：`3743fc7`（run `48127261693`）與 `9cdf10a`（run `48135657381`），226 案 0 rejected。
- 65 案待 Maker 以外的獨立裁決；卷宗與簽署表在 `delivery/`，不把卷宗數當 PASS。
- 本分支是交付候選；**合併後 main 才含產品**，合併前的 main 只有資格骨架。
- 正式升格需要真正隔離的管理 principal 與 `pa-ase/qualified` required check；Maker 目前仍具 repo admin，不能用於升格。

## 入口

- `delivery/START-HERE.md` — 第一次啟動與使用
- `delivery/USER-GUIDE.md` — 繁中操作說明
- `delivery/RESUME.md` — 當前狀態與歷史
- `delivery/ACTION-REQUIRED-R25.md` — 真正外部阻擋
- `delivery/KNOWN-LIMITATIONS.md` — 已知限制

## 邊界

本 repo 不含 secrets、私人資料、holdout 或未授權來源；也不宣告 `PRODUCT_QUALIFIED`／`DELIVERED`／`CLOSED`。
