"""The doctor is a read-only observable: healthy fixtures pass, drift fails."""

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pa_ases import cli  # noqa: E402
from pa_ases.doctor import run_checks  # noqa: E402


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")


def make_fixture(tmp_path: Path, *, release_allowed: bool = False,
                 manifest_digest: str | None = None) -> dict:
    ambp = tmp_path / "ambp"
    manifest = ambp / "governance" / "manifest.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text('{"package_id": "PA-ASES_AMBP"}\n', encoding="utf-8")
    actual = hashlib.sha256(manifest.read_bytes()).hexdigest()
    write_json(ambp / "ACTIVE-TARGET.json", {
        "schema_version": 1,
        "state": "ACTIVE_TARGET",
        "revision": "test-revision",
        "spec_sha256": "a" * 64,
        "product": "PRODUCT_HOLD",
        "release_allowed": release_allowed,
        "candidate_manifest_sha256": manifest_digest or actual,
    })

    private = tmp_path / "private"
    write_json(private / "install-receipt.json", {
        "schema_version": 1,
        "kind": "PAASES_INSTALL_RECEIPT",
        "version": "0.2.0",
        "dist_digest": "b" * 64,
        "file_count": 2,
        "formal": False,
        "release_class": "candidate",
        "readback": [{"path": "a", "ok": True},
                     {"path": "b", "ok": True}],
    })

    plugin_dist = tmp_path / "plugin-dist"
    plugin = plugin_dist / "pa-ases-demo"
    write_json(plugin / "plugin.json",
               {"name": "pa-ases-demo", "version": "0.2.0"})
    (plugin / "skills").mkdir(parents=True, exist_ok=True)
    (plugin / "skills" / "SKILL.md").write_text("# demo\n", encoding="utf-8")
    return {"ambp": ambp, "private": private, "plugin_dist": plugin_dist}


def make_cache_fixture(tmp_path: Path) -> tuple[Path, Path]:
    dist = tmp_path / "plugin-dist" / "pa-ases-demo"
    write_json(dist / "plugin.json",
               {"name": "pa-ases-demo", "version": "0.2.0"})
    (dist / "skills").mkdir(parents=True, exist_ok=True)
    (dist / "skills" / "SKILL.md").write_text("# demo\n", encoding="utf-8")
    (dist / "references").mkdir(parents=True, exist_ok=True)
    (dist / "references" / "authority.md").write_text("authority\n",
                                                      encoding="utf-8")
    cache = tmp_path / "cache"
    shutil.copytree(dist, cache / "pa-ases-demo")
    return dist.parent, cache


def test_healthy_fixture_is_ok(tmp_path):
    fixture = make_fixture(tmp_path)
    result = run_checks(**fixture)
    assert result["ok"] is True, result
    assert result["kind"] == "PAASES_DOCTOR"
    assert result["schema_version"] == 1
    assert result["product"] == "PRODUCT_HOLD"
    assert result["formal"] is False
    assert result["problems"] == []
    assert result["checks"]["ambp"]["detail"]["revision"] == "test-revision"
    assert result["checks"]["ambp"]["detail"]["spec_sha"] == "a" * 64
    assert result["checks"]["private"]["detail"]["version"] == "0.2.0"


def test_release_allowed_with_hold_fails(tmp_path):
    fixture = make_fixture(tmp_path, release_allowed=True)
    result = run_checks(ambp=fixture["ambp"])
    assert result["ok"] is False
    assert "RELEASE_ALLOWED_WITH_HOLD" in result["problems"]
    assert result["checks"]["ambp"]["ok"] is False


def test_manifest_sha_mismatch_fails(tmp_path):
    fixture = make_fixture(tmp_path, manifest_digest="0" * 64)
    result = run_checks(ambp=fixture["ambp"])
    assert result["ok"] is False
    assert "MANIFEST_SHA_MISMATCH" in result["problems"]
    assert result["checks"]["ambp"]["ok"] is False


def test_missing_ambp_path_is_named(tmp_path):
    result = run_checks(ambp=tmp_path / "absent")
    assert result["ok"] is False
    assert "AMBP_PATH_MISSING" in result["problems"]


def test_dirty_git_repo_fails(tmp_path):
    git = shutil.which("git")
    if not git:
        pytest.skip("git is not available")
    repo = tmp_path / "repo"
    repo.mkdir()
    run = lambda *args: subprocess.run(  # noqa: E731
        [git, *args], cwd=str(repo), check=True, capture_output=True,
        text=True)
    run("init", "-b", "main")
    run("config", "user.email", "doctor@example.test")
    run("config", "user.name", "Doctor Test")
    tracked = repo / "tracked.txt"
    tracked.write_text("clean\n", encoding="utf-8")
    run("add", "tracked.txt")
    run("commit", "-m", "clean")

    clean = run_checks(repo=repo)
    assert clean["ok"] is True, clean
    assert clean["checks"]["repo"]["detail"]["branch"] == "main"

    tracked.write_text("dirty\n", encoding="utf-8")
    dirty = run_checks(repo=repo)
    assert dirty["ok"] is False
    assert "REPO_DIRTY" in dirty["problems"]
    assert dirty["checks"]["repo"]["ok"] is False


def test_identical_cache_is_ok(tmp_path):
    plugin_dist, cache = make_cache_fixture(tmp_path)
    result = run_checks(plugin_dist=plugin_dist, cache=cache)
    assert result["ok"] is True, result
    assert result["checks"]["cache"]["ok"] is True
    assert result["checks"]["cache"]["detail"]["changed"] == []


def test_cache_drift_fails(tmp_path):
    plugin_dist, cache = make_cache_fixture(tmp_path)
    (cache / "pa-ases-demo" / "skills" / "SKILL.md").write_text(
        "# changed\n", encoding="utf-8")
    result = run_checks(plugin_dist=plugin_dist, cache=cache)
    assert result["ok"] is False
    assert "CACHE_DRIFT" in result["problems"]
    assert result["checks"]["cache"]["ok"] is False
    assert "skills/SKILL.md" in result["checks"]["cache"]["detail"]["changed"]


def test_cache_ignores_receipt_and_plugin_metadata(tmp_path):
    plugin_dist, cache = make_cache_fixture(tmp_path)
    root = cache / "pa-ases-demo"
    write_json(root / "install-receipt.json", {"ok": True})
    write_json(root / ".codex-remote-plugin-install.json", {"ok": True})
    (root / ".codex-plugin").mkdir()
    (root / ".codex-plugin" / "state.json").write_text("{}", encoding="utf-8")
    (root / "__pycache__").mkdir()
    (root / "__pycache__" / "x.pyc").write_bytes(b"x")
    result = run_checks(plugin_dist=plugin_dist, cache=cache)
    assert result["ok"] is True, result


def test_cli_exits_zero_when_ok_and_one_when_not(tmp_path, capsys):
    fixture = make_fixture(tmp_path)
    args = ["doctor", "--ambp", str(fixture["ambp"]),
            "--private", str(fixture["private"]),
            "--plugin-dist", str(fixture["plugin_dist"])]
    assert cli.main(args) == 0
    assert json.loads(capsys.readouterr().out)["ok"] is True

    failing = make_fixture(tmp_path / "failing", release_allowed=True)
    code = cli.main(["doctor", "--ambp", str(failing["ambp"])])
    assert code == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False


def test_cli_out_writes_the_same_document(tmp_path, capsys):
    fixture = make_fixture(tmp_path)
    out = tmp_path / "evidence" / "doctor.json"
    code = cli.main(["doctor", "--ambp", str(fixture["ambp"]),
                     "--out", str(out)])
    assert code == 0
    printed = json.loads(capsys.readouterr().out)
    assert json.loads(out.read_text(encoding="utf-8")) == printed
