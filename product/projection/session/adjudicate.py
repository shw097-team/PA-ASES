import csv, json, pathlib, sys
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
repo = ws/"trustroot"/"repo"
rows = list(csv.DictReader(open(repo/"acceptance/cases.tsv", encoding="utf-8-sig"), delimiter="\t"))
thin = set(harness.THIN)
rem = [r for r in rows if r["case_id"] not in thin]

# (class, status, evidence, blocker)
M = {
"SRC04:T07":("MEASUREMENT","HUMAN_REQUIRED","—","owner intervention count is not instrumented; needs a measured run"),
"SRC04:T19":("EVIDENCE","PARTIAL_EVIDENCE","assure.consume exact/refs; no CLI max_age","freshness/expiry re-verification not exposed"),
"SRC04:T20":("GOVERNANCE","PARTIAL_EVIDENCE","trust-root branch + protected verifier","negative co-change-of-oracle test not executed"),
"SRC04:T21":("EVIDENCE","PARTIAL_EVIDENCE","manifest scope/subject bindings","trusted producer chain not independently adjudicated"),
"SRC04:T22":("GOVERNANCE","HUMAN_REQUIRED","—","open-finding closure is an independent review act"),
"SRC04:T27":("MEASUREMENT","HUMAN_REQUIRED","—","comparison metrics not measured in this scope"),
"SRC04:T28":("MEASUREMENT","HUMAN_REQUIRED","—","soft metrics are NOT_MEASURED"),
"SRC04:T29":("GOVERNANCE","PARTIAL_EVIDENCE","workflow required checks","aggregate SHA/source adjudication not performed"),
"SRC05:AC-018":("DOMAIN","PARTIAL_EVIDENCE","PoC0+Poc1+Poc2","two-PoC comparison and twelve metrics not recorded"),
"SRC05:G0":("GATE","PARTIAL_EVIDENCE","probe VERIFIED_LOCAL","two-independent-support matrix incomplete"),
"SRC05:G1":("GATE","PARTIAL_EVIDENCE","291 tables, AC-020 zero dangling","REQ->AC->VER chain not fully adjudicated"),
"SRC05:G2":("GATE","EVIDENCE_AVAILABLE","B4 clean rebuild (pytest+chain)","formal gate adjudication pending"),
"SRC05:G3":("GATE","AGGREGATE_PENDING","195/291 executed","depends on remaining domain cases"),
"SRC05:G4":("GATE","PARTIAL_EVIDENCE","single current pointer; skill manifests","incremental benefit/cost not measured"),
"SRC05:GQ":("GATE","PARTIAL_EVIDENCE","Q01-Q12 executed","paper/live evidence out of scope"),
"SRC05:GS":("GATE","PARTIAL_EVIDENCE","S01-S11 executed","identity/ontology/policy/restore covered; formal adjudication pending"),
"SRC05:G8":("GATE","AGGREGATE_PENDING","—","depends on all gates and zero blocking CR"),
"SRC05:T08":("GOVERNANCE","HUMAN_REQUIRED","—","diagnosis-change policy is procedural"),
"SRC05:T10":("HOST","HOST_REQUIRED","—","native vs admitted skill comparison needs live hosts"),
"SRC05:T11":("GOVERNANCE","UNRESOLVED","—","dual-controller refusal is not implemented as a product check"),
"SRC05:T12":("GOVERNANCE","EVIDENCE_AVAILABLE","changed expected rejected (AC-012/T15)","README-declared completion not modelled"),
"SRC05:T13":("DOMAIN","PARTIAL_EVIDENCE","small-task path (T25)","risk-scaled documentation not implemented"),
"SRC05:T14":("SECURITY","PARTIAL_EVIDENCE","path/secret denial (AC-014)","lock/dependency admission not implemented"),
"SRC05:T16":("CI","PARTIAL_EVIDENCE","required checks in workflow","skip/cancel/needs-fail semantics not exercised"),
"SRC05:T17":("CI","PARTIAL_EVIDENCE","trusted verifier blocks tamper","admin-bypass probe not run"),
"SRC05:T18":("GOVERNANCE","UNRESOLVED","—","eval provider unavailability not modelled"),
"SRC05:T21":("DOMAIN","UNRESOLVED","—","fenced document parser is not part of the product"),
"SRC06:G-INTENT":("GATE","PARTIAL_EVIDENCE","discovery trace (AC01/T01)","independent RDR review not performed"),
"SRC06:G-BASELINE":("GATE","EVIDENCE_AVAILABLE","single-writer/AC06","formal gate adjudication pending"),
"SRC06:G-HOST":("GATE","PARTIAL_EVIDENCE","probe T06/AC-003","per-host install/trigger evidence is session-level"),
"SRC06:G-INDEPENDENCE":("GATE","EVIDENCE_AVAILABLE","trust-root verifier + protected run","fresh independent review pending"),
"SRC06:G-VERIFY":("GATE","PARTIAL_EVIDENCE","formal 86/88 run","195-case formal run pending promotion"),
"SRC06:G-EVIDENCE":("GATE","EVIDENCE_AVAILABLE","manifest bindings + raw","open findings closure pending"),
"SRC06:G-PROVIDER":("GATE","HUMAN_REQUIRED","LICENSE/NOTICE","provider locks/rights parity not adjudicated"),
"SRC06:G-RECOVERY":("GATE","EVIDENCE_AVAILABLE","AC12/T09","formal gate adjudication pending"),
"SRC06:G-UX":("GATE","EVIDENCE_AVAILABLE","T14/AC17 docs+serve","owner walkthrough not witnessed"),
"SRC06:G-PILOTS":("GATE","HUMAN_REQUIRED","—","legacy pilot mapping is an evidence audit"),
"SRC06:G-QUANT":("GATE","EXECUTED_ELSEWHERE","T19 aggregate","responsibility covered by executed aggregate"),
"SRC06:G-SEM":("GATE","EXECUTED_ELSEWHERE","T20 aggregate","responsibility covered by executed aggregate"),
"SRC06:G-CROSS":("GATE","EXECUTED_ELSEWHERE","SRC06:T-CROSS","responsibility covered by executed case"),
"SRC06:G-OPS":("GATE","EXECUTED_ELSEWHERE","SRC06:T-OPS","responsibility covered by executed case"),
"SRC06:G-LIVE":("SCOPE","EXCLUDED_SCOPE","—","live trading is outside the frozen scope"),
"SRC06:G-RELEASE":("GATE","HUMAN_REQUIRED","—","JQ five-dimension conjunction requires closed review"),
"SRC06:T-TRACE":("EVIDENCE","PARTIAL_EVIDENCE","AC01/T01","multi-round exception trace partially covered"),
"SRC06:T-SOURCE":("EVIDENCE","EVIDENCE_AVAILABLE","missing attachment HOLD (T02)","formal adjudication pending"),
"SRC06:T-WRITER":("SECURITY","EVIDENCE_AVAILABLE","PathGuard/digest rejection","co-change negative pending"),
"SRC06:T-REVIEW":("EVIDENCE","EVIDENCE_AVAILABLE","consume rejections (T15)","supersession authority not modelled"),
"SRC06:T-ROUTE":("GOVERNANCE","PARTIAL_EVIDENCE","micro path (T25)","profile selection not implemented"),
"SRC06:T-SURFACE":("HOST","HOST_REQUIRED","—","per-host install/invoke/uninstall needs live hosts"),
"SRC06:T-DENY":("SECURITY","EVIDENCE_AVAILABLE","path/network/secret denial","host-level publish denial not exercised"),
"SRC06:T-INDEP":("GOVERNANCE","EVIDENCE_AVAILABLE","trust-root separation","independent principal evidence session-level"),
"SRC06:T-ASSET":("EVIDENCE","EVIDENCE_AVAILABLE","revise affected_cases (AC14)","asset invalidation matrix not enumerated"),
"SRC06:T-JQ":("GATE","HUMAN_REQUIRED","—","JQ conjunction is a review act"),
"SRC06:T-PIN":("GATE","HUMAN_REQUIRED","—","provider locks/rights not adjudicated"),
"SRC06:T-RECOVERY":("EVIDENCE","EVIDENCE_AVAILABLE","AC12/T15/T09","formal adjudication pending"),
"SRC06:T-UX":("DOMAIN","EVIDENCE_AVAILABLE","T14/AC17","owner walkthrough pending"),
"SRC06:T-LEGACY":("GOVERNANCE","HUMAN_REQUIRED","—","legacy ID mapping audit"),
"SRC06:T-PILOTS":("GOVERNANCE","HUMAN_REQUIRED","—","legacy pilot receipts"),
"SRC06:T-Q-PAPER":("SCOPE","EXCLUDED_SCOPE","—","paper credentials/market data outside scope"),
"SRC06:T-CI":("CI","PARTIAL_EVIDENCE","dispatch runs","cancel/skip/fake-check scenarios not exercised"),
"CTRL01:PB-G01":("BLUEPRINT","HUMAN_REQUIRED","bundle files","11-MD byte/version audit is a review act"),
"CTRL01:PB-G02":("BLUEPRINT","PARTIAL_EVIDENCE","AC01 trace","reviewer independent reverse-check pending"),
"CTRL01:PB-G03":("BLUEPRINT","HUMAN_REQUIRED","—","disposition of EP/D/ADR/CR is document review"),
"CTRL01:PB-G04":("BLUEPRINT","HOST_REQUIRED","probe","Work/Chat capability probe needs live hosts"),
"CTRL01:PB-G05":("BLUEPRINT","HUMAN_REQUIRED","—","version/license/dependency provenance audit"),
"CTRL01:PB-G06":("BLUEPRINT","PARTIAL_EVIDENCE","T14/AC16","native artifact roundtrip pending"),
"CTRL01:PB-G07":("BLUEPRINT","EVIDENCE_AVAILABLE","AC06 single writer","formal adjudication pending"),
"CTRL01:PB-G08":("BLUEPRINT","PARTIAL_EVIDENCE","four packs/AC01","A0-A6/profile boundary audit pending"),
"CTRL01:PB-G09":("BLUEPRINT","PARTIAL_EVIDENCE","manifest/frozen exact set","target preflight pending promotion"),
"CTRL01:PB-G10":("BLUEPRINT","PARTIAL_EVIDENCE","raw refs/bindings","environment/authority audited at promotion"),
"CTRL01:BX01":("BOOTSTRAP","EVIDENCE_AVAILABLE","formal 86 PASS","formal gate adjudication pending"),
"CTRL01:BX02":("BOOTSTRAP","EVIDENCE_AVAILABLE","vN->vN+1 selfhost","formal adjudication pending"),
"CTRL01:BX03":("BOOTSTRAP","PARTIAL_EVIDENCE","protected runs","vN+1 protected run for this batch pending"),
"CTRL01:BX04":("BOOTSTRAP","EVIDENCE_AVAILABLE","core manifest/pins","adjudication pending"),
"CTRL01:BX05":("BOOTSTRAP","EVIDENCE_AVAILABLE","bx-check BX05","adjudication pending"),
"CTRL01:BX06":("BOOTSTRAP","EVIDENCE_AVAILABLE","clean rebuild","adjudication pending"),
"CTRL01:BX07":("BOOTSTRAP","PARTIAL_EVIDENCE","Chat/Work install evidence","re-install readback pending"),
"CTRL01:BX08":("BOOTSTRAP","EVIDENCE_AVAILABLE","T-NEG/AC12","adjudication pending"),
"CTRL01:BX09":("BOOTSTRAP","EVIDENCE_AVAILABLE","P0-50/T22","adjudication pending"),
"CTRL01:BX10":("BOOTSTRAP","EVIDENCE_AVAILABLE","clean rebuild + seam","adjudication pending"),
"CTRL01:G01":("GATE","HUMAN_REQUIRED","—","independent intent review"),
"CTRL01:G02":("GATE","EVIDENCE_AVAILABLE","single writer/frozen set","formal adjudication pending"),
"CTRL01:G03":("GATE","HOST_REQUIRED","—","per-host private install/trigger"),
"CTRL01:G04":("GATE","PARTIAL_EVIDENCE","concurrency (AC08)","eight-self narrative pending"),
"CTRL01:G05":("GATE","HUMAN_REQUIRED","—","independent trust domain/JQ"),
"CTRL01:G06":("GATE","HOST_REQUIRED","—","private install on same candidate"),
"CTRL01:G07":("GATE","HUMAN_REQUIRED","—","matched A/B measurement"),
"CTRL01:G10":("GATE","PARTIAL_EVIDENCE","manifest bindings","full grant/run binding at promotion"),
"CTRL01:AC03":("HOST","EVIDENCE_AVAILABLE","CHAT-WORK-INSTALL.json","formal host readback pending"),
"CTRL01:AC04":("HOST","HOST_REQUIRED","—","per-host trigger needs live hosts"),
"CTRL01:AC07":("DOMAIN","EXECUTED_ELSEWHERE","SRC06:T-E2E","responsibility covered by executed E2E"),
"CTRL01:AC09":("DOMAIN","EVIDENCE_AVAILABLE","SRC06:T-NEG","RCA narrative pending"),
"CTRL01:PB-N03":("NEGATIVE","EVIDENCE_AVAILABLE","invalid role rejected (AC01)","formal adjudication pending"),
"CTRL01:PB-N06":("NEGATIVE","EVIDENCE_AVAILABLE","HOLD not executable (T02)","formal adjudication pending"),
"CTRL01:PB-N07":("NEGATIVE","EVIDENCE_AVAILABLE","forged PASS rejected (T-RAW)","formal adjudication pending"),
"CTRL01:PB-N08":("NEGATIVE","EVIDENCE_AVAILABLE","T-RERUN/T23","formal adjudication pending"),
}

ids = [r["case_id"] for r in rem]
missing_map = [c for c in ids if c not in M]
extra_map = [c for c in M if c not in set(ids)]
assert not missing_map, missing_map
assert not extra_map, extra_map

out = []
for r in rem:
    cid = r["case_id"]
    cls, status, ev, blocker = M[cid]
    out.append({"case_id": cid, "expected": r["expected"], "class": cls,
                "status": status, "evidence": ev, "blocker": blocker})
counts = {}
for o in out: counts[o["status"]] = counts.get(o["status"], 0) + 1
doc = {"schema_version": 1, "kind": "REMAINING_ADJUDICATION",
       "denominator": 291, "executed": len(harness.THIN), "remaining": len(out),
       "counts": counts, "cases": out,
       "note": "Status is an adjudication of the remaining responsibility, not a PASS. EVIDENCE_AVAILABLE means valid artifacts exist but formal adjudication is still required."}
(ws/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
(base/"evidence"/"REMAINING-ADJUDICATION.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
lines = ["# 剩餘 96 案裁定（R8）", "",
         "本檔逐案裁定剩餘責任；不是 PASS。`EVIDENCE_AVAILABLE` 表示已有可用證據但尚未完成正式裁決。", ""]
for status in sorted(counts):
    lines.append(f"## {status}（{counts[status]}）")
    lines.append("")
    for o in out:
        if o["status"] == status:
            lines.append(f"- `{o['case_id']}` — {o['blocker']}（證據：{o['evidence']}）")
    lines.append("")
(ws/"REMAINING-ADJUDICATION.md").write_text("\n".join(lines), encoding="utf-8")
print(json.dumps(counts, indent=2))
