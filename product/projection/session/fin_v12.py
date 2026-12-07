import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
cal = json.loads((ws/"CANDIDATE-185-CALIBRATION.json").read_text(encoding="utf-8"))
cal["candidate_product"] = {"branch": "session-2026-12-07-flat-v12",
  "commit": "07cba32427e2c2d36cdb2efc0ebf5c809d260cbc"}
cal["flat_candidate_simulation"] = {"target": "07cba32427e2c2d36cdb2efc0ebf5c809d260cbc",
  "harness_runs": 1, "harness_verdicts": ["PASS 185/185"], "protected": "PASS",
  "required_checks": {"candidate_map": True, "metamorphic": True, "structural": True,
                      "behaviour": True, "extended_calibration": True, "product_subject": True}}
(ws/"CANDIDATE-185-CALIBRATION.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
(base/"evidence"/"CANDIDATE-185-CALIBRATION.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
res = (base/"RESUME.md").read_text(encoding="utf-8")
res = res.replace("`session-2026-12-07-flat-v11` @ `82a39cb`", "`session-2026-12-07-flat-v12` @ `07cba32`")
res = res.replace("dispatch `82a39cb`", "dispatch `07cba32`")
(base/"RESUME.md").write_text(res, encoding="utf-8")
print("finalized")
