"""CLI must not report success when the chain verdict is not COMPLETE."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pa_ases.cli as cli  # noqa: E402


def run_chain(monkeypatch, tmp_path, status):
    monkeypatch.setattr(cli, "run_thin_chain", lambda root, sources: {"status": status, "steps": []})
    return cli.main([
        "chain",
        "--root", str(tmp_path / "run"),
        "--sources", str(tmp_path / "sources.json"),
    ])


def test_failed_chain_exits_nonzero(monkeypatch, tmp_path):
    assert run_chain(monkeypatch, tmp_path, "FAILED") == 1


def test_complete_chain_exits_zero(monkeypatch, tmp_path):
    assert run_chain(monkeypatch, tmp_path, "COMPLETE") == 0
