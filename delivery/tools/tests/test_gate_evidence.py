"""G-EVIDENCE raw checks: package drift, declared closure, subject existence."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import gate_evidence as ge  # noqa: E402


def make_package(repo: Path, drift=False):
    pkg = repo / "packages" / "demo"
    pkg.mkdir(parents=True)
    src = repo / "core" / "skill.md"
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_text("skill\n", encoding="utf-8")
    data = src.read_bytes()
    manifest = {"schema_version": 1, "name": "demo",
                "files": [{"path": "core/skill.md",
                           "sha256": hashlib.sha256(data).hexdigest(),
                           "bytes": len(data)}]}
    manifest["package_digest"] = hashlib.sha256(json.dumps(
        manifest, ensure_ascii=False, sort_keys=True,
        separators=(",", ":")).encode("utf-8")).hexdigest()
    (pkg / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    if drift:
        src.write_text("changed\n", encoding="utf-8")


def test_package_drift_is_reported(tmp_path):
    make_package(tmp_path, drift=False)
    assert ge.package_drift(tmp_path)["ok"] is True
    make_package(tmp_path / "b", drift=True)
    out = ge.package_drift(tmp_path / "b")
    assert out["ok"] is False
    assert out["failed"] == ["demo"]


def test_closure_digest_mismatch_is_reported(tmp_path):
    (tmp_path / "raw.json").write_text("{}", encoding="utf-8")
    rec = {"files": [{"path": "raw.json", "sha256": "0" * 64}]}
    (tmp_path / "rec.json").write_text(json.dumps(rec), encoding="utf-8")
    out = ge.declared_closure(tmp_path, ["rec.json"])
    assert out["ok"] is False
    assert out["bad"][0]["why"] == "DIGEST"


def test_a_closure_file_with_no_digest_claims_proves_nothing(tmp_path):
    (tmp_path / "real.json").write_text("{}", encoding="utf-8")
    rec = {"artifacts": [{"path": "real.json"}]}
    (tmp_path / "claim.json").write_text(json.dumps(rec), encoding="utf-8")
    out = ge.declared_closure(tmp_path, ["claim.json"])
    assert out["ok"] is False
    assert out["refs_checked"] == 0
    assert out["bad"][0]["why"] == "NO_DIGEST"


def test_repo_rooted_ref_is_checkable(tmp_path):
    repo = tmp_path / "repo"
    (repo / "examples").mkdir(parents=True)
    (repo / "examples" / "r.py").write_text("x=1\n", encoding="utf-8")
    ev = tmp_path / "ev"
    ev.mkdir()
    digest = hashlib.sha256((repo / "examples" / "r.py").read_bytes()).hexdigest()
    rec = {"registry": {"path": "examples/r.py", "sha256": digest, "root": "repo"}}
    (ev / "rec.json").write_text(json.dumps(rec), encoding="utf-8")
    out = ge.declared_closure(ev, ["rec.json"], repo)
    assert out["ok"] is True, out["bad"]


def test_subject_must_exist_with_its_tree(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
    for cmd in (["git", "init", "-q"], ["git", "add", "-A"]):
        subprocess.run(cmd, cwd=repo, check=True)
    (repo / "f.txt").write_text("x\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(["git", "commit", "-qm", "c"], cwd=repo, check=True, env={**env})
    sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, check=True,
                         capture_output=True, text=True).stdout.strip()
    tree = subprocess.run(["git", "rev-parse", "HEAD^{tree}"], cwd=repo, check=True,
                          capture_output=True, text=True).stdout.strip()
    ev = tmp_path / "ev"
    ev.mkdir()
    (ev / "good.json").write_text(json.dumps({"subject": sha, "tree": tree}),
                                  encoding="utf-8")
    (ev / "bad.json").write_text(json.dumps({"subject": sha, "tree": "0" * 40}),
                                 encoding="utf-8")
    out = ge.subject_existence(repo, ev, ["good.json", "bad.json"])
    assert out["bad_count"] == 1
    assert out["bad"][0]["why"] == "TREE_MISMATCH"
