"""The signable sheet must only list approved cases with real artifacts."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import signable_list as sl  # noqa: E402

SUB = "15f11e3e007c7a623dd98cf8c1246ac08730afd1"
TREE = "44217287d73a2582dcda2f98647cfda4403be5c6"


def setup(tmp_path):
    (tmp_path / "cases.tsv").write_text("case_id\texpected\nA\tok\nB\tno\n",
                                        encoding="utf-8")
    (tmp_path / "ev").mkdir()
    (tmp_path / "ev" / "raw.json").write_bytes(b"{}")
    digest = hashlib.sha256(b"{}").hexdigest()
    contract = {"adjudicated": {"case_ids": ["A"]}}
    docket = {"rows": [{"case_id": "A", "support": "DIRECT",
                        "rationale": "r", 
                        "artifacts": [{"path": "raw.json", "sha256": digest}]}]}
    return contract, docket


def run(tmp_path, contract, docket):
    return sl.evaluate(docket, tmp_path / "cases.tsv", contract, tmp_path / "ev", SUB, TREE)


def test_valid_sheet_lists_the_case(tmp_path):
    contract, docket = setup(tmp_path)
    sheet = run(tmp_path, contract, docket)
    assert sheet["problems"] == []
    assert sheet["cases"] == 1
    row = sheet["rows"][0]
    assert row["frozen_expected"] == "ok"
    assert SUB in row["make_command"] and "adjudication_record.py make" in row["make_command"]
    assert "本表不含任何簽名" in sl.to_markdown(sheet)


def test_case_outside_the_adjudicated_side_is_refused(tmp_path):
    contract, docket = setup(tmp_path)
    docket["rows"][0]["case_id"] = "B"
    sheet = run(tmp_path, contract, docket)
    assert any("CASE_NOT_ADJUDICATED:B" == p for p in sheet["problems"])


def test_bad_artifact_digest_is_refused(tmp_path):
    contract, docket = setup(tmp_path)
    docket["rows"][0]["artifacts"][0]["sha256"] = "0" * 64
    sheet = run(tmp_path, contract, docket)
    assert any(p.startswith("ARTIFACT_BAD:") for p in sheet["problems"])
