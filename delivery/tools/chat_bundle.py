#!/usr/bin/env python3
"""Normalise Chat-produced PACK files into an importable bundle.json.

The Chat host has no filesystem, so a model can produce correct PACK bytes but
cannot necessarily compute or lay out a valid envelope.  This receiver-side
adapter keeps the *content* exactly as produced and only builds the envelope
(`bundle.json`, `dag.tsv` if missing) that `pa_ases import` validates.

  python chat_bundle.py --dir <dir-with-packs> --revision 2026.12.08-chat-1 \
         --mission bmk-local-cli --scope cw-fixture/1
"""
import argparse
import hashlib
import json
from pathlib import Path

PACKS = ["packs/01-intent-outcomes.md", "packs/02-domain-requirements.md",
         "packs/03-architecture-contracts.md", "packs/04-implementation-verification.md"]


def cjson(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build(root, revision, mission, scope, base_ref="none", target="refs/heads/main",
          acceptance="openspec:build-private-ase-stack"):
    root = Path(root)
    missing = [p for p in PACKS if not (root / p).is_file()]
    if missing:
        raise SystemExit("missing packs: " + ", ".join(missing))
    dag = root / "dag.tsv"
    if not dag.is_file():
        dag.write_text("task_id\tdepends_on\nT01\t\n", encoding="utf-8", newline="\n")
    files = []
    for rel in PACKS + ["dag.tsv"]:
        b = (root / rel).read_bytes()
        files.append({"path": rel, "sha256": hashlib.sha256(b).hexdigest()})
    bundle = {"schema_version": 1, "mission_id": mission, "revision": revision,
              "base_ref": base_ref, "target_ref": target,
              "acceptance_ref": acceptance, "scope_ref": scope, "files": files}
    bundle["content_digest"] = hashlib.sha256(cjson(bundle).encode()).hexdigest()
    bundle["bundle_digest"] = hashlib.sha256(cjson(bundle).encode()).hexdigest()
    (root / "bundle.json").write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n",
                                      encoding="utf-8", newline="\n")
    return bundle


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--revision", required=True)
    ap.add_argument("--mission", required=True)
    ap.add_argument("--scope", required=True)
    a = ap.parse_args()
    b = build(a.dir, a.revision, a.mission, a.scope)
    print(json.dumps({"bundle_digest": b["bundle_digest"], "files": len(b["files"])}, ensure_ascii=False))


if __name__ == "__main__":
    main()
