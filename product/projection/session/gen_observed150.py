import json, sys, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
a = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\obs150-a\raw")
b = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\full150-b\raw")
cases={}; diffs=[]
for cid in harness.THIN:
    name = cid.replace(":","_")+".json"
    db = json.loads((b/name).read_text(encoding="utf-8"))
    da = json.loads((a/name).read_text(encoding="utf-8"))
    assert db["exit"]==0, cid
    if da["observed"] != db["observed"]:
        diffs.append((cid, da["observed"], db["observed"]))
    cases[cid]=db["observed"]
out={"schema_version":1,"kind":"PRODUCT_SUBJECT_OBSERVED",
     "note":"Frozen observed values for every required product-subject case. The trusted entry re-adjudicates the harness raw records against this table; changing it requires a trust-root change.",
     "cases":cases}
p=pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product\observed.json")
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
print("cases",len(cases),"diffs",len(diffs),"bytes",p.stat().st_size)
for d in diffs: print(d[0], json.dumps(d[1],ensure_ascii=False)[:200], "||", json.dumps(d[2],ensure_ascii=False)[:200])
