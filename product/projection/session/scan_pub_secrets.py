import re, pathlib
root = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\pub-b5\product")
pats = [re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), re.compile(r"ghp_[A-Za-z0-9]{20,}"),
        re.compile(r"AKIA[0-9A-Z]{16}"), re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")]
hits=[]
for p in root.rglob("*"):
    if not p.is_file() or p.stat().st_size > 20_000_000: continue
    try: t = p.read_text(encoding="utf-8", errors="ignore")
    except OSError: continue
    for pat in pats:
        if pat.search(t): hits.append(str(p.relative_to(root)))
print("hits", hits)
