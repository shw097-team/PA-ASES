import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
doc = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
overrides = {
 "CTRL01:PB-G09": ("EXECUTED_ELSEWHERE", "PROMOTION-RECEIPT-212 / manifest preflight",
                   "target preflight, frozen state and authorization covered by controlled promotion"),
 "CTRL01:PB-G10": ("EXECUTED_ELSEWHERE", "PROMOTION-RECEIPT-212 / RESULT-MANIFEST-212",
                   "candidate/oracle/authority/raw bindings covered by the promotion receipt"),
}
for c in doc["cases"]:
    if c["case_id"] in overrides:
        s,e,b = overrides[c["case_id"]]
        c["status"], c["evidence"], c["blocker"] = s,e,b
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
print(counts)
