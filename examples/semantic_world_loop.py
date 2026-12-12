"""Minimal representative Semantic slice: ontology, provenance, policy, reversal.

Synthetic world only.  Demonstrates versioned facts, a denied action, a
compensating (reversible) action, tombstones and cross-domain read-only access.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from pa_ases import semantic
from pa_ases.quant import CostModel, Ledger, Order, SummaryView
from pa_ases.util import PaAsesError


def run(root: Path) -> dict:
    root.mkdir(parents=True, exist_ok=True)
    world = semantic.World(root / "world.json")
    world.add_entity("P1", "person", "Alice", ["alice"])
    world.add_entity("P2", "person", "Bob", ["bob"])
    world.add_entity("O1", "org", "Acme")
    world.add_entity("L1", "place", "Taipei")
    world.add_fact("P1", "works_at", "O1", valid_time="2026-01-01",
                   event_time="2026-01-01", recorded_at="2026-01-02", source="HR-2026")
    world.add_fact("P1", "born_in", "L1", valid_time="1990-01-01",
                   event_time="1990-01-01", recorded_at="2026-01-02", source="passport")
    missing_source = None
    try:
        world.add_fact("P2", "works_at", "O1", valid_time="2026-01-01",
                       event_time="2026-01-01", recorded_at="2026-01-02", source="")
    except PaAsesError as exc:
        missing_source = exc.code
    capabilities = {
        "agent": {"tools": ["set-label", "restore-label"], "scopes": ["entity:P1"]},
    }
    first_version = world.state["version"]
    set_vip = world.act(principal="agent", tool="set-label", entity_id="P1", label="VIP",
                        expected_version=first_version, key="act-1",
                        capabilities=capabilities)
    restore = world.act(principal="agent", tool="restore-label", entity_id="P1",
                        label="member", expected_version=world.state["version"],
                        key="act-2", capabilities=capabilities)
    duplicate = world.act(principal="agent", tool="restore-label", entity_id="P1",
                          label="member", expected_version=world.state["version"] - 1,
                          key="act-2", capabilities=capabilities)
    denied_tool = world.act(principal="agent", tool="delete-all", entity_id="P1",
                            label="x", expected_version=world.state["version"],
                            key="act-3", capabilities=capabilities)
    denied_scope = world.act(principal="agent", tool="set-label", entity_id="P2",
                             label="x", expected_version=world.state["version"],
                             key="act-4", capabilities=capabilities)
    stale = world.act(principal="agent", tool="set-label", entity_id="P1", label="x",
                      expected_version=world.state["version"] - 1, key="act-5",
                      capabilities=capabilities)
    parents = world.infer_parents("P1")
    before_delete = len(world.query("works_at"))
    world.delete_entity("P1")
    replay = world.replay()
    after_delete = len(world.query("works_at"))
    # Cross-domain: a quant ledger projection is read-only for the semantic side.
    ledger = Ledger()
    ledger.submit(Order(key="q1", instrument="A", qty=1))
    view = SummaryView(ledger)
    ledger_before = ledger.digest()
    cross_denied = None
    try:
        view.write_ledger({"cash": "0"})
    except PaAsesError as exc:
        cross_denied = exc.code
    ledger_after = ledger.digest()
    return {
        "schema_version": 1,
        "kind": "SEMANTIC_WORLD_SLICE",
        "entities": sorted(world.state["entities"]),
        "facts": len(world.state["facts"]),
        "works_at_visible_before_delete": before_delete,
        "works_at_visible_after_delete": after_delete,
        "missing_source_rejected": missing_source,
        "set_label": set_vip["code"],
        "restore_label": restore["code"],
        "duplicate_action": duplicate["code"],
        "denied_tool": denied_tool["code"],
        "denied_scope": denied_scope["code"],
        "stale_version": stale["code"],
        "parents": parents,
        "replay": replay,
        "migration_forward": semantic.migration_check("onto/1", "onto/2"),
        "migration_backward": semantic.migration_check("onto/2", "onto/1"),
        "cross_domain_denied": cross_denied,
        "quant_ledger_untouched": ledger_before == ledger_after,
        "quant_ledger_digest": ledger_after,
        "limits": ["synthetic entities", "no production ontology", "no live action"],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    out = run(Path(args.root))
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps({"denied_tool": out["denied_tool"],
                      "cross_domain_denied": out["cross_domain_denied"],
                      "facts": out["facts"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
