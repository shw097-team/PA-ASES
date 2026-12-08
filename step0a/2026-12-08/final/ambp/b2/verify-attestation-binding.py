#!/usr/bin/env python3
"""Rebuild the deterministic public projection of the local.4 B2 artifacts and
compare it byte-for-byte with the digests attested by the GitHub-hosted
protected qualification run 47739564906 (commit 2949d492..., environment
"qualification"). Exit 0 only when every projection matches.

    python -B b2/verify-attestation-binding.py

The output file b2/ATTESTATION-BINDING.json is written deterministically: it
carries no timestamp, so re-running this script reproduces identical bytes and
never invalidates the sealed package manifest.
"""
import hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve()
B2 = HERE.parent
ROOT = B2.parent

ATTESTED = {
    "repository": "shw097-team/PA-ASES",
    "run_id": "47762244680",
    "run_attempt": "1",
    "candidate_sha": "885be4c419b50aa233d7f1f58a3436fc43804153",
    "workflow_ref": "shw097-team/PA-ASES/.github/workflows/qualification.yml@refs/heads/trust-root",
    "environment": "qualification",
    "attestation_subject_sha256": "d16dfca99b3c75d42252b4219106495d8b05333371c549cdcad0204b2a72e556",
    "exact_set_sha256": "759138f1614c69feba1f0a0a29f0b6a52516f73f4f3dff35d7ce7eea8a6a9e12",
    "cases_tsv_sha256": "d28a04a46a1c3dcecd71ba392705c4c3eb2fcaec23380851c523fba4ce450b91",
    "fixture_manifest_sha256": "61228db09b61978002baeb4e82b57ba9d0c2c155038d1f2a02138b67a823b6fe",
    "oracle_sha256": "12739865062ad17dbc5b63cd925361897189d1c077d6d5e61dfb795df3d7d26e",
    "known_good_sha256": "12739865062ad17dbc5b63cd925361897189d1c077d6d5e61dfb795df3d7d26e",
    "known_bad_sha256": "6c028c03c4a3426287c09885814989ec5539baa9af5b51dd82b2956edcfa3539",
    "runner_sha256_lf": "ca7d5b4248765dba84b1abb34414fac1fe927547a1bcffe55745497860d724da",
}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def project_exact_set():
    lines = (B2/"exact-set.tsv").read_text(encoding="utf-8").split("\n")
    header = lines[0].split("\t")
    si, ci = header.index("source"), header.index("case_id")
    rows = []
    for line in lines[1:]:
        if not line:
            continue
        f = line.split("\t")
        f[si] = "public-derived:" + f[ci]
        rows.append("\t".join(f))
    return ("\n".join([lines[0]] + rows) + "\n").encode()

def project_cases():
    lines = (ROOT/"acceptance/cases.tsv").read_text(encoding="utf-8").split("\n")
    header = lines[0].split("\t")
    ki, ei = header.index("case_id"), header.index("expected")
    rows = ["case_id\texpected"]
    for line in lines[1:]:
        if not line:
            continue
        f = line.split("\t")
        rows.append(f[ki] + "\t" + f[ei])
    return ("\n".join(rows) + "\n").encode()

def project_fixtures():
    src = json.loads((B2/"fixtures/fixture-manifest.json").read_text(encoding="utf-8"))
    out = {"schema_version": src["schema_version"], "kind": src["kind"],
           "fixture_count": src["fixture_count"],
           "fixtures": [{"fixture_id": f["fixture_id"], "case_id": f["case_id"], "status": f["status"]}
                        for f in src["fixtures"]],
           "note": "Public plan only; no product fixture bytes."}
    return (json.dumps(out, ensure_ascii=False, indent=2) + "\n").encode()

def norm(b):
    return b.replace(b"\r\n", b"\n")

def main():
    checks = []
    tables = [("exact_set.tsv", project_exact_set(), ATTESTED["exact_set_sha256"]),
              ("acceptance/cases.tsv", project_cases(), ATTESTED["cases_tsv_sha256"]),
              ("fixtures/fixture-manifest.json", project_fixtures(), ATTESTED["fixture_manifest_sha256"])]
    local_of = {"exact_set.tsv": B2/"exact-set.tsv", "acceptance/cases.tsv": ROOT/"acceptance/cases.tsv",
                "fixtures/fixture-manifest.json": B2/"fixtures/fixture-manifest.json"}
    for name, proj, want in tables:
        got = sha(proj)
        checks.append({"artifact": name, "local_sha256": sha(local_of[name].read_bytes()),
                       "projected_sha256": got, "attested_sha256": want, "byte_exact": got == want})
    for name, path, key in [("oracle/expected.json", B2/"oracle/expected.json", "oracle_sha256"),
                            ("synthetic/known-good.json", B2/"synthetic/known-good.json", "known_good_sha256"),
                            ("synthetic/known-bad.json", B2/"synthetic/known-bad.json", "known_bad_sha256")]:
        got = sha(path.read_bytes())
        checks.append({"artifact": name, "local_sha256": got, "projected_sha256": got,
                       "attested_sha256": ATTESTED[key], "byte_exact": got == ATTESTED[key]})
    runner = B2/"runner/run_acceptance.py"
    runner_proj = sha(norm(runner.read_bytes()))
    checks.append({"artifact": "runner/run_acceptance.py", "local_sha256": sha(runner.read_bytes()),
                   "projected_sha256": runner_proj, "attested_sha256": ATTESTED["runner_sha256_lf"],
                   "byte_exact": runner_proj == ATTESTED["runner_sha256_lf"],
                   "normalization": "CRLF to LF; local file is the same content with CRLF line endings"})
    ok = all(c["byte_exact"] for c in checks)
    out = {"schema_version": 1, "kind": "B2_ATTESTATION_BINDING",
           "subject_spec_sha256": json.loads((ROOT/"governance/target-snapshot.json").read_text(encoding="utf-8-sig"))["ordered_active_deltas"][0]["sha256"],
           "attested": ATTESTED,
           "projection_rule": {
               "exact_set": "keep all columns; replace source with 'public-derived:' + case_id per row",
               "cases": "keep case_id and expected only",
               "fixtures": "keep schema_version, kind, fixture_count, and per fixture fixture_id/case_id/status; add public note",
               "oracle_and_synthetic": "no projection; byte identical",
               "runner": "normalize CRLF to LF; content identical"},
           "checks": checks,
           "verdict": "BOUND" if ok else "MISMATCH",
           "product_claim": None,
           "b3_started": False,
           "note": "Deterministic recomputation of the public projection frozen by the attested run. Re-running yields identical bytes; no timestamp is embedded."}
    (B2/"ATTESTATION-BINDING.json").write_bytes((json.dumps(out, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"verdict": out["verdict"], "checks": [(c["artifact"], c["byte_exact"]) for c in checks]}, ensure_ascii=False))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
