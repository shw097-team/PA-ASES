import json, pathlib
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\qualification\promotion\MANIFEST.json")
m = json.loads(p.read_text(encoding="utf-8")); m["candidate_sha"] = "2128bed29531cb6a0a76ade2f60094d14c70267a"
p.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("ok")
