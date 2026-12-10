"""Legacy bundles stay readable; bundles predating scope/role are refused."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import legacy_probe as lp  # noqa: E402


def test_probe_records_both_directions(tmp_path):
    out = tmp_path / "legacy.json"
    assert lp.main(["--out", str(out)]) == 0
    doc = json.loads(out.read_text(encoding="utf-8"))
    cases = doc["cases"]
    assert cases["current_validates"]["ok"] is True
    assert cases["legacy_without_content_digest_validates"]["ok"] is True
    assert cases["legacy_has_no_stable_identity"] is True
    assert cases["without_scope_state"]["code"] == "MISSING_SCOPE_STATE"
    assert cases["member_without_role"]["code"] == "MISSING_MEMBER_ROLE"
    assert doc["verdict"] == "PASS"
