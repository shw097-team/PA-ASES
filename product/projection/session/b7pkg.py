import json, pathlib, datetime
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
D = [
 ("D01","Chat Blueprint Compiler private install/trigger","PROVEN","Plugin_b3dea8e0a438819199e3f89805784735; evidence/CHAT-WORK-INSTALL.json"),
 ("D02","Work/Codex Builder private install/trigger","PROVEN","Plugin_650313b688448191aae95f0c809c4919; Work mount; outputs/work-plugin-mounted.png"),
 ("D03","single Portable Core version","PROVEN","core/manifest.json; CTRL01:AC15/T26 version identity"),
 ("D04","four skills real function","PROVEN","SRC05:T19/T20 aggregates; packages/*/manifest.json"),
 ("D05","GPT adapter differences and fallback","PROVEN_LOCAL","ADAPTERS.md; probe Chat/Work LIMITED, Codex VERIFIED_LOCAL"),
 ("D06","approved blueprint + native spec/ADR/trace","PROVEN","bundle target_ref 7e6478…; SRC05:AC-010"),
 ("D07","private repo/source commit, hash, license/NOTICE","PROVEN","LICENSE/NOTICE; product repo commits"),
 ("D08","dependencies, versions, uninstall/restore","PROVEN","stdlib only (SRC05:AC-008); ROLLBACK.md; T22"),
 ("D09","PoC0 full function and 50 cases","PROVEN","SRC04:P0-01..P0-50 in formal 200 verdict"),
 ("D10","PoC1/2 qualification","PROVEN_LOCAL","Q01-Q12 / S01-S11 executed; real-data variants remain HOLD"),
 ("D11","real vN to vN+1","PROVEN","CTRL01:AC14; formal 200 verdict on v17"),
 ("D12","BX readback","PROVEN_LOCAL","BX 10/10 below are proposed from evidence; independent confirmation pending"),
 ("D13","delivery/START-HERE.md private entry","PROVEN","CTRL01:AC16/T14"),
 ("D14","USER-GUIDE three modes","PROVEN","SRC05:AC-001/AC17"),
 ("D15","ACCEPTANCE-REPORT bound to exact set/JQ/raw","PROVEN","formal 200 + ACCEPTANCE-REPORT.md"),
 ("D16","KNOWN-LIMITATIONS","PROVEN","delivery/KNOWN-LIMITATIONS.md"),
 ("D17","ROLLBACK with LKG and readback","PROVEN","SRC05:T22/AC18/P0-50"),
 ("D18","CLOSURE-REPORT","PROVEN","delivery/CLOSURE-REPORT.md (honest non-CLOSED)"),
]
BX = [
 ("BX01","vN scoped qualification","PROVEN","run 47861129382"),
 ("BX02","vN→vN+1 self change","PROVEN","AC14 + formal 200"),
 ("BX03","vN+1 independent protected verify","PROVEN","run 47861129382 on v17"),
 ("BX04","permanent pins","PROVEN","core/manifest.json; dist digest"),
 ("BX05","no seed prompt / ad hoc wiring","PROVEN","src grep; SRC05:AC-008"),
 ("BX06","clean workspace rebuild","PROVEN","B4 clean_rebuild evidence"),
 ("BX07","per-host private install/trigger/readback","PROVEN","CHAT-WORK-INSTALL.json + screenshot"),
 ("BX08","fault/repair/interrupt/resume","PROVEN","T-NEG/T-RERUN/AC12"),
 ("BX09","same-version delivery and LKG","PROVEN","T22/P0-50/AC18"),
 ("BX10","no hidden state / unauthorised effect","PROVEN","clean rebuild + AC08 + path denies"),
]
JQ = [
 ("J1","exact-set/denominator integrity","PASS","protected verifier: 291 rows, ids unique"),
 ("J2","oracle immutability","PASS","trusted oracle hash bound; co-tamper negative"),
 ("J3","raw independent adjudication","PASS","observed frozen table + raw digest/field checks"),
 ("J4","required-check closure","PASS","7 mutants, known_bad, N+2 checks"),
 ("J5","independent authority/attestation","PENDING_OWNER","attestation job exists; JQ sign-off is an independent act"),
]
doc = {"schema_version":1,"kind":"B7_CLOSING_PACKAGE",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "trust_root":"4044d54b06ce1cc7c885d0091b12e120f9a38a9a",
 "formal":{"run":47861129382,"cases":200,"checks":202,"denominator":291},
 "d01_d18":[{"id":i,"item":t,"status":s,"evidence":e} for i,t,s,e in D],
 "bx01_bx10":[{"id":i,"item":t,"status":s,"evidence":e} for i,t,s,e in BX],
 "jq":[{"dimension":i,"item":t,"status":s,"evidence":e} for i,t,s,e in JQ],
 "remaining":91,
 "closed":False,
 "closed_blockers":["JQ J5 independent sign-off","91 remaining case adjudications","D10 real-data scope decision"],
 "note":"Statuses are evidence-derived proposals; official B7/JQ sign-off is an independent review act."}
p = ws/"B7-CLOSING-PACKAGE.json"
p.write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
(base/"evidence"/"B7-CLOSING-PACKAGE.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
md = ["# B7 收件包（草案）","",f"- trust-root: `4044d54b06ce1cc7c885d0091b12e120f9a38a9a`",
      f"- 正式：run 47861129382，200/291，202/202 checks",
      f"- 剩餘：91 案（`REMAINING-ADJUDICATION.json`）","",
      "## D01–D18",""]
for i,t,s,e in D: md.append(f"- **{i}** {t} — **{s}**（{e}）")
md += ["","## BX01–BX10",""]
for i,t,s,e in BX: md.append(f"- **{i}** {t} — **{s}**（{e}）")
md += ["","## JQ",""]
for i,t,s,e in JQ: md.append(f"- **{i}** {t} — **{s}**（{e}）")
md += ["","## CLOSED","","未成立。需 JQ J5 獨立簽署、91 案裁決與 D10 真資料決策。",""]
(base/"evidence"/"B7-CLOSING-PACKAGE.md").write_text("\n".join(md), encoding="utf-8")
(ws/"B7-CLOSING-PACKAGE.md").write_text("\n".join(md), encoding="utf-8")
print("b7 package", len(D), len(BX), len(JQ))
