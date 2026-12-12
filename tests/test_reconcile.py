"""R58: an UNKNOWN effect is reconciled explicitly, then resumed."""
from __future__ import annotations

import json

import pytest

from pa_ases.execution import Budget, Executor, read_dag
from pa_ases.recovery import reconcile
from pa_ases.util import PaAsesError, write_json


def _unknown_state(tmp_path):
    state = tmp_path / "state"
    state.mkdir()
    write_json(state / "task-T01.json", {
        "task": "T01", "status": "UNKNOWN", "attempt": 1,
        "input_digest": "digest", "reason": "crashed_after_intent_before_readback"})
    write_json(state / "unknown.json", {"task": "T01"})
    (state / "events.jsonl").write_text("", encoding="utf-8")
    return state


def test_reconcile_applied_records_evidence_and_clears_marker(tmp_path):
    state = _unknown_state(tmp_path)
    result = reconcile(state, "T01", "APPLIED", "receiver shows the fill once")
    assert result["status"] == "APPLIED"
    assert result["unknown_marker_removed"] is True
    assert not (state / "unknown.json").exists()
    cp = json.loads((state / "task-T01.json").read_text(encoding="utf-8"))
    assert cp["status"] == "APPLIED"
    assert cp["detail"]["evidence"] == "receiver shows the fill once"
    assert "Reconciled" in (state / "events.jsonl").read_text(encoding="utf-8")


def test_reconcile_not_applied_allows_one_real_retry(tmp_path):
    state = _unknown_state(tmp_path)
    reconcile(state, "T01", "NOT_APPLIED", "receiver has no record")
    dag = [{"task_id": "T01", "depends_on": []}]
    calls = []

    def task(row):
        calls.append(1)
        return {"ok": True}

    result = Executor(state, {"T01": task}, Budget(5, 30)).run(dag, "digest")
    assert result["status"] == "COMPLETE"
    assert calls == [1]
    cp = json.loads((state / "task-T01.json").read_text(encoding="utf-8"))
    assert cp["status"] == "APPLIED"
    assert cp["attempt"] == 2


def test_reconcile_refuses_non_unknown_and_missing_evidence(tmp_path):
    state = _unknown_state(tmp_path)
    with pytest.raises(PaAsesError) as empty:
        reconcile(state, "T01", "APPLIED", "  ")
    assert empty.value.code == "EVIDENCE_REQUIRED"
    write_json(state / "task-T02.json", {"task": "T02", "status": "APPLIED"})
    with pytest.raises(PaAsesError) as wrong:
        reconcile(state, "T02", "APPLIED", "x")
    assert wrong.value.code == "NOT_RECONCILABLE"
    with pytest.raises(PaAsesError) as missing:
        reconcile(state, "T03", "APPLIED", "x")
    assert missing.value.code == "NOT_FOUND"
