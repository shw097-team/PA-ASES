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
    if cid in by_id:
        out.append(by_id[cid])
    else:
        out.append({"case_id": cid, "expected": r["expected"], "class": "UNCLASSIFIED",
                    "status": "UNRESOLVED", "evidence": "—", "blocker": "newly remaining; needs adjudication"})
counts = {}
for o in out: counts[o["status"]] = counts.get(o["status"], 0) + 1
doc = {"schema_version": 1, "kind": "REMAINING_ADJUDICATION",
       "denominator": 291, "executed": len(harness.THIN), "remaining": len(out),
       "counts": counts, "cases": out,
       "note": "Status is an adjudication of the remaining responsibility, not a PASS."}
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
lines = ["# 剩餘 %d 案裁定（R8）" % len(out), "",
         "本檔逐案裁定剩餘責任；不是 PASS。", ""]
for status in sorted(counts):
    lines.append(f"## {status}（{counts[status]}）")
    lines.append("")
    for o in out:
        if o["status"] == status:
            lines.append(f"- `{o['case_id']}` — {o['blocker']}（證據：{o['evidence']}）")
    lines.append("")
(ws/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines), encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines), encoding="utf-8")
(base/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines), encoding="utf-8")
(ws/"product"/"delivery"/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines), encoding="utf-8")
# remaining coverage md
g = {}
def cat(cid):
    if cid.startswith("CTRL01:"): return "CTRL01 治理閘門"
    if cid.startswith("SRC06:"): return "SRC06 native 閘門"
    if cid.startswith("SRC05:G"): return "SRC05 gate"
    if cid.startswith("SRC05:"): return "SRC05 其餘閘門/交付"
    if cid.startswith("SRC04:"): return "SRC04 meta/量測"
    return "AMBP"
for r in rem: g.setdefault(cat(r["case_id"]), []).append(r)
lines2 = ["# 剩餘覆蓋清冊（%d 案）" % len(rem), "",
          "全部維持 NOT_EXECUTED；不因列冊視為 PASS。", ""]
for k in sorted(g):
    lines2.append("## %s（%d）" % (k, len(g[k]))); lines2.append("")
    for r in g[k]: lines2.append("- `%s` — %s" % (r["case_id"], r["expected"]))
    lines2.append("")
lines2 += ["## 合計", "", "- 已執行：200", "- 未執行：%d" % len(rem), "- 分母：291"]
(ws/"REMAINING-COVERAGE.md").write_text("\n".join(lines2), encoding="utf-8")
(base/"evidence"/"REMAINING-COVERAGE.md").write_text("\n".join(lines2), encoding="utf-8")
(base/"product"/"delivery"/"REMAINING-COVERAGE.md").write_text("\n".join(lines2), encoding="utf-8")
(ws/"product"/"delivery"/"REMAINING-COVERAGE.md").write_text("\n".join(lines2), encoding="utf-8")
print(len(rem), counts)
