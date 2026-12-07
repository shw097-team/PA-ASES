import json, sys, pathlib, csv
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
t = ws/"sim/trusted"
a = t/"v18c"/"raw"; b = t/"v18d"/"raw"
cases={}; diffs=[]
for cid in harness.THIN:
    name = cid.replace(":","_")+".json"
    db = json.loads((b/name).read_text(encoding="utf-8")); assert db["exit"]==0, cid
    da = json.loads((a/name).read_text(encoding="utf-8"))
    if da["observed"] != db["observed"]: diffs.append(cid)
    cases[cid]=db["observed"]
out={"schema_version":1,"kind":"PRODUCT_SUBJECT_OBSERVED",
     "note":"Frozen observed values for every required product-subject case. The trusted entry re-adjudicates the harness raw records against this table; changing it requires a trust-root change.",
     "cases":cases}
p = ws/"trustroot/qualification/product/observed.json"
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
print("observed", len(cases), "diffs", diffs)
# adjudication for remaining
rows = list(csv.DictReader(open(ws/"trustroot/repo/acceptance/cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
thin = set(harness.THIN)
rem = [r for r in rows if r["case_id"] not in thin]
old = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
by_id = {c["case_id"]: c for c in old["cases"]}
out2=[]
for r in rem:
    cid=r["case_id"]
    out2.append(by_id.get(cid) or {"case_id":cid,"expected":r["expected"],"class":"UNCLASSIFIED",
                                   "status":"UNRESOLVED","evidence":"—","blocker":"newly remaining"})
counts={}
for o in out2: counts[o["status"]]=counts.get(o["status"],0)+1
doc={"schema_version":1,"kind":"REMAINING_ADJUDICATION","denominator":291,
     "executed":len(harness.THIN),"remaining":len(out2),"counts":counts,"cases":out2,
     "note":"Status is an adjudication of the remaining responsibility, not a PASS."}
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("remaining", len(out2), counts)
# B7 package v2 (version-agnostic)
b7 = json.loads((ws/"B7-CLOSING-PACKAGE.json").read_text(encoding="utf-8"))
b7["formal"] = {"source": "qualification/evidence/QUALIFICATION-B7-FORMAL-*.json (latest protected verdict)",
                "denominator": 291}
b7["remaining"] = len(out2)
b7["generated_at"] = "2026-12-08T00:00:00+0800"
(ws/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("b7 updated")
