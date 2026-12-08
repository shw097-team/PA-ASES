"""Tests for the entry-document path binder."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import guide_check as gc

START = """# start
1. run:
   ```powershell
   .\\scripts\\start-poc0.ps1
   ```
2. open http://127.0.0.1:8765/
3. fallback: delivery/ROLLBACK.md
"""


def make(tmp_path, dist_has_script):
    delivery = tmp_path / "product/delivery"
    delivery.mkdir(parents=True)
    (delivery / "START-HERE.md").write_text(START, encoding="utf-8")
    (delivery / "USER-GUIDE.md").write_text("# guide\n", encoding="utf-8")
    (delivery / "ROLLBACK.md").write_text("# rollback\n", encoding="utf-8")
    (tmp_path / "product/scripts").mkdir(parents=True)
    (tmp_path / "product/scripts/start-poc0.ps1").write_text("# launcher\n",
                                                             encoding="utf-8")
    dist = tmp_path / "dist"
    (dist / "delivery").mkdir(parents=True)
    (dist / "delivery/START-HERE.md").write_text(START, encoding="utf-8")
    (dist / "delivery/USER-GUIDE.md").write_text("# guide\n", encoding="utf-8")
    (dist / "delivery/ROLLBACK.md").write_text("# rollback\n", encoding="utf-8")
    if dist_has_script:
        (dist / "scripts").mkdir(parents=True)
        (dist / "scripts/start-poc0.ps1").write_text("# launcher\n", encoding="utf-8")
    return delivery, tmp_path / "product", dist


def test_pass_when_dist_ships_launcher(tmp_path):
    delivery, product, dist = make(tmp_path, True)
    out = gc.evaluate(delivery, product, dist)
    assert out["verdict"] == "PASS", out["detail"]


def test_fail_when_dist_misses_launcher(tmp_path):
    delivery, product, dist = make(tmp_path, False)
    out = gc.evaluate(delivery, product, dist)
    assert out["checks"]["dist_has_scripts"] is False
    assert out["verdict"] == "FAIL"


def test_fail_when_doc_reference_missing(tmp_path):
    delivery, product, dist = make(tmp_path, True)
    (product / "delivery/ROLLBACK.md").unlink()
    out = gc.evaluate(delivery, product, dist)
    assert out["checks"]["product_has_referenced_docs"] is False


def test_fail_when_no_launcher_reference(tmp_path):
    delivery, product, dist = make(tmp_path, True)
    (delivery / "START-HERE.md").write_text("# nothing\n", encoding="utf-8")
    out = gc.evaluate(delivery, product, dist)
    assert out["checks"]["has_launcher_reference"] is False
