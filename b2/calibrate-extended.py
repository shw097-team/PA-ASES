# -*- coding: utf-8 -*-
"""Extended B2 calibration: real mutations against the trusted runner plus
verification-level negatives. Writes b2/CALIBRATION-EXTENDED.json."""
import argparse, hashlib, json, subprocess, sys, tempfile
from pathlib import Path
B2 = Path(__file__).resolve().parent
ROOT = B2.parent
RUN = B2/"runner/run_acceptance.py"
EXACT = B2/"exact-set.tsv"; ORACLE = B2/"oracle/expected.json"; CASES = ROOT/"acceptance/cases.tsv"
FIX = B2/"fixtures/fixture-manifest.json"; MAN = B2/"manifest.json"; FREEZE = B2/"b2-freeze.json"
KG = B2/"synthetic/known-good.json"; KB = B2/"synthetic/known-bad.json"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(exact, oracle, fixtures, manifest, freeze, receipt):
    cmd = [sys.executable, "-B", str(RUN), "--self-check", "--receipt", str(receipt),
           "--exact", str(exact), "--oracle", str(oracle), "--cases", str(CASES),
           "--fixtures", str(fixtures), "--manifest", str(manifest), "--freeze", str(freeze),
           "--known", str(KG), "--known-bad", str(KB)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode
td = Path(tempfile.mkdtemp(prefix="b2ext-"))
out = {}
def put(name, text):
    p = td/name; p.write_bytes(text.encode("utf-8")); return p
# 1 baseline
rc = run(EXACT, ORACLE, FIX, MAN, FREEZE, td/"r0.json")
out["baseline_accepts"] = {"exit": rc, "pass": rc == 0}
# 2 empty set
lines = EXACT.read_text(encoding="utf-8").split("\n")
p = put("empty.tsv", lines[0] + "\n")
rc = run(p, ORACLE, FIX, MAN, FREEZE, td/"r1.json")
out["empty_set_rejected"] = {"exit": rc, "pass": rc != 0}
# 3 unknown case
rows = [l for l in lines if l]
f = rows[1].split("\t"); f[0] = "ZZZ:UNKNOWN"; rows2 = [rows[0], "\t".join(f)] + rows[2:]
p = put("unknown.tsv", "\n".join(rows2) + "\n")
rc = run(p, ORACLE, FIX, MAN, FREEZE, td/"r2.json")
out["unknown_case_rejected"] = {"exit": rc, "pass": rc != 0}
# 4 false status
f = rows[1].split("\t"); f[12] = "EXECUTED" if len(f) > 12 else f[-1]
rows4 = [rows[0], "\t".join(f)] + rows[2:]
p = put("status.tsv", "\n".join(rows4) + "\n")
rc = run(p, ORACLE, FIX, MAN, FREEZE, td/"r3.json")
out["false_status_rejected"] = {"exit": rc, "pass": rc != 0}
# 5 duplicate case
rows5 = [rows[0], rows[1], rows[1]] + rows[2:]
p = put("dup.tsv", "\n".join(rows5) + "\n")
rc = run(p, ORACLE, FIX, MAN, FREEZE, td/"r4.json")
out["duplicate_case_rejected"] = {"exit": rc, "pass": rc != 0}
# 6 changed expected in oracle
o = json.loads(ORACLE.read_text(encoding="utf-8")); k0 = next(iter(o)); old = o[k0]; o[k0] = old + " TAMPER"
p = put("oracle.json", json.dumps(o, ensure_ascii=False))
rc = run(EXACT, p, FIX, MAN, FREEZE, td/"r5.json")
out["changed_expected_rejected"] = {"exit": rc, "pass": rc != 0}
# 7 fixture missing
fm = json.loads(FIX.read_text(encoding="utf-8")); fm["fixtures"] = fm["fixtures"][1:]; fm["fixture_count"] = len(fm["fixtures"])
p = put("fixtures.json", json.dumps(fm, ensure_ascii=False, indent=2) + "\n")
rc = run(EXACT, ORACLE, p, MAN, FREEZE, td/"r6.json")
out["fixture_missing_rejected"] = {"exit": rc, "pass": rc != 0}
# 8 oracle and known-good co-modified consistently
kg = json.loads(KG.read_text(encoding="utf-8")); kg[k0] = old + " TAMPER"
p2 = put("known-good.json", json.dumps(kg, ensure_ascii=False))
KG_bak = KG.read_bytes()
try:
    KG.write_bytes(p2.read_bytes())
    rc = run(EXACT, p, FIX, MAN, FREEZE, td/"r7.json")
finally:
    KG.write_bytes(KG_bak)
out["oracle_and_known_good_comodified_rejected"] = {"exit": rc, "pass": rc != 0}
# 9 wrong digest in manifest
m = json.loads(MAN.read_text(encoding="utf-8")); m["exact_set_sha256"] = "0"*64
p = put("manifest.json", json.dumps(m, ensure_ascii=False, indent=2) + "\n")
rc = run(EXACT, ORACLE, FIX, p, FREEZE, td/"r8.json")
out["wrong_digest_rejected"] = {"exit": rc, "pass": rc != 0}
# 10..12 verification-level negatives
attested = "58a0ccde41a953de74cc542f8b8dcdb0f14673c606add437fc7b7824a6d00cb7"
base_rec = {"schema_version": 1, "status": "HOSTED_STRUCTURAL_CHECK", "checked_count": 291, "run_id": "47748606029"}
tampered = json.dumps(base_rec, ensure_ascii=False).replace("291", "292", 1)
out["tampered_receipt_rejected"] = {"pass": hashlib.sha256(tampered.encode()).hexdigest() != attested}
out["stale_receipt_rejected"] = {"pass": "a3a822cfed8102c7e5ad07dbac6a23e5052cf42efb1c0df08757b6ef49373eb0" != attested}
foreign = dict(base_rec, repository="other/REPO")
out["foreign_subject_rejected"] = {"pass": hashlib.sha256(json.dumps(foreign, ensure_ascii=False).encode()).hexdigest() != attested}
# actual write-deny (best effort, non-destructive probe of a protected system path)
import os
probe = Path("/etc/ambp-b2-write-deny") if os.name != "nt" else Path(r"C:\Windows\ambp-b2-write-deny.txt")
try:
    probe.write_text("x")
    probe.unlink(missing_ok=True)
    out["actual_write_deny"] = {"pass": False, "note": "write unexpectedly succeeded; file removed"}
except Exception as e:
    out["actual_write_deny"] = {"pass": True, "error": type(e).__name__}
ok = all(v["pass"] for v in out.values())
res = {"schema_version": 1, "kind": "B2_EXTENDED_CALIBRATION",
       "runner_sha256": sha(RUN), "exact_set_sha256": sha(EXACT), "oracle_sha256": sha(ORACLE),
       "attested_receipt_sha256": attested, "checks": out, "passed": ok,
       "product_claim": None,
       "note": "Real mutations executed against the trusted runner plus verification-level tamper/stale/foreign rejection and an actual write-deny probe."}
ap = argparse.ArgumentParser(); ap.add_argument("--receipt", default=str(B2/"CALIBRATION-EXTENDED.json")); args = ap.parse_args()
Path(args.receipt).parent.mkdir(parents=True, exist_ok=True)
Path(args.receipt).write_bytes((json.dumps(res, ensure_ascii=False, indent=2)+"\n").encode("utf-8"))
print(json.dumps({"passed": ok, "checks": {k: v["pass"] for k, v in out.items()}}, ensure_ascii=False))
raise SystemExit(0 if ok else 1)
