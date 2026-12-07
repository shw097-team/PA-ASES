import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
d = json.loads((ws/"REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
b7 = json.loads((ws/"B7-CLOSING-PACKAGE.json").read_text(encoding="utf-8"))
b7["remaining"] = d["remaining"]; b7["remaining_status_counts"] = d["counts"]
b7["formal"] = {"source":"qualification/evidence/QUALIFICATION-B7-FORMAL-*.json (latest protected verdict)","denominator":291}
(ws/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(b7,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("b7 updated", d["counts"])
