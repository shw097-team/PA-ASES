"""One writable spec, one change, twelve slices, frozen copy equal."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gate_writer as gw  # noqa: E402

CHANGE = "changes/ch"
SPEC = "changes/ch/specs/spec.md"
TASKS = "changes/ch/tasks.md"


@pytest.fixture(autouse=True)
def short_paths(monkeypatch):
    """Keep fixture paths short; the real long path is exercised live."""
    monkeypatch.setattr(gw, "CHANGE", CHANGE)
    monkeypatch.setattr(gw, "SPEC_REL", SPEC)


def build(tmp_path, second_spec=False, second_change=False, slices=12):
    repo = tmp_path / "repo"
    spec = repo / SPEC
    spec.parent.mkdir(parents=True)
    spec.write_bytes(b"# spec\n")
    (repo / CHANGE / ".openspec.yaml").write_text(
        "schema: 1\n", encoding="utf-8")
    rows = "\n".join(f"- [ ] 1.{i} slice:S{i:02d} — x" for i in range(1, slices + 1))
    (repo / TASKS).write_text(rows + "\n", encoding="utf-8")
    if second_spec:
        extra = repo / CHANGE / "specs" / "other" / "spec.md"
        extra.parent.mkdir(parents=True)
        extra.write_bytes(b"# second\n")
    if second_change:
        other = repo / "changes" / "another-change"
        other.mkdir(parents=True)
    rev = tmp_path / "rev"
    frozen = rev / SPEC
    frozen.parent.mkdir(parents=True)
    frozen.write_bytes(b"# spec\n")
    return repo, rev


def flunk(out):
    return {c["check"] for c in out["checks"] if not c["ok"]}


def test_consistent_tree_passes(tmp_path):
    repo, rev = build(tmp_path)
    out = gw.evaluate(repo, rev)
    assert out["verdict"] == "PASS", flunk(out)


def test_second_spec_is_refused(tmp_path):
    repo, rev = build(tmp_path, second_spec=True)
    out = gw.evaluate(repo, rev)
    assert "exactly_one_spec_file" in flunk(out)


def test_second_active_change_is_refused(tmp_path):
    repo, rev = build(tmp_path, second_change=True)
    out = gw.evaluate(repo, rev)
    assert "exactly_one_active_change" in flunk(out)


def test_slice_drift_is_refused(tmp_path):
    repo, rev = build(tmp_path, slices=11)
    out = gw.evaluate(repo, rev)
    assert "slice_count_is_12" in flunk(out)


def test_spec_drift_from_frozen_copy_is_refused(tmp_path):
    repo, rev = build(tmp_path)
    (repo / SPEC).write_bytes(b"# spec changed\n")
    out = gw.evaluate(repo, rev)
    assert "working_spec_matches_frozen_copy" in flunk(out)
