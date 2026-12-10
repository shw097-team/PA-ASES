"""The adjudication record binds one case, one subject and one observation."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import adjudication_record as ar  # noqa: E402

NOW = datetime(2026, 12, 10, 12, 0, 0, tzinfo=timezone.utc)
SUBJECT = "8e8f38c0a1b2c3d4e5f60718293a4b5c6d7e8f90"
TREE = "6c0522ede19ab9c441f9c876f67f156575ca5836"
EXPECTED = {"SRC04:T22": "未解 finding 不被新 PASS 掩蓋", "X:1": "two"}
POLICY = {"kind": "PAASES_RELEASE_POLICY", "maker": "maker-pa-ases",
          "max_age_hours": 72, "trusted_principals": ["reviewer-01"]}


def observation(tmp_path, text='{"ok": true}'):
    p = tmp_path / "obs.json"
    p.write_text(text, encoding="utf-8")
    return p


def make(tmp_path, **over):
    kwargs = dict(expected=EXPECTED, case_id="SRC04:T22", subject=SUBJECT,
                  tree=TREE, observation=observation(tmp_path),
                  procedure="release_gate: open finding", verdict="PASS",
                  signer="reviewer-01", signed_at=(NOW - timedelta(hours=1)).isoformat())
    kwargs.update(over)
    return ar.build_record(**kwargs)


def verify(record, **over):
    kwargs = dict(record=record, expected=EXPECTED, policy=POLICY, now=NOW)
    kwargs.update(over)
    return ar.verify_record(**kwargs)


def test_record_binds_and_verifies(tmp_path):
    rec = make(tmp_path)
    out = verify(rec)
    assert out["ok"] is True, out["problems"]
    assert rec["expected_sha256"] == ar.sha_text(EXPECTED["SRC04:T22"])
    assert rec["observation_sha256"] == ar.sha_file(observation(tmp_path))


def test_unknown_case_is_refused(tmp_path):
    with pytest.raises(ValueError) as exc:
        make(tmp_path, case_id="NOPE")
    assert "CASE_NOT_IN_AUTHORITY" in str(exc.value)


def test_undecided_verdict_is_refused(tmp_path):
    with pytest.raises(ValueError) as exc:
        make(tmp_path, verdict="HOLD")
    assert "VERDICT_NOT_DECIDED" in str(exc.value)


def test_signer_and_subject_are_mandatory(tmp_path):
    with pytest.raises(ValueError):
        make(tmp_path, signer="  ")
    with pytest.raises(ValueError):
        make(tmp_path, subject="abc")


def test_expected_drift_is_detected(tmp_path):
    rec = make(tmp_path)
    rec["expected_sha256"] = "0" * 64
    rec["record_sha256"] = ar._record_digest(rec)
    out = verify(rec)
    assert "FROZEN_EXPECTATION_DRIFT" in out["problems"]


def test_maker_signature_is_refused(tmp_path):
    rec = make(tmp_path, signer="maker-pa-ases")
    out = verify(rec)
    assert "SIGNER_IS_MAKER" in out["problems"]


def test_stranger_signature_is_refused(tmp_path):
    out = verify(make(tmp_path, signer="stranger"))
    assert "SIGNER_NOT_ADMITTED" in out["problems"]


def test_stale_record_is_refused(tmp_path):
    rec = make(tmp_path, signed_at=(NOW - timedelta(hours=100)).isoformat())
    out = verify(rec)
    assert "RECORD_STALE" in out["problems"]


def test_tampered_record_is_detected(tmp_path):
    rec = make(tmp_path)
    rec["verdict"] = "FAIL"
    out = verify(rec)
    assert "RECORD_DIGEST_MISMATCH" in out["problems"]


def test_missing_observation_is_refused(tmp_path):
    with pytest.raises(ValueError) as exc:
        make(tmp_path, observation=tmp_path / "absent.json")
    assert "OBSERVATION_MISSING" in str(exc.value)


def test_cli_make_and_verify(tmp_path):
    cases = tmp_path / "cases.tsv"
    cases.write_text("case_id\texpected\n" + "".join(
        f"{k}\t{v}\n" for k, v in EXPECTED.items()), encoding="utf-8")
    pol = tmp_path / "policy.json"
    pol.write_text(json.dumps(POLICY), encoding="utf-8")
    out = tmp_path / "rec.json"
    assert ar.main(["make", "--cases", str(cases), "--case", "SRC04:T22",
                    "--subject", SUBJECT, "--tree", TREE,
                    "--observation", str(observation(tmp_path)),
                    "--procedure", "p", "--verdict", "PASS",
                    "--signer", "reviewer-01", "--out", str(out)]) == 0
    assert ar.main(["verify", "--record", str(out), "--cases", str(cases),
                    "--policy", str(pol)]) in (0, 1)


# --- F03: the observation binding is carried, so it must also be checkable --

def test_build_record_stores_a_relative_observation_ref(tmp_path):
    obs = observation(tmp_path)
    rec = make(tmp_path)
    assert rec["observation_ref"] == "obs.json"
    assert "\\" not in rec["observation_ref"]
    assert not Path(rec["observation_ref"]).is_absolute()
    assert rec["observation_sha256"] == ar.sha_file(obs)
    assert rec["observation_bytes"] == obs.stat().st_size


def test_observation_ref_is_relative_to_the_given_root(tmp_path):
    root = tmp_path / "root"
    (root / "raw").mkdir(parents=True)
    obs = root / "raw" / "obs.json"
    obs.write_text('{"ok": true}', encoding="utf-8")
    rec = make(tmp_path, observation=obs, observation_root=root)
    assert rec["observation_ref"] == "raw/obs.json"
    assert "\\" not in rec["observation_ref"]
    out = verify(rec, observation_root=root)
    assert out["ok"] is True, out["problems"]


def test_observation_outside_the_build_root_is_refused(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    with pytest.raises(ValueError) as exc:
        make(tmp_path, observation_root=root)
    assert "OBSERVATION_OUTSIDE_ROOT" in str(exc.value)


def test_matching_observation_under_the_root_verifies(tmp_path):
    rec = make(tmp_path)
    out = verify(rec, observation_root=tmp_path)
    assert out["ok"] is True, out["problems"]


def test_missing_observation_under_the_root_is_refused(tmp_path):
    rec = make(tmp_path)
    (tmp_path / "obs.json").unlink()
    out = verify(rec, observation_root=tmp_path)
    assert out["ok"] is False
    assert "OBSERVATION_NOT_FOUND" in out["problems"]


def test_changed_observation_size_is_refused(tmp_path):
    rec = make(tmp_path)
    (tmp_path / "obs.json").write_text('{"ok": true} ', encoding="utf-8")
    out = verify(rec, observation_root=tmp_path)
    assert out["ok"] is False
    assert "OBSERVATION_SIZE_MISMATCH" in out["problems"]
    assert "OBSERVATION_DIGEST_MISMATCH" not in out["problems"]


def test_same_size_different_bytes_are_refused_by_digest(tmp_path):
    rec = make(tmp_path)
    before, after = '{"ok": true}', '{"ok": tru3}'
    assert len(before) == len(after)
    (tmp_path / "obs.json").write_text(after, encoding="utf-8")
    out = verify(rec, observation_root=tmp_path)
    assert out["ok"] is False
    assert "OBSERVATION_DIGEST_MISMATCH" in out["problems"]
    assert "OBSERVATION_SIZE_MISMATCH" not in out["problems"]


def test_record_without_observation_ref_is_refused(tmp_path):
    rec = make(tmp_path)
    del rec["observation_ref"]
    rec["record_sha256"] = ar._record_digest(rec)
    out = verify(rec, observation_root=tmp_path)
    assert out["ok"] is False
    assert "OBSERVATION_REF_MISSING" in out["problems"]


def test_observation_ref_cannot_escape_the_root(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "outside.json"
    outside.write_text('{"ok": true}', encoding="utf-8")
    rec = make(tmp_path)  # observation_ref defaults to "obs.json"
    refs = ["../outside.json", "..", str(outside), outside.as_posix(),
            "sub/../../outside.json"]
    for ref in refs:
        bad = dict(rec, observation_ref=ref)
        bad["record_sha256"] = ar._record_digest(bad)
        out = verify(bad, observation_root=root)
        assert "OBSERVATION_PATH_ESCAPE" in out["problems"], ref
        assert "OBSERVATION_NOT_FOUND" not in out["problems"], ref


def test_without_a_root_the_binding_stays_carried_only(tmp_path):
    rec = make(tmp_path)
    before = rec["observation_sha256"]
    # Rewrite the observation *and* strip the ref: a legacy caller that never
    # asked for a re-check must keep today's verdict.
    (tmp_path / "obs.json").write_text('{"ok": false, "drifted": true}',
                                       encoding="utf-8")
    assert ar.sha_file(tmp_path / "obs.json") != before
    out = verify(rec)
    assert out["ok"] is True, out["problems"]
    del rec["observation_ref"]
    rec["record_sha256"] = ar._record_digest(rec)
    assert verify(rec)["ok"] is True


def test_cli_verify_checks_the_observation_root(tmp_path):
    cases = tmp_path / "cases.tsv"
    cases.write_text("case_id\texpected\n" + "".join(
        f"{k}\t{v}\n" for k, v in EXPECTED.items()), encoding="utf-8")
    pol = tmp_path / "policy.json"
    pol.write_text(json.dumps(POLICY), encoding="utf-8")
    out = tmp_path / "rec.json"
    vout = tmp_path / "verify.json"
    obs = observation(tmp_path)
    assert ar.main(["make", "--cases", str(cases), "--case", "SRC04:T22",
                    "--subject", SUBJECT, "--tree", TREE,
                    "--observation", str(obs), "--observation-root",
                    str(tmp_path), "--procedure", "p", "--verdict", "PASS",
                    "--signer", "reviewer-01", "--out", str(out)]) == 0
    assert json.loads(out.read_text(encoding="utf-8"))["observation_ref"] == "obs.json"
    assert ar.main(["verify", "--record", str(out), "--cases", str(cases),
                    "--policy", str(pol), "--observation-root", str(tmp_path),
                    "--out", str(vout)]) == 0
    assert json.loads(vout.read_text(encoding="utf-8"))["ok"] is True
    (tmp_path / "obs.json").write_text('{"ok": tru3}', encoding="utf-8")
    assert ar.main(["verify", "--record", str(out), "--cases", str(cases),
                    "--policy", str(pol), "--observation-root", str(tmp_path),
                    "--out", str(vout)]) == 1
    assert "OBSERVATION_DIGEST_MISMATCH" in json.loads(
        vout.read_text(encoding="utf-8"))["problems"]


def test_under_root_refuses_absolute_refs_even_at_the_root(tmp_path):
    root = Path(tmp_path.anchor)
    assert ar._under_root(root, str(tmp_path / "x")) is None


def test_under_root_allows_contained_refs_at_the_root(tmp_path):
    root = Path(tmp_path.anchor)
    ref = tmp_path.relative_to(root).as_posix()
    assert ar._under_root(root, ref) == str((tmp_path).resolve())
