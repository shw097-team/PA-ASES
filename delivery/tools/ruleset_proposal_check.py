#!/usr/bin/env python3
"""Validate a protected-main ruleset proposal before an isolated authority applies it."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

REQUIRED_RULES = {"deletion", "non_fast_forward", "pull_request",
                  "required_status_checks"}
CHECK_NAME = "pa-ase/qualified"
DEFAULT_APP_ID = 15368


def evaluate(proposal: dict, live: dict | None = None,
             app_id: int = DEFAULT_APP_ID) -> dict:
    problems: list[str] = []
    rules = {str(r.get("type")): r for r in (proposal.get("rules") or [])
             if isinstance(r, dict)}
    if proposal.get("target") != "branch":
        problems.append("TARGET_NOT_BRANCH")
    if proposal.get("enforcement") != "active":
        problems.append("NOT_ACTIVE")
    if proposal.get("bypass_actors"):
        problems.append("BYPASS_ACTORS_PRESENT")
    includes = (((proposal.get("conditions") or {}).get("ref_name") or {})
                .get("include") or [])
    if not ({"~DEFAULT_BRANCH", "refs/heads/main"} & set(includes)):
        problems.append("MAIN_NOT_COVERED")
    missing = sorted(REQUIRED_RULES - set(rules))
    if missing:
        problems.append("MISSING_RULES:" + ",".join(missing))
    check_rule = rules.get("required_status_checks") or {}
    params = check_rule.get("parameters") or {}
    if params.get("strict_required_status_checks_policy") is not True:
        problems.append("STRICT_POLICY_MISSING")
    entries = params.get("required_status_checks") or []
    match = next((e for e in entries if e.get("context") == CHECK_NAME), None)
    if match is None:
        problems.append("QUALIFIED_CHECK_NOT_REQUIRED")
    elif match.get("integration_id") != app_id:
        problems.append("QUALIFIED_CHECK_APP_MISMATCH")

    if live is not None:
        live_rules = {str(r.get("type")) for r in (live.get("rules") or [])
                      if isinstance(r, dict)}
        downgraded = sorted(live_rules - set(rules))
        if downgraded:
            problems.append("DOWNGRADES_LIVE_RULES:" + ",".join(downgraded))
        live_includes = (((live.get("conditions") or {}).get("ref_name") or {})
                         .get("include") or [])
        lost_refs = sorted(set(live_includes) - set(includes))
        if lost_refs:
            problems.append("DROPS_LIVE_REFS:" + ",".join(lost_refs))
        if live.get("enforcement") == "active" and proposal.get("enforcement") != "active":
            problems.append("DOWNGRADES_ENFORCEMENT")

    return {
        "schema_version": 1,
        "kind": "RULESET_PROPOSAL_CHECK",
        "checks": {
            "active": proposal.get("enforcement") == "active",
            "no_bypass": not proposal.get("bypass_actors"),
            "main_covered": not ("MAIN_NOT_COVERED" in problems),
            "required_rules": not missing,
            "qualified_check": match is not None,
            "strict": params.get("strict_required_status_checks_policy") is True,
            "app_pinned": bool(match and match.get("integration_id") == app_id),
        },
        "required_app_id": app_id,
        "live_checked": live is not None,
        "problems": problems,
        "verdict": "PASS" if not problems else "REFUSE",
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--proposal", required=True)
    parser.add_argument("--live", default="")
    parser.add_argument("--app-id", type=int, default=DEFAULT_APP_ID)
    parser.add_argument("--out", default="RULESET-PROPOSAL-CHECK.json")
    args = parser.parse_args(argv)
    proposal = json.loads(Path(args.proposal).read_text(encoding="utf-8"))
    live = (json.loads(Path(args.live).read_text(encoding="utf-8"))
            if args.live else None)
    result = evaluate(proposal, live, args.app_id)
    Path(args.out).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(result["verdict"], result["problems"])
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
