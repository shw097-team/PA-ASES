"""Negative-first tests for the bundle contract differ."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))

import bundle_contract_diff as bcd  # noqa: E402
from pa_ases.bundle import build_bundle  # noqa: E402

PACKS = {f"pack0{i}": f"# pack {i}\n" for i in range(1, 5)}
DAG = [{"task_id": "S01", "depends_on": "", "write_scope": "a", "expected": "x"}]


def make(out: Path, **over):
    kwargs = dict(mission_id="M", revision="r1", base_ref="empty", target_ref="t",
                  acceptance_ref="a", scope_ref="s", packs=PACKS, dag_rows=DAG,
                  source_refs=[{"turn": "T1", "role": "explicit"}])
    kwargs.update(over)
    return build_bundle(out, **kwargs)


def rewrite(out: Path, mutate):
    meta = out / "bundle.json"
    doc = json.loads(meta.read_text(encoding="utf-8"))
    mutate(doc)
    meta.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")


def codes(report):
    return {d["code"] for d in report["deltas"]}


def test_native_bundle_is_conformant(tmp_path):
    make(tmp_path / "b")
    report = bcd.diff(tmp_path / "b")
    assert report["verdict"] == "CONFORMANT", report["deltas"]
    assert report["observed"]["content_digest_matches"] is True


def test_chat_shaped_bundle_reports_every_delta(tmp_path):
    """The chat-host bundle shape: no scope_state, no roles, no created_at."""
    make(tmp_path / "b")

    def mutate(doc):
        doc.pop("scope_state", None)
        doc.pop("created_at", None)
        doc.pop("source_refs", None)
        for item in doc["files"]:
            item.pop("role", None)

    rewrite(tmp_path / "b", mutate)
    report = bcd.diff(tmp_path / "b")
    assert report["verdict"] == "NONCONFORMANT"
    assert {"MISSING_FIELD", "MEMBER_WITHOUT_ROLE"} <= codes(report)
    missing = {d["detail"] for d in report["deltas"] if d["code"] == "MISSING_FIELD"}
    assert missing == {"scope_state"}


def test_unknown_field_and_bad_scope_are_named(tmp_path):
    make(tmp_path / "b")
    rewrite(tmp_path / "b", lambda d: d.update({"extra": 1, "scope_state": "MAYBE"}))
    report = bcd.diff(tmp_path / "b")
    assert {"UNKNOWN_FIELD", "SCOPE_STATE_NOT_ADMITTED"} <= codes(report)


def test_tampered_member_is_named(tmp_path):
    make(tmp_path / "b")
    (tmp_path / "b" / "packs" / "01-intent-outcomes.md").write_text("# changed\n",
                                                                    encoding="utf-8")
    report = bcd.diff(tmp_path / "b")
    assert "MEMBER_DIGEST_MISMATCH" in codes(report)


def test_cli_exit_codes(tmp_path):
    make(tmp_path / "b")
    assert bcd.main(["--bundle", str(tmp_path / "b")]) == 0
    rewrite(tmp_path / "b", lambda d: d.pop("scope_state", None))
    assert bcd.main(["--bundle", str(tmp_path / "b")]) == 1
