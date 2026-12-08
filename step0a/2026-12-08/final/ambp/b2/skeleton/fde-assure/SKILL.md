# fde-assure · B2 skeleton only

**Status：`SKELETON_NOT_INSTALLED`；不是產品 Plugin，也不代表 B3 已開工。**

- 角色：Independent assurance
- 最小責任：contract readiness、fresh review、actual blackbox/negative、J5/JQ、requalify；輸出 finding。
- 必須拒絕：不改 candidate/oracle；不因角色名自稱 independent。
- 正式行為權威：../../../openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md
- 施工入口：../../../BOOTSTRAP-START.md

## Bootstrap mode（B3 初期）

本 skill 尚未建造，因此 **B3 前段不得要求它先可用**。此時的獨立驗收由既有的 **Bootstrap Protected Qualification** 承擔：

1. 從 `refs/heads/trust-root` 執行 `protected-qualification`（environment `qualification`）。
2. 以平台 attestation 綁定 receipt，並以 `b2/b2-freeze.json` 的 oracle／exact set 作判定。
3. finding 記在 `b2/CALIBRATION-EXTENDED.json` 風格的結構化檔，不另建治理。

當 `fde-assure` 實際封裝、安裝、觸發並通過同宿主驗收後，才由它接手；接手前不得宣稱「已具獨立驗收」，也不得把 bootstrap 結果記成產品 verdict。
