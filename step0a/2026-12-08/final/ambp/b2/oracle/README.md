# Oracle 候選

`expected.json` 由 `../../acceptance/cases.tsv` 的 expected 派生，只用於 B2 結構與 known-good/bad 校準。它不是受保護 oracle：Maker 可寫此檔，因此不得當正式 PASS 或產品資格。正式 B2 必須由分離身份在 Maker 不可寫的 protected root 重建/凍結，並以同一 digest 讀回。

候選 scope：291 cases；不得刪除、改名或事後改 expected。任何變更走新 baseline/CR，保留舊失敗。
