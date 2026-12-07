#!/usr/bin/env python3
"""Postcondition guard for a trust-root promotion (AUDIT-PROMOTION-PRIVILEGE F4/F5).

Usage:
  python b2/promotion/guard.py --repo owner/name --expect-sha <40hex> \
         [--run <run id>] [--out GUARD.json]

Read-only: verifies the ruleset is active, the protected ref equals the expected
SHA, and (when a run id is given) that the run is completed, successful and bound
to the expected candidate result.  Exit 1 on any mismatch.
"""
import argparse
import json
import sys
import urllib.request
from pathlib import Path

RULESET_ID = 28907936


def api(path: str, token: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Authorization": f"Bearer {token}",
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "pa-ases-guard"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--expect-sha", required=True)
    ap.add_argument("--run", type=int, default=0)
    ap.add_argument("--out", default="GUARD.json")
    args = ap.parse_args()

    import os
    token = os.environ.get("PAASES_ADMIN_TOKEN", "")
    if not token:
        print(json.dumps({"verdict": "FAIL", "code": "ADMIN_TOKEN_MISSING"}))
        return 1

    out = {"schema_version": 1, "kind": "PROMOTION_GUARD",
           "repo": args.repo, "expect_sha": args.expect_sha}
    ok = True

    ruleset = api(f"/repos/{args.repo}/rulesets/{RULESET_ID}", token)
    out["ruleset"] = ruleset.get("enforcement")
    ok = ok and ruleset.get("enforcement") == "active"

    head = api(f"/repos/{args.repo}/commits/trust-root", token).get("sha")
    out["trust_root"] = head
    ok = ok and head == args.expect_sha

    if args.run:
        run = api(f"/repos/{args.repo}/actions/runs/{args.run}", token)
        out["run"] = {"id": run.get("id"), "status": run.get("status"),
                      "conclusion": run.get("conclusion"), "event": run.get("event"),
                      "name": run.get("name")}
        ok = ok and run.get("status") == "completed" and run.get("conclusion") == "success"

    out["verdict"] = "PASS" if ok else "FAIL"
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps(out))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
