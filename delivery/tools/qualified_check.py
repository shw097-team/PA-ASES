#!/usr/bin/env python3
"""Build and verify the trusted ``pa-ase/qualified`` check run (W1/T29/G10).

The producer must be the protected workflow on trust-root (GitHub Actions),
bound to the exact subject SHA, scope, run/attempt and result-manifest digest.
Maker-created checks must not satisfy the gate, so consumers also require the
GitHub Actions app id (15368).

  # build the POST /check-runs payload from gate results
  python qualified_check.py build --subject <sha> --scope product-thin \
         --run 47958454241 --attempt 1 --manifest-sha256 <64hex> \
         --cases 226 --verdict PASS --out check.json

  # verify a ruleset + check-run listing
  python qualified_check.py verify --check check.json --ruleset ruleset.json \
         --subject <sha> [--scope product-thin] --out verify.json
"""
import argparse
import json
from pathlib import Path

NAME = "pa-ase/qualified"
ACTIONS_APP_ID = 15368


def canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build_payload(*, subject, scope, run, attempt, manifest_sha256, cases,
                  verdict, repo="shw097-team/PA-ASES"):
    ok = verdict == "PASS"
    external = {"repo": repo, "subject": subject, "scope": scope,
                "run": int(run), "attempt": int(attempt),
                "manifest_sha256": manifest_sha256, "cases": int(cases),
                "verdict": verdict}
    return {
        "name": NAME,
        "head_sha": subject,
        "status": "completed",
        "conclusion": "success" if ok else "failure",
        "external_id": canonical(external),
        "output": {
            "title": f"PA-ASES qualified: {scope}",
            "summary": (f"subject {subject[:12]} · run {run}/{attempt} · "
                        f"{cases} cases · manifest {manifest_sha256[:12]}"),
        },
    }


def verify_check(check, *, subject, scope=None, app_id=ACTIONS_APP_ID,
                 manifest_sha256=None, repo=None, run=None, attempt=None) -> dict:
    problems = []
    if check.get("name") != NAME:
        problems.append("NAME_MISMATCH")
    if check.get("head_sha") != subject:
        problems.append("SUBJECT_MISMATCH")
    if (check.get("app") or {}).get("id") != app_id:
        problems.append("APP_NOT_TRUSTED")
    if check.get("status") != "completed":
        problems.append("NOT_COMPLETED")
    if check.get("conclusion") != "success":
        problems.append("NOT_SUCCESS")
    try:
        ext = json.loads(check.get("external_id") or "")
    except Exception:
        problems.append("EXTERNAL_ID_UNPARSEABLE")
        ext = {}
    for key in ("repo", "subject", "scope", "run", "attempt", "manifest_sha256",
                "cases", "verdict"):
        if key not in ext:
            problems.append(f"EXTERNAL_MISSING:{key}")
    if repo is not None and ext.get("repo") != repo:
        problems.append("REPO_MISMATCH")
    if ext.get("subject") != subject:
        problems.append("EXTERNAL_SUBJECT_MISMATCH")
    if run is not None and str(ext.get("run")) != str(run):
        problems.append("RUN_MISMATCH")
    if attempt is not None and str(ext.get("attempt")) != str(attempt):
        problems.append("ATTEMPT_MISMATCH")
    if scope is not None and ext.get("scope") != scope:
        problems.append("SCOPE_MISMATCH")
    if manifest_sha256 is not None and ext.get("manifest_sha256") != manifest_sha256:
        problems.append("MANIFEST_MISMATCH")
    if ext.get("verdict") != "PASS":
        problems.append("EXTERNAL_VERDICT_NOT_PASS")
    return {"ok": not problems, "problems": problems, "external": ext}


def verify_required(ruleset, checks, *, subject, scope=None,
                    manifest_sha256=None, repo=None, run=None, attempt=None) -> dict:
    problems = []
    rules = ruleset.get("rules") or []
    required = None
    for rule in rules:
        if rule.get("type") == "required_status_checks":
            required = rule.get("parameters") or {}
    if required is None:
        problems.append("RULESET_MISSING_REQUIRED_CHECK")
        entries = []
    else:
        entries = required.get("required_status_checks") or []
    match = next((e for e in entries if e.get("context") == NAME), None)
    if match is None:
        problems.append("CONTEXT_NOT_REQUIRED")
    elif match.get("integration_id") != ACTIONS_APP_ID:
        problems.append("REQUIRED_SOURCE_NOT_ACTIONS")
    verified = [verify_check(c, subject=subject, scope=scope,
                             manifest_sha256=manifest_sha256, repo=repo,
                             run=run, attempt=attempt) for c in checks
                if c.get("name") == NAME]
    if not verified:
        problems.append("NO_QUALIFIED_CHECK")
    elif not any(v["ok"] for v in verified):
        problems.extend(sorted({p for v in verified for p in v["problems"]}))
    return {"ok": not problems, "problems": sorted(set(problems)),
            "required_entry": match, "checked": len(verified)}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--subject", required=True)
    b.add_argument("--scope", required=True)
    b.add_argument("--run", required=True)
    b.add_argument("--attempt", required=True)
    b.add_argument("--manifest-sha256", required=True)
    b.add_argument("--cases", required=True)
    b.add_argument("--verdict", required=True)
    b.add_argument("--out", default="check.json")
    v = sub.add_parser("verify")
    v.add_argument("--check", required=True)
    v.add_argument("--ruleset", required=True)
    v.add_argument("--subject", required=True)
    v.add_argument("--scope", default="")
    v.add_argument("--manifest-sha256", default="")
    v.add_argument("--repo", default="")
    v.add_argument("--run", default="")
    v.add_argument("--attempt", default="")
    v.add_argument("--out", default="verify.json")
    args = ap.parse_args()
    if args.cmd == "build":
        out = build_payload(subject=args.subject, scope=args.scope, run=args.run,
                            attempt=args.attempt,
                            manifest_sha256=args.manifest_sha256,
                            cases=args.cases, verdict=args.verdict)
        Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                                  encoding="utf-8", newline="\n")
        print("built", out["name"], out["conclusion"])
        return 0
    check = json.loads(Path(args.check).read_text(encoding="utf-8"))
    ruleset = json.loads(Path(args.ruleset).read_text(encoding="utf-8"))
    out = verify_required(ruleset, [check], subject=args.subject,
                          scope=args.scope or None,
                          manifest_sha256=args.manifest_sha256 or None,
                          repo=args.repo or None,
                          run=args.run or None,
                          attempt=args.attempt or None)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps({"ok": out["ok"], "problems": out["problems"]}))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
