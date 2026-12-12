"""Bidirectional exact mapping between sources, discovery and PACK01."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gate_source_ledger as gs  # noqa: E402


def build(tmp_path, missing=False, scope_state=None):
    turns = [{"id": "T1", "role": "explicit", "text": "first"},
             {"id": "T2", "role": "rejected", "text": "no"}]
    if missing:
        turns.append({"id": "T3", "role": "missing", "text": "gap"})
    sources = {"turns": turns}
    sp = tmp_path / "sources.json"
    sp.write_text(json.dumps(sources), encoding="utf-8")

    bundle = tmp_path / "bundle"
    (bundle / "packs").mkdir(parents=True)
    items = [{"turn": t["id"], "role": t["role"], "text": t["text"]} for t in turns]
    expected_scope = "HOLD" if missing else "OPEN"
    (bundle / "bundle.json").write_text(json.dumps({
        "bundle_digest": "d", "scope_state": scope_state or expected_scope}),
        encoding="utf-8")
    (bundle / "discovery.json").write_text(json.dumps({
        "items": items,
        "missing": [i for i in items if i["role"] == "missing"],
        "conflicts": [], "rejected": [i for i in items if i["role"] == "rejected"],
        "blocked": False}), encoding="utf-8")
    ledger = ["# PACK01", ""] + [f"- `{t['id']}` [{t['role']}] {t['text']}" for t in turns]
    (bundle / "packs" / "01-intent-outcomes.md").write_text(
        "\n".join(ledger) + "\n", encoding="utf-8")
    return sp, bundle


def mutate(path, fn):
    doc = json.loads(path.read_text(encoding="utf-8"))
    fn(doc)
    path.write_text(json.dumps(doc), encoding="utf-8")


def test_consistent_ledger_passes(tmp_path):
    sp, bundle = build(tmp_path)
    out = gs.evaluate(sp, bundle)
    assert out["verdict"] == "PASS", [c for c in out["checks"] if not c["ok"]]


def test_missing_turn_with_hold_scope_passes(tmp_path):
    sp, bundle = build(tmp_path, missing=True)
    out = gs.evaluate(sp, bundle)
    assert out["verdict"] == "PASS", [c for c in out["checks"] if not c["ok"]]


def test_invented_discovery_item_is_refused(tmp_path):
    sp, bundle = build(tmp_path)
    mutate(bundle / "discovery.json",
           lambda d: d["items"].append({"turn": "T9", "role": "explicit", "text": "x"}))
    out = gs.evaluate(sp, bundle)
    assert "source_set_equals_discovery_set" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_rewritten_text_is_refused(tmp_path):
    sp, bundle = build(tmp_path)
    mutate(bundle / "discovery.json",
           lambda d: d["items"][0].update({"text": "rewritten"}))
    out = gs.evaluate(sp, bundle)
    assert "discovery_keeps_original_text" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_scope_must_follow_the_missing_marker(tmp_path):
    sp, bundle = build(tmp_path, missing=True, scope_state="OPEN")
    out = gs.evaluate(sp, bundle)
    assert "scope_state_matches_missing" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_pack01_drift_is_refused(tmp_path):
    sp, bundle = build(tmp_path)
    (bundle / "packs" / "01-intent-outcomes.md").write_text(
        "- `T1` [explicit] first\n", encoding="utf-8")
    out = gs.evaluate(sp, bundle)
    assert "pack01_set_equals_source_set" in {
        c["check"] for c in out["checks"] if not c["ok"]}
