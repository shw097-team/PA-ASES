"""Tests for the aggregate verification gate."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import verify_all


def test_all_pass():
    out = verify_all.combine([{"name": "a", "verdict": "PASS"},
                              {"name": "b", "verdict": "PASS"}])
    assert out["verdict"] == "PASS"


def test_one_fail_blocks():
    out = verify_all.combine([{"name": "a", "verdict": "PASS"},
                              {"name": "b", "verdict": "FAIL"}])
    assert out["verdict"] == "FAIL"
    assert out["failed"] == ["b"]


def test_all_skip_is_not_a_pass():
    out = verify_all.combine([{"name": "a", "verdict": "SKIP"}])
    assert out["verdict"] == "FAIL"


def test_qualified_bindings_are_all_or_nothing():
    full = {name: "x" for name in verify_all.QUALIFIED_BINDINGS}
    assert verify_all.qualified_plan(full)["action"] == "run"
    assert verify_all.qualified_plan({})["action"] == "skip"
    partial = dict(full)
    partial.pop("attempt")
    plan = verify_all.qualified_plan(partial)
    assert plan["action"] == "fail"
    assert plan["missing"] == ["attempt"]


def test_skip_plus_pass_is_pass():
    out = verify_all.combine([{"name": "a", "verdict": "PASS"},
                              {"name": "b", "verdict": "SKIP"}])
    assert out["verdict"] == "PASS"
    assert out["ran"] == 1


def test_manifest_digest_is_derived_from_bytes(tmp_path):
    path = tmp_path / "RESULT-MANIFEST.json"
    path.write_bytes(b'{"verdict":"PASS"}\n')
    assert verify_all.sha256_file(path) == (
        "19b672853cf67e9af453239f826ef5ca074276d449c2a364b94df862e63aa2cd")


def test_ok_boolean_maps_to_verdict(tmp_path):
    out = tmp_path / "out.json"
    out.write_text('{"ok": true, "problems": []}', encoding="utf-8")
    assert verify_all.run("qualified", ["python", "-c", "pass"], out, tmp_path)["verdict"] == "PASS"


def test_nonzero_exit_cannot_be_pass(tmp_path):
    out = tmp_path / "out.json"
    script = tmp_path / "green_but_fail.py"
    script.write_text(
        "from pathlib import Path\n"
        f"Path({str(out)!r}).write_text('{{\"verdict\": \"PASS\"}}', encoding='utf-8')\n"
        "raise SystemExit(1)\n",
        encoding="utf-8")
    result = verify_all.run("x", [sys.executable, str(script)], out, tmp_path)
    assert result["verdict"] == "FAIL" and result["exit"] == 1
