# 驗收契約

1. **判定權**：只有 `trust-root` 上的 qualification workflow（environment `qualification`）能產生正式 verdict；其輸出以平台 attestation 綁定。
2. **B2 基線**：`b2/b2-freeze.json`（`FROZEN`／`ATTESTED_STRUCTURAL`）凍結 exact set、oracle、fixtures、runner；291 案仍全部 `NOT_EXECUTED`。
3. **B3 薄鏈**：`SRC06:T-E2E`、`SRC06:T-NEG`、`SRC06:T-RAW`、`SRC04:P0-01/04/24/31/32/48`；fixture 見 `b2/fixtures/materialized/`，`SRC06:T-RAW` 為 holdout。
4. **切片驗收**：每切片先由 `fde-assure` 檢查契約與保護，再施工；B3 初期由既有 Bootstrap Protected Qualification 承擔驗收（見 fde-assure 的 bootstrap mode），不得要求尚不存在的產品 skill 先可用。
5. **拒絕條件**：變更 expected、縮減分母、以同名 check／自填旗標／HTTP 200 冒充、以其他宿主成功借用、缺 raw 證據 → 一律拒收並保留原記錄。
6. **跨階段**：`SRC04:T30`（私裝／未授權公開拒絕／復原）與 `CTRL01:AC09`（事故停效／合法裁決／重新准入）維持原階段責任，不提前宣告。
