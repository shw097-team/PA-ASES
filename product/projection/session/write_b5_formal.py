import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
m_path = ev/"RESULT-MANIFEST-B5.json"
m = json.loads(m_path.read_text(encoding="utf-8-sig"))
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
art = ev/"qualification-b5"
receipt = next(art.rglob("protected-receipt.json"), None)
rec = json.loads(receipt.read_text(encoding="utf-8-sig")) if receipt else {}
out = {
 "schema_version": 1,
 "kind": "QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"],
 "scope": m["scope"],
 "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "attempt": m["run_attempt"], "repository": m["repository"],
         "url": "https://github.com/shw097-team/PA-ASES/actions/runs/" + str(m["run_id"])},
 "trust_root": {"commit": "e15c28432887607878e10ef1fea9e37f8f758422",
                "previous": "2eb1f2d1d9fa5aa0b9f73b3520dbf6632a142f86",
                "ruleset": "28907936 restored active",
                "trusted_entry_sha256": m.get("trusted_entry_sha256"),
                "trusted_harness_sha256": m.get("trusted_harness_sha256"),
                "trusted_observed_sha256": m.get("trusted_observed_sha256"),
                "baseline_sha256": m.get("baseline_sha256")},
 "manifest_sha256": sha(m_path),
 "receipt_sha256": sha(receipt) if receipt else None,
 "exact_set_size": 86,
 "product_subject": {"ok": m["product_subject"]["ok"],
                     "checks": len(m["product_subject"]["checks"]),
                     "all_true": all(v is True for v in m["product_subject"]["checks"].values()),
                     "required_checks_ok": m["product_subject"].get("required_checks_ok"),
                     "detail_codes": sorted(set((m["product_subject"].get("case_details") or {}).values()))},
 "required_checks": m.get("required_checks"),
 "structural": {"exit": m["structural"]["exit"],
                "structural_errors": m["structural"]["structural_errors"],
                "known_bad_errors": m["structural"]["known_bad_errors"],
                "mutants": m["structural"]["mutants"]},
 "behaviour": m["behaviour"],
 "extended_calibration": m["extended_calibration"],
 "coverage": {"executed_formal": 86, "denominator": 291, "remaining": 205},
 "artifacts": "evidence/qualification-b5/ (product-subject, candidate-result, attested-result)",
}
p = ev/"QUALIFICATION-B5-FORMAL-86.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(p, p.stat().st_size)
print("all_true", out["product_subject"]["all_true"], "checks", out["product_subject"]["checks"])
