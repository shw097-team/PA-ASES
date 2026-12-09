#!/usr/bin/env python3
"""Fail-closed promotion verifier and planner (no secrets, no protection stop).

This tool is deployment preparation for an isolated authorized management
surface.  It never calls GitHub, never reads credentials, never disables a
ruleset and never writes a protected ref.  It accepts a JSON record describing
the candidate, qualification, ruleset, main ref and required check, then emits
GO/NO_GO plus a safe plan.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

HEX64 = re.compile(r"^[0-9a-f]{64}$")
HEX40 = re.compile(r"^[0-9a-f]{40}$")
SAFE_METHODS = {"protected-workflow-pr-merge", "approved-fast-forward"}


def _hex(value, length, field, reasons):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{%d}" % length, value):
        reasons.append(f"BAD_{field.upper()}")


def verify(doc: dict, release_gate: dict | None = None,
           require_release_gate: bool = False) -> dict:
    reasons: list[str] = []
    q = doc.get("qualification") or {}
    ps = q.get("product_subject") or {}
    candidate = doc.get("candidate_sha")
    run_id = doc.get("run_id")
    attempt = doc.get("attempt")

    if q.get("verdict") != "PASS":
        reasons.append("QUALIFICATION_NOT_PASS")
    scope = str(q.get("scope") or "")
    if not scope.startswith("product"):
        reasons.append("THIN_SCOPE")
    if ps.get("required") is not True or ps.get("ok") is not True or ps.get("required_checks_ok") is not True:
        reasons.append("PRODUCT_SUBJECT_NOT_OK")
    if q.get("run_id") != run_id or q.get("attempt") != attempt:
        reasons.append("RUN_ID_MISMATCH")
    if q.get("candidate_sha") != candidate:
        reasons.append("CANDIDATE_MISMATCH")
    _hex(candidate, 40, "candidate_sha", reasons)

    for name, value in (doc.get("artifacts") or {}).items():
        _hex(value, 64, f"artifact_{name}", reasons)
    if not doc.get("artifacts"):
        reasons.append("ARTIFACTS_MISSING")

    ruleset = doc.get("ruleset") or {}
    if ruleset.get("enforcement") != "active":
        reasons.append("RULESET_NOT_ACTIVE")
    if ruleset.get("bypass_actors"):
        reasons.append("BYPASS_ACTORS_PRESENT")
    if not ruleset.get("id"):
        reasons.append("RULESET_ID_MISSING")

    main = doc.get("main") or {}
    _hex(main.get("current_sha"), 40, "main_current_sha", reasons)
    if main.get("ancestor") is not True:
        reasons.append("CANDIDATE_NOT_ANCESTOR")
    if main.get("default_branch") != "main":
        reasons.append("DEFAULT_BRANCH_NOT_MAIN")

    check = doc.get("required_check") or {}
    if check.get("name") != "pa-ase/qualified":
        reasons.append("REQUIRED_CHECK_NAME")
    if check.get("enforced") is not True:
        reasons.append("REQUIRED_CHECK_NOT_ENFORCED")
    if check.get("conclusion") != "success":
        reasons.append("REQUIRED_CHECK_NOT_SUCCESS")
    if check.get("subject_sha") != candidate:
        reasons.append("REQUIRED_CHECK_SUBJECT")
    if check.get("source") != "trusted":
        reasons.append("REQUIRED_CHECK_SOURCE")

    method = doc.get("method")
    if method not in SAFE_METHODS:
        reasons.append("UNSAFE_METHOD")

    fresh = doc.get("fresh_seconds")
    if not isinstance(fresh, int) or fresh < 0 or fresh > 7 * 24 * 3600:
        reasons.append("STALE_OR_UNKNOWN_FRESHNESS")

    if require_release_gate and release_gate is None:
        reasons.append("RELEASE_GATE_MISSING")
    if release_gate is not None:
        if release_gate.get("subject") != candidate:
            reasons.append("RELEASE_GATE_SUBJECT")
        if release_gate.get("verdict") != "ADMIT" or release_gate.get("releasable") is not True:
            reasons.append("RELEASE_GATE_NOT_ADMIT")

    return {
        "schema_version": 1,
        "kind": "PROMOTE_SAFE_VERDICT",
        "candidate_sha": candidate,
        "run_id": run_id,
        "attempt": attempt,
        "verdict": "GO" if not reasons else "NO_GO",
        "reasons": sorted(set(reasons)),
        "release_gate_required": bool(require_release_gate),
        "release_gate_checked": release_gate is not None,
        "no_protection_stop": True,
    }


def plan(doc: dict, verdict: dict) -> dict:
    return {
        "schema_version": 1,
        "kind": "PROMOTE_SAFE_PLAN",
        "verdict": verdict["verdict"],
        "steps": [
            "Freeze old/new trust SHA, candidate SHA, run/attempt, artifact digests and expected scope.",
            "Independent authorized management surface reads current ruleset, environment reviewers and main ref.",
            "Use only a fixed trusted program with the candidate as data; never disable/downgrade the ruleset.",
            "Require the platform pa-ase/qualified check on the exact subject/merge SHA from a trusted source.",
            "Promote only if verify() returns GO; keep old main SHA and LKG for rollback.",
            "Read back main, ruleset, required check, trust-root and LKG; record APPLIED/NO_GO.",
        ],
        "forbidden": [
            "disable or downgrade a ruleset",
            "force-push or overwrite protected refs",
            "use Maker self-hash, latest run, or CI SUCCESS as a substitute",
            "execute the historical promote.py stop-protection path",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--release-gate")
    ap.add_argument("--require-release-gate", action="store_true")
    args = ap.parse_args()
    doc = json.loads(Path(args.input).read_text(encoding="utf-8"))
    gate = (json.loads(Path(args.release_gate).read_text(encoding="utf-8"))
            if args.release_gate else None)
    verdict = verify(doc, gate, args.require_release_gate)
    out = {"verdict": verdict, "plan": plan(doc, verdict)}
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False))
    return 0 if verdict["verdict"] == "GO" else 1


if __name__ == "__main__":
    raise SystemExit(main())
