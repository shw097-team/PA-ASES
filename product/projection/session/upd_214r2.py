import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
doc = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
for c in doc["cases"]:
    if c["case_id"] == "SRC06:T-WRITER":
        c["status"]="EXECUTED_ELSEWHERE"
        c["evidence"]="tamper negatives for spec/oracle/manifest/cases/exact-set; trust-root only changes via promotion CR (run 47881821478)"
        c["blocker"]="candidate tamper is rejected; legitimate change requires the protected promotion"
counts={}
for c in doc["cases"]: counts[c["status"]]=counts.get(c["status"],0)+1
doc["counts"]=counts
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# 剩餘 %d 案裁定（R8）"%doc["remaining"],"","本檔逐案裁定剩餘責任；不是 PASS。",""]
for st in sorted(counts):
    lines.append("## %s（%d）"%(st,counts[st])); lines.append("")
    for c in doc["cases"]:
        if c["status"]==st: lines.append("- `%s` — %s（證據：%s）"%(c["case_id"],c["blocker"],c["evidence"]))
    lines.append("")
(ws/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(base/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(ws/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
acc = base/"product"/"delivery"/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("`eda1b49ca43397c3903c0a136eb038fbe6efde27`（**214 案**）","`2695eb896ccf010c77ca8e980302619e8587eae0`（**214 案＋spec 綁定**）")
t = t.replace("run **47880741417** PASS，**216/216** checks（jobs 全 success，JQ J1–J4 true）","run **47881821478** PASS，**216/216** checks（7 negatives，spec 綁定，jobs 全 success）")
acc.write_text(t,encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t,encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **214 案**：run 47881821478 PASS，216/216 checks |
| 驗收器 | 7 個攻擊負測＋control；候選 spec 必須等於凍結 hash；promotion 要求每個 job success |
| JQ | J1–J4 true；J5 PENDING_INDEPENDENT_SIGNOFF |
| trust-root | `2695eb89`（214 案＋spec 綁定） |
| 升格 | 十五次受控升格 |
| 產品候選 | `session-2026-12-07-flat-v22` @ `8aedcdd` |
| 覆蓋 | **214/291 正式**；剩餘 **76**（EXEC 20／PARTIAL 22／HUMAN 18／EVID 8／HOST 6／AGG 2／EXCL 2 — 以裁定檔計數為準） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5 簽署；D10 真資料 |
| 下一步 | 76 案外部裁決 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-214-R2.json、evidence\\PROMOTION-RECEIPT-214-R2.json
""",encoding="utf-8")
print("updated", counts)
