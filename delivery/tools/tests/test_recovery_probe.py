"""A real process kill must block on UNKNOWN and never duplicate the effect."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import recovery_probe as rp  # noqa: E402


def test_kill_then_reconcile_is_single_effect(tmp_path):
    out = tmp_path / "recovery.json"
    code = rp.main(["--out", str(out)])
    record = json.loads(out.read_text(encoding="utf-8"))
    steps = record["steps"]
    assert steps["killed_while_running"] is True
    assert steps["checkpoint_after_kill"] == "IN_FLIGHT"
    assert steps["resume_without_reconcile"] == "BLOCKED_UNKNOWN"
    assert steps["unknown_record_written"] is True
    assert len(steps["effect_ledger_after_block"]) == 1
    assert steps["resume_after_reconcile"] == "COMPLETE"
    assert steps["effect_counts"] == {"A": 1, "B": 1}
    assert record["verdict"] == "PASS"
    assert code == 0
