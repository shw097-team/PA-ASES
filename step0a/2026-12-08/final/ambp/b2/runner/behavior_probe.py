#!/usr/bin/env python3
"""Real synthetic behaviour probe.

Executes subject_good / subject_bad in subprocesses and compares their stdout
byte-for-byte with the frozen fixtures.

Gate (strict):
  * the good subject must match all cases (9/9);
  * the bad subject must be detected on exactly the injected defect case
    (SRC06:T-RAW) and must still match the other eight cases.
"""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path

B2 = Path(__file__).resolve().parent.parent
EXPECTED_BAD_CASE = "SRC06:T-RAW"

def sha(b): return hashlib.sha256(b).hexdigest()

def run(subject, case, fixture):
    r = subprocess.run([sys.executable, "-B", str(B2/"synthetic"/subject), case, str(fixture)],
                       capture_output=True)
    return {"exit": r.returncode, "stdout_sha256": sha(r.stdout), "stdout_len": len(r.stdout)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures", default=str(B2/"fixtures/materialized"))
    ap.add_argument("--receipt", default="")
    a = ap.parse_args()
    d = Path(a.fixtures)
    man = json.loads((d/"MANIFEST.json").read_text(encoding="utf-8"))
    rows, good_fail, bad_mismatch = [], [], []
    for rel in man["files"].values():
        f = d/Path(rel["case_id"].replace(":", "_") + ".json")
        obj = json.loads(f.read_text(encoding="utf-8"))
        expected_sha = sha(obj["expected"].encode())
        g = run("subject_good.py", obj["case_id"], f)
        b = run("subject_bad.py", obj["case_id"], f)
        g_ok = g["exit"] == 0 and g["stdout_sha256"] == expected_sha
        b_ok = b["exit"] == 0 and b["stdout_sha256"] == expected_sha
        if not g_ok:
            good_fail.append(obj["case_id"])
        if not b_ok:
            bad_mismatch.append(obj["case_id"])
        rows.append({"case_id": obj["case_id"], "holdout": obj.get("holdout", False),
                     "expected_sha256": expected_sha,
                     "good_ok": g_ok, "bad_matched": b_ok,
                     "good_stdout_sha256": g["stdout_sha256"],
                     "bad_stdout_sha256": b["stdout_sha256"]})
    total = len(rows)
    gate = {
        "good_all_match": not good_fail and total > 0,
        "bad_detected_exactly_on_holdout": bad_mismatch == [EXPECTED_BAD_CASE],
        "bad_other_cases_still_match": len(bad_mismatch) == 1 and bad_mismatch[0] == EXPECTED_BAD_CASE,
    }
    out = {"schema_version": 1, "kind": "BEHAVIOR_OBSERVATION",
           "total": total, "good_fail_cases": good_fail, "bad_mismatch_cases": bad_mismatch,
           "expected_bad_case": EXPECTED_BAD_CASE, "gate": gate,
           "verdict": "PASS" if all(gate.values()) else "FAIL",
           "cases": rows,
           "note": "Subjects executed as subprocesses; stdout compared byte-for-byte with frozen fixtures. The good subject must match all cases; the faulty subject must be detected on exactly the injected holdout case."}
    if a.receipt:
        Path(a.receipt).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))
    return 0 if out["verdict"] == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
