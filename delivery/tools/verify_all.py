#!/usr/bin/env python3
"""One-command verification gate for the delivery tree (R23).

Runs the existing checkers against the current R layout and aggregates their
verdicts.  Optional checks (guide/dist, platform required check) are reported as
SKIP when their inputs are absent, never as PASS.

  python verify_all.py --base C:/Projects/.../PA-ASES-NATIVE-CONSTRUCTION \
         [--dist <built dist>] [--ruleset r.json --check c.json --subject <sha>]
"""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

CORE = ("status", "jq_packet", "dossier", "provenance", "guide")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def combine(results):
    """PASS only when every non-SKIP check passes."""
    failed = [r["name"] for r in results if r["verdict"] == "FAIL"]
    ran = [r for r in results if r["verdict"] != "SKIP"]
    ok = bool(ran) and not failed
    return {"checks": results, "ran": len(ran), "failed": failed,
            "verdict": "PASS" if ok else "FAIL"}


def run(name, cmd, out, tmp):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    doc = {}
    p = Path(out)
    if p.is_file():
        try:
            doc = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            doc = {}
    verdict = doc.get("verdict")
    if verdict is None and isinstance(doc.get("ok"), bool):
        verdict = "PASS" if doc["ok"] else "FAIL"
    if verdict not in ("PASS", "FAIL", "CONSISTENT", "DRIFT", "MATCH"):
        verdict = "FAIL"
    if verdict == "CONSISTENT":
        verdict = "PASS"
    if verdict == "DRIFT":
        verdict = "FAIL"
    if verdict == "MATCH":
        verdict = "PASS"
    if verdict == "PASS" and proc.returncode != 0:
        # A contradictory green document from a failed process is not a pass.
        verdict = "FAIL"
    return {"name": name, "verdict": verdict, "exit": proc.returncode,
            "detail": (proc.stdout or proc.stderr).strip()[:300]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--product", default="")
    ap.add_argument("--evidence", default="")
    ap.add_argument("--dist", default="")
    ap.add_argument("--ruleset", default="")
    ap.add_argument("--check", default="")
    ap.add_argument("--subject", default="")
    ap.add_argument("--manifest", default="")
    ap.add_argument("--manifest-sha256", default="")
    ap.add_argument("--artifact-zip", default="")
    ap.add_argument("--raw-dir", default="")
    ap.add_argument("--release-gates", default="")
    ap.add_argument("--release-policy", default="")
    ap.add_argument("--require-release", action="store_true")
    ap.add_argument("--out", default="VERIFY-ALL.json")
    args = ap.parse_args()

    base = Path(args.base)
    product = Path(args.product) if args.product else base / "product"
    evidence = Path(args.evidence) if args.evidence else base / "evidence"
    tools = product / "delivery/tools"
    delivery = product / "delivery"
    py = sys.executable
    results = []
    with tempfile.TemporaryDirectory(prefix="verify-all-") as tmp:
        tmp = Path(tmp)
        q = evidence / "QUALIFICATION-B7-FORMAL-226-R2.json"
        r = evidence / "PROMOTION-RECEIPT-226-R2.json"
        m = evidence / "promotion-226-r2/RESULT-MANIFEST.json"
        results.append(run("status", [py, str(tools / "status_consistency.py"),
                                      "--root", str(delivery),
                                      "--adjudication", str(evidence / "REMAINING-ADJUDICATION.json"),
                                      "--qualification", str(q),
                                      "--receipt", str(r),
                                      "--manifest", str(m),
                                      "--receipts-dir", str(evidence),
                                      "--out", str(tmp / "status.json")], tmp / "status.json", tmp))
        results.append(run("jq_packet", [py, str(tools / "jq_packet_check.py"),
                                         "--packet", str(delivery / "JQ-J5-PACKET.md"),
                                         "--qualification", str(q),
                                         "--manifest", str(m),
                                         "--receipt", str(r),
                                         "--out", str(tmp / "jq.json")], tmp / "jq.json", tmp))
        results.append(run("dossier", [py, str(tools / "dossier_check.py"),
                                       "--dossier", str(evidence / "ADJUDICATION-DOSSIER.json"),
                                       "--adjudication", str(evidence / "REMAINING-ADJUDICATION.json"),
                                       "--manifest", str(m),
                                       "--search", str(evidence),
                                       "--search", str(delivery),
                                       "--out", str(tmp / "dossier.json")], tmp / "dossier.json", tmp))
        results.append(run("provenance", [py, str(tools / "provenance_check.py"),
                                          "--product", str(product),
                                          "--out", str(tmp / "prov.json")], tmp / "prov.json", tmp))
        guide_cmd = [py, str(tools / "guide_check.py"),
                     "--delivery", str(delivery), "--product", str(product),
                     "--out", str(tmp / "guide.json")]
        if args.dist:
            guide_cmd += ["--dist", args.dist]
        results.append(run("guide", guide_cmd, tmp / "guide.json", tmp))
        if args.ruleset and args.check and args.subject:
            manifest_sha = args.manifest_sha256
            if not manifest_sha and args.manifest:
                manifest_path = Path(args.manifest)
                manifest_sha = sha256_file(manifest_path) if manifest_path.is_file() else ""
            if not manifest_sha:
                results.append({"name": "qualified", "verdict": "SKIP",
                                "detail": "--manifest or --manifest-sha256 not supplied"})
            else:
                results.append(run("qualified", [py, str(tools / "qualified_check.py"), "verify",
                                                 "--check", args.check, "--ruleset", args.ruleset,
                                                 "--subject", args.subject,
                                                 "--manifest-sha256", manifest_sha,
                                                 "--out", str(tmp / "qual.json")],
                                   tmp / "qual.json", tmp))
        else:
            results.append({"name": "qualified", "verdict": "SKIP",
                            "detail": "ruleset/check/subject not supplied"})
        artifact = (Path(args.artifact_zip) if args.artifact_zip
                    else evidence / "promotion-226-r2" / "product-subject-47958454241.zip")
        if args.raw_dir and artifact.is_file():
            results.append(run("raw", [py, str(tools / "raw_recompare.py"),
                                       "--artifact-zip", str(artifact),
                                       "--local-raw", args.raw_dir,
                                       "--out", str(tmp / "raw.json")],
                               tmp / "raw.json", tmp))
        else:
            results.append({"name": "raw", "verdict": "SKIP",
                            "detail": "artifact zip or --raw-dir not supplied"})
        if args.release_gates and args.subject:
            policy = args.release_policy or str(product / "delivery/RELEASE-POLICY.json")
            release_cmd = [py, str(tools / "release_gate.py"),
                           "--gates", args.release_gates,
                           "--subject", args.subject,
                           "--policy", policy,
                           "--findings", str(evidence / "FINDINGS-CLOSURE-R25.json"),
                           "--jq", str(evidence / "JQ-5D-R25.json"),
                           "--promotion", str(evidence / "PROMOTION-READINESS-R25.json"),
                           "--evidence-root", str(base),
                           "--out", str(tmp / "release.json")]
            results.append(run("release", release_cmd, tmp / "release.json", tmp))
        else:
            if args.require_release:
                results.append({"name": "release", "verdict": "FAIL",
                                "detail": "required release gate not supplied"})
            else:
                results.append({"name": "release", "verdict": "SKIP",
                                "detail": "release gates or subject not supplied"})
    out = combine(results)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(out["verdict"], f"{out['ran']} ran", "failed:", out["failed"])
    return 0 if out["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
