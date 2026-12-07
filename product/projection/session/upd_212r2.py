import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
doc = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
upd = {
 "SRC04:T20": ("PARTIAL_EVIDENCE", "metamorphic negatives: oracle+known-good+manifest, cases.tsv, exact-set; run 47877742201",
               "protected-ref co-change of the spec file is not yet in the negative set"),
 "SRC06:T-WRITER": ("PARTIAL_EVIDENCE", "co-change negatives for oracle/manifest/cases/exact-set (run 47877742201)",
                    "frozen spec file negative still pending"),
 "SRC06:T-CI": ("PARTIAL_EVIDENCE", "promotion requires run success AND every job success (run 47877742201)",
                "admin-bypass probe not run"),
}
for c in doc["cases"]:
    if c["case_id"] in upd:
        s,e,b = upd[c["case_id"]]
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
acc = base/"product"/"delivery"/"ACCEPTANCE-REPORT.md"
t = acc.read_text(encoding="utf-8")
t = t.replace("`dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f`（**212 案**）","`5e4d36868c4337ea66540d9c94f11fb30e8249fd`（**212 案＋強化驗收器**）")
t = t.replace("run **47876400152** PASS，**214/214** checks（JQ J1–J4 true）","run **47877742201** PASS，**214/214** checks（7 negatives，jobs 全 success，JQ J1–J4 true）")
acc.write_text(t,encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t,encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **212 案**：run 47877742201 PASS，214/214 checks |
| 驗收器 | 7 個 metamorphic checks（含 cases.tsv/exact-set 篡改負測）；promotion 要求每個 job success |
| JQ | J1–J4 true；J5 PENDING_INDEPENDENT_SIGNOFF |
| trust-root | `5e4d368`（212 案＋強化驗收器） |
| 升格 | 十三次受控升格 |
| 產品候選 | `session-2026-12-07-flat-v22` @ `8aedcdd` |
| 覆蓋 | **212/291 正式**；剩餘 **79**（0 unresolved） |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5 簽署；D10 真資料 |
| 下一步 | 79 案外部裁決（人／宿主）→ B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-212-R2.json、evidence\\PROMOTION-RECEIPT-212-R2.json
""",encoding="utf-8")
print("updated", counts)
