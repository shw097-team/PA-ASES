import json, pathlib
mp = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\qualification\promotion\MANIFEST.json")
m = json.loads(mp.read_text(encoding="utf-8"))
m["evidence"] = "evidence/CANDIDATE-200-CALIBRATION.json"
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence pointer updated")
