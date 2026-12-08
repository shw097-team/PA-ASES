#!/usr/bin/env python3
"""Fail-closed promotion executor for an isolated authorised management surface.

Never disables or downgrades a ruleset, never force-pushes, never reads
credentials itself: the token is taken from an environment variable by the
caller.  The decision logic is injected with a client so it can be tested
without network access.

  python promote_apply.py --record RECORD.json --out RECEIPT.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from promote_safe import verify  # noqa: E402


class Refused(Exception):
    def __init__(self, code: str):
        super().__init__(code)
        self.code = code


def apply(record: dict, client, now: str | None = None) -> dict:
    decision = verify(record)
    if decision["verdict"] != "GO":
        return {"verdict": "REFUSED", "stage": "verify", "reasons": decision["reasons"]}

    live_main = client.get_ref("main")
    if live_main != record["main"]["current_sha"]:
        return {"verdict": "REFUSED", "stage": "live_main", "reasons": ["LIVE_MAIN_MOVED"]}

    ruleset = client.get_ruleset(record["ruleset"]["id"])
    if ruleset.get("enforcement") != "active":
        return {"verdict": "REFUSED", "stage": "ruleset", "reasons": ["RULESET_NOT_ACTIVE_LIVE"]}
    if ruleset.get("bypass_actors"):
        return {"verdict": "REFUSED", "stage": "ruleset", "reasons": ["BYPASS_ACTORS_PRESENT_LIVE"]}

    candidate = record["candidate_sha"]
    if not client.is_ancestor(live_main, candidate):
        return {"verdict": "REFUSED", "stage": "ancestry", "reasons": ["NOT_FAST_FORWARD"]}

    try:
        client.update_ref("main", candidate, force=False)
    except Exception as exc:  # pragma: no cover - surfaced to the operator
        return {"verdict": "REFUSED", "stage": "update", "reasons": [f"UPDATE_FAILED:{exc}"]}

    if client.get_ref("main") != candidate:
        return {"verdict": "REFUSED", "stage": "readback", "reasons": ["READBACK_MISMATCH"],
                "old": live_main, "new": candidate}
    return {
        "schema_version": 1,
        "kind": "PROMOTE_APPLY_RECEIPT",
        "verdict": "APPLIED",
        "old_main": live_main,
        "new_main": candidate,
        "run_id": record["run_id"],
        "attempt": record["attempt"],
        "scope": record["qualification"]["scope"],
        "applied_at": now or dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(timespec="seconds"),
        "no_protection_stop": True,
        "forced": False,
    }


class GitHubClient:
    """Minimal client; used only on an isolated surface with a real token."""

    def __init__(self, repo: str, token: str):
        import urllib.request

        self._repo = repo
        self._token = token
        self._urlopen = urllib.request.urlopen

    def _call(self, method: str, path: str, body: dict | None = None):
        import json as _json
        import urllib.request

        data = _json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(
            f"https://api.github.com{path}", data=data, method=method,
            headers={"Authorization": f"token {self._token}",
                     "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json"},
        )
        with self._urlopen(req) as resp:
            raw = resp.read()
        return _json.loads(raw) if raw else {}

    def get_ref(self, ref: str) -> str:
        return self._call("GET", f"/repos/{self._repo}/git/ref/heads/{ref}")["object"]["sha"]

    def get_ruleset(self, ruleset_id) -> dict:
        return self._call("GET", f"/repos/{self._repo}/rulesets/{ruleset_id}")

    def is_ancestor(self, base: str, head: str) -> bool:
        res = self._call("GET", f"/repos/{self._repo}/compare/{base}...{head}")
        return res.get("status") in ("ahead", "identical")

    def update_ref(self, ref: str, sha: str, force: bool = False):
        return self._call("PATCH", f"/repos/{self._repo}/git/refs/heads/{ref}",
                          {"sha": sha, "force": bool(force)})


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--repo", default="")
    ap.add_argument("--token-env", default="PA_ASES_ADMIN_TOKEN")
    args = ap.parse_args()
    record = json.loads(Path(args.record).read_text(encoding="utf-8"))
    token = os.environ.get(args.token_env, "")
    if not token or not args.repo:
        Path(args.out).write_text(json.dumps(
            {"verdict": "REFUSED", "stage": "environment",
             "reasons": ["MISSING_TOKEN_OR_REPO"]}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8", newline="\n")
        print("REFUSED MISSING_TOKEN_OR_REPO")
        return 1
    result = apply(record, GitHubClient(args.repo, token))
    Path(args.out).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(result["verdict"], result.get("stage", ""), result.get("reasons", []))
    return 0 if result["verdict"] == "APPLIED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
