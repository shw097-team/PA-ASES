import json, sys, importlib.util, pathlib
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
spec = importlib.util.spec_from_file_location("pq", t/"b2/runner/protected_qualify.py")
pq = importlib.util.module_from_spec(spec); spec.loader.exec_module(pq)
s = json.loads((t/"v9-out"/"summary.json").read_text(encoding="utf-8"))
cand = "9"*40
ids = [c.get("case_id") for c in s["cases"]]
raws = [c.get("raw") for c in s["cases"]]
print("schema", s.get("schema_version"), "kind", s.get("kind"))
print("exact_set==THIN", s.get("exact_set") == pq.PRODUCT_THIN, len(s.get("exact_set") or []), len(pq.PRODUCT_THIN))
print("subject", s.get("subject_sha") == cand, "verdict", s.get("verdict"))
print("ids==THIN", ids == pq.PRODUCT_THIN, "uniq", len(set(ids))==len(ids), "raws", len(set(raws))==len(raws))
diff = [(i,a,b) for i,(a,b) in enumerate(zip(ids, pq.PRODUCT_THIN)) if a!=b]
print("first diffs", diff[:5], "len", min(len(ids),len(pq.PRODUCT_THIN)))
print("extra ids", [x for x in ids if x not in pq.PRODUCT_THIN][:5])
print("missing ids", [x for x in pq.PRODUCT_THIN if x not in ids][:5])
