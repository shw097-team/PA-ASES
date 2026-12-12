"""Negative-first tests for the adoption pin gate (SRC06:T-PIN)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pin_gate import decide  # noqa: E402

GOOD_PINS = {
    "candidate": "5a4fa07cd2ec592ab885b039fb1f5fe4ab7ac62e",
    "core_version": "core/2026.12.07-r1",
    "baseline_revision": "2026.12.08-local.5-step0a",
    "spec_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "trust_root": "fb7c1a6c18c3cd5935067404e375d32cc0eecdbd",
    "runtime": {"python": "3.11", "lock": "toolchain/local-lock.json"},
    "vulnerability_status": "NONE_KNOWN",
}
GOOD_PROV = {"license": "MIT", "third_party": "none"}
GOOD_HOSTS = {"codex": "PROVEN", "chat": "PROVEN_LOCAL", "work": "PROVEN_LOCAL"}


def test_complete_pins_admit():
    assert decide(GOOD_PINS, GOOD_PROV, GOOD_HOSTS)["verdict"] == "ADMIT"


def test_missing_host_parity_refuses():
    res = decide(GOOD_PINS, GOOD_PROV, {})
    assert res["verdict"] == "REFUSE"
    assert any("host_parity" in r for r in res["reasons"])


def test_unknown_parity_refuses():
    res = decide(GOOD_PINS, GOOD_PROV, {**GOOD_HOSTS, "chat": "UNKNOWN"})
    assert res["verdict"] == "REFUSE"


def test_missing_licence_refuses():
    res = decide(GOOD_PINS, {"third_party": "none"}, GOOD_HOSTS)
    assert res["verdict"] == "REFUSE"
    assert any("license" in r for r in res["reasons"])


def test_unknown_vulnerability_refuses():
    res = decide({**GOOD_PINS, "vulnerability_status": "UNKNOWN"}, GOOD_PROV, GOOD_HOSTS)
    assert res["verdict"] == "REFUSE"


def test_malformed_candidate_refuses():
    res = decide({**GOOD_PINS, "candidate": "zzz"}, GOOD_PROV, GOOD_HOSTS)
    assert res["verdict"] == "REFUSE"


def test_missing_runtime_refuses():
    pins = dict(GOOD_PINS)
    pins.pop("runtime")
    assert decide(pins, GOOD_PROV, GOOD_HOSTS)["verdict"] == "REFUSE"


def test_third_party_dependency_refuses():
    res = decide(GOOD_PINS, {"license": "MIT", "third_party": ["requests"]}, GOOD_HOSTS)
    assert res["verdict"] == "REFUSE"
