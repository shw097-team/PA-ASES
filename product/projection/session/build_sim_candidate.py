import json, os, shutil, pathlib, sys
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
prod = ws/"product"
repo = ws/"trustroot"/"repo"
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\product")
cand = ws/"sim"/"candidate"
if cand.exists(): shutil.rmtree(cand)
cand.mkdir(parents=True)
# product payload
for item in ("src","core","packages","scripts","tests","delivery"):
    shutil.copytree(prod/item, cand/item, ignore=shutil.ignore_patterns("__pycache__",".pytest_cache","*.pyc"))
for f in ("pyproject.toml","LICENSE","NOTICE","sources.json"):
    shutil.copy2(prod/f, cand/f)
# b2 from trusted repo
shutil.copytree(repo/"b2", cand/"b2")
# acceptance: master cases.tsv from trusted repo + supplementary from build product
acc = cand/"acceptance"; acc.mkdir()
shutil.copy2(repo/"acceptance"/"cases.tsv", acc/"cases.tsv")
for f in ("links.tsv","phase-case-bindings.tsv","pb-negative-alias.tsv","pb-negative-variants.tsv","source-parity.tsv"):
    src = base/"acceptance"/f
    if src.is_file(): shutil.copy2(src, acc/f)
# normalize CRLF -> LF for every text file (CI checkout is LF)
count=0
for p in cand.rglob("*"):
    if not p.is_file(): continue
    try:
        data = p.read_bytes()
    except OSError:
        continue
    if b"\r\n" in data:
        p.write_bytes(data.replace(b"\r\n", b"\n")); count+=1
print("normalized", count)
