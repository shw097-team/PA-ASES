import json, sys, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
obs_path = r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product\observed.json"
data = json.loads(pathlib.Path(obs_path).read_text(encoding="utf-8"))
for cid in harness.THIN:
    d = json.loads((t/"product-subject"/"raw"/(cid.replace(":","_")+".json")).read_text(encoding="utf-8"))
    assert d["exit"] == 0, cid
    data["cases"][cid] = d["observed"]
pathlib.Path(obs_path).write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("updated from v9 run; cases", len(data["cases"]), "bytes", pathlib.Path(obs_path).stat().st_size)
print("T05", json.dumps(data["cases"]["SRC04:T05"], ensure_ascii=False))
