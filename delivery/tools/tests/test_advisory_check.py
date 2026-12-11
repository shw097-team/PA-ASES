"""An advisory docket must be true about its own files and cases."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import advisory_check as ac  # noqa: E402


def setup(tmp_path):
    (tmp_path / "cases.tsv").write_text("case_id\texpected\nA\tx\nB\ty\n",
                                        encoding="utf-8")
    (tmp_path / "ev").mkdir()
    (tmp_path / "ev" / "raw.json").write_text("{}", encoding="utf-8")
    contract = {"adjudicated": {"case_ids": ["A"]}}
    return contract


def docket(tmp_path, **over):
    doc = {"rows": [{"case_id": "A", "support": "DIRECT",
                     "artifacts": [{"path": "raw.json",
                                    "sha256": ac.sha(tmp_path / "ev" / "raw.json")}]}]}
    doc.update(over)
    return doc


def run(tmp_path, doc, contract):
    return ac.check(docket=doc, cases_path=tmp_path / "cases.tsv",
                    contract=contract, evidence_root=tmp_path / "ev")


def test_valid_advisory_passes(tmp_path):
    contract = setup(tmp_path)
    out = run(tmp_path, docket(tmp_path), contract)
    assert out["verdict"] == "PASS", out["problems"]


def test_case_outside_the_adjudicated_side_is_refused(tmp_path):
    contract = setup(tmp_path)
    doc = docket(tmp_path, rows=[{"case_id": "B", "support": "DIRECT",
                                  "artifacts": [{"path": "raw.json",
                                                 "sha256": ac.sha(tmp_path / "ev" / "raw.json")}]}])
    out = run(tmp_path, doc, contract)
    assert {p["code"] for p in out["problems"]} >= {"CASE_NOT_ADJUDICATED"}


def test_missing_artifact_is_refused(tmp_path):
    contract = setup(tmp_path)
    doc = docket(tmp_path, rows=[{"case_id": "A", "support": "DIRECT",
                                  "artifacts": [{"path": "gone.json", "sha256": "0" * 64}]}])
    out = run(tmp_path, doc, contract)
    assert {p["code"] for p in out["problems"]} >= {"ARTIFACT_MISSING"}


def test_digest_mismatch_is_refused(tmp_path):
    contract = setup(tmp_path)
    doc = docket(tmp_path, rows=[{"case_id": "A", "support": "DIRECT",
                                  "artifacts": [{"path": "raw.json", "sha256": "0" * 64}]}])
    out = run(tmp_path, doc, contract)
    assert {p["code"] for p in out["problems"]} >= {"ARTIFACT_DIGEST_MISMATCH"}


def test_empty_docket_is_refused(tmp_path):
    contract = setup(tmp_path)
    out = run(tmp_path, docket(tmp_path, rows=[]), contract)
    assert "DOCKET_EMPTY" in {p["code"] for p in out["problems"]}


def test_artifact_ref_cannot_escape_the_evidence_root(tmp_path):
    contract = setup(tmp_path)
    outside = tmp_path / "outside.json"
    outside.write_text("{}", encoding="utf-8")
    doc = docket(tmp_path, rows=[{
        "case_id": "A", "support": "DIRECT",
        "artifacts": [{"path": "../outside.json", "sha256": ac.sha(outside)}]}])
    out = run(tmp_path, doc, contract)
    assert {p["code"] for p in out["problems"]} >= {"ARTIFACT_PATH_ESCAPE"}


def test_absolute_artifact_path_is_not_a_root_relative_ref(tmp_path):
    contract = setup(tmp_path)
    target = tmp_path / "ev" / "raw.json"
    doc = docket(tmp_path, rows=[{
        "case_id": "A", "support": "DIRECT",
        "artifacts": [{"path": str(target), "sha256": ac.sha(target)}]}])
    out = run(tmp_path, doc, contract)
    assert {p["code"] for p in out["problems"]} >= {"ARTIFACT_PATH_ESCAPE"}


def test_cli_exit_code(tmp_path):
    contract = setup(tmp_path)
    contracts = tmp_path / "contract.json"
    contracts.write_text(json.dumps(contract), encoding="utf-8")
    doc = tmp_path / "docket.json"
    doc.write_text(json.dumps(docket(tmp_path)), encoding="utf-8")
    assert ac.main(["--docket", str(doc), "--cases", str(tmp_path / "cases.tsv"),
                    "--contract", str(contracts),
                    "--evidence-root", str(tmp_path / "ev")]) == 0
