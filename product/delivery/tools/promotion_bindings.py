#!/usr/bin/env python3
"""Promotion binding checker (CTRL01:G10).

Read-only. Binds one promotion: candidate, oracle, verifier (runner), environment
(ruleset), grant (CR), run, raw result and the protected merge SHA must all agree.

  python promotion_bindings.py --repo owner/name --run <id> --trust-root <sha> \
         [--target-tree <checkout>] [--out BINDINGS.json]

Environment: PAASES_ADMIN_TOKEN with contents:read (rulesets:read for the env check).
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request
import zipfile
from pathlib import Path


def api(path, token):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "pa-ases-bindings"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--run", type=int, required=True)
    ap.add_argument("--trust-root", required=True)
    ap.add_argument("--target-tree", default="")
    ap.add_argument("--manifest", default="qualification/promotion/MANIFEST.json")
    ap.add_argument("--out", default="BINDINGS.json")
    args = ap.parse_args()

    token = os.environ.get("PAASES_ADMIN_TOKEN", "")
    if not token:
        print(json.dumps({"verdict": "FAIL", "code": "ADMIN_TOKEN_MISSING"}))
        return 1

    checks, detail = {}, {}

    run = api(f"/repos/{args.repo}/actions/runs/{args.run}", token)
    jobs = api(f"/repos/{args.repo}/actions/runs/{args.run}/jobs?per_page=50", token)["jobs"]
    checks["run_completed"] = run.get("status") == "completed"
    checks["run_success"] = run.get("conclusion") == "success"
    checks["jobs_all_success"] = bool(jobs) and all(j.get("conclusion") == "success" for j in jobs)
    detail["jobs"] = {j.get("name"): j.get("conclusion") for j in jobs}
    detail["event"] = run.get("event")

    head = api(f"/repos/{args.repo}/commits/trust-root", token).get("sha")
    checks["merge_sha_matches"] = head == args.trust_root
    detail["trust_root"] = head

    try:
        ruleset = api(f"/repos/{args.repo}/rulesets/28907936", token)
        checks["environment_active"] = ruleset.get("enforcement") == "active"
        detail["ruleset"] = ruleset.get("enforcement")
    except Exception as exc:
        checks["environment_active"] = False
        detail["ruleset_error"] = str(exc)[:200]

    artifacts = api(f"/repos/{args.repo}/actions/runs/{args.run}/artifacts", token)["artifacts"]
    art = next((a for a in artifacts if a.get("name") == "candidate-result"), None)
    checks["raw_artifact_present"] = art is not None
    manifest_doc = None
    if art is not None:
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *_a, **_k):
                return None

        req = urllib.request.Request(
            f"https://api.github.com/repos/{args.repo}/actions/artifacts/{art['id']}/zip",
            headers={"Authorization": f"Bearer {token}",
                     "Accept": "application/vnd.github+json",
                     "User-Agent": "pa-ases-bindings"})
        opener = urllib.request.build_opener(NoRedirect)
        try:
            with opener.open(req, timeout=120) as resp:
                status, headers, payload = resp.status, dict(resp.headers), resp.read()
        except urllib.error.HTTPError as exc:
            status, headers, payload = exc.code, dict(exc.headers), exc.read()
        if status in (301, 302, 303, 307, 308):
            location = headers.get("Location")
            with urllib.request.urlopen(urllib.request.Request(location), timeout=120) as blob:
                payload = blob.read()
        elif status != 200:
            payload = b""
        tmp = Path(args.out).with_suffix(".zip")
        tmp.write_bytes(payload)
        with zipfile.ZipFile(tmp) as zf:
            names = zf.namelist()
            if "RESULT-MANIFEST.json" in names:
                manifest_doc = json.loads(zf.read("RESULT-MANIFEST.json").decode("utf-8"))
        tmp.unlink(missing_ok=True)

    checks["result_manifest_present"] = manifest_doc is not None
    if manifest_doc:
        subject_checks = ((manifest_doc.get("product_subject") or {}).get("checks") or {})
        exact_size = len(manifest_doc.get("exact_set") or []) or max(0, len(subject_checks) - 2)
        detail["candidate"] = manifest_doc.get("candidate_sha")
        detail["exact_set"] = exact_size
        detail["verdict"] = manifest_doc.get("verdict")
        checks["result_verdict_pass"] = manifest_doc.get("verdict") == "PASS"
        required = manifest_doc.get("required_checks") or {}
        checks["required_checks_true"] = bool(required) and all(required.values())
        checks["exact_set_nonempty"] = exact_size > 0
        raw = manifest_doc.get("raw_evidence") or {}
        checks["raw_refs_present"] = bool(raw) and all(
            str(v) for v in (raw.values() if isinstance(raw, dict) else raw))

    tree = Path(args.target_tree) if args.target_tree else None
    if tree and tree.is_dir():
        mpath = tree / args.manifest
        if mpath.is_file():
            manifest = json.loads(mpath.read_text(encoding="utf-8"))
            detail["manifest_candidate"] = manifest.get("candidate_sha")
            checks["candidate_matches_manifest"] = (
                manifest_doc is not None
                and manifest.get("candidate_sha") == detail.get("candidate"))
            for rel, key in (("qualification/product/oracle.json", "oracle_sha256"),
                             ("qualification/product/harness.py", "harness_sha256"),
                             ("qualification/product/observed.json", "observed_sha256"),
                             ("qualification/promotion/CR-TRUST-ROOT.md", "cr_sha256")):
                p = tree / rel
                data = p.read_bytes() if p.is_file() else b""
                actual = sha_bytes(data) if data else None
                expected = manifest.get(key)
                if key == "cr_sha256" and data:
                    actual = sha_bytes(data.replace(b"\r\n", b"\n"))
                checks[f"{key}_matches_tree"] = actual is not None and actual == expected
            cr = tree / "qualification/promotion/CR-TRUST-ROOT.md"
            if cr.is_file():
                text = cr.read_text(encoding="utf-8", errors="replace")
                checks["grant_references_previous"] = bool(manifest.get("expected_old")) and \
                    str(manifest.get("expected_old")) in text
            checks["harness_cases_bound"] = manifest.get("harness_cases") == detail.get("exact_set")

    out = {"schema_version": 1, "kind": "PROMOTION_BINDINGS",
           "repo": args.repo, "run": args.run, "trust_root": args.trust_root,
           "checks": checks, "detail": detail,
           "verdict": "PASS" if checks and all(checks.values()) else "FAIL"}
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps(out["verdict"]), len(checks), "checks")
    return 0 if out["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
