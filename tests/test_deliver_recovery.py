"""Install/rollback must protect the last good copy (LKG) and fail closed."""
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pa_ases.deliver import (build_dist, content_dist_digest, install, rollback,  # noqa: E402
                             verify_install)
from pa_ases.util import PaAsesError, canonical_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def _manifest(dist: Path) -> dict:
    """Read a dist manifest as the bytes were written (UTF-8, never the locale).

    On a cp950 host the default text encoding cannot decode the Chinese
    product name in this file, so the suite used to pass only under
    PYTHONUTF8=1.  Every read here is explicit.
    """
    return json.loads((dist / "dist-manifest.json").read_text(encoding="utf-8"))


def _mutate(dist: Path, tag: str) -> Path:
    target = dist / "core" / "manifest.json"
    target.write_bytes(target.read_bytes() + tag.encode("utf-8"))
    manifest = json.loads((dist / "dist-manifest.json").read_text(encoding="utf-8"))
    for item in manifest["files"]:
        if item["path"] == "core/manifest.json":
            item["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
    if "content_digest" in manifest:
        manifest["content_digest"] = content_dist_digest(manifest)
    body = {k: v for k, v in manifest.items() if k != "dist_digest"}
    manifest["dist_digest"] = hashlib.sha256(
        canonical_json(body).encode("utf-8")).hexdigest()
    (dist / "dist-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    return dist


@pytest.fixture()
def two_dists(tmp_path):
    d1 = tmp_path / "d1"
    d2 = tmp_path / "d2"
    build_dist(ROOT, d1)
    build_dist(ROOT, d2)
    _mutate(d2, "v2\n")
    return d1, d2


def _digest(dist):
    return _manifest(dist)["dist_digest"]


def test_reinstall_same_digest_keeps_the_lkg(tmp_path, two_dists):
    d1, d2 = two_dists
    home = tmp_path / "home"
    install(d1, home)
    install(d2, home)
    receipt = install(d2, home)
    assert receipt["same_digest_reinstall"] is True
    lkg = tmp_path / "home.lkg"
    assert lkg.is_dir() and verify_install(lkg)["ok"]
    assert _manifest(lkg)["dist_digest"] == _digest(d1)
    assert rollback(home)["dist_digest"] == _digest(d1)


def test_corrupt_dest_does_not_destroy_the_good_lkg(tmp_path, two_dists):
    d1, d2 = two_dists
    home = tmp_path / "home"
    install(d1, home)
    install(d2, home)
    member = home / "core" / "manifest.json"
    member.write_bytes(member.read_bytes() + b"CORRUPT")
    install(d2, home)
    lkg = tmp_path / "home.lkg"
    assert lkg.is_dir()
    assert _manifest(lkg)["dist_digest"] == _digest(d1)
    assert rollback(home)["dist_digest"] == _digest(d1)


def test_rollback_refuses_an_invalid_lkg_and_keeps_the_working_tree(tmp_path, two_dists):
    d1, d2 = two_dists
    home = tmp_path / "home"
    install(d1, home)
    install(d2, home)
    lkg_manifest = tmp_path / "home.lkg" / "dist-manifest.json"
    lkg_manifest.write_text("{", encoding="utf-8")
    with pytest.raises(PaAsesError) as exc:
        rollback(home)
    assert "LKG_INVALID" in str(exc.value)
    assert verify_install(home)["ok"]
    assert _manifest(home)["dist_digest"] == _digest(d2)


def test_rollback_recovers_the_interrupted_install_window(tmp_path, two_dists):
    d1, _ = two_dists
    home = tmp_path / "home"
    install(d1, home)
    # Simulate the crash between "dest -> lkg" and "staging -> dest".
    os.replace(home, tmp_path / "home.lkg")
    assert not home.exists()
    out = rollback(home)
    assert out["recovered_interrupted_install"] is True
    assert verify_install(home)["ok"]
    assert out["dist_digest"] == _digest(d1)


def test_install_refuses_an_undeclared_member(tmp_path, two_dists):
    d1, _ = two_dists
    (d1 / "extra.ps1").write_text("x", encoding="utf-8")
    with pytest.raises(PaAsesError) as exc:
        install(d1, tmp_path / "home")
    assert "UNEXPECTED_MEMBER" in str(exc.value)


def test_full_install_requires_a_final_phase_gate(tmp_path):
    dist = tmp_path / "d"
    commit = "a" * 40
    build_dist(ROOT, dist, commit)
    gate = {"verdict": "ADMIT", "releasable": True, "subject": commit,
            "phase": "PRE_CHECK", "scope": "product-x"}
    with pytest.raises(PaAsesError) as exc:
        install(dist, tmp_path / "home", release_gate=gate, release_class="full")
    assert "RELEASE_GATE_PHASE" in str(exc.value)
