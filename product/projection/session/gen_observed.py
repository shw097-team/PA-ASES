import json, sys, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
raw = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\obs-a\raw")
cases={}
for cid in harness.THIN:
    p = raw / (cid.replace(":", "_") + ".json")
    d = json.loads(p.read_text(encoding="utf-8"))
    assert d["case_id"]==cid and d["exit"]==0, cid
    cases[cid]=d["observed"]
out={"schema_version":1,"kind":"PRODUCT_SUBJECT_OBSERVED",
     "note":"Frozen observed values for every required product-subject case. The trusted entry re-adjudicates the harness raw records against this table; changing it requires a trust-root change.",
     "cases":cases}
path=pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product\observed.json")
path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
print(len(cases), path.stat().st_size)
