# Qualification status（2026-12-09）

- Trust root：`refs/heads/trust-root`（ruleset `28907936`，empty bypass）。
- Trigger：Maker `repository_dispatch`；實際 workflow 固定於 `trust-root`。
- 最近受保護 PASS：
  - `3743fc7`（mainline candidate）— run `48127261693`，226 案、trace 291、`product_subject` required/ok/required_checks_ok 全 true、J1–J4 true。
  - `9cdf10a`（delivery candidate）— run `48135657381`，同上。
- 正式產品：**226/291**；剩餘 65 案待 Maker 以外身分逐案裁決。
- JQ：J1–J4 true，J5 待獨立簽署；五維合取 **NOT_PASS**。
- OpenSpec tasks：**0/12**（main 曾標示的 9/12 無退出證據，已由交付候選校正）。
- Main：合併前仍只有資格骨架；交付 PR open，未合併。
- `pa-ase/qualified`：尚未部署／未列入 required check；Maker token 目前具 admin，隔離未成立。
- 狀態：`PARTIAL_HOLD`；不宣告 `PRODUCT_QUALIFIED`／`DELIVERED`／`CLOSED`。

本檔是公開狀態摘要；完整證據與裁決材料在交付分支與本機 evidence，不以摘要代替獨立 verdict。
