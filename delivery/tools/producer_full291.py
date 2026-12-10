#!/usr/bin/env python3
"""Assemble the 291-case publication manifest from the two attested inputs (F04).

``adjudication_merge`` produces a ``RESULT-MANIFEST`` with a top-level
``case_details``; the publisher (``check_publisher``) and the success contract
(``qualified_check``) consume a ``QUALIFICATION_RESULT_MANIFEST`` with
``product_subject.case_details``, a frozen ``scope`` and the run/attempt that
produced it.  Nothing in the tree performed that reshape, so a merged full set
could not be published at all.  This tool is that producer seam:

  * the approved phase contract must be APPROVED and its 226/65 partition must
    reconstruct the authority case set exactly;
  * the policy must freeze the same union digest (F08) and the full scope;
  * the harness result must be for this subject and this run/attempt, and the
    receipt (when supplied) must agree;
  * observation bytes must be verified under ``--observation-root``;
  * the merge must yield exactly the contract's harness and adjudicated sets.

It never signs a case, never invents a verdict and never calls the network.  A
missing/duplicate/foreign case, a stale record or a tampered observation is a
refusal, and the output manifest is written with ``verdict=FAIL`` so nothing
downstream can mistake a short set for a qualification.

  python producer_full291.py assemble \
      --cases acceptance/cases.tsv \
      --harness-manifest result/product-subject.json \
      --harness-receipt result/protected-receipt.json \
      --phase-contract delivery/PHASE-CONTRACT-R312.json \
      --policy RELEASE-POLICY.json \
      --adjudications ADJUDICATIONS/ \
      --observation-root OBSERVATIONS/ \
      --subject <40hex> --tree <40hex> --scope <full scope> \
      --run 123 --attempt 1 --out RESULT-MANIFEST-291.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import adjudication_merge  # noqa: E402
import adjudication_record  # noqa: E402

PUBLICATION_KIND = "QUALIFICATION_RESULT_MANIFEST"
PRODUCER_KIND = "FULL_PREQUAL_PRODUCER_RECEIPT"
PHASE_KIND = "QUALIFICATION_PHASE_CONTRACT"
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(obj) -> str:
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()


def _problem(code, detail=""):
    return {"code": code, "detail": detail}


def _policy_digest(policy) -> str:
    return digest(policy)


def assemble(*, expected: dict, harness_manifest: dict, adjudications: list,
             policy: dict, phase_contract: dict, subject: str, tree: str,
             run, attempt, scope: str, observation_root,
             harness_manifest_sha256: str = "", receipt_sha256: str = "",
             harness_receipt: dict | None = None, now=None) -> dict:
    """Return the publication manifest; ``verdict`` is PASS only when exact."""
    problems = []
    case_set = set(expected)

    # --- the trusted policy must freeze this denominator and this exact set ---
    if not isinstance(policy, dict) or policy.get("kind") != "PAASES_RELEASE_POLICY":
        problems.append(_problem("POLICY_MALFORMED"))
    full_scope = policy.get("full_prequal_scope") if isinstance(policy, dict) else None
    if not isinstance(full_scope, str) or not full_scope.strip():
        problems.append(_problem("SCOPE_NOT_PINNED"))
    elif isinstance(scope, str) and scope and scope != full_scope:
        problems.append(_problem("SCOPE_MISMATCH", scope))
    full_cases = policy.get("full_prequal_cases") if isinstance(policy, dict) else None
    if not isinstance(full_cases, int) or isinstance(full_cases, bool) or full_cases <= 0:
        problems.append(_problem("FULL_PREQUAL_CASES_NOT_FROZEN"))
    elif full_cases != len(case_set):
        problems.append(_problem("FULL_PREQUAL_CASES_MISMATCH",
                                 f"{full_cases}!={len(case_set)}"))
    exact_pin = policy.get("full_prequal_case_set_sha256") if isinstance(policy, dict) else None
    if not isinstance(exact_pin, str) or not HEX64.match(exact_pin):
        problems.append(_problem("POLICY_UNION_NOT_PINNED"))

    # --- the approved contract must reconstruct exactly this authority set ---
    harness_ids, adj_ids = adjudication_merge._check_phase_contract(
        phase_contract, case_set, problems)
    if harness_ids is None or adj_ids is None:
        problems.append(_problem("CONTRACT_UNUSABLE"))
        harness_ids, adj_ids = set(), set()
    else:
        union = (phase_contract or {}).get("union") or {}
        union_digest = adjudication_merge.set_digest(case_set)
        if union.get("case_set_sha256") != union_digest:
            problems.append(_problem("UNION_DIGEST_MISMATCH"))
        if exact_pin is not None and union.get("case_set_sha256") != exact_pin:
            problems.append(_problem("POLICY_UNION_MISMATCH"))
        if union.get("count") != len(case_set):
            problems.append(_problem("UNION_COUNT_MISMATCH", union.get("count")))

    # --- observation bytes are mandatory for a publication-grade merge ---
    if not observation_root or not str(observation_root).strip():
        problems.append(_problem("OBSERVATION_ROOT_REQUIRED"))

    # --- the harness result must be this subject and this run ---
    if not isinstance(harness_manifest, dict):
        problems.append(_problem("HARNESS_MANIFEST_MISSING"))
        harness_manifest = {}
    elif harness_manifest.get("candidate_sha") != subject:
        problems.append(_problem("HARNESS_SUBJECT_MISMATCH",
                                 harness_manifest.get("candidate_sha")))
    if "run_id" in harness_manifest and str(harness_manifest.get("run_id")) != str(run):
        problems.append(_problem("HARNESS_RUN_MISMATCH", harness_manifest.get("run_id")))
    if "run_attempt" in harness_manifest and \
            str(harness_manifest.get("run_attempt")) != str(attempt):
        problems.append(_problem("HARNESS_ATTEMPT_MISMATCH",
                                 harness_manifest.get("run_attempt")))
    if harness_receipt is not None:
        if not isinstance(harness_receipt, dict):
            problems.append(_problem("RECEIPT_MALFORMED"))
        else:
            if harness_receipt.get("candidate_sha") not in (None, subject):
                problems.append(_problem("RECEIPT_SUBJECT_MISMATCH",
                                         harness_receipt.get("candidate_sha")))
            if harness_receipt.get("run_id") not in (None, str(run)):
                problems.append(_problem("RECEIPT_RUN_MISMATCH",
                                         harness_receipt.get("run_id")))
            if harness_receipt.get("run_attempt") not in (None, str(attempt)):
                problems.append(_problem("RECEIPT_ATTEMPT_MISMATCH",
                                         harness_receipt.get("run_attempt")))

    merge = adjudication_merge.merge(
        expected=expected, harness_manifest=harness_manifest,
        adjudications=adjudications, policy=policy, subject=subject, tree=tree,
        now=now, phase_contract=phase_contract,
        observation_root=str(observation_root) if observation_root else None)
    problems.extend(merge.get("problems") or [])

    details = merge.get("case_details") or {}
    harness_count = (merge.get("inputs") or {}).get("harness_cases")
    adjudicated = (merge.get("inputs") or {}).get("adjudicated_cases")
    if harness_ids and harness_count != len(harness_ids):
        problems.append(_problem("HARNESS_PARTITION_INCOMPLETE",
                                 f"{harness_count}!={len(harness_ids)}"))
    if adj_ids and adjudicated != len(adj_ids):
        problems.append(_problem("ADJUDICATED_PARTITION_INCOMPLETE",
                                 f"{adjudicated}!={len(adj_ids)}"))
    if len(details) != len(case_set):
        problems.append(_problem("CASE_COUNT_NOT_FULL_PREQUAL",
                                 f"{len(details)}!={len(case_set)}"))
    if exact_pin and details and adjudication_merge.set_digest(details.keys()) != exact_pin:
        problems.append(_problem("CASE_SET_NOT_FROZEN"))

    by_verdict = {}
    for verdict in details.values():
        by_verdict[verdict] = by_verdict.get(verdict, 0) + 1
    refused = by_verdict.get("FAIL", 0) or by_verdict.get("REJECTED", 0)
    ok = not problems and not refused
    verdict = "PASS" if ok else "FAIL"
    obs_verified = (bool(observation_root) and adj_ids
                    and adjudicated == len(adj_ids)
                    and not any(str(p.get("code", "")).startswith("OBSERVATION_")
                                for p in problems))

    manifest = {
        "schema_version": 1,
        "kind": PUBLICATION_KIND,
        "verdict": verdict,
        "formal": False,
        "note": ("Assembled from the approved phase contract + attested harness "
                 "result + subject-bound adjudications. formal=false: publishing "
                 "still needs the dedicated App and a PRE_CHECK ADMIT gate."),
        "candidate_sha": subject,
        "tree": tree,
        "scope": full_scope,
        "run_id": str(run),
        "run_attempt": str(attempt),
        "cases": len(details),
        "counts": by_verdict,
        "required_checks_ok": ok,
        "product_subject": {
            "required": True,
            "ok": ok,
            "required_checks_ok": ok,
            "case_details": dict(sorted(details.items())),
        },
        "case_details": dict(sorted(details.items())),
        "problems": problems,
        "producer": {
            "kind": PRODUCER_KIND,
            "case_count": len(details),
            "harness_case_set_sha256": adjudication_merge.set_digest(harness_ids),
            "adjudicated_case_set_sha256": adjudication_merge.set_digest(adj_ids),
            "union_case_set_sha256": adjudication_merge.set_digest(case_set),
            "case_details_sha256": digest(dict(sorted(details.items()))),
            "policy_sha256": _policy_digest(policy),
            "phase_contract_sha256": digest(phase_contract),
            "harness_manifest_sha256": harness_manifest_sha256 or digest(harness_manifest),
            "harness_receipt_sha256": receipt_sha256 or "",
            "subject": subject,
            "tree": tree,
            "run": str(run),
            "attempt": str(attempt),
            "observation_root_verified": bool(obs_verified),
            "protected_context": os.environ.get("PAASES_PROTECTED_PRODUCER") == "1",
            "workflow_ref": os.environ.get("GITHUB_WORKFLOW_REF", ""),
        },
    }
    if isinstance(phase_contract, dict):
        manifest["phase_contract"] = {
            "kind": PHASE_KIND,
            "approved": bool(harness_ids and adj_ids),
            "harness_case_set_sha256": (phase_contract.get("harness") or {}).get("case_set_sha256"),
            "adjudicated_case_set_sha256": (phase_contract.get("adjudicated") or {}).get("case_set_sha256"),
            "union_case_set_sha256": (phase_contract.get("union") or {}).get("case_set_sha256"),
        }
    return manifest


def load_records(paths) -> list:
    records = []
    for raw in paths:
        path = Path(raw)
        files = sorted(path.glob("*.json")) if path.is_dir() else [path]
        for item in files:
            doc = json.loads(item.read_text(encoding="utf-8"))
            records.extend(doc if isinstance(doc, list) else [doc])
    return records


def sha_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("assemble")
    a.add_argument("--cases", required=True)
    a.add_argument("--harness-manifest", required=True)
    # The protected producer path always has the attested receipt; a merge
    # without one is a legacy/advisory use, which the library entry still
    # allows but the formal CLI does not.
    a.add_argument("--harness-receipt", required=True)
    a.add_argument("--phase-contract", required=True)
    a.add_argument("--policy", required=True)
    a.add_argument("--adjudications", nargs="+", required=True)
    a.add_argument("--observation-root", required=True)
    a.add_argument("--subject", required=True)
    a.add_argument("--tree", required=True)
    a.add_argument("--scope", default="")
    a.add_argument("--run", required=True)
    a.add_argument("--attempt", required=True)
    a.add_argument("--out", required=True)
    args = ap.parse_args(argv)

    manifest_path = Path(args.harness_manifest)
    harness = json.loads(manifest_path.read_text(encoding="utf-8"))
    receipt = None
    receipt_sha = ""
    if args.harness_receipt:
        receipt_path = Path(args.harness_receipt)
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        receipt_sha = sha_file(receipt_path)
    out = assemble(
        expected=adjudication_record.read_expected(Path(args.cases)),
        harness_manifest=harness,
        harness_manifest_sha256=sha_file(manifest_path),
        harness_receipt=receipt,
        receipt_sha256=receipt_sha,
        adjudications=load_records(args.adjudications),
        policy=json.loads(Path(args.policy).read_text(encoding="utf-8")),
        phase_contract=json.loads(Path(args.phase_contract).read_text(encoding="utf-8")),
        subject=args.subject, tree=args.tree, scope=args.scope,
        run=args.run, attempt=args.attempt,
        observation_root=args.observation_root)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps({"verdict": out["verdict"], "cases": out["cases"],
                      "inputs": out.get("counts"), "problems": len(out["problems"])},
                     ensure_ascii=False))
    return 0 if out["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
