# JQ 五維獨立裁決包（PA-ASES B7 / 226 案）

本包供**與 Maker 分離**之獨立裁決者（Owner 或 IV&V）使用。Maker 不得自核。

正式產品資格為 **JQ 五維合取 OVE／RCV／IAQA／GACA／EIFS**（見 \delivery/JQ-5D.md\）。下列 J1–J5 僅為驗收器自檢，**不得**取代五維合取。

## 1. 受驗對象（固定值）

| 欄位 | 值 |
|---|---|
| Repository | `shw097-team/PA-ASES` |
| Protected ref | `refs/heads/trust-root` |
| Trust-root commit | `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd` |
| Protected run | `47958454241`（conclusion `success`） |
| Ruleset | `28907936`（`active`） |
| Product candidate | `79850e1ecb96fc270e0a7a1943a74a8954001c34` |
| Harness cases（exact set） | 226（分母 291，未縮減） |
| product_subject checks | 228/228 true |
| RESULT-MANIFEST sha256 | `733a7c0264352bed6560192c22cceb0bc60d6d5ac63abfdbcfbdf23fcdd15f97` |
| Trusted workflow sha256 | `83307b26e4eac7921a4f1c094c425bebb95f0e7cb0bd2b99637ec178e0a36a91` |

## 2. 驗收器自檢五項（J1–J5，非產品資格）

1. **exact set 綁定**：run 之 `candidate_map` 為 true，226 個 case id 與 trusted harness `THIN` 完全一致（無增、無減、無重複）。
2. **oracle 不可竄改**：run 之 `metamorphic` 為 true，且下列 8 個負測全為 `ok: true`：
   `co_tampered_oracle_known_good_manifest_rejected`、`control_accepted`、
   `fixture_artifact_path_mismatch_rejected`、`fixture_missing_rejected`、
   `freeze_digest_mismatch_rejected`、`tampered_cases_tsv_rejected`、
   `tampered_exact_set_rejected`、`tampered_spec_rejected`。
3. **raw 獨立重判**：`protected-receipt.json` 之 observed 與 `RESULT-MANIFEST.json` 之逐案 verdict 一致，且 raw 依 `run_id` 保存、未被改寫。
4. **required checks**：`candidate_map`、`metamorphic`、`trace_integrity`、`structural`、`behaviour`、`extended_calibration`、`product_subject` 全為 true；`trace_integrity` 為 291 案唯一、324 links／291 phases 全解析、spec 雜湊相符。
5. **信任邊界**：`ADMIN-BYPASS-PROBE.json` 顯示 Maker 憑證以「直推 verifier 竄改」與「force-push 回捲」兩種方式嘗試寫入 `trust-root` 均被平台以 GH013 拒絕，分支 SHA 未變、ruleset 於探測期間為 `active`；Maker 未取得 ruleset 或 secret 權限。

## 3. 取得證據（唯讀）

```bash
gh run view 47958454241 --repo shw097-team/PA-ASES --json conclusion,jobs
gh run download 47958454241 --repo shw097-team/PA-ASES -n candidate-result -D ./j5
sha256sum ./j5/RESULT-MANIFEST.json     # 應為 8db0af88…81c8a
gh api repos/shw097-team/PA-ASES/rulesets/28907936 --jq .enforcement   # active
gh api repos/shw097-team/PA-ASES/commits/trust-root --jq .sha          # d2dce0e…
```

離線副本：`evidence/promotion-226-r2/RESULT-MANIFEST.json`、`evidence/promotion-226-r2/protected-receipt.json`、`evidence/QUALIFICATION-B7-FORMAL-226-R2.json`、`evidence/PROMOTION-RECEIPT-226-R2.json`、`evidence/ADMIN-BYPASS-PROBE.json`。

## 4. 簽署模板

```
JQ J5 SIGN-OFF
簽署者：____________________（角色：Owner / IV&V，與 Maker 分離）
日期：______________________
受驗 run：47958454241   trust-root：fb7c1a6c18c3cd5935067404e375d32cc0eecdbd
RESULT-MANIFEST sha256：733a7c0264352bed6560192c22cceb0bc60d6d5ac63abfdbcfbdf23fcdd15f97

[ ] 1 exact set = 215，與 THIN 一致
[ ] 2 八個 metamorphic 負測全拒
[ ] 3 raw 重判一致、per-run 保存
[ ] 4 七項 required checks 全 true、trace_integrity 291×6（含 expected_matches_frozen）
[ ] 5 Maker 未能寫入 trust-root／oracle（含 bypass probe）

結論：J5 = PASS / FAIL（劃除一項）
備註：__________________________________________
簽章：______________________
```

簽署後請將本檔 §4 填妥版本提交至 `delivery/`，並在 `CLOSURE-REPORT.md` 引用；此即 CLOSED 之唯一決定性輸入。
