import csv, json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
rows = list(csv.DictReader(open(ws/"trustroot/repo/acceptance/cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
thin = set(harness.THIN)
rem = [r for r in rows if r["case_id"] not in thin]
old = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
by_id = {c["case_id"]: c for c in old["cases"]}
out = []
for r in rem:
    cid = r["case_id"]
    out.append(by_id.get(cid) or {"case_id": cid, "expected": r["expected"], "class":"UNCLASSIFIED",
                                  "status":"UNRESOLVED","evidence":"—","blocker":"newly remaining"})
counts = {}
for o in out: counts[o["status"]] = counts.get(o["status"], 0) + 1
doc = {"schema_version":1,"kind":"REMAINING_ADJUDICATION","denominator":291,
       "executed":len(harness.THIN),"remaining":len(out),"counts":counts,"cases":out,
       "note":"Status is an adjudication of the remaining responsibility, not a PASS."}
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# 剩餘 %d 案裁定（R8）"%len(out),"","本檔逐案裁定剩餘責任；不是 PASS。",""]
for status in sorted(counts):
    lines.append("## %s（%d）"%(status,counts[status])); lines.append("")
    for o in out:
        if o["status"]==status: lines.append("- `%s` — %s（證據：%s）"%(o["case_id"],o["blocker"],o["evidence"]))
    lines.append("")
(ws/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(base/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
(ws/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines),encoding="utf-8")
# docs
acc=(base/"product"/"delivery"/"ACCEPTANCE-REPORT.md")
t=acc.read_text(encoding="utf-8")
t=t.replace("正式 200 → 候選 203 案","正式 203 案")
t=t.replace("| 現行 trust-root | `4044d54b06ce1cc7c885d0091b12e120f9a38a9a`（200 案） |","| 現行 trust-root | `4acf97adcd1056fb459d531ba570be14e0bbc031`（**203 案**） |")
t=t.replace("| 正式 verdict | run 47861129382 PASS，202/202 checks |","| 正式 verdict | run **47864606101** PASS，**205/205** checks |")
t=t.replace("| 候選 | 203 案（本批次，待升格） |","| 候選 | 203 案（已升格） |")
t=t.replace("| 剩餘 | **88**（`REMAINING-ADJUDICATION.json`） |","| 剩餘 | **88**（`REMAINING-ADJUDICATION.json`） |")
t=t.replace("- VERIFIED：200 案（202/202）","- VERIFIED：203 案（205/205）")
t=t.replace("- 203 案：本機校準，待升格","- 203 案：已升格，正式 verdict PASS")
acc.write_text(t,encoding="utf-8")
(ws/"product"/"delivery"/"ACCEPTANCE-REPORT.md").write_text(t,encoding="utf-8")
(base/"RESUME.md").write_text("""# RESUME · PA-ASES-NATIVE-CONSTRUCTION

| 欄位 | 值 |
|---|---|
| 正式受保護 verdict | **203 案**：run 47864606101 PASS，205/205 checks |
| trust-root | `4acf97ad`（203 案＋promotion＋evidence binding）；ruleset active |
| 升格 | 五次受控升格（含一次 fail-closed 修正） |
| 產品候選 | `session-2026-12-07-flat-v18` @ `e53b355` |
| 覆蓋 | **203/291 正式**；剩餘 **88** |
| 事故紀錄 | b1146f6 曾因 PRODUCT_THIN 未同步而 fail-closed；已由 4acf97ad 修正 |
| 一次性剩餘 | environment secret（Owner UI）；JQ J5；D10 真資料 |
| 下一步 | 88 案裁決 → B7/JQ 收件 |

證據：evidence\\QUALIFICATION-B7-FORMAL-203.json、evidence\\PROMOTION-RECEIPT-203.json、evidence\\REMAINING-ADJUDICATION.json
""",encoding="utf-8")
print("remaining",len(out),counts)
