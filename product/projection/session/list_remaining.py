import sys, csv
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
thin=set(harness.THIN)
print("THIN", len(harness.THIN), "unique", len(thin))
rows=list(csv.DictReader(open(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\acceptance\cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
allids=[r["case_id"] for r in rows]
print("CASES", len(allids))
missing=[r for r in rows if r["case_id"] not in thin]
print("REMAINING", len(missing))
from collections import Counter
print(Counter(r["case_id"].split(":")[0] for r in missing))
print("NOT_IN_CASES", [t for t in harness.THIN if t not in set(allids)])
out=r"C:\Users\user\Documents\Codex\2026-12-07\56\work\remaining.tsv"
with open(out,"w",encoding="utf-8") as fh:
    for r in missing:
        fh.write(r["case_id"]+"\t"+r["expected"]+"\n")
