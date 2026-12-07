import json, sys, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
raw = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\full120-b\raw")
a = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\obs120-a\raw")
cases={}
diffs=0
for cid in harness.THIN:
    d = json.loads((raw/(cid.replace(":","_")+".json")).read_text(encoding="utf-8"))
    assert d["case_id"]==cid and d["exit"]==0, cid
    old = json.loads((a/(cid.replace(":","_")+".json")).read_text(encoding="utf-8"))["observed"]
    if old != d["observed"]:
        diffs += 1
        print("DIFF", cid)
    cases[cid]=d["observed"]
out={"schema_version":1,"kind":"PRODUCT_SUBJECT_OBSERVED",
     "note":"Frozen observed values for every required product-subject case. The trusted entry re-adjudicates the harness raw records against this table; changing it requires a trust-root change.",
     "cases":cases}
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product\observed.json")
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
print("cases", len(cases), "diffs_vs_runA", diffs, "bytes", p.stat().st_size)
