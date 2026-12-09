"""The installed-tree verify action is a real read-only CLI observable."""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_deliver_verify_cli(tmp_path):
    from pa_ases.deliver import build_dist, install

    dist = tmp_path / "d"
    build_dist(ROOT, dist)
    install(dist, tmp_path / "home")
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "src")
    proc = subprocess.run(
        [sys.executable, "-m", "pa_ases", "deliver", "verify",
         "--dest", str(tmp_path / "home")],
        cwd=str(ROOT), env=env, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    doc = json.loads(proc.stdout)
    manifest = json.loads((dist / "dist-manifest.json").read_text(encoding="utf-8"))
    assert doc["ok"] is True and doc["file_count"] == len(manifest["files"])
