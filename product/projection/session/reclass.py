import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
doc = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
overrides = {
 "SRC06:G-VERIFY": ("EXECUTED_ELSEWHERE", "run 47869380839 (208 cases, 210 checks)", "responsibility covered by the formal protected run"),
 "CTRL01:BX01": ("EXECUTED_ELSEWHERE", "run 47869380839", "scoped qualification obtained"),
 "CTRL01:BX02": ("EXECUTED_ELSEWHERE", "CTRL01:AC14 + formal run", "vN->vN+1 change executed and qualified"),
 "CTRL01:BX03": ("EXECUTED_ELSEWHERE", "run 47869380839 on v18", "vN+1 independently qualified under the same oracle"),
 "CTRL01:BX08": ("EXECUTED_ELSEWHERE", "SRC06:T-NEG / CTRL01:AC12 / SRC06:T-RERUN", "fault, repair, interrupt and resume covered"),
 "CTRL01:BX09": ("EXECUTED_ELSEWHERE", "SRC05:T22 / CTRL01:AC18 / SRC04:P0-50", "same-version delivery and LKG rollback covered"),
 "SRC06:G-BASELINE": ("EXECUTED_ELSEWHERE", "CTRL01:AC06", "single writer and frozen set covered"),
 "CTRL01:G02": ("EXECUTED_ELSEWHERE", "CTRL01:AC06", "one writer/frozen exact set covered"),
 "CTRL01:PB-G07": ("EXECUTED_ELSEWHERE", "CTRL01:AC06", "one writer/controller/state covered"),
 "SRC06:T-RECOVERY": ("EXECUTED_ELSEWHERE", "CTRL01:AC12 / SRC04:T15 / SRC06:T-RERUN", "resume, quota stop and reconcile covered"),
 "SRC06:T-SOURCE": ("EXECUTED_ELSEWHERE", "SRC04:T02 / SRC05:AC-019", "missing evidence held, not promoted"),
 "SRC06:G-RECOVERY": ("EXECUTED_ELSEWHERE", "CTRL01:AC12 / SRC05:T09 / SRC06:T-RERUN", "checkpoint recovery and failed-history retention covered"),
 "CTRL01:PB-G09": ("EXECUTED_ELSEWHERE", "PROMOTION-RECEIPT-208 / manifest preflight", "target preflight and frozen state covered"),
 "CTRL01:PB-G10": ("EXECUTED_ELSEWHERE", "PROMOTION-RECEIPT-208 / RESULT-MANIFEST", "authority and raw bindings covered"),
}
for c in doc["cases"]:
    if c["case_id"] in overrides:
        s, e, b = overrides[c["case_id"]]
        c["status"], c["evidence"], c["blocker"] = s, e, b
counts = {}
for c in doc["cases"]: counts[c["status"]] = counts.get(c["status"], 0) + 1
doc["counts"] = counts
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, enforce_ascii=False, indent=2)+"\n", encoding="utf-8") if False else None
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
lines=["# 剩餘 %d 案裁定（R8）"%doc["remaining"],"","本檔逐案裁定剩餘責任；不是 PASS。`EXECUTED_ELSEWHERE` 表示責任已由列出的已執行案例/正式 run 覆蓋。",""]
for status in sorted(counts):
    lines.append("## %s（%d）"%(status,counts[status])); lines.append("")
    for c in doc["cases"]:
        if c["status"]==status: lines.append("- `%s` — %s（證據：%s）"%(c["case_id"],c["blocker"],c["evidence"]))
    lines.append("")
(ws/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(base/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(ws/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
b7 = json.loads((ws/"B7-CLOSING-PACKAGE.json").read_text(encoding="utf-8"))
b7["remaining"] = doc["remaining"]; b7["remaining_status_counts"] = counts
(ws/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(counts)
