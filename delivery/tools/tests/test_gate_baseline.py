"""G-BASELINE evidence must fail closed on any broken binding."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gate_baseline as gb  # noqa: E402

import pytest  # noqa: E402

SPEC = "spec/spec.md"


@pytest.fixture(autouse=True)
def short_spec_path(monkeypatch):
    """Keep the fixture tree short; the literal long path is exercised for real."""
    monkeypatch.setattr(gb, "SPEC_REL", SPEC)


def build_tree(tmp_path, revision="rev-1"):
    ambp = tmp_path / "ambp"
    rev = ambp / "revisions" / revision
    (rev / "governance").mkdir(parents=True)
    (rev / SPEC).parent.mkdir(parents=True)
    spec_bytes = b"# spec\nRequirement: x\n"
    (rev / SPEC).write_bytes(spec_bytes)
    spec_sha = hashlib.sha256(spec_bytes).hexdigest()
    (rev / "governance" / "CR-adoption.md").write_text(
        f"adopting {revision}\n", encoding="utf-8")
    (rev / "core").mkdir()
    (rev / "core" / "manifest.json").write_bytes(b"{}\n")
    files = []
    for rel in ("core/manifest.json", SPEC):
        data = (rev / rel).read_bytes()
        files.append({"path": rel, "bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest()})
    manifest = {"revision": revision, "native_target_sha256": spec_sha,
                "files": files, "verification_excluded": []}
    mpath = rev / "governance" / "manifest.json"
    mpath.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8")
    approval = {"subject_sha256": spec_sha, "decision": "APPROVED_TARGET",
                "product": "PRODUCT_HOLD"}
    (rev / "governance" / "approval.json").write_text(json.dumps(approval),
                                                      encoding="utf-8")
    target = {"revision": revision, "local_root": str(rev),
              "spec_sha256": spec_sha,
              "candidate_manifest_sha256": hashlib.sha256(mpath.read_bytes()).hexdigest(),
              "product": "PRODUCT_HOLD"}
    (ambp / "ACTIVE-TARGET.json").write_text(json.dumps(target), encoding="utf-8")
    repo = tmp_path / "repo"
    (repo / SPEC).parent.mkdir(parents=True)
    (repo / SPEC).write_bytes(spec_bytes)
    return ambp, repo, rev


def test_valid_baseline_passes(tmp_path):
    ambp, repo, _ = build_tree(tmp_path)
    out = gb.evaluate(ambp, repo)
    assert out["verdict"] == "PASS", [c for c in out["checks"] if not c["ok"]]


def test_changed_manifest_breaks_the_binding(tmp_path):
    ambp, repo, rev = build_tree(tmp_path)
    mpath = rev / "governance" / "manifest.json"
    mpath.write_text(mpath.read_text(encoding="utf-8") + " ", encoding="utf-8")
    out = gb.evaluate(ambp, repo)
    assert out["verdict"] == "FAIL"
    assert "manifest_sha_matches_active_target" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_repo_spec_drift_is_caught(tmp_path):
    ambp, repo, _ = build_tree(tmp_path)
    (repo / SPEC).write_bytes(b"# spec\nRequirement: changed\n")
    out = gb.evaluate(ambp, repo)
    assert out["verdict"] == "FAIL"
    assert "repo_spec_matches_revision_copy" in {
        c["check"] for c in out["checks"] if not c["ok"]}


def test_manifest_member_tamper_is_caught(tmp_path):
    ambp, repo, rev = build_tree(tmp_path)
    (rev / "core" / "manifest.json").write_bytes(b'{"changed":1}\n')
    out = gb.evaluate(ambp, repo)
    assert "manifest_files_match_bytes_and_digest" in {
        c["check"] for c in out["checks"] if not c["ok"]}
