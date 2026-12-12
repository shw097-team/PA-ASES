"""Negative tests for the fail-closed filesystem guard."""

import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import safe_fs


def test_refuses_allow_root_itself(tmp_path):
    with pytest.raises(safe_fs.GuardError) as exc:
        safe_fs.check(tmp_path, tmp_path)
    assert exc.value.code == "TARGET_IS_ROOT"


def test_refuses_outside_root(tmp_path):
    root = tmp_path / "root"
    other = tmp_path / "other"
    root.mkdir()
    other.mkdir()
    with pytest.raises(safe_fs.GuardError) as exc:
        safe_fs.check(other, root)
    assert exc.value.code == "OUTSIDE_ROOT"


def test_refuses_home_and_profile_documents():
    home = Path.home()
    with pytest.raises(safe_fs.GuardError) as exc:
        safe_fs.check(home, home.parent)
    assert exc.value.code in {"PROTECTED_PATH", "PROTECTED_ANCESTOR", "OUTSIDE_ROOT"}
    with pytest.raises(safe_fs.GuardError):
        safe_fs.safe_rmtree(home / "Documents", home)


def test_dry_run_does_not_delete(tmp_path):
    root = tmp_path / "root"
    victim = root / "nested" / "payload"
    victim.mkdir(parents=True)
    (victim / "keep.txt").write_text("x", encoding="utf-8")

    result = safe_fs.safe_rmtree(victim, root)

    assert result.startswith("WOULD_DELETE")
    assert victim.exists()


def test_apply_deletes_only_nested_target(tmp_path):
    root = tmp_path / "root"
    victim = root / "nested" / "payload"
    victim.mkdir(parents=True)
    (victim / "keep.txt").write_text("x", encoding="utf-8")

    result = safe_fs.safe_rmtree(victim, root, apply=True)

    assert result.startswith("DELETED")
    assert not victim.exists()
    assert root.exists()


def test_move_refuses_destination_outside_root(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    source = root / "a.txt"
    source.write_text("a", encoding="utf-8")
    with pytest.raises(safe_fs.GuardError) as exc:
        safe_fs.safe_move(source, tmp_path / "outside.txt", root)
    assert exc.value.code == "OUTSIDE_ROOT"


def test_cli_dry_run_exit_zero_apply_exit_zero(tmp_path, capsys):
    root = tmp_path / "root"
    victim = root / "nested"
    victim.mkdir(parents=True)

    assert safe_fs.main(["rmtree", str(victim), "--root", str(root)]) == 0
    assert victim.exists()
    assert safe_fs.main(["rmtree", str(victim), "--root", str(root), "--apply"]) == 0
    assert not victim.exists()


def test_cli_refusal_exit_two(tmp_path, capsys):
    assert safe_fs.main(["rmtree", str(tmp_path), "--root", str(tmp_path)]) == 2
    assert "TARGET_IS_ROOT" in capsys.readouterr().err
