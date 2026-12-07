# 驗收報告（B5 · 受保護產品驗收 86 案）

## 1. 聲明等級

| 等級 | 狀態 | 依據 |
|---|---|---|
| DESIGNED | 成立 | AMBP `2026.12.05-local.4`，spec `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c` |
| IMPLEMENTED | 成立 | 產品 repo commit（`evidence/B5-EVIDENCE.json` / `evidence/QUALIFICATION-B5-FORMAL-86.json`） |
| EXECUTED | 成立 | 受保護 run **47834842228**（trust-root `e15c284`），86 案 real run |
| VERIFIED | 成立 | 受保護評估器逐案重判：**88/88 checks**（identity、trusted_harness、86 案 raw、observed 凍結值） |
| QUALIFIED | **PASS（scope = product-thin）** | 同上；`required_checks` 六項全 True |
| DELIVERED | 進行中 | 私人安裝／回復／文件已具備；B7 收件與 205 案尚待完成 |
| CLOSED | 未成立 | 見 `CLOSURE-REPORT.md` |

## 2. 受保護 run

| 項 | 值 |
|---|---|
| run | `47834842228`（attempt 1，conclusion success） |
| candidate | `dff28599c7e3352108b8c9537c40131e428a863c`（`session-2026-12-07-flat-v5`） |
| trust-root | `e15c28432887607878e10ef1fea9e37f8f758422` |
| scope | `product-thin` |
| product_subject | ok=true，88 checks 全 true |
| required_checks | candidate_map / metamorphic / structural / behaviour / extended_calibration / product_subject 全 true |
| structural | exit 0，errors []，7/7 mutants 全數被拒，known_bad 非空，checked=expected=291 |
| behaviour | PASS 9/9，`bad_mismatch_cases=["SRC06:T-RAW"]` |
| 證據 | `evidence/qualification-b5/`、`evidence/RESULT-MANIFEST-B5.json`、`evidence/QUALIFICATION-B5-FORMAL-86.json` |

## 3. Exact set（86 案，不增不減）

- **CTRL01**（6）：`CTRL01:AC13`, `CTRL01:AC06`, `CTRL01:AC01`, `CTRL01:AC02`, `CTRL01:AC05`, `CTRL01:AC12`
- **SRC04**（62）：`SRC04:P0-01`, `SRC04:P0-04`, `SRC04:P0-24`, `SRC04:P0-31`, `SRC04:P0-32`, `SRC04:P0-48`, `SRC04:P0-02`, `SRC04:P0-03`, `SRC04:P0-05`, `SRC04:P0-06`, `SRC04:P0-07`, `SRC04:P0-11`, `SRC04:P0-13`, `SRC04:P0-15`, `SRC04:P0-16`, `SRC04:P0-17`, `SRC04:P0-22`, `SRC04:P0-08`, `SRC04:P0-09`, `SRC04:P0-10`, `SRC04:P0-12`, `SRC04:P0-14`, `SRC04:P0-18`, `SRC04:P0-19`, `SRC04:P0-21`, `SRC04:P0-23`, `SRC04:P0-25`, `SRC04:P0-27`, `SRC04:P0-28`, `SRC04:P0-29`, `SRC04:P0-30`, `SRC04:P0-20`, `SRC04:P0-26`, `SRC04:P0-33`, `SRC04:P0-34`, `SRC04:P0-35`, `SRC04:P0-36`, `SRC04:P0-37`, `SRC04:P0-38`, `SRC04:P0-39`, `SRC04:P0-40`, `SRC04:P0-41`, `SRC04:P0-42`, `SRC04:P0-43`, `SRC04:P0-44`, `SRC04:P0-45`, `SRC04:P0-46`, `SRC04:P0-47`, `SRC04:P0-49`, `SRC04:P0-50`, `SRC04:Q01`, `SRC04:Q05`, `SRC04:Q10`, `SRC04:Q11`, `SRC04:Q12`, `SRC04:semantic:S03`, `SRC04:semantic:S05`, `SRC04:semantic:S06`, `SRC04:semantic:S09`, `SRC04:semantic:S10`, `SRC04:T14`, `SRC04:T26`
- **SRC05**（29）：`SRC05:T01`, `SRC05:T02`, `SRC05:T03`, `SRC05:T04`, `SRC05:T05`, `SRC05:T06`, `SRC05:T07`, `SRC05:AC-Q01`, `SRC05:AC-Q03`, `SRC05:AC-Q04`, `SRC05:AC-Q06`, `SRC05:AC-Q07`, `SRC05:AC-Q08`, `SRC05:AC-Q11`, `SRC05:AC-S01`, `SRC05:AC-S02`, `SRC05:AC-S04`, `SRC05:AC-S07`, `SRC05:AC-S08`, `SRC05:AC-S11`, `SRC05:AC-019`, `SRC05:AC-020`, `SRC05:AC-022`, `SRC05:AC-005`, `SRC05:AC-007`, `SRC05:AC-011`, `SRC05:AC-014`, `SRC05:AC-012`, `SRC05:T22`
- **SRC06**（3）：`SRC06:T-E2E`, `SRC06:T-NEG`, `SRC06:T-RAW`

## 4. 本輪驗收器強化（缺口已關閉）

1. **exact-set／唯一性**：要求 86 案逐位一致、ID 與 raw 路徑皆不得重複；少一案再複製另一案不再可能 PASS。
2. **raw observed 獨立重判**：新增 `qualification/product/observed.json` 凍結表，逐案比對 raw `observed`，非只信 harness exit。
3. **可信簽證**：`summary.harness_sha256` 必須等於信任根 `harness.py`；候選自帶 harness 無法自我認證。
4. **Required Check 收斂**：七個 mutant 逐一要求、`known_bad_errors` 非空、`checked_count == expected_count == 291`；behaviour 需 total=9、無 good fail、bad mismatch 恰為 `SRC06:T-RAW`。

驗收器自身負測（同一入口）：control 接受，missing／duplicate／observed 篡改／harness digest／raw exit／raw digest／expected 篡改／subject 綁定／raw 缺檔 **9/9 全拒**。

## 5. 覆蓋率

- **正式受保護覆蓋：86 / 291（29.6%）**
- 剩餘 **205**：CTRL01 52、SRC04 54、SRC05 48、SRC06 50、AMBP 1。
- 未執行案例一律 `NOT_EXECUTED`，不以 N/A 或推論記 PASS。

## 6. 重跑方式

```powershell
# 1) 以 repository_dispatch 觸發（candidate 可換）
$body = @{ event_type="ambp-qualify"; client_payload=@{ candidate_sha="<sha>"; scope="product-thin" } } | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/dispatches" -Body $body -ContentType "application/json"
# 2) 讀回 candidate-result / product-subject / attested-result artifacts
```

## 7. 限制

- 205 案未實作；D10（PoC1/2 真資料版本）維持 PARTIAL。
- 實盤／真資產／Hermes B8 依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
