import csv, sys, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
thin=set(harness.THIN)
rows=list(csv.DictReader(open(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\acceptance\cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
for fam in ("CTRL01","SRC06","SRC05","SRC04","AMBP"):
    rem=[r for r in rows if r["case_id"].split(":")[0]==fam and r["case_id"] not in thin]
    print("=== %s (%d) ===" % (fam, len(rem)))
    for r in rem:
        print(r["case_id"], "|", r["expected"][:90])
