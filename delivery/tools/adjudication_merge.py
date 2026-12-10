#!/usr/bin/env python3
"""Merge harness results and per-case adjudications into one 291-case manifest.

The trusted harness decides 226 cases for an exact subject.  The remaining 65
cases are host triggers, private-install/use/restore observations and
governance gates, so they are decided by a subject-bound independent
adjudication record, not by a static harness.  A full PREQUAL manifest is the
union of both inputs -- and nothing else.

Every refusal below is a *missing case*, never a silently smaller denominator:

* a case outside ``acceptance/cases.tsv`` is FOREIGN
* a case decided twice is DUPLICATE
* a missing adjudication, or an adjudication whose subject/tree/expected
  differ from the authority, is MISSING/DRIFT
* a PASS signed by the maker, an unadmitted principal or an unsigned record is
  refused

  python adjudication_merge.py merge \
      --cases acceptance/cases.tsv \
      --harness-manifest HARNESS-MANIFEST.json \
      --adjudications ADJ/*.json --policy RELEASE-POLICY.json \
      --subject <40hex> --tree <40hex> --out RESULT-MANIFEST.json
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

HEX40 = re.compile(r"^[0-9a-f]{40}$")
VERDICTS = {"PASS", "FAIL"}


def _parse_time(value):
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else None


def read_expected(path: Path) -> dict:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return {r["case_id"].strip(): r.get("expected", "") for r in
                csv.DictReader(fh, delimiter="\t")}


def load_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def expected_digest(text) -> str:
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()


def merge(*, expected, harness_manifest, adjudications, policy, subject, tree,
          now=None, max_age_hours=None) -> dict:
    now = now or datetime.now(timezone.utc)
    problems = []
    maker = (policy or {}).get("maker")
    principals = {p for p in ((policy or {}).get("trusted_principals") or [])
                  if isinstance(p, str) and p.strip()}
    age = max_age_hours if max_age_hours is not None else (policy or {}).get("max_age_hours", 72)
    if not isinstance(age, (int, float)) or not 0 < age <= 168:
        problems.append({"code": "MAX_AGE_INVALID", "detail": repr(age)})
        age = 0
    if not principals:
        problems.append({"code": "NO_TRUSTED_PRINCIPAL", "detail": []})
    if not isinstance(subject, str) or not HEX40.match(subject):
        problems.append({"code": "SUBJECT_MALFORMED", "detail": repr(subject)})
    if not isinstance(tree, str) or not HEX40.match(tree):
        problems.append({"code": "TREE_MALFORMED", "detail": repr(tree)})

    case_set = set(expected)
    if not case_set:
        # An empty denominator can never be a complete merge; otherwise
        # len(details) == len(case_set) == 0 would read as PASS.
        problems.append({"code": "CASE_SET_EMPTY", "detail": []})
    details: dict = {}
    harness_count = 0
    harness_subject = (harness_manifest or {}).get("candidate_sha")
    if not isinstance(harness_manifest, dict):
        problems.append({"code": "HARNESS_MANIFEST_MISSING", "detail": []})
        harness_manifest = {}
    elif harness_manifest.get("verdict") != "PASS":
        problems.append({"code": "HARNESS_NOT_PASS",
                         "detail": harness_manifest.get("verdict")})
    if harness_subject is not None and harness_subject != subject:
        problems.append({"code": "HARNESS_SUBJECT_MISMATCH",
                         "detail": harness_subject})

    harness_details = (harness_manifest.get("case_details")
                       or (harness_manifest.get("product_subject") or {}).get("case_details")
                       or {})
    for cid, verdict in harness_details.items():
        cid = str(cid).strip()
        if cid not in case_set:
            problems.append({"code": "FOREIGN_CASE", "detail": cid})
            continue
        if cid in details:
            problems.append({"code": "DUPLICATE_CASE", "detail": cid})
            continue
        details[cid] = verdict
        harness_count += 1

    adjudicated = 0
    for record in adjudications:
        if not isinstance(record, dict):
            problems.append({"code": "RECORD_MALFORMED", "detail": []})
            continue
        cid = record.get("case_id")
        if not isinstance(cid, str) or cid not in case_set:
            problems.append({"code": "FOREIGN_CASE", "detail": cid})
            continue
        if cid in details:
            problems.append({"code": "DUPLICATE_CASE", "detail": cid})
            continue
        if record.get("subject") != subject:
            problems.append({"code": "CASE_SUBJECT_MISMATCH", "detail": cid})
            continue
        if record.get("tree") != tree:
            problems.append({"code": "CASE_TREE_MISMATCH", "detail": cid})
            continue
        if record.get("expected_digest") != expected_digest(expected[cid]):
            problems.append({"code": "FROZEN_EXPECTATION_DRIFT", "detail": cid})
            continue
        verdict = record.get("verdict")
        if verdict not in VERDICTS:
            problems.append({"code": "VERDICT_NOT_DECIDED", "detail": f"{cid}:{verdict!r}"})
            continue
        signer = record.get("signer")
        if not isinstance(signer, str) or not signer.strip() or signer == maker:
            problems.append({"code": "SIGNER_NOT_INDEPENDENT", "detail": cid})
            continue
        if signer not in principals:
            problems.append({"code": "SIGNER_NOT_ADMITTED", "detail": cid})
            continue
        signed_at = _parse_time(record.get("signed_at"))
        if signed_at is None:
            problems.append({"code": "RECORD_UNDATED", "detail": cid})
            continue
        if now - signed_at > timedelta(hours=float(age)):
            problems.append({"code": "RECORD_STALE", "detail": cid})
            continue
        if not record.get("observation_sha256") or not record.get("procedure"):
            problems.append({"code": "OBSERVATION_MISSING", "detail": cid})
            continue
        details[cid] = verdict
        adjudicated += 1

    missing = sorted(case_set - set(details))
    for cid in missing:
        problems.append({"code": "CASE_MISSING", "detail": cid})

    by_verdict = {}
    for verdict in details.values():
        by_verdict[verdict] = by_verdict.get(verdict, 0) + 1
    ok = not problems and len(details) == len(case_set)
    manifest = {
        "schema_version": 1,
        "kind": "RESULT-MANIFEST",
        "verdict": "PASS" if ok and not by_verdict.get("FAIL") else "FAIL",
        "formal": False,
        "note": ("Merged from the trusted harness plus subject-bound "
                 "adjudications. formal=false: publishing needs the protected "
                 "producer and the dedicated App."),
        "candidate_sha": subject,
        "tree": tree,
        "cases": len(details),
        "counts": by_verdict,
        "inputs": {"harness_cases": harness_count, "adjudicated_cases": adjudicated},
        "case_details": dict(sorted(details.items())),
        "problems": problems,
    }
    return manifest


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("--cases", required=True)
    m.add_argument("--harness-manifest", required=True)
    m.add_argument("--adjudications", nargs="*", default=[])
    m.add_argument("--policy", required=True)
    m.add_argument("--subject", required=True)
    m.add_argument("--tree", required=True)
    m.add_argument("--out", default="RESULT-MANIFEST.json")
    a = ap.parse_args(argv)

    records = []
    for path in a.adjudications:
        doc = load_json(Path(path))
        records.extend(doc if isinstance(doc, list) else [doc])
    out = merge(expected=read_expected(Path(a.cases)),
                harness_manifest=load_json(Path(a.harness_manifest)),
                adjudications=records, policy=load_json(Path(a.policy)),
                subject=a.subject, tree=a.tree)
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8", newline="\n")
    print(json.dumps({"verdict": out["verdict"], "cases": out["cases"],
                      "inputs": out["inputs"], "problems": len(out["problems"])},
                     ensure_ascii=False))
    return 0 if out["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
