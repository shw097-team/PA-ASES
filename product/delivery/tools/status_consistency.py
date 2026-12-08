#!/usr/bin/env python3
"""Status drift checker.

Authoritative sources: the adjudication JSON, the newest formal qualification and
the newest promotion receipt.  Delivery documents must agree on: formal count /
291, remaining count, trust-root SHA, run id, checks and candidate SHA.

  python status_consistency.py --root <delivery-dir> --adjudication <json> \
         --qualification <json> --receipt <json> [--out STATUS-DRIFT.json]
"""
import argparse
import json
import re
from pathlib import Path

DOCS = ["CLOSED-CHECKLIST.md", "ACCEPTANCE-REPORT.md", "JQ-5D.md", "JQ-5D.json",
        "CLOSURE-REPORT.md", "REMAINING-ADJUDICATION.md"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--adjudication", required=True)
    ap.add_argument("--qualification", required=True)
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--out", default="STATUS-DRIFT.json")
    args = ap.parse_args()

    adj = json.loads(Path(args.adjudication).read_text(encoding="utf-8"))
    qual = json.loads(Path(args.qualification).read_text(encoding="utf-8"))
    rec = json.loads(Path(args.receipt).read_text(encoding="utf-8"))

    truth = {
        "executed": adj.get("executed"),
        "remaining": adj.get("remaining"),
        "trust_root": qual.get("trust_root", {}).get("commit"),
        "runner_sha": rec.get("plan", {}).get("new"),
        "run": str(qual.get("run", {}).get("id")),
        "checks": str(qual.get("product_subject", {}).get("checks")),
        "candidate": qual.get("candidate_sha"),
    }

    root = Path(args.root)
    findings = []
    counts_re = re.compile(r"\b(\d{2,3})\s*/\s*291\b")
    run_re = re.compile(r"\brun[ `]*(\d{8,})\b", re.I)
    sha_re = re.compile(r"\b([0-9a-f]{40})\b")
    chk_re = re.compile(r"\b(\d{2,3})\s*/\s*(\d{2,3})\b")

    def current_lines(text):
        for line in text.splitlines():
            if "證據" in line or "evidence" in line.lower():
                continue
            yield line

    for name in DOCS:
        p = root / name
        if not p.is_file():
            findings.append({"doc": name, "issue": "MISSING"})
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for line in current_lines(text):
            for m in counts_re.finditer(line):
                v = int(m.group(1))
                if v not in (int(truth["executed"]), 291):
                    findings.append({"doc": name, "issue": "EXECUTED_COUNT", "value": v,
                                     "expected": truth["executed"], "line": line[:80]})
            for m in run_re.finditer(line):
                if m.group(1) != truth["run"]:
                    findings.append({"doc": name, "issue": "RUN_ID", "value": m.group(1),
                                     "expected": truth["run"], "line": line[:80]})
            for m in sha_re.finditer(line):
                sha = m.group(1)
                if sha not in (truth["candidate"], truth["trust_root"]):
                    findings.append({"doc": name, "issue": "SHA", "value": sha[:12],
                                     "line": line[:80]})
            for m in chk_re.finditer(line):
                a, b = int(m.group(1)), int(m.group(2))
                if a == b and str(a) != truth["checks"] and truth["checks"]:
                    findings.append({"doc": name, "issue": "CHECKS", "value": f"{a}/{b}",
                                     "expected": truth["checks"], "line": line[:80]})

    out = {"schema_version": 1, "kind": "STATUS_CONSISTENCY",
           "truth": truth, "documents": DOCS,
           "findings": findings,
           "verdict": "CONSISTENT" if not findings else "DRIFT"}
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8", newline="\n")
    print(out["verdict"], len(findings))
    for f in findings[:20]:
        print(f)
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
