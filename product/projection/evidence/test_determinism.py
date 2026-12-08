"""R21: content-addressed identity for bundles and distributions."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pa_ases.bundle import build_bundle, compute_digest, validate_bundle
from pa_ases.compiler import revise
from pa_ases.deliver import build_dist
from pa_ases.util import PaAsesError, canonical_json, sha256_bytes

PACKS = {f"pack0{i}": f"# pack {i}\n" for i in range(1, 5)}
DAG = [{"task_id": "S01", "depends_on": "", "write_scope": "a", "expected": "x"}]


def make_bundle(out):
    return build_bundle(
        out, mission_id="M", revision="r1", base_ref="empty", target_ref="t",
        acceptance_ref="a", scope_ref="s", packs=PACKS, dag_rows=DAG,
        source_refs=[{"turn": "T1", "role": "explicit"}])


def test_compile_twice_same_digest(tmp_path):
    a = make_bundle(tmp_path / "a")
    b = make_bundle(tmp_path / "b")
    assert a["digest_scheme"] == "content-v2"
    assert a["bundle_digest"] == b["bundle_digest"]
    assert [(f["path"], f["sha256"]) for f in a["files"]] == \
           [(f["path"], f["sha256"]) for f in b["files"]]


def test_revise_twice_same_digest(tmp_path):
    base = tmp_path / "base"
    make_bundle(base)
    change = {"reason": "r", "affected_cases": ["X"], "revision": "r1+1",
              "source_refs": ["R"]}
    first = revise(base, change, tmp_path / "v1")
    second = revise(base, change, tmp_path / "v2")
    assert first["bundle"]["bundle_digest"] == second["bundle"]["bundle_digest"]
    assert (tmp_path / "v1/revision.json").read_bytes() == \
           (tmp_path / "v2/revision.json").read_bytes()
    assert validate_bundle(tmp_path / "v1")["bundle_digest"] == \
        first["bundle"]["bundle_digest"]


def test_legacy_bundle_still_validates(tmp_path):
    out = tmp_path / "legacy"
    make_bundle(out)
    doc = json.loads((out / "bundle.json").read_text(encoding="utf-8"))
    doc.pop("digest_scheme")
    legacy_payload = {k: v for k, v in doc.items() if k != "bundle_digest"}
    doc["bundle_digest"] = sha256_bytes(canonical_json(legacy_payload).encode())
    (out / "bundle.json").write_text(
        json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    assert validate_bundle(out)["bundle_digest"] == doc["bundle_digest"]


def test_unknown_scheme_rejected(tmp_path):
    out = tmp_path / "bad"
    make_bundle(out)
    doc = json.loads((out / "bundle.json").read_text(encoding="utf-8"))
    doc["digest_scheme"] = "content-v9"
    (out / "bundle.json").write_text(json.dumps(doc), encoding="utf-8")
    with pytest.raises(PaAsesError):
        validate_bundle(out)


def test_tampered_member_still_rejected(tmp_path):
    out = tmp_path / "tamper"
    make_bundle(out)
    (out / "packs/01-intent-outcomes.md").write_text("changed\n", encoding="utf-8")
    with pytest.raises(PaAsesError):
        validate_bundle(out)


def test_dist_twice_same_digest(tmp_path):
    product = Path(__file__).resolve().parents[1]
    first = build_dist(product, tmp_path / "d1")
    second = build_dist(product, tmp_path / "d2")
    assert first["digest_scheme"] == "content-v2"
    assert first["dist_digest"] == second["dist_digest"]


def test_compute_digest_ignores_created_at(tmp_path):
    out = tmp_path / "t"
    doc = make_bundle(out)
    other = dict(doc, created_at="2030-01-01T00:00:00+0000")
    assert compute_digest(doc) == compute_digest(other)
