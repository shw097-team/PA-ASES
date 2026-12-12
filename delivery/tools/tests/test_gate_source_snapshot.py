"""The source snapshot must still resolve, and ledgers must not invent ids."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gate_source_snapshot as gss  # noqa: E402


def build(tmp_path, tamper=False, unknown_id=False):
    root = tmp_path / "root"
    src = root / "docs" / "src.md"
    src.parent.mkdir(parents=True)
    src.write_bytes(b"source\n")
    data = src.read_bytes()
    sources = [{"id": "SRC01", "path": "docs/src.md",
                "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}]
    rev = root / "rev"
    gov = rev / "governance"
    gov.mkdir(parents=True)
    (gov / "sources.json").write_text(json.dumps(sources), encoding="utf-8")
    (gov / "turns.tsv").write_text("source\tturn\nSRC01\t0\n", encoding="utf-8")
    (gov / "requirements.tsv").write_text(
        "id\ttitle\tsource\nREQ-001\tt\tSRC01:L1\n" +
        ("REQ-002\tt\tSRC09:L1\n" if unknown_id else ""), encoding="utf-8")
    (gov / "unit-sources.tsv").write_text(
        "unit\tpack\tsource_designators\n01.1\tblueprint/pack.md\tSRC01\n", encoding="utf-8")
    (gov / "decisions-and-registries.tsv").write_text(
        "id\tsource\nD1\tSRC01\n", encoding="utf-8")
    (rev / "blueprint").mkdir()
    (rev / "blueprint" / "pack.md").write_text("# pack\n", encoding="utf-8")
    if tamper:
        src.write_bytes(b"changed\n")
    return root, rev


def flunk(out):
    return {c["check"] for c in out["checks"] if not c["ok"]}


def test_consistent_snapshot_passes(tmp_path):
    root, rev = build(tmp_path)
    out = gss.evaluate(root, rev)
    assert out["verdict"] == "PASS", flunk(out)


def test_edited_source_is_caught(tmp_path):
    root, rev = build(tmp_path, tamper=True)
    out = gss.evaluate(root, rev)
    assert "every_source_resolves_with_recorded_digest" in flunk(out)


def test_unknown_source_id_is_caught(tmp_path):
    root, rev = build(tmp_path, unknown_id=True)
    out = gss.evaluate(root, rev)
    assert "ledgers_only_name_declared_sources" in flunk(out)


def test_missing_pack_is_caught(tmp_path):
    root, rev = build(tmp_path)
    (rev / "blueprint" / "pack.md").unlink()
    out = gss.evaluate(root, rev)
    assert "unit_rows_point_at_existing_packs" in flunk(out)


def test_a_missing_ledger_cannot_pass_by_being_skipped(tmp_path):
    root, rev = build(tmp_path)
    (rev / "governance" / "turns.tsv").unlink()
    out = gss.evaluate(root, rev)
    assert out["verdict"] == "FAIL"
    assert "every_ledger_present" in flunk(out)
