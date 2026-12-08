#!/usr/bin/env python3
"""Pre-qualification gate (PREQUAL) for a promotion candidate.

Aggregates *existing* evidence into a single GO / NO-GO.  It does not re-run
qualification and it never turns an absent file into PASS.

  python prequal.py --evidence <evidence-dir> --out PREQUAL.json
"""
import argparse
import json
from pathlib import Path


def load(root, name):
    p = Path(root) / name
    if not p.is_file():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def qual_ok(q):
    return bool(q) and q.get("run", {}).get("conclusion") == "success" \
        and q.get("manifest", {}).get("verdict") == "PASS" \
        and q.get("manifest", {}).get("cases") == 226 \
        and all(q.get("manifest", {}).get("required_checks", {}).values())


def rebuild_ok(r):
    return bool(r) and r.get("rebuild_equal") is True \
        and (r.get("pytest") or {}).get("verdict") == "PASS" \
        and (r.get("chain") or {}).get("status") == "COMPLETE" \
        and (r.get("install_verify") or {}).get("verdict") == "PASS" \
        and (r.get("doc_exec") or {}).get("verdict") == "PASS"


def evaluate(ev):
    r21 = load(ev, "RAW-RECOMPARE-R23.json")
    rv34 = load(ev, "candidate-v34b/RAW-RECOMPARE.json")
    bx10 = load(ev, "BX10-EVIDENCE.json")
    items = [
        ("qualification", qual_ok(load(ev, "QUALIFICATION-V34B-R23.json")),
         "protected run success / 226 cases / 7 required"),
        ("raw_recompare_vn", bool(r21) and r21.get("verdict") == "MATCH", "vN 226/226"),
        ("raw_recompare_vn1", bool(rv34) and rv34.get("verdict") == "MATCH"
         and rv34.get("compared") == 226, "vN+1 226/226"),
        ("rebuild", rebuild_ok(load(ev, "REBUILD-V34B.json")),
         "same digest / pytest / chain / install / doc-exec"),
        ("status_consistency", (load(ev, "STATUS-DRIFT-R23-POST.json") or {}).get("verdict") == "CONSISTENT",
         "delivery docs vs adjudication"),
        ("verify_all", (load(ev, "VERIFY-ALL-R23.json") or {}).get("verdict") == "PASS",
         "status/JQ/dossier/provenance/guide/raw"),
        ("jq_packet", (load(ev, "JQ-PACKET-CHECK-R23.json") or {}).get("verdict") == "PASS",
         "17/17 packet bindings"),
        ("bx10", bool(bx10) and bx10.get("verdict") == "PASS_LOCAL"
         and all(v == 0 for v in bx10.get("shipped_code_scan", {}).get("counts", {}).values()),
         "no hidden workspace / manual step"),
    ]
    w1 = load(ev, "W1-READY-V34B.json") or {}
    rsp = load(ev, "RULESET-UPDATE-PLAN-28907936.json") or {}
    items.append(("required_check_wiring",
                  w1.get("verdict") == "WIRING_READY" and rsp.get("verdict") == "PAYLOAD_VALIDATED",
                  "positive+negative calibration and ruleset payload"))
    promo = load(ev, "PROMOTION-CANDIDATE-V34B.json") or {}
    items.append(("promotion_dry_run",
                  (promo.get("dry_run") or {}).get("verdict") == "DRY_RUN_OK"
                  and promo.get("expected_old") == "fb7c1a6c18c3cd5935067404e375d32cc0eecdbd",
                  "promote.py --dry-run from trust-root"))
    ok = all(v for _, v, _ in items)
    return {
        "schema_version": 1,
        "kind": "PREQUAL",
        "candidate": (promo.get("candidate") or "78f34ea75fd05ef6dbeccc5710338e05d7fbbca6"),
        "target": promo.get("target"),
        "items": [{"name": n, "ok": v, "detail": d} for n, v, d in items],
        "failed": [n for n, v, _ in items if not v],
        "blockers": [
            "owner promotion execution (isolated admin identity)",
            "Chat/Work real function evidence",
            "JQ five-dimension independent adjudication",
        ],
        "verdict": "GO_PENDING_OWNER" if ok else "NO_GO",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--out", default="PREQUAL.json")
    a = ap.parse_args()
    out = evaluate(a.evidence)
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8", newline="\n")
    print(out["verdict"], "failed:", out["failed"])
    return 0 if out["verdict"] == "GO_PENDING_OWNER" else 1


if __name__ == "__main__":
    raise SystemExit(main())
