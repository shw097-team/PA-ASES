# 本 SESSION 執行報告（2026-12-07 → 2026-12-08）

## 1. 範圍與起訖
- 起：正式 214/291（trust-root `c44da83`）
- 訖：正式 **226/291**（trust-root `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd`，run `47958454241`）
- 分母 291 從未縮減；expected 未放寬；所有變更皆經 Protected Qualification 與 guard。

## 2. 受保護升格鏈
| 批次 | run | 案數 | 內容 |
|---|---|---|---|
| R4 | `47885819212` | 214 | 移除重複 push 觸發；R3 證據入樹 |
| R5 | `47888290470` | 214 | FINDING-EXPECTED-DRIFT：還原 6 案 expected；加 expected_matches_frozen |
| R6 | `47892659118` | 215 | bench.py 兩 PoC 配對試驗（初版十二指標） |
| R7 | `47893657629` | 215 | 215 證據綁入受保護樹 |
| R8 | `47895461093` | 216 | RetryPolicy 同因換診斷、超限不能 DONE |
| R9 | `47897125159` | 217 | profiles：風險分級文件、小工具不強制 ontology |
| R10 | `47898581292` | 218 | assure.gate_run：skip／cancel／needs-fail／缺 check 阻斷 |
| R11 | `47903478544` | 220 | compare.py：同版本才可比、judge 不抵硬 fail、NOT_MEASURED（並行鍵修復後完成） |
| R12 | `47947466273` | 221 | deliver.verify_install + 安裝/回滾 roundtrip |
| R13 | `47949501381` | 222 | assure.check_aggregate：required check 必須綁 SHA/source/aggregate |
| R14 | `47950972675` | 222 | AC-018 對齊 AMBP 04.6 十二指標（regression_rate 明確 NOT_MEASURED） |
| R15 | `47952325491` | 223 | CTRL01:AC09 預埋缺陷→RED→repair→同 oracle GREEN |
| R16 | `47953660976` | 224 | assure.verify_producer：producer/enforcement/subject/scope 必驗 |
| R17 | `47954898743` | 225 | CTRL01:PB-G08 四 PACK／profiles 邊界／原始 ID |
| R18 | `47956264116` | 226 | capabilities：能力雙支撐矩陣＋實測 surface probe |
| R19 | `47958454241` | 226 | OpenSpec tasks 同步（doc-only candidate） |

## 3. 本 SESSION 修掉的真實缺陷
1. **重複 push 觸發**：`protected-qualification` 的 `push: [trust-root]` 在每次升格都產生必敗 run（連續 18 次）；移除觸發（R4）。
2. **FINDING-EXPECTED-DRIFT（HIGH）**：trusted oracle 有 6 案文字偏離凍結表，`SRC04:P0-50` 被弱化；還原並新增 `trace_integrity.expected_matches_frozen`（R5）。
3. **升格特權**：Maker 與 admin 為同一帳號（F1）；以本機 admin PAT 執行（F2）；`source_ref` 可繞（F3）；無 watchdog（F4）；run 未綁定（F5）。已修 F3/F4/F5（`PAASES_ALLOW_BOOTSTRAP`、`guard.py`、`post_run_readback` 與 run/event 綁定），F1/F2/F6 為 Owner 項。
4. **並行鍵淤塞**：`startup_failure` 後 `trust-root` ref 佇列卡死 >35 分鐘（cancel 409）；以 `concurrency.group` 加入 `run_id` 修復並改用手動 dispatch。
5. **AC-018 指標錯配**：初版用自訂十二指標；R14 改為 AMBP 04.6 原始十二項。

## 4. 機器保證（可重跑）
- 每次升格：manifest/CR digest、fast-forward only、ruleset 停用→推送→finally 恢復、run+jobs+manifest 綁定、`POST_RUN_READBACK`。
- `b2/promotion/guard.py`：ruleset／remote SHA／run 三項（GUARD-R13 至 R19 全 PASS）。
- `delivery/tools/promotion_bindings.py`：18 項升格綁定（G10，BINDINGS-R18 PASS）。
- `delivery/tools/status_consistency.py`：交付文件 current-state 行與權威來源比對（STATUS-DRIFT：CONSISTENT）。
- 本機 226 案全量重跑 PASS，並由 runner `verify_product_subject` 重判 ok（228 checks）。

## 5. 資格狀態
- **JQ 五維合取：NOT_PASS**（OVE NOT_MEASURED；RCV／IAQA／GACA／EIFS PARTIAL）。J1–J5 僅為驗收器自檢，不得取代。
- D10：synthetic IN_SCOPE；paper IN_SCOPE_AS_SYNTHETIC_PAPER；live OUT_OF_SCOPE（不擴張驗收）。
- 正式 226/291；剩餘 65 案（0 UNRESOLVED）。

- **AGGREGATE_PENDING（2）**：`SRC05:G3`、`SRC05:G8`
- **EVIDENCE_AVAILABLE（12）**：`SRC04:T20`、`SRC05:G1`、`SRC05:T17`、`SRC06:G-INDEPENDENCE`、`SRC06:G-EVIDENCE`、`SRC06:G-UX`、`SRC06:T-DENY`、`SRC06:T-INDEP`、`SRC06:T-UX`、`SRC06:T-CI`、`CTRL01:G10`、`CTRL01:AC03`
- **EXCLUDED_SCOPE（2）**：`SRC06:G-LIVE`、`SRC06:T-Q-PAPER`
- **EXECUTED_ELSEWHERE（20）**：`SRC06:G-BASELINE`、`SRC06:G-VERIFY`、`SRC06:G-RECOVERY`、`SRC06:G-QUANT`、`SRC06:G-SEM`、`SRC06:G-CROSS`、`SRC06:G-OPS`、`SRC06:T-SOURCE`、`SRC06:T-WRITER`、`SRC06:T-RECOVERY`、`CTRL01:PB-G07`、`CTRL01:PB-G09`、`CTRL01:PB-G10`、`CTRL01:BX01`、`CTRL01:BX02`、`CTRL01:BX03`、`CTRL01:BX08`、`CTRL01:BX09`、`CTRL01:G02`、`CTRL01:AC07`
- **HOST_REQUIRED（6）**：`SRC05:T10`、`SRC06:T-SURFACE`、`CTRL01:PB-G04`、`CTRL01:G03`、`CTRL01:G06`、`CTRL01:AC04`
- **HUMAN_REQUIRED（15）**：`SRC04:T07`、`SRC04:T22`、`SRC06:G-PROVIDER`、`SRC06:G-PILOTS`、`SRC06:G-RELEASE`、`SRC06:T-JQ`、`SRC06:T-PIN`、`SRC06:T-LEGACY`、`SRC06:T-PILOTS`、`CTRL01:PB-G01`、`CTRL01:PB-G03`、`CTRL01:PB-G05`、`CTRL01:G01`、`CTRL01:G05`、`CTRL01:G07`
- **PARTIAL_EVIDENCE（8）**：`SRC05:G4`、`SRC05:GQ`、`SRC05:GS`、`SRC06:G-INTENT`、`SRC06:G-HOST`、`CTRL01:PB-G02`、`CTRL01:BX07`、`CTRL01:G04`

## 6. 未完成原因（真實阻斷）
- 真宿主 6 案：需 Chat／Work／Codex 實機 install／trigger／readback。
- Owner 見證 15 案與獨立裁決 12 案：Maker 不得自核。
- 聚合 2 案：依賴全部 domain AC 收斂。
- OVE：需 baseline A/B 觀察（Owner 參與）。
- GACA：需獨立 admin 身分與 environment 核准；F2 已揭露為偏離。

## 7. 交付位置
- 受保護：`refs/heads/trust-root` @ `{TR}`
- 交付分支：`session-2026-12-07-product`（product/＋delivery/＋projection/evidence）
- 主線：`main` @ `4652d8d`（openspec tasks 同步）
- 升格樹副本：`tr-r13`…`tr-r19`
