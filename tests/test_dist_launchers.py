"""R22: the installed distribution must ship the launchers START-HERE refers to."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pa_ases.deliver import build_dist, install

PRODUCT = Path(__file__).resolve().parents[1]
LAUNCHERS = {"scripts/start-poc0.ps1", "scripts/backup-poc0.ps1",
             "scripts/restore-poc0.ps1"}


def test_dist_ships_user_launchers(tmp_path):
    manifest = build_dist(PRODUCT, tmp_path / "dist")
    paths = {f["path"] for f in manifest["files"]}
    assert LAUNCHERS <= paths
    for rel in LAUNCHERS:
        assert (tmp_path / "dist" / rel).is_file()


def test_dist_excludes_dev_scripts(tmp_path):
    manifest = build_dist(PRODUCT, tmp_path / "dist")
    paths = {f["path"] for f in manifest["files"]}
    assert "scripts/selfhost.py" not in paths
    assert "scripts/tcase-suite.py" not in paths


def test_launchers_install_and_readback(tmp_path):
    build_dist(PRODUCT, tmp_path / "dist")
    receipt = install(tmp_path / "dist", tmp_path / "home")
    assert all(r["ok"] for r in receipt["readback"])
    assert (tmp_path / "home/scripts/start-poc0.ps1").is_file()
