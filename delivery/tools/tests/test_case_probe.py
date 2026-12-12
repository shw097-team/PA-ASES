"""Structural tests for the subject-bound case probe runner."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import case_probe as cp  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
CONTRACT = REPO / "delivery" / "PHASE-CONTRACT-R312.json"


def test_every_probe_targets_an_adjudicated_case():
    """A probe may only carry evidence for a case the contract puts on the
    adjudicated side; a harness case must never be re-decided here."""
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    adjudicated = set(contract["adjudicated"]["case_ids"])
    stray = sorted(set(cp.PROBES) - adjudicated)
    assert not stray, stray


def test_every_probe_is_a_callable():
    for cid, fn in cp.PROBES.items():
        assert callable(fn), cid


def test_expected_text_is_read_from_the_authority():
    expected = cp.read_expected(REPO / "acceptance" / "cases.tsv")
    assert len(expected) == 291
    for cid in cp.PROBES:
        assert cid in expected, cid
        assert expected[cid].strip(), cid


def test_a_probe_records_real_exit_codes(tmp_path, monkeypatch):
    monkeypatch.setattr(cp, "SUBJECT", ["9c54cdf3d8a61fdc2c3117399e3a933308180ff1"])
    monkeypatch.setattr(cp, "TREE", "73e2f9aa1836e52dac2c93d734e43ed61a3c9d3e")
    checks, complete, external = cp.PROBES["SRC04:T22"](tmp_path)
    assert complete is False and external
    assert len(checks) == 3
    assert all(c["exit"] in (0, 1) for c in checks)
    assert all(c["stdout_sha256"] for c in checks)
    assert all(c["ok"] for c in checks), [c["name"] for c in checks if not c["ok"]]


def test_authority_probe_hashes_every_listed_file():
    checks, complete, external = cp.PROBES["CTRL01:PB-G01"](Path("."))
    assert complete is True and external == []
    assert all(c["ok"] for c in checks), checks
    hashed = next(c for c in checks if c["name"].startswith("every listed file"))
    assert "mismatch" in hashed["observed"]


def test_partial_probes_declare_what_they_cannot_observe(tmp_path, monkeypatch):
    monkeypatch.setattr(cp, "SUBJECT", ["9c54cdf3d8a61fdc2c3117399e3a933308180ff1"])
    monkeypatch.setattr(cp, "TREE", "73e2f9aa1836e52dac2c93d734e43ed61a3c9d3e")
    for cid in ("SRC04:T22", "SRC05:T17", "SRC06:T-PIN"):
        checks, complete, external = cp.PROBES[cid](tmp_path / cid.replace(":", "_"))
        assert complete is False, cid
        assert external, cid
        assert all(c["ok"] for c in checks), cid
