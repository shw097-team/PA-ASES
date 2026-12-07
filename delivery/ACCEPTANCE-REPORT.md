# 驗收報告（B6 · 正式 86 案 / 候選 185 案）

## 1. 兩層狀態

| 層 | 狀態 | 依據 |
|---|---|---|
| 正式受保護（trust-root `e15c284`） | **PASS，86 案** | run `47834842228`，product_subject 88/88 |
| 候選（`tr-product-subject-b5` @ `ea7f9a9`） | **本機校準 PASS，185 案** | 2×全量 PASS、observed 0 差異、受保護入口模擬 PASS |
| 候選升格 | **未執行**（無隔離管理面） | `ACTION-REQUIRED-trust-root-b6.md` |
| 產品候選 | `session-2026-12-07-flat-v11` @ `82a39cb` | 含三項產品修補 |

## 2. 正式受保護 run（86 案）

| 項 | 值 |
|---|---|
| run | `47834842228`（conclusion success） |
| candidate | `dff28599c7e3352108b8c9537c40131e428a863c` |
| trust-root | `e15c28432887607878e10ef1fea9e37f8f758422` |
| product_subject | 88 checks 全 true |
| required_checks | 六項全 true；7/7 mutants；checked=expected=291 |
| 證據 | `evidence/QUALIFICATION-B5-FORMAL-86.json`、`evidence/qualification-b5/` |

## 3. 候選 185 案（未升格）

- Harness 185/185 PASS ×2；`observed` 跨次 0 差異。
- v11 實際候選樹 pre-flight：harness PASS、受保護入口 PASS（required_checks 六項全 true）。
- 產品修補：
  1. `consume` 拒收空 exact set；
  2. `run_exact_set` 以 `raw/<run_id>/` 保存，避免覆寫失敗 raw；
  3. `deliver` 目錄切換加入有界重試，降低 Windows 檔案鎖造成的暫時 rollback 失敗。
- 證據：`evidence/CANDIDATE-185-CALIBRATION.json`。

## 4. Exact set（候選 185，不增不減）

- **AMBP**（1）：`AMBP:COMP-REVISE`
- **CTRL01**（19）：`CTRL01:AC13`, `CTRL01:AC06`, `CTRL01:AC01`, `CTRL01:AC02`, `CTRL01:AC05`, `CTRL01:AC12`, `CTRL01:AC10`, `CTRL01:AC11`, `CTRL01:AC14`, `CTRL01:AC15`, `CTRL01:AC16`, `CTRL01:AC17`, `CTRL01:AC18`, `CTRL01:PB-N01`, `CTRL01:PB-N05`, `CTRL01:PB-N09`, `CTRL01:PB-N10`, `CTRL01:G08`, `CTRL01:G09`
- **SRC04**（95）：`SRC04:P0-01`, `SRC04:P0-04`, `SRC04:P0-24`, `SRC04:P0-31`, `SRC04:P0-32`, `SRC04:P0-48`, `SRC04:P0-02`, `SRC04:P0-03`, `SRC04:P0-05`, `SRC04:P0-06`, `SRC04:P0-07`, `SRC04:P0-11`, `SRC04:P0-13`, `SRC04:P0-15`, `SRC04:P0-16`, `SRC04:P0-17`, `SRC04:P0-22`, `SRC04:P0-08`, `SRC04:P0-09`, `SRC04:P0-10`, `SRC04:P0-12`, `SRC04:P0-14`, `SRC04:P0-18`, `SRC04:P0-19`, `SRC04:P0-21`, `SRC04:P0-23`, `SRC04:P0-25`, `SRC04:P0-27`, `SRC04:P0-28`, `SRC04:P0-29`, `SRC04:P0-30`, `SRC04:P0-20`, `SRC04:P0-26`, `SRC04:P0-33`, `SRC04:P0-34`, `SRC04:P0-35`, `SRC04:P0-36`, `SRC04:P0-37`, `SRC04:P0-38`, `SRC04:P0-39`, `SRC04:P0-40`, `SRC04:P0-41`, `SRC04:P0-42`, `SRC04:P0-43`, `SRC04:P0-44`, `SRC04:P0-45`, `SRC04:P0-46`, `SRC04:P0-47`, `SRC04:P0-49`, `SRC04:P0-50`, `SRC04:Q01`, `SRC04:Q05`, `SRC04:Q10`, `SRC04:Q11`, `SRC04:Q12`, `SRC04:semantic:S03`, `SRC04:semantic:S05`, `SRC04:semantic:S06`, `SRC04:semantic:S09`, `SRC04:semantic:S10`, `SRC04:T14`, `SRC04:T26`, `SRC04:semantic:S01`, `SRC04:semantic:S02`, `SRC04:semantic:S04`, `SRC04:semantic:S11`, `SRC04:semantic:S12`, `SRC04:Q03`, `SRC04:Q04`, `SRC04:Q07`, `SRC04:Q08`, `SRC04:Q09`, `SRC04:T02`, `SRC04:T03`, `SRC04:T04`, `SRC04:T05`, `SRC04:T06`, `SRC04:T09`, `SRC04:T11`, `SRC04:T12`, `SRC04:T13`, `SRC04:T15`, `SRC04:T01`, `SRC04:T23`, `SRC04:T30`, `SRC04:T16`, `SRC04:T17`, `SRC04:T18`, `SRC04:T24`, `SRC04:T08`, `SRC04:T10`, `SRC04:T25`, `SRC04:semantic:S07`, `SRC04:semantic:S08`, `SRC04:Q06`
- **SRC05**（51）：`SRC05:T01`, `SRC05:T02`, `SRC05:T03`, `SRC05:T04`, `SRC05:T05`, `SRC05:T06`, `SRC05:T07`, `SRC05:AC-Q01`, `SRC05:AC-Q03`, `SRC05:AC-Q04`, `SRC05:AC-Q06`, `SRC05:AC-Q07`, `SRC05:AC-Q08`, `SRC05:AC-Q11`, `SRC05:AC-S01`, `SRC05:AC-S02`, `SRC05:AC-S04`, `SRC05:AC-S07`, `SRC05:AC-S08`, `SRC05:AC-S11`, `SRC05:AC-019`, `SRC05:AC-020`, `SRC05:AC-022`, `SRC05:AC-005`, `SRC05:AC-007`, `SRC05:AC-011`, `SRC05:AC-014`, `SRC05:AC-012`, `SRC05:T22`, `SRC05:AC-001`, `SRC05:AC-002`, `SRC05:AC-003`, `SRC05:AC-004`, `SRC05:AC-006`, `SRC05:AC-008`, `SRC05:AC-009`, `SRC05:AC-010`, `SRC05:AC-013`, `SRC05:AC-015`, `SRC05:AC-021`, `SRC05:AC-Q05`, `SRC05:AC-Q10`, `SRC05:AC-S03`, `SRC05:AC-S05`, `SRC05:AC-S06`, `SRC05:AC-S09`, `SRC05:AC-S10`, `SRC05:T09`, `SRC05:T15`, `SRC05:T19`, `SRC05:T20`
- **SRC06**（19）：`SRC06:T-E2E`, `SRC06:T-NEG`, `SRC06:T-RAW`, `SRC06:T-SET`, `SRC06:T-SKIP`, `SRC06:T-STALE`, `SRC06:T-EMPTY`, `SRC06:T-Q-TIME`, `SRC06:T-Q-SCI`, `SRC06:T-Q-RISK`, `SRC06:T-Q-IDEM`, `SRC06:T-Q-RECON`, `SRC06:T-S-FACT`, `SRC06:T-S-TIME`, `SRC06:T-S-INJECT`, `SRC06:T-S-POLICY`, `SRC06:T-S-RECEIPT`, `SRC06:T-CROSS`, `SRC06:T-OPS`

## 5. 覆蓋率

- 正式生效：**86 / 291**
- 已校準候選：**185 / 291**
- 未執行：**106**（`REMAINING-COVERAGE.md`），一律 NOT_EXECUTED，不記 PASS。

## 6. 聲明等級

| 等級 | 狀態 |
|---|---|
| DESIGNED / IMPLEMENTED / EXECUTED | 成立（含受保護 86 案 real run） |
| VERIFIED | 成立（88/88 獨立重判） |
| QUALIFIED（product-thin） | 成立（86 案）；185 案待升格 |
| DELIVERED | 進行中（安裝/回復/文件已具備，B7 收件未完成） |
| CLOSED | 未成立（106 案與 D10 未完成） |
