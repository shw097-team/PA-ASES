import json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
groups={}
for cid in harness.THIN: groups.setdefault(cid.split(":")[0],[]).append(cid)
listing="\n".join("- **{0}**（{1}）：{2}".format(k,len(v),", ".join("`"+c+"`" for c in v)) for k,v in sorted(groups.items()))
acc = """# 驗收報告（B7 · 正式 86→195→200 案）

## 1. 受保護狀態

| 項 | 值 |
|---|---|
| 現行 trust-root | `f96456caa46ba2a9fcbb0aca3313110114cc5491`（195 案，已升格） |
| 195 案正式 verdict | run **47858687780** PASS，product_subject 197/197 |
| 升格 receipt | run 47858687780/47859532263，ruleset 恢復 active |
| 200 案候選 | `tr-product-subject-b5`（下一批次，本機校準） |
| 正式覆蓋 | **195/291**；候選 200/291 |
| 剩餘 | **91**（`REMAINING-ADJUDICATION.json`） |

## 2. Exact set（200，候選）

{listing}

## 3. 升格能力
`b2/promotion/promote.py` 已實跑兩次（e15c284→032378e→f96456c）：manifest 驗證、fast-forward、
ruleset 停用/恢復、讀回、dispatch、manifest 驗證、promotion receipt。
Environment `promotion` 已建立；workflow 已進 trust-root。
唯一未完成的自動化前置：environment secret `PAASES_ADMIN_TOKEN`（管理憑證無 Secrets 權限，需 Owner UI 一次性新增）。

## 4. 聲明
- VERIFIED：195 案（197/197）
- 200 案：本機校準，待下一批次升格
- CLOSED：未成立（91 案與 D10 收件）
""".format(listing=listing)
closure = """# 結案報告（B7 現況）

**未達 CLOSED。**
- 正式受保護：**195/291**（run 47858687780，197/197 checks；trust-root `f96456c`）
- 候選：**200/291**（本機校準 200/200）
- 剩餘：**91 案**（逐案裁定見 `REMAINING-ADJUDICATION.json`）
- 升格能力：已實跑兩次；environment `promotion` 與 workflow 已就位；缺一次性 environment secret。

## 未完成
| 項目 | 現況 | 續行 |
|---|---|---|
| 200 案升格 | 待下一次 promotion | 更新 manifest/expected_old 後執行 |
| 91 案裁決 | 分類完成 | EVIDENCE_AVAILABLE 31 等逐案收斂 |
| D10 真資料 | PARTIAL | 合成已納入 |
| B7/JQ 收件 | 未完成 | 正式 verdict 後由 Owner/IV&V 收件 |
"""
known = """# 已知限制（B7）

1. 正式 195/291；候選 200/291；剩餘 91 案 NOT_EXECUTED。
2. `promotion` environment 已建立、workflow 已在 trust-root；environment secret `PAASES_ADMIN_TOKEN` 需 Owner UI 一次性新增（管理憑證無 Secrets 權限）。
3. D10 真資料 PARTIAL。
4. Chat/Work 入口以各宿主實測為準。
5. 實盤/真資產/Hermes B8 NOT_EXECUTED。
6. Windows 檔案鎖：deliver 有界重試。
"""
for name,text in (("ACCEPTANCE-REPORT.md",acc),("CLOSURE-REPORT.md",closure),("KNOWN-LIMITATIONS.md",known)):
    (dl/name).write_text(text,encoding="utf-8"); (ws/"product"/"delivery"/name).write_text(text,encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **195 案**：run 47858687780 PASS，197/197 checks |
| trust-root | `f96456c`（195 案＋promotion workflow）；ruleset active |
| 升格能力 | 已實跑兩次（e15c284→032378e→f96456c）；environment `promotion` 已建立 |
| 候選 | `tr-product-subject-b5`（**200 案**，本機 200/200 PASS） |
| 覆蓋 | **195/291 正式**、200/291 候選；剩餘 **91** |
| 一次性剩餘 | environment secret `PAASES_ADMIN_TOKEN`（Owner UI） |
| 下一步 | 200 案升格（更新 manifest/expected_old → promote）→ 91 案證據裁決 → B7/JQ |

證據：evidence\\QUALIFICATION-B6-FORMAL-195.json、evidence\\PROMOTION-RECEIPT-195.json、evidence\\REMAINING-ADJUDICATION.json
""",encoding="utf-8")
print("docs 200")
