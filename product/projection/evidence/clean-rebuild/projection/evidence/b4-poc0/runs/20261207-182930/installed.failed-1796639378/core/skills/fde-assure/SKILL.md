---
name: fde-assure
description: 在受影響施工前做 readiness 檢查，或在候選完成後以 exact set 獨立重判 raw 證據；拒絕缺案、skip、tamper、stale、foreign。當使用者要驗收、要判斷某批結果是否可信時使用。
---

# fde-assure（Assurance 端）

## readiness（開工前）
```text
python -m pa_ases assure-readiness --bundle <bundle> --oracle <oracle.json> --exact <ids> --subject <subject>
```
檢查：bundle digest、Oracle 存在且不在 subject 可寫範圍、exact set 非空且無重複、runner 覆蓋每個 ID。
任一缺 → `HOLD`，禁止該切片新效果。

## qualification（候選完成後）
```text
python -m pa_ases assure-run     --root <root> --exact <ids>
python -m pa_ases assure-consume --receipt <receipt.json> --exact <ids> --subject <subject> --oracle <oracle.json>
```
判準（全部合取）：
- exact set 與要求完全相等，無缺、無多、無重複；
- 每個 case 自己一份 raw，`exit == 0`；
- subject tree digest 與本次一致（非 stale/foreign）；
- 每案 expected 與凍結 Oracle 相同（非 tamper）；
- `skipped`、`expected_echo_only` 一律拒。

## 邊界
本 skill 不簽正式 verdict；正式判定只在 `trust-root` 受保護 qualification。本地結果標 `TEST_ENV_ONLY`。
