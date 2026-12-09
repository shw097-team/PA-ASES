"""Separation tests for the Maker credential check."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import maker_identity_check as check


def repo(**permissions):
    return {"full_name": "o/r", "permissions": permissions}


def test_push_only_is_isolated():
    result = check.evaluate({"login": "maker"}, repo(push=True, pull=True), "maker")
    assert result["verdict"] == "MAKER_ISOLATED"
    assert result["reasons"] == []


def test_admin_is_not_isolated():
    result = check.evaluate({"login": "maker"}, repo(admin=True, push=True, pull=True))
    assert result["verdict"] == "MAKER_NOT_ISOLATED"
    assert "REPO_ADMIN" in result["reasons"]


def test_maintain_is_not_isolated():
    result = check.evaluate({"login": "maker"}, repo(maintain=True, push=True))
    assert "REPO_MAINTAIN" in result["reasons"]


def test_read_only_is_not_isolated():
    result = check.evaluate({"login": "maker"}, repo(pull=True))
    assert "NO_PUSH" in result["reasons"]


def test_login_mismatch():
    result = check.evaluate({"login": "other"}, repo(push=True), "maker")
    assert "LOGIN_MISMATCH" in result["reasons"]
