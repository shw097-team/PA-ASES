"""One pinned provider: runtime, skills and baseline must agree with the lock."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gate_provider as gp  # noqa: E402


def build(tmp_path, skill_drift=False, baseline_drift=False, extra_lock=False,
          rights=True):
    repo = tmp_path / "repo"
    (repo / "core").mkdir(parents=True)
    rev = tmp_path / "rev"
    (rev / "toolchain").mkdir(parents=True)
    skills = tmp_path / "skills"
    (skills / "demo-skill").mkdir(parents=True)
    (skills / "demo-skill" / "SKILL.md").write_bytes(b"skill\n" if not skill_drift else b"x\n")
    digest = hashlib.sha256(b"skill\n").hexdigest()
    lock = {"writer": "OpenSpec 2.0.0", "git": "2.53.0.windows.1", "node": "v24.19.0",
            "python": "3.11.9",
            "skills": [{"skill": "demo-skill", "observed_text_sha256": digest}]}
    if rights:
        lock.update({"license": "MIT", "rights": "owner", "vulnerability_status": "NONE_KNOWN"})
    (rev / "toolchain" / "local-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    spec = "a" * 64
    core = {"baseline": {"revision": "rev-1" if not baseline_drift else "rev-0",
                         "spec_sha256": spec}}
    (repo / "core" / "manifest.json").write_text(json.dumps(core), encoding="utf-8")
    target = tmp_path / "ACTIVE-TARGET.json"
    target.write_text(json.dumps({"revision": "rev-1", "spec_sha256": spec}),
                      encoding="utf-8")
    if extra_lock:
        (repo / "provider-lock.json").write_text("{}", encoding="utf-8")
    return repo, rev, target, skills


def patch_runtime(monkeypatch, values=("git version 2.53.0.windows.1", "v24.19.0",
                                       "2.0.0")):
    seq = list(values)
    monkeypatch.setattr(gp, "run", lambda cmd: seq.pop(0))
    monkeypatch.setattr(gp.sys, "version_info", (3, 11, 9, "final", 0))


def test_consistent_provider_passes(tmp_path, monkeypatch):
    repo, rev, target, skills = build(tmp_path)
    patch_runtime(monkeypatch)
    out = gp.evaluate(repo, rev, target, skills)
    assert out["verdict"] == "PASS", [c for c in out["checks"] if not c["ok"]]


def test_skill_digest_drift_is_caught(tmp_path, monkeypatch):
    repo, rev, target, skills = build(tmp_path, skill_drift=True)
    patch_runtime(monkeypatch)
    out = gp.evaluate(repo, rev, target, skills)
    assert "skill_identities_match_installed" in {
        c["check"] for c in out["checks"] if not c["ok"]}
    assert out["verdict"] == "FAIL"


def test_baseline_drift_is_caught(tmp_path, monkeypatch):
    repo, rev, target, skills = build(tmp_path, baseline_drift=True)
    patch_runtime(monkeypatch)
    out = gp.evaluate(repo, rev, target, skills)
    assert "core_baseline_revision_matches_active_target" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_competing_lock_is_caught(tmp_path, monkeypatch):
    repo, rev, target, skills = build(tmp_path, extra_lock=True)
    patch_runtime(monkeypatch)
    out = gp.evaluate(repo, rev, target, skills)
    assert "single_provider_lock_in_repo" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_missing_rights_makes_the_evidence_partial(tmp_path, monkeypatch):
    repo, rev, target, skills = build(tmp_path, rights=False)
    patch_runtime(monkeypatch)
    out = gp.evaluate(repo, rev, target, skills)
    assert out["verdict"] == "PARTIAL"
    assert "lock.license" in out["unverified"]
