import pathlib
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
p = base/"RESUME.md"
t = p.read_text(encoding="utf-8")
t = t.replace("| 本機校準 |", "| v16 正式回歸 | run **47856905953**：PASS，86 案，88/88（同 oracle 對 v16 候選） |\n| 本機校準 |")
p.write_text(t, encoding="utf-8")
print("resume updated")
