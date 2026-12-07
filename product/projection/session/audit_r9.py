import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
rows = [
 ("CTRL01:AC10","oracle inside subject is refused by readiness (ORACLE_WRITABLE_BY_SUBJECT)","product policy + trust-root branch separation","supported; OS-level maker separation is enforced by the protected ref, not OS ACLs"),
 ("CTRL01:AC14","vN->vN+1 revise/import/execute with v1 preserved and affected cases recorded","harness execution + protected raw adjudication","jointly supported; independent qualification of the revised bundle is the protected run of this candidate"),
 ("CTRL01:AC15","clean install from dist runs (import pa_ases from dest/src)","harness","supported; scaffolding removal is evidenced by AC-008 (stdlib only) and BX05"),
 ("CTRL01:AC16","installed candidate serves and accepts an upload","harness","supported"),
 ("CTRL01:AC17","Chinese guide with no code reading + synthetic create/export","harness","supported"),
 ("CTRL01:G08","PoC1 aggregate incl. time/risk/idem/recon/kill/paper","harness aggregate","supported; live trading excluded by scope"),
 ("CTRL01:G09","PoC2 semantic aggregate incl. identity/policy/provenance/migration","harness aggregate","supported"),
]
doc = {"schema_version":1,"kind":"EXECUTED_CASE_SEMANTIC_AUDIT","cases":[
  {"case_id":c,"observed_basis":o,"verification_routing":r,"verdict":v} for c,o,r,v in rows],
  "note":"Audit of the specific cases named in R9. No expected text was relaxed; routing states where each obligation is actually adjudicated."}
(ws/"EXECUTED-CASE-AUDIT.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"EXECUTED-CASE-AUDIT.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
md = ["# R9 · 已執行案例語義審核","","未放寬任何 expected；以下說明其實際判定基礎與路由。",""]
for c,o,r,v in rows:
    md += [f"## {c}", f"- 觀測基礎：{o}", f"- 判定路由：{r}", f"- 結論：{v}", ""]
(ws/"EXECUTED-CASE-AUDIT.md").write_text("\n".join(md),encoding="utf-8")
(base/"evidence"/"EXECUTED-CASE-AUDIT.md").write_text("\n".join(md),encoding="utf-8")
print("audit written")
