import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
d = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
by = {}
for c in d["cases"]: by.setdefault(c["status"], []).append(c)
def lst(status, what):
    return "\n".join(f"- `{c['case_id']}` — {what}（{c['blocker']}；證據：{c['evidence']}）" for c in by.get(status, []))
text = f"""# CLOSED 檢查清單（最後一哩）

## 0. 現況（權威）
- trust-root `eda1b49ca43397c3903c0a136eb038fbe6efde27`，214/291 正式 PASS
- run `47880741417`，216/216 checks，jobs 全 success
- JQ J1–J4 true；J5 **待獨立簽署**
- 剩餘 {d['remaining']} 案：EXEC_ELSEWHERE 19、EVIDENCE_AVAILABLE 8、PARTIAL_EVIDENCE 22、HUMAN_REQUIRED 18、HOST_REQUIRED 6、AGGREGATE_PENDING 2、EXCLUDED_SCOPE 2

## 1. JQ J5 獨立簽署（唯一不可自核項）
簽署者需與 Maker 分離。輸入：
1. `evidence/QUALIFICATION-B7-FORMAL-214.json`（run 47880741417）
2. `evidence/PROMOTION-RECEIPT-214.json`（old 5e4d368 → new eda1b49；ruleset active）
3. `evidence/promotion-214/RESULT-MANIFEST.json`（required_checks、jq、negatives）
4. 291 分母與 observed/oracle/harness 雜湊（manifest 內）

簽署內容：確認 exact-set=214、raw 重判一致、6 個攻擊負測全拒、required_checks 全 true、JQ J1–J4 成立，且 Maker 未能寫入受保護 oracle/validator。

## 2. 人工見證（{len(by.get('HUMAN_REQUIRED', []))} 案）
{lst('HUMAN_REQUIRED', '需人工觀察/量測')}

## 3. 真宿主（{len(by.get('HOST_REQUIRED', []))} 案）
{lst('HOST_REQUIRED', '需 Chat/Work/Codex 實機 install/trigger/readback')}

## 4. 證據在手、待裁決（{len(by.get('EVIDENCE_AVAILABLE', []))} 案）
{lst('EVIDENCE_AVAILABLE', '證據已在手，需正式裁決')}

## 5. 部分證據（{len(by.get('PARTIAL_EVIDENCE', []))} 案）
{lst('PARTIAL_EVIDENCE', '僅部分成立')}

## 6. 已交叉覆蓋（{len(by.get('EXECUTED_ELSEWHERE', []))} 案）
{lst('EXECUTED_ELSEWHERE', '由已執行案例/正式 run 覆蓋')}

## 7. 聚合（{len(by.get('AGGREGATE_PENDING', []))} 案）
{lst('AGGREGATE_PENDING', '取決於上述完成')}

## 8. 排除（{len(by.get('EXCLUDED_SCOPE', []))} 案）
{lst('EXCLUDED_SCOPE', 'scope 外')}

## 9. D10 決策
合成 PoC1/PoC2 已合格；真資料版本可選：
- (a) 提供真資料版本並另行 qualification；或
- (b) 明示 `no-qualification for real-data variants`，D10 以 synthetic 定案。

## 10. 最終收件
1. 完成 J5 與見證後，將結果寫入 `delivery/CLOSURE-REPORT.md`（CLOSED 判定、簽署者、日期、run id）。
2. 若期間有任何變更，重新 promotion 並綁定最新 evidence 後再簽署。
3. 保持 ruleset `28907936` active；不得以 bypass 取代簽署。
"""
for p in (ws/"CLOSED-CHECKLIST.md", base/"evidence"/"CLOSED-CHECKLIST.md", base/"product"/"delivery"/"CLOSED-CHECKLIST.md", ws/"product"/"delivery"/"CLOSED-CHECKLIST.md"):
    p.write_text(text, encoding="utf-8")
b7 = json.loads((ws/"B7-CLOSING-PACKAGE.json").read_text(encoding="utf-8"))
b7["remaining_status_counts"] = d["counts"]
(ws/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("checklist written", len(text))
