import json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
delivery = base/"product"/"delivery"
groups = {}
for cid in harness.THIN:
    groups.setdefault(cid.split(":")[0], []).append(cid)
listing = "\n".join("- **{0}**（{1}）：{2}".format(k, len(v), ", ".join("`"+c+"`" for c in v))
                    for k, v in sorted(groups.items()))

acc = """# 驗收報告（B5 · 受保護產品驗收 86 案）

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

{listing}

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
$body = @{{ event_type="ambp-qualify"; client_payload=@{{ candidate_sha="<sha>"; scope="product-thin" }} }} | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/dispatches" -Body $body -ContentType "application/json"
# 2) 讀回 candidate-result / product-subject / attested-result artifacts
```

## 7. 限制

- 205 案未實作；D10（PoC1/2 真資料版本）維持 PARTIAL。
- 實盤／真資產／Hermes B8 依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
""".format(listing=listing)

closure = """# 結案報告（B5 現況）

## 結論

**未達 CLOSED。** 產品在 `product-thin` scope 已取得受保護 **PASS（86 案 / 88 checks）**，
但 291 案分母仍有 **205 案未執行**，且 D10（PoC1/2 真資料版本）為 PARTIAL，故不得宣稱
`PRODUCT_QUALIFIED → DELIVERED → CLOSED` 全部完成。

## 已成立

1. 受保護產品驗收：run `47834842228`，candidate `dff28599`，trust-root `e15c284`，
   product_subject 88/88、required_checks 六項全 True。
2. 驗收器四缺口關閉：exact-set 唯一性、raw observed 凍結重判、trusted harness 綁定、
   Required Check 收斂（7 mutants＋291 分母）。
3. 86 案 exact set 實跑；兩次獨立全量重跑 observed 0 差異。
4. 驗收器負測 9/9 全拒（附 `evidence/VERIFIER-B5-HARDENING.json`）。
5. B3–B5 既有成果（薄鏈、PoC0 50 案、vN→vN+1、clean rebuild、私裝）維持有效。
6. 私人交付：install／UI／upload／backup／restore／rollback 讀回通過。

## 未完成（阻斷 CLOSED）

| 項目 | 現況 | 下一步 |
|---|---|---|
| 剩餘 205 案 | NOT_EXECUTED | 分批擴充 harness／或由受保護 gate 對應證據，逐批升格 |
| D10 PoC1/2 真資料 | PARTIAL | 需真資料版本或明確 no-qualification |
| B7 最終收件 | 未完成 | 交付清單、Owner 驗收與 CLOSED 判定 |
| 正式 CLOSED 判定 | 未成立 | 上述三項完成後重跑受保護驗收並更新本報告 |

## 資源

額外費用 NT$0；未擴張平台權限；未上傳任何憑證。
"""

known = """# 已知限制（B5）

1. **覆蓋率**：正式受保護驗收為 **86/291**；其餘 205 案尚未執行，不得視為已合格。
2. **D10（PoC1/2 真資料）**：維持 PARTIAL；合成 fixture 已通過，但真資料版本未取得。
3. **Chat／Work 入口**：私人 skills-plugin 已建立、安裝並觸發；跨宿主能力仍以各宿主實測為準（`ADAPTERS.md`）。
4. **真 browser**：P0-31/T14 以本機 HTTP 服務驗證；沙箱內 socket 受限時於宿主執行。
5. **實盤／真資產／Hermes B8**：依 `SCOPE-DETERMINATION.md` 保持 NOT_EXECUTED。
6. **workflow 斷言**：`observed.json` 存在性斷言未推送（Maker token 缺 workflow scope）；缺少時評估器仍 fail-closed（`SUMMARY_UNREADABLE`）。
7. **時間相依量測**：AC-007 逾時案例在極短預算下可能完成 0 或 1 個切片；觀測已改為布林值，不凍結時間敏感數字。
"""

for name, text in (("ACCEPTANCE-REPORT.md", acc), ("CLOSURE-REPORT.md", closure), ("KNOWN-LIMITATIONS.md", known)):
    (delivery/name).write_text(text, encoding="utf-8")
    print(name, len(text))
