import pathlib
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
t = (base/"RESUME.md").read_text(encoding="utf-8")
t = t.replace("EVID 21／PARTIAL 26／HUMAN 18／HOST 6／EXEC 5／UNRES 3／AGG 2／EXCL 2","EXEC_ELSEWHERE 19／EVID 11／PARTIAL 22／HUMAN 18／HOST 6／UNRES 3／AGG 2／EXCL 2")
(base/"RESUME.md").write_text(t, encoding="utf-8")
print("resume")
