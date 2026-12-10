"""Project TaskRef registry for a chat-compiled blueprint bundle.

The Compiler skill on the Chat host emits a bundle whose DAG ids are project
task ids (D01..D06), not the product's own S01..S12.  This is the documented
seam: point ``pa-ases execute --registry`` at this file and the same bundle
runs.  Every task only reports what it can observe in the execution root.

  pa-ases execute --root <imported-root> --sources sources.json \
      --bundle <bundle-dir> --registry examples/chat-bundle-registry.py
"""
from __future__ import annotations

from pathlib import Path

from pa_ases.bundle import validate_bundle
from pa_ases.compiler import discover
from pa_ases.execution import read_dag
from pa_ases.util import read_json


def registry(tc):
    def d01_intake(row):
        ledger = discover(tc.sources)
        return {"items": len(ledger["items"]), "missing": len(ledger["missing"]),
                "conflicts": len(ledger["conflicts"]), "rejected": len(ledger["rejected"]),
                "ledger": tc.record("D01-intake", ledger)}

    def d02_compiler(row):
        if not tc.bundle_dir:
            return {"ok": False, "reason": "NO_BUNDLE"}
        bundle = validate_bundle(tc.bundle_dir)
        packs = [f["path"] for f in bundle["files"] if f["path"].lower().endswith(".md")]
        return {"ok": len(packs) == 4, "packs": packs,
                "bundle_digest": bundle["bundle_digest"],
                "report": tc.record("D02-compiler", {"packs": packs})}

    def d03_builder_import(row):
        current = read_json(tc.root / "current.json")
        dag = read_dag(tc.root / current["dag_ref"])
        return {"ok": current["bundle_digest"] != "" and len(dag) > 0,
                "bundle_digest": current["bundle_digest"], "dag_ref": current["dag_ref"],
                "dag_tasks": [r["task_id"] for r in dag]}

    def d04_revision_store(row):
        revision = Path(tc.bundle_dir) / "revision.json" if tc.bundle_dir else None
        present = bool(revision and revision.is_file())
        record = read_json(revision) if present else None
        return {"ok": True, "revision_present": present,
                "reason": None if present else "NO_REVISION_IN_CHAT_BUNDLE",
                "revision": record}

    def d05_impact_mapper(row):
        revision = Path(tc.bundle_dir) / "revision.json" if tc.bundle_dir else None
        record = read_json(revision) if revision and revision.is_file() else {}
        affected = record.get("affected_cases") or []
        return {"ok": True, "affected_cases": affected,
                "reason": None if affected else "NO_REVISION_IN_CHAT_BUNDLE"}

    def d06_acceptance(row):
        if not tc.bundle_dir:
            return {"ok": False, "reason": "NO_BUNDLE"}
        bundle = validate_bundle(tc.bundle_dir)
        current = read_json(tc.root / "current.json")
        same = bundle["bundle_digest"] == current["bundle_digest"]
        return {"ok": same, "bundle_digest": bundle["bundle_digest"],
                "imported_digest": current["bundle_digest"],
                "report": tc.record("D06-acceptance", {"same": same})}

    return {"D01": d01_intake, "D02": d02_compiler, "D03": d03_builder_import,
            "D04": d04_revision_store, "D05": d05_impact_mapper,
            "D06": d06_acceptance}
