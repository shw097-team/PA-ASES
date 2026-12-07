import json
import tempfile
from pathlib import Path

from pa_ases.assure import consume, run_exact_set, tree_digest
from pa_ases.util import sha256_file

t = Path(tempfile.mkdtemp())
s = t / "s"
s.mkdir()
(s / "f").write_text("x")
r = run_exact_set(exact_ids=["A"], runners={"A": lambda: {"ok": 1}}, oracle={"A": "x"},
                  subject_dir=s, out_dir=t / "out", raw_dir=t / "out" / "raw", scope="x")
p = t / "out" / ("receipt-" + r["run_id"] + ".json")
rec = json.loads(p.read_text(encoding="utf-8"))
raw = t / "out" / rec["cases"][0]["raw_ref"]
print("rec sha", rec["cases"][0]["raw_sha256"][:12])
print("file sha", sha256_file(raw)[:12])
doc = json.loads(raw.read_text(encoding="utf-8"))
print("obs equal", doc["observed"] == rec["cases"][0]["observed"])
print("raw_ref", rec["cases"][0]["raw_ref"], "exists", raw.is_file())
print(consume(p, expected_exact=["A"], expected_subject_digest=tree_digest(s), oracle={"A": "x"}))
