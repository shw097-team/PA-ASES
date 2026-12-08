"""Tests for the provenance checker."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import provenance_check as pc


def make(tmp_path, deps="[]", code="import json\nimport os\n", license_file=True):
    (tmp_path / "src/pa_ases").mkdir(parents=True)
    (tmp_path / "src/pa_ases/__init__.py").write_text(code, encoding="utf-8")
    (tmp_path / "pyproject.toml").write_text(
        "[project]\nname='x'\nversion='0'\ndependencies=" + deps + "\n", encoding="utf-8")
    if license_file:
        (tmp_path / "LICENSE").write_text("private\n", encoding="utf-8")
    (tmp_path / "NOTICE").write_text("Third-party runtime: standard library only\n",
                                     encoding="utf-8")
    return tmp_path


def test_stdlib_only_passes(tmp_path):
    out = pc.evaluate(make(tmp_path))
    assert out["verdict"] == "PASS", [k for k, v in out["checks"].items() if not v]


def test_declared_dependency_fails(tmp_path):
    out = pc.evaluate(make(tmp_path, deps='["requests"]'))
    assert out["checks"]["runtime_dependencies_empty"] is False


def test_third_party_import_fails(tmp_path):
    out = pc.evaluate(make(tmp_path, code="import requests\n"))
    assert out["checks"]["no_third_party_imports"] is False
    assert "requests" in out["detail"]["third_party_imports"]


def test_missing_license_fails(tmp_path):
    out = pc.evaluate(make(tmp_path, license_file=False))
    assert out["checks"]["license_present"] is False
