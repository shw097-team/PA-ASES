# R62 — 2026-12-12 ChatGPT 私人雲端外掛換裝（A 案：刪舊→上傳最終版）

去敏公開投影；私人 raw、備份與安裝樹留在 Mission 私域。產品仍是
`PRODUCT_HOLD`、`release_allowed=false`，J5 pending。本次只處理 ChatGPT
個人（雲端）外掛，不改變正式資格，也不宣稱 Chat／Work 已驗收。

## F1 基線（繼承，不重建）

- `engineering-main` HEAD `8a9493e`、tree `54b886d`、clean；`main` 同點。
- 受保護 run `48927996759` PASS（226/226、7/7 checks、J1–J4、J5 pending）。
- 最終封裝 `plugin-dist/`：FDE `0.1.0`、Compiler `0.3.4`。
- 本機 Codex plugin `pa-ases-local` 兩個 plugin installed+enabled（R60），
  本輪未改動。

## F2 問題與實測（換裝前）

ChatGPT「新增 → 上傳外掛程式封存檔」可讀取 `plugin.json`，但同名不可覆蓋：

```
已有名為「pa-ases-fde-stack」的外掛程式。
已有名為「pa-ases-blueprint-compiler」的外掛程式。
```

雲端舊件與最終版落差（實測）：`PA-ASES FDE Stack` 版本 `0.1.0`（舊內容）、
`PA-ASES Blueprint Compiler` 版本 **`0.3.0`**（最終為 `0.3.4`）。ChatGPT 介面
沒有就地更新入口（外掛頁只有「設定／在對話中試用」，設定頁只有
「解除安裝／刪除外掛程式」）。因此採 Owner 裁決的 A 案：先刪舊、再上傳最終版。

## F3 換裝（已執行，含確認）

刪除前先在本機私域做可還原備份（`_attic-plugin-cloud-2026-12-12/`，內容取自
`created-by-me-remote` cache 的完整舊件，含 `.codex-plugin/plugin.json`）：

| 舊件 | 備份 zip SHA-256 |
|---|---|
| `pa-ases-fde-stack` 0.1.0 | `1D2F4CEBBAF3663E23AB98B08298EA54DD0FE55E57108953180CC25444BFBE40` |
| `pa-ases-blueprint-compiler` 0.3.0 | `68BCBE82A6068EC47ED06B4CEF4ACD659571566C5DCDC67A5A8A3BAC7034CE04` |

刪除（Owner 於對話中對 A 案逐項授權；UI 二次確認文案：
「是否刪除 …？這會永久刪除外掛程式，且無法復原。」）：

| 舊外掛 id | 版本 | 結果 |
|---|---|---|
| `Plugin_650313b688448191aae95f0c809c4919` | 0.1.0 | 已刪除；設定清單不再出現 |
| `Plugin_b3dea8e0a438819199e3f89805784735` | 0.3.0 | 已刪除；設定清單不再出現 |

上傳最終封存（bytes 與 `plugin-dist/` 逐檔 SHA-256 相等，上傳前已核）：

| 上傳檔 | 大小 | SHA-256 |
|---|---|---|
| `pa-ases-fde-stack.zip` | 7,583 B | `A1DD0146D19027A6DC209954F3545670ACA7A68DA5C786D00F871E19C73DCA9E` |
| `pa-ases-blueprint-compiler.zip` | 5,480 B | `0935B16BC42D5BBB72822072A318B4694F955655A274CCD5ABEE1A6A72772DB9` |

新件 id：`PA-ASES FDE Stack` → `Plugin_b407b0c74fa08191b2a520c6e5633bae`；
`PA-ASES Blueprint Compiler` → `Plugin_ad8e8507b4e481919dcbece0eaecd799`。
兩者建立後各按一次「安裝外掛程式」，UI 回「已安裝 … 外掛程式／立即試用」。

## F4 讀回（真實 UI）

| 檢查 | FDE | Compiler |
|---|---|---|
| 版本 | `0.1.0` | `0.3.4` |
| 技能 | 3（fde-assure／fde-deliver／fde-execute） | 1（blueprint-compile） |
| 技能開關 | 三個皆 `使用 … = 1` | 已啟用 |
| 個人群組 | 你的雲端外掛程式 | 你的雲端外掛程式 |
| 對話外掛選單 | 可掛載 | 可掛載 |

技能說明已換成最終版文字（例：`fde-assure` 由「做 readiness 檢查」改為
「確認 expected/fixture/Oracle 與寫域一致…」，`fde-deliver` 改為
「對已取得適用證據且 digest 相同的 subject 做私人建置…」），與
`plugin-dist` 內 `SKILL.md` frontmatter 一致；舊文案已不存在。

## 限制

- ChatGPT 不提供 `SKILL.md` 全文讀回；已驗證的是清單／版本／技能名／
  frontmatter 說明與啟用狀態，**未**逐 byte 讀回正文。上傳 byte 相等由
  SHA-256 事前核對保證。
- 依 Owner addendum，Chat／Work 實測不在本次分母；此處僅完成雲端
  建立、安裝與可掛載，不宣稱已驗收。
- 平台若日後提供就地更新，仍應改走官方 update 路徑，不再用刪除換裝。

## 檔案

| 檔案 | 內容 |
|---|---|
| `cloud-plugin.json` | 舊／新外掛 id、版本、zip 與備份 digest、讀回結果（去敏） |
