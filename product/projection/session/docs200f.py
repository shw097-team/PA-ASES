import pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
groups={}
for cid in harness.THIN: groups.setdefault(cid.split(":")[0],[]).append(cid)
listing="\n".join("- **{0}**（{1}）：{2}".format(k,len(v),", ".join("`"+c+"`" for c in v)) for k,v in sorted(groups.items()))
acc = """# 驗收報告（B7 · 正式 200 案）

## 1. 受保護狀態

| 項 | 值 |
|---|---|
| trust-root | `4044d54b06ce1cc7c885d0091b12e120f9a38a9a`（**200 案**） |
| 正式 verdict | run **47861129382** PASS，product_subject **202/202** |
| 升格 receipt | `evidence/PROMOTION-RECEIPT-200.json`（old f96456c → new 4044d54，ruleset active） |
| 正式覆蓋 | **200 / 291** |
| 剩餘 | **91**（`REMAINING-ADJUDICATION.json`） |
| 產品候選 | `session-2026-12-07-flat-v17` @ `de4965d` |

## 2. Exact set（200，正式）

{listing}

## 3. 升格能力（已實跑三次）
`b2/promotion/promote.py`：e15c284 → 032378e → f96456c → 4044d54。
manifest 驗證、fast-forward、ruleset 停用/恢復（finally）、讀回、dispatch、
RESULT-MANIFEST 驗證、PROMOTION-RECEIPT。
`promotion` environment 已建立；workflow 已進 trust-root。
唯一剩餘自動化前置：environment secret `PAASES_ADMIN_TOKEN`（管理憑證無 Secrets 權限，需 Owner UI 一次性新增）。

## 4. 聲明
- VERIFIED：200 案（202/202 checks）
- CLOSED：未成立（91 案、D10 真資料、B7/JQ 收件）
""".format(listing=listing)
closure = """# 結案報告（B7 現況）

**未達 CLOSED。**
- 正式受保護：**200/291**（run 47861129382，202/202 checks；trust-root `4044d54`）
- 升格：三次受控升格完成（e15c284→032378e→f96456c→4044d54），ruleset 全程恢復 active
- 剩餘：**91 案**（EVIDENCE_AVAILABLE 28、PARTIAL_EVIDENCE 27、HUMAN 18、HOST 6、EXECUTED_ELSEWHERE 5、UNRESOLVED 3、AGGREGATE 2、EXCLUDED 2）
- 自動化前置：environment secret `PAASES_ADMIN_TOKEN`（Owner UI）

## 未完成
| 項目 | 續行 |
|---|---|
| 91 案裁決 | 證據消費／聚合／真宿主／見證逐案收斂 |
| D10 真資料 | 合成已納入；真資料另行裁定 |
| B7/JQ 收件 | 正式 verdict 後由 Owner/IV&V 收件 |
"""
known = """# 已知限制（B7）

1. 正式 200/291；剩餘 91 案 NOT_EXECUTED。
2. `promotion` environment 與 workflow 已就位；environment secret `PAASES_ADMIN_TOKEN` 需 Owner UI 一次性新增（管理憑證無 Secrets 權限）。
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
| 正式受保護 verdict | **200 案**：run 47861129382 PASS，202/202 checks |
| trust-root | `4044d54`（200 案＋promotion workflow）；ruleset active |
| 升格 | 三次受控升格完成（e15c284→032378e→f96456c→4044d54） |
| 候選產品 | `session-2026-12-07-flat-v17` @ `de4965d` |
| 覆蓋 | **200/291 正式**；剩餘 **91**（裁決：EVID 28／PARTIAL 27／HUMAN 18／HOST 6／EXEC 5／UNRES 3／AGG 2／EXCL 2） |
| 一次性剩餘 | environment secret `PAASES_ADMIN_TOKEN`（Owner UI） |
| 下一步 | 91 案證據裁決 → D10 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-200.json、evidence\\PROMOTION-RECEIPT-200.json、evidence\\REMAINING-ADJUDICATION.json
""",encoding="utf-8")
print("docs 200 formal")
