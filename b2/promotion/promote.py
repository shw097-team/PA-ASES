#!/usr/bin/env python3
"""Controlled trust-root promotion (fail-closed, ruleset restored in finally).

The entry runs inside the protected `promotion` environment. It verifies a
frozen promotion manifest against the candidate tree, requires a legal
fast-forward, temporarily disables the ruleset, pushes, restores the ruleset,
reads back the ref, dispatches the protected qualification and verifies the
bound result manifest.

`--dry-run` performs every local check and prints the plan without touching
GitHub, so the seam can be rehearsed before the environment secret exists.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULESET_ID = 28907936
HEX40 = re.compile(r"^[0-9a-f]{40}$")
MANIFEST_KEYS = ("schema_version", "kind", "expected_old", "harness_cases",
                 "observed_sha256", "oracle_sha256", "harness_sha256",
                 "cr_sha256", "candidate_sha", "calibration")


def fail(code: str, detail: str = "") -> "NoReturn":
    print(json.dumps({"verdict": "FAIL", "code": code, "detail": detail},
                     ensure_ascii=False))
    raise SystemExit(2)


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(Path(path).read_bytes())


def git(*args: str, env: dict | None = None, check: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                          env={**os.environ, **(env or {})})
    if check and proc.returncode != 0:
        fail("GIT_FAILED", f"{' '.join(args)}: {proc.stderr[-300:]}")
    return proc


def api(method: str, path: str, token: str, body: dict | None = None) -> tuple[int, dict]:
    url = "https://api.github.com" + path
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = {"message": raw[:300].decode("utf-8", "replace")}
        return exc.code, parsed


def load_manifest(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail("MANIFEST_UNREADABLE", str(exc))
    missing = [k for k in MANIFEST_KEYS if k not in data]
    if missing:
        fail("MANIFEST_INCOMPLETE", ",".join(missing))
    if data.get("kind") != "PROMOTION_MANIFEST":
        fail("MANIFEST_KIND")
    if data.get("calibration") != "PASS_LOCAL":
        fail("CALIBRATION_NOT_PASSED", str(data.get("calibration")))
    if not HEX40.match(str(data.get("expected_old", ""))):
        fail("MANIFEST_EXPECTED_OLD")
    if not HEX40.match(str(data.get("candidate_sha", ""))):
        fail("MANIFEST_CANDIDATE")
    return data


def check_trusted_files(target: str, manifest: dict) -> dict:
    expected = {
        "qualification/product/observed.json": manifest["observed_sha256"],
        "qualification/product/oracle.json": manifest["oracle_sha256"],
        "qualification/product/harness.py": manifest["harness_sha256"],
    }
    observed = None
    for rel, want in expected.items():
        proc = subprocess.run(["git", "show", f"{target}:{rel}"], cwd=ROOT,
                              capture_output=True)
        if proc.returncode != 0:
            fail("TRUSTED_FILE_MISSING", rel)
        actual = sha_bytes(proc.stdout)
        if actual != want:
            fail("TRUSTED_FILE_MISMATCH", f"{rel} {actual} != {want}")
        if rel.endswith("observed.json"):
            observed = json.loads(proc.stdout.decode("utf-8"))
    cases = len((observed or {}).get("cases") or {})
    if cases != int(manifest["harness_cases"]):
        fail("HARNESS_CASE_COUNT", f"{cases} != {manifest['harness_cases']}")
    for rel, want in (manifest.get("evidence_files") or {}).items():
        proc = subprocess.run(["git", "show", f"{target}:{rel}"], cwd=ROOT,
                              capture_output=True)
        if proc.returncode != 0:
            fail("EVIDENCE_FILE_MISSING", rel)
        actual = sha_bytes(proc.stdout)
        if actual != want:
            fail("EVIDENCE_FILE_MISMATCH", f"{rel} {actual} != {want}")
    return {"cases": cases}


def check_cr(cr_path: Path, manifest: dict, target: str) -> None:
    if not cr_path.is_file():
        fail("CR_MISSING", str(cr_path))
    data = cr_path.read_bytes().replace(b"\r\n", b"\n")
    if sha_bytes(data) != manifest["cr_sha256"]:
        fail("CR_DIGEST_MISMATCH")
    text = data.decode("utf-8", "replace")
    if manifest["expected_old"] not in text:
        fail("CR_OLD_SHA_MISSING")
    if "fast-forward" not in text.lower():
        fail("CR_FF_NOT_STATED")


def wait_run(token: str, repo: str, baseline: int, timeout: int) -> dict:
    deadline = time.time() + timeout
    run = None
    while time.time() < deadline:
        status, data = api("GET", f"/repos/{repo}/actions/runs?event=repository_dispatch&per_page=10",
                           token)
        runs = (data.get("workflow_runs") or []) if status == 200 else []
        newer = [r for r in runs if int(r.get("id", 0)) > baseline]
        if newer:
            run = sorted(newer, key=lambda r: int(r["id"]))[0]
            break
        time.sleep(10)
    if run is None:
        fail("RUN_NOT_DISPATCHED")
    while run.get("status") != "completed" and time.time() < deadline:
        time.sleep(20)
        status, run = api("GET", f"/repos/{repo}/actions/runs/{run['id']}", token)
    if run.get("status") != "completed":
        fail("RUN_TIMEOUT", str(run.get("id")))
    return run


def download_artifact(token: str, repo: str, run_id: int, name: str, dest: Path) -> Path | None:
    status, data = api("GET", f"/repos/{repo}/actions/runs/{run_id}/artifacts?per_page=30", token)
    if status != 200:
        return None
    art = next((a for a in data.get("artifacts", []) if a.get("name") == name), None)
    if art is None:
        return None
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *_args, **_kwargs):
            return None

    api_zip = f"https://api.github.com/repos/{repo}/actions/artifacts/{art['id']}/zip"
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(api_zip, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        with opener.open(req, timeout=120) as resp:
            status, headers, payload = resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as exc:
        status, headers, payload = exc.code, dict(exc.headers), exc.read()
    if status in (301, 302, 303, 307, 308):
        location = headers.get("Location")
        if not location:
            return None
        # The signed blob URL rejects a forwarded bearer token; fetch it without auth.
        with urllib.request.urlopen(urllib.request.Request(location), timeout=120) as blob:
            payload = blob.read()
    elif status != 200:
        return None
    dest.mkdir(parents=True, exist_ok=True)
    zip_path = dest / f"{name}.zip"
    zip_path.write_bytes(payload)
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(dest)
    return dest


def verify_result(manifest_path: Path, manifest: dict, candidate: str) -> dict:
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    checks = (m.get("product_subject") or {}).get("checks") or {}
    expected_checks = int(manifest["harness_cases"]) + 2
    if m.get("verdict") != "PASS":
        fail("RESULT_VERDICT", str(m.get("verdict")))
    if m.get("candidate_sha") != candidate:
        fail("RESULT_CANDIDATE_MISMATCH")
    if (m.get("product_subject") or {}).get("ok") is not True:
        fail("RESULT_PRODUCT_SUBJECT")
    if len(checks) != expected_checks or not all(v is True for v in checks.values()):
        fail("RESULT_CHECK_CLOSURE", f"{len(checks)} != {expected_checks}")
    required = m.get("required_checks") or {}
    if not required or not all(required.values()):
        fail("RESULT_REQUIRED_CHECKS", json.dumps(required))
    if m.get("trusted_observed_sha256") != manifest["observed_sha256"]:
        fail("RESULT_OBSERVED_BINDING")
    return {"run_id": m.get("run_id"), "checks": len(checks),
            "required_checks": required}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="owner/name")
    ap.add_argument("--target", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--cr", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--scope", default="product-thin")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-candidate-ref", action="store_true")
    ap.add_argument("--timeout", type=int, default=2400)
    args = ap.parse_args()

    target = args.target.strip().lower()
    candidate = args.candidate.strip().lower()
    if not HEX40.match(target) or not HEX40.match(candidate):
        fail("SHA_FORMAT")

    manifest = load_manifest(Path(args.manifest))
    if manifest["candidate_sha"] != candidate:
        fail("MANIFEST_CANDIDATE_MISMATCH")
    identity = check_trusted_files(target, manifest)
    check_cr(Path(args.cr), manifest, target)

    git("cat-file", "-e", f"{target}^{{commit}}")
    current = git("rev-parse", "origin/trust-root").stdout.strip()
    if current != manifest["expected_old"]:
        fail("CURRENT_TRUST_ROOT_CHANGED", f"{current} != {manifest['expected_old']}")
    if target == current:
        fail("TARGET_IS_CURRENT")
    anc = subprocess.run(["git", "merge-base", "--is-ancestor", current, target], cwd=ROOT)
    if anc.returncode != 0:
        fail("NOT_FAST_FORWARD")

    plan = {"repository": args.repo, "old": current, "new": target,
            "candidate": candidate, "harness_cases": identity["cases"],
            "scope": args.scope, "ruleset": RULESET_ID}
    if args.dry_run:
        print(json.dumps({"verdict": "DRY_RUN_OK", **plan}, ensure_ascii=False))
        return 0

    token = os.environ.get("PAASES_ADMIN_TOKEN", "")
    if not token:
        fail("ADMIN_TOKEN_MISSING")
    if os.environ.get("GITHUB_ACTIONS"):
        ref = os.environ.get("GITHUB_WORKFLOW_REF", "")
        if not ref.endswith("@refs/heads/trust-root") and not args.allow_candidate_ref:
            fail("WORKFLOW_REF_NOT_TRUST_ROOT", ref)
    if args.allow_candidate_ref and os.environ.get("PAASES_ALLOW_BOOTSTRAP") != "1":
        fail("BOOTSTRAP_NOT_AUTHORIZED",
             "non-trust-root promotion entries require PAASES_ALLOW_BOOTSTRAP=1")

    status, rs = api("GET", f"/repos/{args.repo}/rulesets/{RULESET_ID}", token)
    if status != 200 or rs.get("enforcement") != "active":
        fail("RULESET_NOT_ACTIVE", str(status))

    disabled = False
    receipt: dict = {"schema_version": 1, "kind": "PROMOTION_RECEIPT",
                     "plan": plan, "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    try:
        status, _ = api("PUT", f"/repos/{args.repo}/rulesets/{RULESET_ID}", token,
                        {"enforcement": "disabled"})
        if status not in (200, 204):
            fail("RULESET_DISABLE_FAILED", str(status))
        disabled = True
        status, rs2 = api("GET", f"/repos/{args.repo}/rulesets/{RULESET_ID}", token)
        if rs2.get("enforcement") != "disabled":
            fail("RULESET_NOT_DISABLED")

        env = {"PAASES_TOKEN": token, "GIT_TERMINAL_PROMPT": "0"}
        helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
        git("-c", f"credential.helper={helper}", "-c", "core.safecrlf=false",
            "push", "origin", f"{target}:refs/heads/trust-root", env=env)
        remote = git("-c", f"credential.helper={helper}", "ls-remote", "origin",
                     "refs/heads/trust-root", env=env).stdout.split()
        if not remote or remote[0] != target:
            fail("READBACK_MISMATCH", " ".join(remote))
        receipt["readback"] = target
    finally:
        if disabled:
            api("PUT", f"/repos/{args.repo}/rulesets/{RULESET_ID}", token,
                {"enforcement": "active"})
            status, rs3 = api("GET", f"/repos/{args.repo}/rulesets/{RULESET_ID}", token)
            receipt["ruleset"] = rs3.get("enforcement")
            if rs3.get("enforcement") != "active":
                fail("RULESET_RESTORE_FAILED", str(status))

    status, before = api("GET", f"/repos/{args.repo}/actions/runs?event=repository_dispatch&per_page=5",
                         token)
    baseline = max([int(r["id"]) for r in before.get("workflow_runs", [])] or [0])
    status, _ = api("POST", f"/repos/{args.repo}/dispatches", token,
                    {"event_type": "ambp-qualify",
                     "client_payload": {"candidate_sha": candidate, "scope": args.scope}})
    if status not in (200, 204):
        fail("DISPATCH_FAILED", str(status))
    run = wait_run(token, args.repo, baseline, args.timeout)
    if int(run.get("id", 0)) <= baseline:
        fail("RUN_NOT_NEWER", str(run.get("id")))
    if run.get("event") != "repository_dispatch":
        fail("RUN_EVENT_MISMATCH", str(run.get("event")))
    if str(run.get("name") or "") != "qualification-trigger":
        fail("RUN_WORKFLOW_MISMATCH", str(run.get("name")))
    receipt["run"] = {"id": run.get("id"), "conclusion": run.get("conclusion")}
    if run.get("conclusion") != "success":
        fail("QUALIFICATION_FAILED", str(run.get("conclusion")))
    status, jobs = api("GET", f"/repos/{args.repo}/actions/runs/{run['id']}/jobs?per_page=50", token)
    job_conc = {j.get("name"): j.get("conclusion") for j in (jobs.get("jobs") or [])}
    if status != 200 or not job_conc or any(c != "success" for c in job_conc.values()):
        fail("JOB_NOT_SUCCESS", json.dumps(job_conc, ensure_ascii=False))
    receipt["jobs"] = job_conc

    out = Path("promotion-out")
    download_artifact(token, args.repo, int(run["id"]), "candidate-result", out)
    manifest_path = next(out.rglob("RESULT-MANIFEST.json"), None)
    if manifest_path is None:
        fail("RESULT_MANIFEST_MISSING")
    receipt["result"] = verify_result(manifest_path, manifest, candidate)
    receipt["result"]["manifest_sha256"] = sha_file(manifest_path)
    remote_after = git("-c", f"credential.helper={helper}", "ls-remote", "origin",
                       "refs/heads/trust-root", env={"PAASES_TOKEN": token,
                                                    "GIT_TERMINAL_PROMPT": "0"}).stdout.split()
    if not remote_after or remote_after[0] != target:
        fail("POST_RUN_READBACK_MISMATCH", " ".join(remote_after))
    receipt["post_run_readback"] = target
    receipt["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    receipt["verdict"] = "PASS"
    Path("PROMOTION-RECEIPT.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"verdict": "PROMOTED", **plan}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
