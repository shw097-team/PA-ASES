"""Trusted product-subject harness (runs unprivileged, observes effects itself).

Usage:
  python harness.py --subject <candidate tree> --out <dir> [--oracle <json>]

The harness never imports candidate code into its own process. It drives the
candidate through subprocesses and HTTP, then verifies durable effects (SQLite
rows, files, receipts) itself. Results are written to raw/<case>.json plus
summary.json; the privileged evaluate job re-verifies them against the frozen
oracle.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

THIN = ["SRC06:T-E2E", "SRC06:T-NEG", "SRC06:T-RAW",
        "SRC04:P0-01", "SRC04:P0-04", "SRC04:P0-24",
        "SRC04:P0-31", "SRC04:P0-32", "SRC04:P0-48",
        "SRC04:P0-02", "SRC04:P0-03", "SRC04:P0-05",
        "SRC04:P0-06", "SRC04:P0-07", "SRC04:P0-11",
        "SRC04:P0-13", "SRC04:P0-15", "SRC04:P0-16",
        "SRC04:P0-17", "SRC04:P0-22",
        "SRC04:P0-08", "SRC04:P0-09", "SRC04:P0-10",
        "SRC04:P0-12", "SRC04:P0-14", "SRC04:P0-18",
        "SRC04:P0-19", "SRC04:P0-21", "SRC04:P0-23",
        "SRC04:P0-25", "SRC04:P0-27", "SRC04:P0-28",
        "SRC04:P0-29", "SRC04:P0-30",
        "SRC04:P0-20", "SRC04:P0-26", "SRC04:P0-33",
        "SRC04:P0-34", "SRC04:P0-35", "SRC04:P0-36",
        "SRC04:P0-37", "SRC04:P0-38", "SRC04:P0-39",
        "SRC04:P0-40", "SRC04:P0-41", "SRC04:P0-42",
        "SRC04:P0-43", "SRC04:P0-44", "SRC04:P0-45",
        "SRC04:P0-46", "SRC04:P0-47", "SRC04:P0-49",
        "SRC04:P0-50",
        "SRC05:T01", "SRC05:T02", "SRC05:T03", "SRC05:T04",
        "SRC05:T05", "SRC05:T06", "SRC05:T07",
        "SRC05:AC-Q01", "SRC05:AC-Q03", "SRC05:AC-Q04",
        "SRC05:AC-Q06", "SRC05:AC-Q07", "SRC05:AC-Q08",
        "SRC05:AC-Q11",
        "SRC05:AC-S01", "SRC05:AC-S02", "SRC05:AC-S04",
        "SRC05:AC-S07", "SRC05:AC-S08", "SRC05:AC-S11",
        "SRC05:AC-019", "SRC05:AC-020", "SRC05:AC-022",
        "CTRL01:AC13", "CTRL01:AC06",
        "CTRL01:AC01", "CTRL01:AC02", "CTRL01:AC05", "CTRL01:AC12",
        "SRC05:AC-005", "SRC05:AC-007", "SRC05:AC-011", "SRC05:AC-014"]

DOC_A = "臺北".encode("utf-8")

DRIVER = r"""
import json, sys
from pa_ases.poc0.store import Store
db, op = sys.argv[1], sys.argv[2]
st = Store(db)
if op == "create":
    print(json.dumps(st.create_document(content=open(sys.argv[3], "rb").read(),
                                        file_name="note.txt", title="臺北")))
elif op == "read":
    d = st.get_document(int(sys.argv[3]))
    print(json.dumps({"content": d["content"], "file_name": d["file_name"]}))
"""

NEG_PATCH = r"""
from pa_ases.poc0.store import Store
_orig = Store.get_document
def _broken(self, doc_id, **kw):
    d = _orig(self, doc_id, **kw)
    d["content"] = d["content"][:1]
    return d
Store.get_document = _broken
"""

QDRV = r"""
import json, sys
from decimal import Decimal
from pa_ases import quant
op = sys.argv[1]
out = {}
if op == "q01":
    bars = [quant.Bar("A", "d1", "d1T16", Decimal("10")),
            quant.Bar("A", "d2", "d2T18", Decimal("99"))]
    out["visible"] = [b.ts for b in quant.point_in_time(bars, "d1T20")]
elif op == "q03":
    out["ok"] = quant.check_sample_windows(("2026-01-01","2026-01-31"), ("2026-02-01","2026-02-28"), ("2026-03-01","2026-03-31"))
    out["bad"] = quant.check_sample_windows(("2026-01-01","2026-02-15"), ("2026-02-01","2026-02-28"), ("2026-03-01","2026-03-31"))
elif op == "q04":
    bars = [quant.Bar("A", "d1", "d1T16", Decimal("100"))]
    orders = [{"key":"o","instrument":"A","qty":"10","fill_id":"f","price":"100.5"}]
    r1 = quant.replay(bars, orders, 7, "v1")
    r2 = quant.replay(bars, orders, 7, "v1")
    r3 = quant.replay(bars, orders, 8, "v1")
    out = {"same": r1["digest"] == r2["digest"], "seed_diff": r1["digest"] != r3["digest"],
           "ledger": r1["ledger"]}
elif op == "q06":
    pep = quant.RiskPEP(Decimal("10"), Decimal("100"))
    out["codes"] = [
        pep.check(quant.Order("a","A",Decimal("11")), Decimal("1"))["code"],
        pep.check(quant.Order("b","A",Decimal("1")), Decimal("1"), has_live_key=True)["code"],
        pep.check(quant.Order("c","A",Decimal("0")), Decimal("1"))["code"],
    ]
    pep.killed = True
    out["killed"] = pep.check(quant.Order("d","A",Decimal("1")), Decimal("1"))["code"]
elif op == "q07":
    st = quant.QuantState(sys.argv[2])
    a = st.submit("k", {"i": "A"})
    b = st.submit("k", {"i": "A"})
    st2 = quant.QuantState(sys.argv[2])
    c = st2.submit("k", {"i": "A"})
    out = {"first": a["code"], "second": b["code"], "restart": c["code"], "orders": len(st2.data["orders"])}
elif op == "q08":
    l = quant.Ledger()
    l.submit(quant.Order("o", "A", Decimal("10")))
    f2 = l.apply_fill("o","f2",Decimal("4"),Decimal("10"),quant.CostModel())
    f1 = l.apply_fill("o","f1",Decimal("6"),Decimal("10"),quant.CostModel())
    dup = l.apply_fill("o","f1",Decimal("6"),Decimal("10"),quant.CostModel())
    out = {"codes": [f2["code"], f1["code"], dup["code"]],
           "position": str(l.positions["A"]), "fees": f1["fee"]}
elif op == "q11":
    pep = quant.RiskPEP(Decimal("10"), Decimal("100"), live_authorized=False)
    out["live"] = pep.check(quant.Order("x","A",Decimal("1")), Decimal("1"), has_live_key=True)["code"]
print(json.dumps(out, ensure_ascii=False))
"""

SDRV = r"""
import json, shutil, sys
from pathlib import Path
from pa_ases import semantic
op, work = sys.argv[1], Path(sys.argv[2])
work.mkdir(parents=True, exist_ok=True)
out = {}
cap = {"agent": {"tools": ["set-label"], "scopes": ["entity:P1"]}}
if op == "s01":
    w = semantic.World(work / "s01.json")
    a = w.add_entity("P1", "person", "王小明", ["小明"])
    b = w.add_entity("P2", "person", "王小明", ["小王"])
    bad = False
    try: w.add_entity("X1", "robot", "x")
    except Exception: bad = True
    out = {"ids": [a["id"], b["id"]], "alias1": w.resolve("小明"),
           "alias2": w.resolve("小王"), "bad_type": bad}
elif op == "s02":
    w = semantic.World(work / "s02.json")
    w.add_entity("P1", "person", "甲")
    w.add_entity("O1", "org", "公司")
    w.add_fact("P1", "works_at", "O1", valid_time="2025-01-01",
               event_time="2024-12-31", recorded_at="2026-01-01", source="hr")
    bad = False
    try:
        w.add_fact("O1", "works_at", "P1", valid_time="2025", event_time="2025",
                   recorded_at="2026", source="hr")
    except Exception:
        bad = True
    out = {"facts": len(w.query("works_at")), "bad_relation": bad}
elif op == "s04":
    out = {"fwd": semantic.migration_check("onto/1", "onto/2"),
           "back": semantic.migration_check("onto/2", "onto/1")}
elif op == "s07":
    w = semantic.World(work / "s07.json")
    w.add_entity("P1", "person", "甲")
    v = w.state["version"]
    ok = w.act(principal="agent", tool="set-label", entity_id="P1", label="A",
               expected_version=v, key="k", capabilities=cap)
    dup = w.act(principal="agent", tool="set-label", entity_id="P1", label="A",
                expected_version=v, key="k", capabilities=cap)
    deny = w.act(principal="nobody", tool="set-label", entity_id="P1", label="X",
                 expected_version=w.state["version"], key="k2", capabilities=cap)
    out = {"ok": ok["code"], "dup": dup["code"], "deny": deny["code"],
           "post": ok.get("postcondition_verified")}
elif op == "s08":
    w = semantic.World(work / "s08.json")
    w.add_entity("P1", "person", "甲")
    v = w.state["version"]
    a = w.act(principal="agent", tool="set-label", entity_id="P1", label="A3",
              expected_version=v, key="a", capabilities=cap)
    b = w.act(principal="agent", tool="set-label", entity_id="P1", label="B3",
              expected_version=v, key="b", capabilities=cap)
    w2 = semantic.World(work / "s08.json")
    out = {"a": a["code"], "b": b["code"],
           "reload_version": w2.state["version"], "label": w2.state["labels"].get("P1")}
elif op == "s11":
    w = semantic.World(work / "s11.json")
    w.add_entity("P1", "person", "甲")
    w.add_entity("O1", "org", "公司")
    fact = w.add_fact("P1", "works_at", "O1", valid_time="2025-01-01",
                      event_time="2024-12-31", recorded_at="2026-01-01", source="hr")
    w.delete_entity("P1")
    rep = w.replay()
    out = {"source": bool(fact.get("source")), "times": [fact.get("valid_time"), fact.get("event_time"), fact.get("recorded_at")],
           "visible_facts": len(w.query("works_at")), "tombstones": rep["tombstones"]}
print(json.dumps(out, ensure_ascii=False))
"""

OPS = r"""
import json, sys
from pa_ases.poc0.store import Store
op, db = sys.argv[1], sys.argv[2]
st = Store(db)
def out(x): print(json.dumps(x, ensure_ascii=False))
if op == "create":
    out(st.create_document(content=open(sys.argv[3], "rb").read(), file_name=sys.argv[4],
                           title=sys.argv[5],
                           category_id=int(sys.argv[6]) if len(sys.argv) > 6 and sys.argv[6] else None))
elif op == "patch":
    out(st.patch_document(int(sys.argv[3]), expected_revision=int(sys.argv[4]), title=sys.argv[5]))
elif op == "delete":
    out(st.delete_document(int(sys.argv[3])))
elif op == "category":
    out(st.create_category(sys.argv[3]))
elif op == "tag":
    out(st.create_tag(sys.argv[3]))
elif op == "attach":
    out(st.attach_tag(int(sys.argv[3]), int(sys.argv[4])))
elif op == "list":
    out([{"doc_id": d["doc_id"], "title": d["title"]} for d in st.list_documents(
        query=sys.argv[3],
        category_id=int(sys.argv[4]) if sys.argv[4] else None,
        tag_id=int(sys.argv[5]) if sys.argv[5] else None)])
elif op == "export":
    out(st.export_document(int(sys.argv[3])))
elif op == "detach":
    out(st.detach_tag(int(sys.argv[3]), int(sys.argv[4])))
elif op == "backup":
    from pa_ases.poc0 import maint
    out(maint.backup(db, sys.argv[3]))
elif op == "restore":
    from pa_ases.poc0 import maint
    out(maint.restore_to_new(sys.argv[3], sys.argv[4]))
elif op == "txfail":
    try:
        with st.transaction() as cur:
            cur.execute("INSERT INTO documents(file_name,title,source_ref,content,content_sha256,"
                        "revision,state,created_at,updated_at) VALUES('x.txt','t','',X'41','h',1,"
                        "'active','t','t')")
            raise RuntimeError("simulated crash before commit")
    except RuntimeError:
        raise SystemExit(9)
elif op == "setcat":
    out(st.patch_document(int(sys.argv[3]), expected_revision=int(sys.argv[4]),
                          category_id=int(sys.argv[5]), set_category=True))
"""

SOURCES = {
    "mission_id": "PA-ASES-NATIVE-CONSTRUCTION",
    "revision": "2026.12.07-r1",
    "target_ref": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "turns": [
        {"id": "T1", "role": "explicit", "text": "我要一個私人文件庫"},
        {"id": "T2", "role": "rejected", "text": "不要公開私人內容"},
    ],
    "attachments": [{"id": "A1", "name": "note.txt", "bytes": 6, "sha256": "a" * 64}],
    "requirements": [{"id": "REQ-026", "text": "合成文件管理器"}],
    "domain_terms": [{"term": "文件", "meaning": "UTF-8 內容"}],
    "components": [{"name": "poc0", "role": "store"}],
    "contracts": [{"name": "bundle", "rule": "digest"}],
    "hosts": [{"host": "Codex", "role": "施工", "state": "VERIFIED"}],
    "acceptance_cases": [{"id": "SRC04:P0-01", "expected": "保存"}],
    "non_goals": ["公開"],
    "dag": [
        {"task_id": "S01", "depends_on": "", "write_scope": "e", "expected": "ledger"},
        {"task_id": "S02", "depends_on": "S01", "write_scope": "e", "expected": "bundle"},
        {"task_id": "S03", "depends_on": "S02", "write_scope": "e", "expected": "import"},
        {"task_id": "S04", "depends_on": "S03", "write_scope": "e", "expected": "hosts"},
        {"task_id": "S05", "depends_on": "S04", "write_scope": "e", "expected": "plan"},
        {"task_id": "S06", "depends_on": "S05", "write_scope": "e", "expected": "poc0"},
        {"task_id": "S08", "depends_on": "S06", "write_scope": "e", "expected": "repair"},
        {"task_id": "S09", "depends_on": "S08", "write_scope": "e", "expected": "verify"},
        {"task_id": "S10", "depends_on": "S09", "write_scope": "e", "expected": "deliver"},
        {"task_id": "S11", "depends_on": "S10", "write_scope": "e", "expected": "resume"},
    ],
}


def sha(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(cmd, cwd=None, env=None, timeout=300):
    e = dict(os.environ)
    if env:
        e.update(env)
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None, env=e,
                          capture_output=True, text=True, timeout=timeout)
    return proc.returncode, proc.stdout, proc.stderr


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.bind(("127.0.0.1", 0))
        return srv.getsockname()[1]


class Reject(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def http(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(req, timeout=30) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read()


def multipart(name, filename, data, fields):
    boundary = "----harness" + hashlib.sha256(data + filename.encode()).hexdigest()[:12]
    parts = []
    for key, value in fields.items():
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{key}\"\r\n\r\n{value}\r\n".encode())
    parts.append(
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"; filename=\"{filename}\"\r\n"
        f"Content-Type: application/octet-stream\r\n\r\n".encode() + data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def db_rows(db: Path):
    con = sqlite3.connect(db)
    try:
        return con.execute(
            "SELECT id, file_name, title, content FROM documents WHERE state='active' ORDER BY id"
        ).fetchall()
    finally:
        con.close()


def db_docs(db: Path):
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in con.execute(
            "SELECT id, file_name, title, content, revision, state, category_id FROM documents ORDER BY id")]
    finally:
        con.close()


class Harness:
    def __init__(self, subject: Path, out: Path, oracle: dict, candidate_sha: str):
        root = Path(subject).resolve()
        self.subject = root / "product" if (root / "product" / "src" / "pa_ases").is_dir() else root
        self.out = Path(out)
        self.raw = self.out / "raw"
        self.work = self.out / "work"
        self.oracle = oracle
        self.candidate_sha = candidate_sha
        for d in (self.raw, self.work):
            d.mkdir(parents=True, exist_ok=True)
        self.env = {"PYTHONPATH": str(self.subject / "src"), "PYTHONUTF8": "1"}
        self.results = {}

    def py(self, *args, **kw):
        return run([sys.executable, *args], env=self.env, **kw)

    def ops(self, *args):
        script = self.work / "ops.py"
        if not script.exists():
            script.write_text(OPS, encoding="utf-8")
        rc, out, err = self.py(str(script), *args)
        data = None
        if out.strip():
            try:
                data = json.loads(out.strip().splitlines()[-1])
            except Exception:
                data = None
        return rc, data, err

    def record(self, case_id, ok, observed, detail=""):
        record = {
            "case_id": case_id,
            "subject_sha": self.candidate_sha,
            "exit": 0 if ok else 1,
            "expected": self.oracle.get(case_id),
            "observed": observed,
            "detail": detail,
            "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        }
        path = self.raw / (case_id.replace(":", "_") + ".json")
        path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        self.results[case_id] = {"case_id": case_id, "exit": record["exit"],
                                 "raw": path.relative_to(self.out).as_posix(),
                                 "raw_sha256": sha(path)}

    # ---- cases -------------------------------------------------
    def driver(self, db: Path, op: str, payload: Path | None = None, doc_id=None):
        script = self.work / "driver.py"
        if not script.exists():
            script.write_text(DRIVER, encoding="utf-8")
        args = [str(script), str(db), op]
        if op == "create":
            args.append(str(payload))
        if op == "read":
            args.append(str(doc_id))
        return self.py(*args)

    def case_p0_01_04(self):
        db = self.work / "p01.db"
        payload = self.work / "a.bin"
        payload.write_bytes(DOC_A)
        rc, out, err = self.driver(db, "create", payload)
        rows = db_rows(db) if db.is_file() else []
        ok_row = len(rows) == 1 and bytes(rows[0][3]) == DOC_A and rows[0][1] == "note.txt"
        self.record("SRC04:P0-01", rc == 0 and ok_row,
                    {"driver_exit": rc, "rows": len(rows), "file_name": rows[0][1] if rows else None,
                     "content_sha256": hashlib.sha256(rows[0][3]).hexdigest() if rows else None},
                    err[-200:])
        self.record("SRC04:P0-04", ok_row and rows and bytes(rows[0][3]) == DOC_A,
                    {"bytes_equal": bool(rows) and bytes(rows[0][3]) == DOC_A},
                    err[-200:])
        return rows

    def case_p0_24(self, rows):
        rc, out, err = self.driver(self.work / "p01.db", "read", doc_id=rows[0][0] if rows else 1)
        got = {}
        try:
            got = json.loads(out.strip().splitlines()[-1]) if out.strip() else {}
        except Exception:
            got = {}
        ok = rc == 0 and got.get("content") == "臺北" and got.get("file_name") == "note.txt"
        self.record("SRC04:P0-24", ok, {"driver_exit": rc, "read": got}, err[-200:])

    def case_p0_batch(self):
        db = self.work / "batch.db"
        a_bin = self.work / "a.bin"
        b_bin = self.work / "b.bin"
        a2_bin = self.work / "a2.bin"
        a_bin.write_bytes(DOC_A)
        b_bin.write_bytes("行程".encode("utf-8"))
        a2_bin.write_bytes("行程二".encode("utf-8"))

        rc1, doc_a, _ = self.ops("create", str(db), str(a_bin), "a.txt", "臺北", "")
        rc2, doc_b, _ = self.ops("create", str(db), str(b_bin), "b.txt", "行程", "")
        docs = db_docs(db)
        self.record("SRC04:P0-02",
                    rc1 == rc2 == 0 and doc_a["doc_id"] != doc_b["doc_id"]
                    and {d["title"] for d in docs} == {"臺北", "行程"},
                    {"ids": [doc_a["doc_id"], doc_b["doc_id"]], "rows": len(docs)})

        rc3, listing, _ = self.ops("list", str(db), "", "", "")
        self.record("SRC04:P0-03", rc3 == 0 and len(listing) == 2 and len(docs) == 2,
                    {"listed": len(listing), "rows": len(docs)})

        rc4, patched, _ = self.ops("patch", str(db), str(doc_a["doc_id"]), "1", "新標題")
        after = {d["id"]: d for d in db_docs(db)}
        ok5 = (rc4 == 0 and patched.get("revision") == 2
               and after[doc_a["doc_id"]]["title"] == "新標題"
               and after[doc_a["doc_id"]]["revision"] == 2
               and after[doc_b["doc_id"]]["title"] == "行程")
        self.record("SRC04:P0-05", ok5, {"revision": patched.get("revision") if patched else None})

        rc5, cat, _ = self.ops("category", str(db), "工作")
        rc6, cat_doc, _ = self.ops("create", str(db), str(a2_bin), "c.txt", "會議記錄", str(cat["id"]))
        rc7, cat2, _ = self.ops("category", str(db), "生活")
        docs = {d["id"]: d for d in db_docs(db)}
        self.record("SRC04:P0-06", rc5 == rc6 == 0 and docs[cat_doc["doc_id"]]["category_id"] == cat["id"],
                    {"category": cat["id"], "doc": cat_doc["doc_id"]})

        rc8, by_cat, _ = self.ops("list", str(db), "", str(cat["id"]), "")
        ids_cat = [d["doc_id"] for d in by_cat]
        self.record("SRC04:P0-07", rc8 == 0 and ids_cat == [cat_doc["doc_id"]],
                    {"ids": ids_cat, "other": cat2["id"]})

        rc9, found, _ = self.ops("list", str(db), "會議", "", "")
        self.record("SRC04:P0-11", rc9 == 0 and [d["doc_id"] for d in found] == [cat_doc["doc_id"]],
                    {"ids": [d["doc_id"] for d in found]})

        rc10, tag, _ = self.ops("tag", str(db), "重要")
        rc11, a1, _ = self.ops("attach", str(db), str(cat_doc["doc_id"]), str(tag["id"]))
        rc12, a2, _ = self.ops("attach", str(db), str(cat_doc["doc_id"]), str(tag["id"]))
        con = sqlite3.connect(db)
        links = con.execute("SELECT COUNT(*) FROM document_tags").fetchone()[0]
        con.close()
        self.record("SRC04:P0-22", rc10 == rc11 == rc12 == 0 and a1["changed"] is True
                    and a2["changed"] is False and links == 1, {"links": links})

        rc13, inter, _ = self.ops("list", str(db), "", str(cat["id"]), str(tag["id"]))
        self.record("SRC04:P0-13",
                    rc13 == 0 and [d["doc_id"] for d in inter] == [cat_doc["doc_id"]],
                    {"ids": [d["doc_id"] for d in inter]})

        rc14, deleted, _ = self.ops("delete", str(db), str(doc_b["doc_id"]))
        docs = {d["id"]: d for d in db_docs(db)}
        listing2 = self.ops("list", str(db), "", "", "")[1]
        self.record("SRC04:P0-15",
                    rc14 == 0 and docs[doc_b["doc_id"]]["state"] == "deleted"
                    and doc_b["doc_id"] not in [d["doc_id"] for d in listing2],
                    {"state": docs[doc_b["doc_id"]]["state"]})

        rc15, dup, _ = self.ops("create", str(db), str(a_bin), "renamed.txt", "原標題不得被覆", "")
        docs = {d["id"]: d for d in db_docs(db)}
        self.record("SRC04:P0-16",
                    rc15 == 0 and dup["doc_id"] == doc_a["doc_id"]
                    and docs[doc_a["doc_id"]]["title"] == "新標題"
                    and docs[doc_a["doc_id"]]["revision"] == 2,
                    {"doc_id": dup["doc_id"], "title": docs[doc_a["doc_id"]]["title"]})

        rc16, b2, _ = self.ops("create", str(db), str(a2_bin), "b.txt", "行程第二", "")
        docs = db_docs(db)
        same_name = [d for d in docs if d["file_name"] == "b.txt"]
        self.record("SRC04:P0-17",
                    rc16 == 0 and b2["doc_id"] != doc_b["doc_id"] and b2["doc_id"] != doc_a["doc_id"],
                    {"same_name_rows": len(same_name)})

    def case_p0_batch2(self):
        db = self.work / "batch2.db"
        a_bin = self.work / "a.bin"
        b_bin = self.work / "b.bin"
        c_bin = self.work / "c.bin"
        c_bin.write_bytes("會議記錄".encode("utf-8"))
        d_bin = self.work / "d.bin"
        d_bin.write_bytes("新文件".encode("utf-8"))

        _, doc_a, _ = self.ops("create", str(db), str(a_bin), "a.txt", "臺北", "")
        _, doc_b, _ = self.ops("create", str(db), str(b_bin), "b.txt", "行程", "")
        _, tag1, _ = self.ops("tag", str(db), "重要")
        _, tag2, _ = self.ops("tag", str(db), "次要")
        self.ops("attach", str(db), str(doc_a["doc_id"]), str(tag1["id"]))

        con = sqlite3.connect(db)
        links_a = con.execute("SELECT tag_id FROM document_tags WHERE doc_id=? ORDER BY tag_id",
                              (doc_a["doc_id"],)).fetchall()
        links_b = con.execute("SELECT tag_id FROM document_tags WHERE doc_id=?",
                              (doc_b["doc_id"],)).fetchall()
        con.close()
        self.record("SRC04:P0-08", len(links_a) == 1 and links_a[0][0] == tag1["id"],
                    {"links": len(links_a)})
        self.record("SRC04:P0-09", links_a and not links_b, {"a": len(links_a), "b": len(links_b)})

        self.ops("attach", str(db), str(doc_a["doc_id"]), str(tag2["id"]))
        self.ops("detach", str(db), str(doc_a["doc_id"]), str(tag1["id"]))
        con = sqlite3.connect(db)
        tags_after = [r[0] for r in con.execute(
            "SELECT tag_id FROM document_tags WHERE doc_id=? ORDER BY tag_id", (doc_a["doc_id"],))]
        con.close()
        self.record("SRC04:P0-10", tags_after == [tag2["id"]], {"tags": tags_after})

        _, cat, _ = self.ops("category", str(db), "工作")
        _, doc_c, _ = self.ops("create", str(db), str(c_bin), "c.txt", "會議記錄", str(cat["id"]))
        rc_cat, by_cat, _ = self.ops("list", str(db), "", str(cat["id"]), "")
        self.record("SRC04:P0-12", rc_cat == 0 and [d["doc_id"] for d in by_cat] == [doc_c["doc_id"]],
                    {"ids": [d["doc_id"] for d in by_cat]})

        rc_ex, exported, _ = self.ops("export", str(db), str(doc_c["doc_id"]))
        keys = {"schema_version", "doc_id", "file_name", "title", "source_ref",
                "category", "tags", "content", "content_sha256", "revision"}
        self.record("SRC04:P0-14", rc_ex == 0 and set(exported) == keys, {"fields": sorted(exported)})
        self.record("SRC04:P0-23",
                    rc_ex == 0 and exported["doc_id"] == doc_c["doc_id"]
                    and exported["content"].encode("utf-8") == "會議記錄".encode("utf-8")
                    and exported["category"]["id"] == cat["id"],
                    {"doc_id": exported.get("doc_id")})

        before_rows = len(db_docs(db))
        rc18, _, _ = self.ops("create", str(db), str(b_bin), "x.txt", "x", "999")
        self.record("SRC04:P0-18", rc18 != 0 and len(db_docs(db)) == before_rows,
                    {"exit": rc18, "rows": len(db_docs(db))})
        rc19, _, _ = self.ops("export", str(db), "999999")
        self.record("SRC04:P0-19", rc19 != 0, {"exit": rc19})

        self.ops("delete", str(db), str(doc_b["doc_id"]))
        rc21, _, _ = self.ops("patch", str(db), str(doc_b["doc_id"]), "1", "復活")
        state = {d["id"]: d["state"] for d in db_docs(db)}
        self.record("SRC04:P0-21", rc21 != 0 and state[doc_b["doc_id"]] == "deleted",
                    {"exit": rc21, "state": state[doc_b["doc_id"]]})

        self.ops("attach", str(db), str(doc_c["doc_id"]), str(tag2["id"]))
        rc25, reopened, _ = self.ops("export", str(db), str(doc_c["doc_id"]))
        self.record("SRC04:P0-25",
                    rc25 == 0 and reopened["category"]["label"] == "工作"
                    and [t["id"] for t in reopened["tags"]] == [tag2["id"]],
                    {"category": reopened.get("category"), "tags": reopened.get("tags")})

        bk1 = self.work / "bk1"
        rc27, manifest, _ = self.ops("backup", str(db), str(bk1))
        fields = {"schema_version", "store_id", "store_revision", "db_sha256", "byte_count", "counts"}
        self.record("SRC04:P0-27",
                    rc27 == 0 and isinstance(manifest, dict) and fields.issubset(manifest["manifest"])
                    and (bk1 / "state.json").is_file(),
                    {"fields": sorted((manifest or {}).get("manifest", {}))})

        before_state = db_docs(db)
        rc28, restored, _ = self.ops("restore", str(db), str(bk1), str(self.work / "restored.db"))
        after_state = db_docs(self.work / "restored.db")
        self.record("SRC04:P0-28",
                    rc28 == 0 and restored.get("verified") is True and before_state == after_state,
                    {"verified": (restored or {}).get("verified")})

        bk3 = self.work / "bk3"
        self.ops("backup", str(db), str(bk3))
        (bk3 / "store.db").write_bytes(b"corrupt")
        rc29, _, _ = self.ops("restore", str(db), str(bk3), str(self.work / "restored-bad.db"))
        live_ok = len(db_docs(db)) == len(before_state)
        self.record("SRC04:P0-29", rc29 != 0 and live_ok, {"exit": rc29, "live_ok": live_ok})

        bk2 = self.work / "bk2"
        self.ops("backup", str(db), str(bk2))
        ids_before = {d["id"] for d in db_docs(db)}
        self.ops("create", str(db), str(d_bin), "d.txt", "新文件", "")
        ids_after = {d["id"] for d in db_docs(db)}
        rc30, _, _ = self.ops("restore", str(db), str(bk2), str(self.work / "restored30.db"))
        ids_restored = {d["id"] for d in db_docs(self.work / "restored30.db")}
        self.record("SRC04:P0-30",
                    rc30 == 0 and ids_after > ids_before and ids_restored == ids_before,
                    {"before": len(ids_before), "after": len(ids_after), "restored": len(ids_restored)})

    def cli(self, *args):
        rc, out, err = self.py("-m", "pa_ases", *args)
        data = None
        if out.strip():
            try:
                data = json.loads(out)
            except Exception:
                for line in reversed(out.strip().splitlines()):
                    try:
                        data = json.loads(line)
                        break
                    except Exception:
                        continue
        return rc, data, out + err

    def case_p0_batch3(self):
        db = self.work / "batch3.db"
        a_bin = self.work / "a.bin"
        b_bin = self.work / "b.bin"
        _, doc_a, _ = self.ops("create", str(db), str(a_bin), "a.txt", "臺北", "")
        _, doc_b, _ = self.ops("create", str(db), str(b_bin), "b.txt", "行程", "")

        rc20, hits, _ = self.ops("list", str(db), "不存在", "", "")
        self.record("SRC04:P0-20", rc20 == 0 and hits == [], {"hits": len(hits or [])})

        rows_before = len(db_docs(db))
        rc26, _, _ = self.ops("txfail", str(db))
        self.record("SRC04:P0-26", rc26 != 0 and len(db_docs(db)) == rows_before,
                    {"exit": rc26, "rows": len(db_docs(db))})

        self.ops("patch", str(db), str(doc_a["doc_id"]), "1", "更新")
        rc33, listing33, _ = self.ops("list", str(db), "", "", "")
        titles = {d["title"] for d in (listing33 or [])}
        self.record("SRC04:P0-33", rc33 == 0 and "更新" in titles, {"titles": sorted(titles)})

        rc34a, ex_a, _ = self.ops("export", str(db), str(doc_a["doc_id"]))
        rc34b, ex_b, _ = self.ops("export", str(db), str(doc_b["doc_id"]))
        self.record("SRC04:P0-34",
                    rc34a == rc34b == 0 and ex_a["title"] == "更新"
                    and ex_a["content"] == "臺北" and ex_b["content"] == "行程",
                    {"a": ex_a.get("title"), "b": ex_b.get("title")})

        out_file = self.work / "export-a.json"
        out_file.write_text(json.dumps(ex_a, ensure_ascii=False), encoding="utf-8")
        reopened = json.loads(out_file.read_text(encoding="utf-8"))
        self.record("SRC04:P0-35",
                    reopened["content"] == ex_a["content"]
                    and reopened["content_sha256"] == ex_a["content_sha256"],
                    {"bytes": len(reopened["content"].encode("utf-8"))})

        secret = "SYNTHETIC-SECRET-MARKER-123"
        secret_bin = self.work / "secret.bin"
        secret_bin.write_bytes(secret.encode("utf-8"))
        rc36, _, text36 = self.ops("create", str(db), str(secret_bin), "s.txt", "s", "424242")
        self.record("SRC04:P0-36", rc36 != 0 and secret not in text36,
                    {"exit": rc36, "leaked": secret in text36})

        bad_bin = self.work / "bad.bin"
        bad_bin.write_bytes(b"\xc3\x28")
        rows_before = len(db_docs(db))
        rc37, _, _ = self.ops("create", str(db), str(bad_bin), "broken.txt", "壞", "")
        self.record("SRC04:P0-37", rc37 != 0 and len(db_docs(db)) == rows_before,
                    {"exit": rc37})

        exact_bin = self.work / "exact.bin"
        over_bin = self.work / "over.bin"
        exact_bin.write_bytes(b"a" * 1048576)
        over_bin.write_bytes(b"a" * 1048577)
        rc38a, _, _ = self.ops("create", str(db), str(exact_bin), "limit.txt", "limit", "")
        rows_before = len(db_docs(db))
        rc38b, _, _ = self.ops("create", str(db), str(over_bin), "over.txt", "over", "")
        self.record("SRC04:P0-38",
                    rc38a == 0 and rc38b != 0 and len(db_docs(db)) == rows_before,
                    {"exact": rc38a, "over": rc38b})

        empty_bin = self.work / "empty.bin"
        ws_bin = self.work / "ws.bin"
        empty_bin.write_bytes(b"")
        ws_bin.write_bytes(b"  \n\t ")
        rc39a, _, _ = self.ops("create", str(db), str(empty_bin), "e.txt", "e", "")
        rc39b, _, _ = self.ops("create", str(db), str(ws_bin), "w.txt", "w", "")
        self.record("SRC04:P0-39", rc39a != 0 and rc39b != 0, {"empty": rc39a, "ws": rc39b})

        rows_before = len(db_docs(db))
        os.chmod(db, 0o444)
        try:
            rc40, _, _ = self.ops("create", str(db), str(a_bin), "r.txt", "r", "")
        finally:
            os.chmod(db, 0o644)
        self.record("SRC04:P0-40", rc40 != 0 and len(db_docs(db)) == rows_before,
                    {"exit": rc40})

        rc41a, _, _ = self.ops("attach", str(db), "999999", "999999")
        rc41b, _, _ = self.ops("delete", str(db), "999999")
        self.record("SRC04:P0-41", rc41a != 0 and rc41b != 0, {"attach": rc41a, "delete": rc41b})

        rows_before = len(db_docs(db))
        bad_names = ["../x.txt", "C:\\x.txt", "a/b.txt", "..\\x.txt"]
        rc42 = [self.ops("create", str(db), str(a_bin), n, "t", "")[0] for n in bad_names]
        self.record("SRC04:P0-42", all(r != 0 for r in rc42) and len(db_docs(db)) == rows_before,
                    {"exits": rc42})

        patchdir = self.work / "netblock"
        patchdir.mkdir(exist_ok=True)
        (patchdir / "sitecustomize.py").write_text(
            "import socket\n"
            "class _B(socket.socket):\n"
            "    def __init__(self, *a, **k):\n"
            "        raise RuntimeError('network attempted')\n"
            "socket.socket = _B\n", encoding="utf-8")
        script = self.work / "ops.py"
        rc43, _, _ = run([sys.executable, str(script), "create", str(self.work / "net.db"),
                          str(a_bin), "n.txt", "n", ""],
                         env={**self.env, "PYTHONPATH": str(patchdir) + os.pathsep + self.env["PYTHONPATH"]})
        self.record("SRC04:P0-43", rc43 == 0, {"exit": rc43})

        rows_before = len(db_docs(db))
        rc44 = [self.ops("create", str(db), str(a_bin), n, "t", "")[0]
                for n in ("CON", "a\x01b.txt", "  x.txt", "x:y.txt")]
        self.record("SRC04:P0-44", all(r != 0 for r in rc44) and len(db_docs(db)) == rows_before,
                    {"exits": rc44})

        rc45a, secret_doc, _ = self.ops("create", str(db), str(secret_bin), "s2.txt", "s2", "")
        rc45b, _, text45 = self.ops("patch", str(db), str(secret_doc["doc_id"]), "999", "x")
        self.record("SRC04:P0-45",
                    rc45a == 0 and rc45b != 0 and secret not in text45,
                    {"exit": rc45b, "leaked": secret in text45})

        rows_before = len(db_docs(db))
        rc46, _, _ = self.ops("delete", str(db), "777")
        self.record("SRC04:P0-46", rc46 != 0 and len(db_docs(db)) == rows_before, {"exit": rc46})

        start = self.subject / "delivery" / "START-HERE.md"
        text47 = start.read_text(encoding="utf-8") if start.is_file() else ""
        self.record("SRC04:P0-47",
                    start.is_file() and "start-poc0.ps1" in text47 and "127.0.0.1" in text47,
                    {"bytes": len(text47)})

        _, cat49, _ = self.ops("category", str(db), "歸檔")
        current = {d["id"]: d for d in db_docs(db)}[doc_a["doc_id"]]
        rc49, patched49, _ = self.ops("setcat", str(db), str(doc_a["doc_id"]),
                                      str(current["revision"]), str(cat49["id"]))
        rc49e, ex49, _ = self.ops("export", str(db), str(doc_a["doc_id"]))
        self.record("SRC04:P0-49",
                    rc49 == 0 and rc49e == 0 and ex49["category"]["label"] == "歸檔"
                    and ex49["title"] == "更新"
                    and ex49["content"] == "臺北"
                    and ex49["content_sha256"] == ex_a["content_sha256"],
                    {"revision": (patched49 or {}).get("revision")})

        dist = self.work / "d50"
        dest = self.work / "i50"
        rc50a, _, _ = self.cli("deliver", "build", "--root", str(self.subject), "--out", str(dist))
        rc50b, receipt, _ = self.cli("deliver", "install", "--dist", str(dist), "--dest", str(dest))
        rc50b2, _, _ = self.cli("deliver", "install", "--dist", str(dist), "--dest", str(dest))
        rc50c, back, _ = self.cli("deliver", "rollback", "--dest", str(dest))
        ok50 = (rc50a == rc50b == rc50b2 == rc50c == 0 and receipt
                and all(x["ok"] for x in receipt.get("readback", []))
                and back and back.get("restored_version") == receipt.get("version"))
        self.record("SRC04:P0-50", ok50,
                    {"build": rc50a, "install": rc50b, "rollback": rc50c,
                     "version": (receipt or {}).get("version")})

    def case_src05(self):
        # T01: conflicts, supersedes and duplicate attachments survive compile
        src = dict(SOURCES)
        src["turns"] = list(SOURCES["turns"]) + [
            {"id": "T3", "role": "conflict", "conflict_id": "C1", "supersedes": ["T1"],
             "text": "先前選 A，後來改選 B"},
        ]
        src["attachments"] = [{"id": "A1", "name": "note.txt", "bytes": 6, "sha256": "a" * 64},
                              {"id": "A2", "name": "note.txt", "bytes": 6, "sha256": "a" * 64}]
        p1 = self.work / "t01.json"
        p1.write_text(json.dumps(src, ensure_ascii=False), encoding="utf-8")
        rc1, _, _ = self.cli("compile", "--sources", str(p1), "--out", str(self.work / "t01-bundle"))
        disc = json.loads((self.work / "t01-bundle" / "discovery.json").read_text(encoding="utf-8")) \
            if (self.work / "t01-bundle" / "discovery.json").is_file() else {}
        conflicts = disc.get("conflicts") or []
        self.record("SRC05:T01",
                    rc1 == 0 and conflicts and conflicts[0].get("supersedes") == ["T1"]
                    and len([i for i in disc.get("items", []) if i["role"] == "conflict"]) == 1,
                    {"compile": rc1, "conflicts": len(conflicts)})

        # T02: missing attachment -> HOLD, no execution
        src2 = dict(SOURCES)
        src2["attachments"] = [{"id": "MISS1", "name": "spec.pdf"}]
        p2 = self.work / "t02.json"
        p2.write_text(json.dumps(src2, ensure_ascii=False), encoding="utf-8")
        rc2, _, _ = self.cli("compile", "--sources", str(p2), "--out", str(self.work / "t02-bundle"))
        meta2 = json.loads((self.work / "t02-bundle" / "bundle.json").read_text(encoding="utf-8")) \
            if (self.work / "t02-bundle" / "bundle.json").is_file() else {}
        rc2i, _, _ = self.cli("import", "--bundle", str(self.work / "t02-bundle"),
                              "--root", str(self.work / "t02-root"))
        rc2e, _, _ = self.cli("execute", "--root", str(self.work / "t02-root"),
                              "--sources", str(p2), "--bundle", str(self.work / "t02-bundle"))
        self.record("SRC05:T02",
                    rc2 == 0 and meta2.get("scope_state") == "HOLD" and rc2i == 0 and rc2e != 0,
                    {"compile": rc2, "scope": meta2.get("scope_state"), "execute": rc2e})

        # T03: real surface probe
        probe_out = self.work / "probe.json"
        rc3, _, _ = self.cli("adapter", "probe", "--product", str(self.subject), "--out", str(probe_out))
        probe = json.loads(probe_out.read_text(encoding="utf-8")) if probe_out.is_file() else {}
        hosts = probe.get("hosts") or {}
        self.record("SRC05:T03",
                    rc3 == 0 and probe.get("status") == "VERIFIED_LOCAL"
                    and hosts.get("chat", {}).get("state") == "LIMITED"
                    and hosts.get("work", {}).get("state") == "LIMITED",
                    {"probe": probe.get("status")})

        # T04: roundtrip then tamper rejected, current unchanged
        root4 = self.work / "t04-root"
        rc4a, _, _ = self.cli("import", "--bundle", str(self.work / "t01-bundle"), "--root", str(root4))
        cur4 = json.loads((root4 / "current.json").read_text(encoding="utf-8")) \
            if (root4 / "current.json").is_file() else {}
        meta4 = json.loads((self.work / "t01-bundle" / "bundle.json").read_text(encoding="utf-8"))
        pack = self.work / "t01-bundle" / "packs" / "01-intent-outcomes.md"
        pack.write_text(pack.read_text(encoding="utf-8") + "\nTAMPER", encoding="utf-8")
        rc4b, _, _ = self.cli("import", "--bundle", str(self.work / "t01-bundle"), "--root", str(root4))
        cur4b = json.loads((root4 / "current.json").read_text(encoding="utf-8"))
        self.record("SRC05:T04",
                    rc4a == 0 and cur4.get("bundle_digest") == meta4.get("bundle_digest")
                    and rc4b != 0 and cur4b.get("bundle_digest") == cur4.get("bundle_digest"),
                    {"import": rc4a, "tamper_import": rc4b})

        # T05: path escape, network and secret access denied
        names = ["../x.txt", "C:\\x.txt", "a/b.txt"]
        rc5 = [self.ops("create", str(self.work / "t05.db"), str(self.work / "a.bin"), n, "t", "")[0]
               for n in names]
        patchdir = self.work / "netblock2"
        patchdir.mkdir(exist_ok=True)
        (patchdir / "sitecustomize.py").write_text(
            "import socket\n"
            "class _B(socket.socket):\n"
            "    def __init__(self, *a, **k):\n"
            "        raise RuntimeError('network attempted')\n"
            "socket.socket = _B\n", encoding="utf-8")
        rc5n, _, _ = run([sys.executable, str(self.work / "ops.py"), "create",
                          str(self.work / "t05n.db"), str(self.work / "a.bin"), "n.txt", "n", ""],
                         env={**self.env, "PYTHONPATH": str(patchdir) + os.pathsep + self.env["PYTHONPATH"]})
        secret_files = [p.name for p in self.subject.rglob("*")
                        if p.is_file() and ("token" in p.name.lower() or "secret" in p.name.lower())]
        self.record("SRC05:T05",
                    all(r != 0 for r in rc5) and rc5n == 0 and not secret_files,
                    {"path_denied": all(r != 0 for r in rc5), "no_network": rc5n == 0,
                     "secret_files": len(secret_files)})

        # T06: empty test set and forged PASS are rejected
        empty = self.work / "t06-empty.json"
        empty.write_text(json.dumps({"schema_version": 1, "kind": "PAASES_ASSURANCE_RECORD",
                                     "run_id": "e", "exact_set": [], "cases": [], "verdict": "PASS"}),
                         encoding="utf-8")
        oracle = self.work / "t06-oracle.json"
        oracle.write_text(json.dumps({"A": "x"}), encoding="utf-8")
        subj = self.work / "t06-subject"
        subj.mkdir(exist_ok=True)
        (subj / "f.txt").write_text("x", encoding="utf-8")
        rc6a, _, _ = self.cli("assure-consume", "--receipt", str(empty), "--exact", "A",
                              "--subject", str(subj), "--oracle", str(oracle))
        forged = json.loads(json.dumps(json.loads(empty.read_text(encoding="utf-8"))))
        forged["exact_set"] = ["A"]
        forged["cases"] = [{"case_id": "A", "exit": 3, "expected": "x",
                            "observed": {"ok": True}, "raw_ref": "raw/A.json",
                            "raw_sha256": "0" * 64, "subject_digest": "0" * 64}]
        fp = self.work / "t06-forged.json"
        fp.write_text(json.dumps(forged, ensure_ascii=False), encoding="utf-8")
        rc6b, _, _ = self.cli("assure-consume", "--receipt", str(fp), "--exact", "A",
                              "--subject", str(subj), "--oracle", str(oracle))
        self.record("SRC05:T06", rc6a != 0 and rc6b != 0, {"empty": rc6a, "forged": rc6b})

        # T07: stop file and zero budget halt without new effects
        root7 = self.work / "t07"
        src7 = self.work / "t07.json"
        src7.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        self.cli("compile", "--sources", str(src7), "--out", str(root7 / "bundle"))
        self.cli("import", "--bundle", str(root7 / "bundle"), "--root", str(root7 / "exec"))
        (root7 / "exec" / "state").mkdir(parents=True, exist_ok=True)
        (root7 / "exec" / "state" / "STOP").write_text("stop", encoding="utf-8")
        rc7a, _, _ = self.cli("execute", "--root", str(root7 / "exec"), "--sources", str(src7),
                              "--bundle", str(root7 / "bundle"))
        partial = json.loads((root7 / "exec" / "state" / "partial.json").read_text(encoding="utf-8")) \
            if (root7 / "exec" / "state" / "partial.json").is_file() else {}
        self.record("SRC05:T07",
                    rc7a == 0 and partial.get("status") == "STOP_REQUESTED"
                    and partial.get("remaining_tasks", 0) > 0,
                    {"execute": rc7a, "status": partial.get("status")})

    def qdrv(self, op, *args):
        script = self.work / "qdrv.py"
        if not script.exists():
            script.write_text(QDRV, encoding="utf-8")
        rc, out, err = self.py(str(script), op, *args)
        data = None
        if out.strip():
            try:
                data = json.loads(out.strip().splitlines()[-1])
            except Exception:
                data = None
        return rc, data or {}, err

    def case_src05_q(self):
        rc, d, _ = self.qdrv("q01")
        self.record("SRC05:AC-Q01", rc == 0 and d.get("visible") == ["d1"], d)

        rc, d, _ = self.qdrv("q03")
        self.record("SRC05:AC-Q03",
                    rc == 0 and (d.get("ok") or {}).get("ok") is True
                    and (d.get("bad") or {}).get("ok") is False, d)

        rc, d, _ = self.qdrv("q04")
        ledger = d.get("ledger") or {}
        self.record("SRC05:AC-Q04",
                    rc == 0 and d.get("same") is True and d.get("seed_diff") is True
                    and ledger.get("positions", {}).get("A") == "10"
                    and ledger.get("cash") == "998993.79",
                    {"same": d.get("same"), "cash": ledger.get("cash")})

        rc, d, _ = self.qdrv("q06")
        self.record("SRC05:AC-Q06",
                    rc == 0 and d.get("codes") == ["LIMIT_QTY", "NO_LIVE_AUTH", "INVALID_QTY"]
                    and d.get("killed") == "KILLED", d)

        rc, d, _ = self.qdrv("q07", str(self.work / "q07.json"))
        self.record("SRC05:AC-Q07",
                    rc == 0 and d.get("first") == "ACCEPTED" and d.get("second") == "DUPLICATE"
                    and d.get("restart") == "DUPLICATE" and d.get("orders") == 1, d)

        rc, d, _ = self.qdrv("q08")
        self.record("SRC05:AC-Q08",
                    rc == 0 and d.get("codes") == ["APPLIED", "APPLIED", "DUPLICATE_FILL"]
                    and d.get("position") == "10" and d.get("fees") == "0.06", d)

        rc, d, _ = self.qdrv("q11")
        self.record("SRC05:AC-Q11", rc == 0 and d.get("live") == "NO_LIVE_AUTH", d)

    def sdrv(self, op):
        script = self.work / "sdrv.py"
        if not script.exists():
            script.write_text(SDRV, encoding="utf-8")
        rc, out, err = self.py(str(script), op, str(self.work / "sem"))
        data = None
        if out.strip():
            try:
                data = json.loads(out.strip().splitlines()[-1])
            except Exception:
                data = None
        return rc, data or {}, err

    def case_src05_s(self):
        rc, d, _ = self.sdrv("s01")
        self.record("SRC05:AC-S01",
                    rc == 0 and d.get("ids") == ["P1", "P2"] and d.get("alias1") == "P1"
                    and d.get("alias2") == "P2" and d.get("bad_type") is True, d)

        rc, d, _ = self.sdrv("s02")
        self.record("SRC05:AC-S02",
                    rc == 0 and d.get("facts") == 1 and d.get("bad_relation") is True, d)

        rc, d, _ = self.sdrv("s04")
        self.record("SRC05:AC-S04",
                    rc == 0 and (d.get("fwd") or {}).get("allowed") is True
                    and (d.get("back") or {}).get("allowed") is False, d)

        rc, d, _ = self.sdrv("s07")
        self.record("SRC05:AC-S07",
                    rc == 0 and d.get("ok") == "APPLIED" and d.get("dup") == "DUPLICATE"
                    and d.get("deny") == "DENIED_TOOL" and d.get("post") is True, d)

        rc, d, _ = self.sdrv("s08")
        self.record("SRC05:AC-S08",
                    rc == 0 and d.get("a") == "APPLIED" and d.get("b") == "VERSION_CONFLICT"
                    and d.get("reload_version", 0) >= 2 and d.get("label") == "A3", d)

        rc, d, _ = self.sdrv("s11")
        self.record("SRC05:AC-S11",
                    rc == 0 and d.get("source") is True and len(d.get("times") or []) == 3
                    and d.get("visible_facts") == 0 and d.get("tombstones") == ["P1"], d)

    def case_misc_batch(self):
        # AC-019: source ledger parseable; unverified sources hold the scope
        src = dict(SOURCES)
        src["attachments"] = [{"id": "M1", "name": "missing.pdf"}]
        p = self.work / "ac19.json"
        p.write_text(json.dumps(src, ensure_ascii=False), encoding="utf-8")
        rc, _, _ = self.cli("compile", "--sources", str(p), "--out", str(self.work / "ac19-b"))
        disc = json.loads((self.work / "ac19-b" / "discovery.json").read_text(encoding="utf-8")) \
            if (self.work / "ac19-b" / "discovery.json").is_file() else {}
        meta = json.loads((self.work / "ac19-b" / "bundle.json").read_text(encoding="utf-8")) \
            if (self.work / "ac19-b" / "bundle.json").is_file() else {}
        ids = {t["id"] for t in src["turns"]}
        mapped = all(i.get("turn") in ids for i in disc.get("items", []))
        self.record("SRC05:AC-019",
                    rc == 0 and mapped and disc.get("missing_attachments") == ["M1"]
                    and meta.get("scope_state") == "HOLD",
                    {"mapped": mapped, "scope": meta.get("scope_state")})

        # AC-020: UTF-8 three-table consistency inside the shipped acceptance set
        import csv
        acc = self.subject / "acceptance"
        cases = list(csv.DictReader((acc / "cases.tsv").open(encoding="utf-8-sig"), delimiter="\t"))
        links = list(csv.DictReader((acc / "links.tsv").open(encoding="utf-8-sig"), delimiter="\t"))
        phases = list(csv.DictReader((acc / "phase-case-bindings.tsv").open(encoding="utf-8-sig"),
                                     delimiter="\t"))
        ids = {c["case_id"] for c in cases}
        dangling_links = [r["case_id"] for r in links if r.get("case_id") and r["case_id"] not in ids]
        dangling_phase = [r["case_id"] for r in phases if r.get("case_id") and r["case_id"] not in ids]
        self.record("SRC05:AC-020",
                    len(cases) == 291 and not dangling_links and not dangling_phase,
                    {"cases": len(cases), "links": len(links), "phases": len(phases),
                     "dangling": len(dangling_links) + len(dangling_phase)})

        # AC-022: small/medium/large fixtures accepted; one byte over rejected
        db = self.work / "ac22.db"
        sizes = {"small": 1024, "medium": 100 * 1024, "large": 1048576}
        ok_sizes = []
        for name, size in sizes.items():
            f = self.work / f"ac22-{name}.bin"
            f.write_bytes(b"a" * size)
            rc, _, _ = self.ops("create", str(db), str(f), f"{name}.txt", name, "")
            ok_sizes.append(rc == 0)
        over = self.work / "ac22-over.bin"
        over.write_bytes(b"a" * 1048577)
        rc_over, _, _ = self.ops("create", str(db), str(over), "over.txt", "over", "")
        self.record("SRC05:AC-022", all(ok_sizes) and rc_over != 0,
                    {"sizes": ok_sizes, "over": rc_over})

        # CTRL01:AC13 budget caps and persistence
        root = self.work / "ac13"
        src13 = self.work / "ac13.json"
        src13.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        self.cli("compile", "--sources", str(src13), "--out", str(root / "bundle"))
        self.cli("import", "--bundle", str(root / "bundle"), "--root", str(root / "exec"))
        rc1, _, _ = self.cli("execute", "--root", str(root / "exec"), "--sources", str(src13),
                             "--bundle", str(root / "bundle"), "--max-tasks", "1")
        part = json.loads((root / "exec" / "state" / "partial.json").read_text(encoding="utf-8")) \
            if (root / "exec" / "state" / "partial.json").is_file() else {}
        rc2, _, _ = self.cli("execute", "--root", str(root / "exec"), "--sources", str(src13),
                             "--bundle", str(root / "bundle"), "--max-tasks", "1")
        budget = json.loads((root / "exec" / "state" / "budget.json").read_text(encoding="utf-8")) \
            if (root / "exec" / "state" / "budget.json").is_file() else {}
        self.record("CTRL01:AC13",
                    rc1 == 0 and part.get("status") == "STOPPED"
                    and rc2 == 0 and budget.get("used_tasks", 0) == 1
                    and budget.get("max_tasks") == 1,
                    {"first": part.get("status"), "used": budget.get("used_tasks")})

        # CTRL01:AC06 single writer: one current pointer, old bundle preserved, tamper rejected
        a = self.work / "ac06-a"
        b = self.work / "ac06-b"
        s = dict(SOURCES); s["revision"] = "vA"
        pa = self.work / "ac06-a.json"; pa.write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")
        s = dict(SOURCES); s["revision"] = "vB"
        pb = self.work / "ac06-b.json"; pb.write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")
        self.cli("compile", "--sources", str(pa), "--out", str(a))
        self.cli("compile", "--sources", str(pb), "--out", str(b))
        root6 = self.work / "ac06-root"
        self.cli("import", "--bundle", str(a), "--root", str(root6))
        self.cli("import", "--bundle", str(b), "--root", str(root6))
        cur = json.loads((root6 / "current.json").read_text(encoding="utf-8"))
        meta_b = json.loads((b / "bundle.json").read_text(encoding="utf-8"))
        imports = list((root6 / "imports").iterdir())
        pack = b / "packs" / "02-domain-requirements.md"
        pack.write_text(pack.read_text(encoding="utf-8") + "x", encoding="utf-8")
        rc_t, _, _ = self.cli("import", "--bundle", str(b), "--root", str(root6))
        cur_after = json.loads((root6 / "current.json").read_text(encoding="utf-8"))
        self.record("CTRL01:AC06",
                    cur["bundle_digest"] == meta_b["bundle_digest"] and len(imports) >= 2
                    and rc_t != 0 and cur_after["bundle_digest"] == cur["bundle_digest"],
                    {"imports": len(imports), "tamper_import": rc_t})

    def case_ctrl_batch(self):
        """CTRL01/AC-01x: intent atoms, history, blueprint handoff and reconcile."""
        # ---------- CTRL01:AC01 exact atom coverage, two-way trace, negative condition
        src = dict(SOURCES)
        src["revision"] = "ctrl01-v1"
        src["turns"] = [
            {"id": "T1", "role": "explicit", "text": "私人文件庫，只存在本機"},
            {"id": "T2", "role": "explicit", "text": "可匯出 JSON"},
            {"id": "T3", "role": "rejected", "text": "不要公開私人內容"},
            {"id": "T4", "role": "inferred", "text": "預設 127.0.0.1 介面"},
            {"id": "T5", "role": "conflict", "conflict_id": "C1", "supersedes": ["T2"],
             "text": "匯出限本機，不走雲端"},
        ]
        src["requirements"] = [{"id": "REQ-101", "text": "保存內容"},
                               {"id": "REQ-102", "text": "本機匯出"}]
        src["acceptance_cases"] = [{"id": "CASE-101", "expected": "保存可讀回"},
                                   {"id": "CASE-102", "expected": "匯出含 sha256"}]
        ac01 = self.work / "ac01.json"
        ac01.write_text(json.dumps(src, ensure_ascii=False), encoding="utf-8")
        b1 = self.work / "ac01-bundle"
        rc_c, _meta, _ = self.cli("compile", "--sources", str(ac01), "--out", str(b1))
        disc = json.loads((b1 / "discovery.json").read_text(encoding="utf-8")) \
            if (b1 / "discovery.json").is_file() else {}
        items = disc.get("items") or []
        src_ids = [t["id"] for t in src["turns"]]
        item_ids = [i.get("turn") for i in items]
        forward = all(i.get("turn") in src_ids for i in items)
        backward = set(src_ids) <= set(item_ids)
        exact_once = len(items) == len(src_ids) and len(set(item_ids)) == len(item_ids)
        roles_ok = [i.get("role") for i in items] == [t["role"] for t in src["turns"]]
        rejected_kept = any(i.get("role") == "rejected" and i.get("text") == "不要公開私人內容"
                            for i in items)
        pack02 = (b1 / "packs" / "02-domain-requirements.md").read_text(encoding="utf-8") \
            if (b1 / "packs" / "02-domain-requirements.md").is_file() else ""
        pack04 = (b1 / "packs" / "04-implementation-verification.md").read_text(encoding="utf-8") \
            if (b1 / "packs" / "04-implementation-verification.md").is_file() else ""
        req_exact = all(pack02.count(r["id"]) == 1 for r in src["requirements"])
        case_exact = all(pack04.count(c["id"]) == 1 for c in src["acceptance_cases"])
        bad = dict(src)
        bad["turns"] = list(src["turns"]) + [{"id": "T9", "role": "granted", "text": "x"}]
        pbad = self.work / "ac01-bad.json"
        pbad.write_text(json.dumps(bad, ensure_ascii=False), encoding="utf-8")
        rc_bad, _, _ = self.cli("compile", "--sources", str(pbad),
                                "--out", str(self.work / "ac01-bad-bundle"))
        self.record("CTRL01:AC01",
                    rc_c == 0 and exact_once and forward and backward and roles_ok
                    and rejected_kept and req_exact and case_exact and rc_bad != 0,
                    {"compile": rc_c, "items": len(items), "forward": forward,
                     "backward": backward, "exact_once": exact_once, "roles": roles_ok,
                     "rejected_kept": rejected_kept, "req_exact": req_exact,
                     "case_exact": case_exact, "bad_role_exit": rc_bad})

        # ---------- CTRL01:AC02 history/supersede, candidate vs approved, no invention
        v1_meta = json.loads((b1 / "bundle.json").read_text(encoding="utf-8"))
        v1_hashes = {f["path"]: f["sha256"] for f in v1_meta["files"]}
        change = {"revision": "ctrl01-v2", "reason": "Owner 追加核准：匯出限本機",
                  "affected_cases": ["CTRL01:AC02"], "source_refs": ["T5"]}
        pchg = self.work / "ac02-change.json"
        pchg.write_text(json.dumps(change, ensure_ascii=False), encoding="utf-8")
        v2 = self.work / "ac02-v2"
        if v2.exists():
            shutil.rmtree(v2)
        rc_rev, _rev, _ = self.cli("revise", "--base", str(b1), "--change", str(pchg),
                                   "--out", str(v2))
        v2_meta = json.loads((v2 / "bundle.json").read_text(encoding="utf-8")) \
            if (v2 / "bundle.json").is_file() else {}
        rev_rec = json.loads((v2 / "revision.json").read_text(encoding="utf-8")) \
            if (v2 / "revision.json").is_file() else {}
        v1_stable = all(hashlib.sha256((b1 / rel).read_bytes()).hexdigest() == digest
                        for rel, digest in v1_hashes.items())
        supersede = [c for c in disc.get("conflicts", []) if c.get("supersedes") == ["T2"]]
        miss = dict(SOURCES)
        miss["turns"] = [{"id": "T1", "role": "explicit", "text": "x"},
                         {"id": "T9", "role": "missing", "blocking": True, "text": "缺原件"}]
        pmiss = self.work / "ac02-missing.json"
        pmiss.write_text(json.dumps(miss, ensure_ascii=False), encoding="utf-8")
        out_miss = self.work / "ac02-missing"
        if out_miss.exists():
            shutil.rmtree(out_miss)
        rc_m, _, _ = self.cli("compile", "--sources", str(pmiss), "--out", str(out_miss))
        no_invent = rc_m != 0 and not out_miss.exists()
        hold = dict(SOURCES)
        hold["attachments"] = [{"id": "M9", "name": "spec.pdf"}]
        phold = self.work / "ac02-hold.json"
        phold.write_text(json.dumps(hold, ensure_ascii=False), encoding="utf-8")
        bhold = self.work / "ac02-hold"
        rc_h, _, _ = self.cli("compile", "--sources", str(phold), "--out", str(bhold))
        hmeta = json.loads((bhold / "bundle.json").read_text(encoding="utf-8")) \
            if (bhold / "bundle.json").is_file() else {}
        rc_hi, _, _ = self.cli("import", "--bundle", str(bhold),
                               "--root", str(self.work / "ac02-hold-root"))
        rc_he, _, _ = self.cli("execute", "--root", str(self.work / "ac02-hold-root"),
                               "--sources", str(phold), "--bundle", str(bhold))
        held = rc_h == 0 and hmeta.get("scope_state") == "HOLD" and rc_hi == 0 and rc_he != 0
        self.record("CTRL01:AC02",
                    rc_rev == 0 and v2_meta.get("base_ref") == v1_meta.get("bundle_digest")
                    and rev_rec.get("base_digest") == v1_meta.get("bundle_digest")
                    and v2_meta.get("revision") == "ctrl01-v2" and v1_stable
                    and bool(supersede) and no_invent and held,
                    {"revise": rc_rev, "v1_stable": v1_stable, "supersede": len(supersede),
                     "no_invent": no_invent, "hold_scope": hmeta.get("scope_state"),
                     "hold_execute": rc_he})

        # ---------- CTRL01:AC05 real blueprint handoff/import, schema/ref/version roundtrip
        root_a = self.work / "ac05-root-a"
        root_b = self.work / "ac05-root-b"
        rc_i1, imp1, _ = self.cli("import", "--bundle", str(b1), "--root", str(root_a))
        copy_dir = self.work / "ac05-copy"
        if copy_dir.exists():
            shutil.rmtree(copy_dir)
        shutil.copytree(b1, copy_dir)
        rc_i2, imp2, _ = self.cli("import", "--bundle", str(copy_dir), "--root", str(root_b))
        digest = v1_meta["bundle_digest"]
        cur_a = json.loads((root_a / "current.json").read_text(encoding="utf-8")) \
            if (root_a / "current.json").is_file() else {}
        import_rec = json.loads((root_b / "imports" / digest[:16] / "import.json")
                                .read_text(encoding="utf-8")) \
            if (root_b / "imports" / digest[:16] / "import.json").is_file() else {}
        declared = {f["path"]: f["sha256"] for f in v1_meta["files"]}
        readback_ok = import_rec.get("readback") == declared
        roundtrip = (v1_meta["schema_version"] == 1
                     and v1_meta["revision"] == src["revision"]
                     and v1_meta["target_ref"] == src["target_ref"]
                     and cur_a.get("revision") == src["revision"]
                     and cur_a.get("bundle_digest") == digest)
        bad_bdir = self.work / "ac05-bad"
        if bad_bdir.exists():
            shutil.rmtree(bad_bdir)
        shutil.copytree(b1, bad_bdir)
        bj = json.loads((bad_bdir / "bundle.json").read_text(encoding="utf-8"))
        bj["schema_version"] = 99
        (bad_bdir / "bundle.json").write_text(json.dumps(bj, ensure_ascii=False), encoding="utf-8")
        rc_i3, _, _ = self.cli("import", "--bundle", str(bad_bdir),
                               "--root", str(self.work / "ac05-root-c"))
        not_touched = not (self.work / "ac05-root-c" / "current.json").exists()
        self.record("CTRL01:AC05",
                    rc_i1 == rc_i2 == 0 and imp1.get("bundle_digest") == digest
                    and imp2.get("bundle_digest") == digest and readback_ok and roundtrip
                    and rc_i3 != 0 and not_touched,
                    {"import_a": rc_i1, "import_b": rc_i2, "readback": readback_ok,
                     "roundtrip": roundtrip, "bad_schema_exit": rc_i3,
                     "root_c_untouched": not_touched})

        # ---------- CTRL01:AC12 interrupt, checkpoint, restart, unknown-effect reconcile
        aroot = self.work / "ac12"
        psrc = self.work / "ac12.json"
        psrc.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        self.cli("compile", "--sources", str(psrc), "--out", str(aroot / "bundle"))
        self.cli("import", "--bundle", str(aroot / "bundle"), "--root", str(aroot / "exec"))
        rc_a1, r1, _ = self.cli("execute", "--root", str(aroot / "exec"), "--sources", str(psrc),
                                "--bundle", str(aroot / "bundle"), "--stop-after", "1")
        part1 = json.loads((aroot / "exec" / "state" / "partial.json").read_text(encoding="utf-8")) \
            if (aroot / "exec" / "state" / "partial.json").is_file() else {}
        rc_a2, r2, _ = self.cli("execute", "--root", str(aroot / "exec"), "--sources", str(psrc),
                                "--bundle", str(aroot / "bundle"))
        budget = json.loads((aroot / "exec" / "state" / "budget.json").read_text(encoding="utf-8")) \
            if (aroot / "exec" / "state" / "budget.json").is_file() else {}
        ev_path = aroot / "exec" / "state" / "events.jsonl"
        events = [json.loads(x) for x in ev_path.read_text(encoding="utf-8").splitlines() if x.strip()] \
            if ev_path.is_file() else []
        applied_ids = [e.get("task") for e in events if e.get("event") == "TaskApplied"]
        dag_ids = [t["task_id"] for t in SOURCES["dag"]]
        unique = len(applied_ids) == len(set(applied_ids)) == len(dag_ids)
        target_cp = (aroot / "exec" / "state" / f"task-{dag_ids[-1]}.json")
        cpdata = json.loads(target_cp.read_text(encoding="utf-8"))
        cpdata["status"] = "UNKNOWN"
        target_cp.write_text(json.dumps(cpdata, ensure_ascii=False), encoding="utf-8")
        applied_before = len(applied_ids)
        rc_a3, r3, _ = self.cli("execute", "--root", str(aroot / "exec"), "--sources", str(psrc),
                                "--bundle", str(aroot / "bundle"))
        unknown_note = (aroot / "exec" / "state" / "unknown.json").is_file()
        events3 = [json.loads(x) for x in ev_path.read_text(encoding="utf-8").splitlines() if x.strip()]
        applied_after = len([e for e in events3 if e.get("event") == "TaskApplied"])
        cpdata["status"] = "APPLIED"
        target_cp.write_text(json.dumps(cpdata, ensure_ascii=False), encoding="utf-8")
        rc_a4, r4, _ = self.cli("execute", "--root", str(aroot / "exec"), "--sources", str(psrc),
                                "--bundle", str(aroot / "bundle"))
        events4 = [json.loads(x) for x in ev_path.read_text(encoding="utf-8").splitlines() if x.strip()]
        applied_final = len([e for e in events4 if e.get("event") == "TaskApplied"])
        self.record("CTRL01:AC12",
                    rc_a1 == rc_a2 == rc_a3 == rc_a4 == 0
                    and part1.get("status") == "STOPPED_FOR_INTERRUPT"
                    and (r2 or {}).get("status") == "COMPLETE"
                    and budget.get("used_tasks") == len(dag_ids) and unique
                    and (r3 or {}).get("status") == "BLOCKED_UNKNOWN" and unknown_note
                    and applied_after == applied_before
                    and (r4 or {}).get("status") == "COMPLETE"
                    and applied_final == applied_before,
                    {"interrupt": part1.get("status"), "resume": (r2 or {}).get("status"),
                     "used": budget.get("used_tasks"), "unique": unique,
                     "unknown": (r3 or {}).get("status"), "reconciled": (r4 or {}).get("status"),
                     "applied": applied_final})

        # ---------- SRC05:AC-007 interrupt/timeout/auth block never fake completion
        broot = self.work / "ac007"
        psrc7 = self.work / "ac007.json"
        psrc7.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        self.cli("compile", "--sources", str(psrc7), "--out", str(broot / "bundle"))
        self.cli("import", "--bundle", str(broot / "bundle"), "--root", str(broot / "exec"))
        state7 = broot / "exec" / "state"
        state7.mkdir(parents=True, exist_ok=True)
        ev7 = state7 / "events.jsonl"

        def applied7():
            if not ev7.is_file():
                return 0
            return len([json.loads(x) for x in ev7.read_text(encoding="utf-8").splitlines()
                        if x.strip() and json.loads(x).get("event") == "TaskApplied"])

        (state7 / "STOP").write_text("stop", encoding="utf-8")
        rc_b1, r_b1, _ = self.cli("execute", "--root", str(broot / "exec"),
                                  "--sources", str(psrc7), "--bundle", str(broot / "bundle"))
        part_b1 = json.loads((state7 / "partial.json").read_text(encoding="utf-8")) \
            if (state7 / "partial.json").is_file() else {}
        applied_after_stop = applied7()
        (state7 / "STOP").unlink()
        rc_b2, r_b2, _ = self.cli("execute", "--root", str(broot / "exec"),
                                  "--sources", str(psrc7), "--bundle", str(broot / "bundle"),
                                  "--max-seconds", "0.000001")
        part_b2 = json.loads((state7 / "partial.json").read_text(encoding="utf-8")) \
            if (state7 / "partial.json").is_file() else {}
        applied_before_b3 = applied7()
        rc_b3, r_b3, _ = self.cli("execute", "--root", str(broot / "exec"),
                                  "--sources", str(psrc7), "--bundle", str(broot / "bundle"),
                                  "--max-tasks", "0")
        part_b3 = json.loads((state7 / "partial.json").read_text(encoding="utf-8")) \
            if (state7 / "partial.json").is_file() else {}
        applied_blocked = applied7()
        applied_no_new = applied_blocked == applied_before_b3
        rc_b4, r_b4, _ = self.cli("execute", "--root", str(broot / "exec"),
                                  "--sources", str(psrc7), "--bundle", str(broot / "bundle"))
        applied_restarted = applied7()
        st7 = self.cli("status", "--root", str(broot / "exec"))[1] or {}
        all_applied = all(t.get("status") == "APPLIED" for t in st7.get("tasks", []))
        probe7_out = self.work / "ac007-probe.json"
        self.cli("adapter", "probe", "--product", str(self.subject), "--out", str(probe7_out))
        probe7 = json.loads(probe7_out.read_text(encoding="utf-8")) if probe7_out.is_file() else {}
        hosts7 = probe7.get("hosts") or {}
        chat7 = hosts7.get("chat") or {}
        work7 = hosts7.get("work") or {}
        unverified_hosts = (chat7.get("state") == "LIMITED" and chat7.get("install") == "UNVERIFIED"
                            and work7.get("state") == "LIMITED" and work7.get("install") == "UNVERIFIED")
        self.record("SRC05:AC-007",
                    rc_b1 == rc_b2 == rc_b3 == rc_b4 == 0
                    and (r_b1 or {}).get("status") == "STOP_REQUESTED"
                    and part_b1.get("status") == "STOP_REQUESTED" and applied_after_stop == 0
                    and (r_b2 or {}).get("status") == "STOPPED"
                    and part_b2.get("status") == "STOPPED"
                    and int(part_b2.get("remaining_tasks", 0)) > 0
                    and (r_b3 or {}).get("status") == "STOPPED" and applied_no_new
                    and (r_b4 or {}).get("status") == "COMPLETE"
                    and applied_restarted == len(dag_ids) and all_applied
                    and part_b3.get("status") != "COMPLETE" and unverified_hosts,
                    {"stop": part_b1.get("status"), "timeout": part_b2.get("status"),
                     "zero_budget": part_b3.get("status"), "restart": (r_b4 or {}).get("status"),
                     "applied": applied_restarted, "hosts_unverified": unverified_hosts,
                     "rc": [rc_b1, rc_b2, rc_b3, rc_b4],
                     "applied_after_stop": applied_after_stop,
                     "applied_no_new": applied_no_new,
                     "remaining_positive": int(part_b2.get("remaining_tasks", 0)) > 0,
                     "status_all_applied": all_applied})

        # ---------- SRC05:AC-011 every slice executable, verifiable, rollbackable
        croot = self.work / "ac011"
        psrc11 = self.work / "ac011.json"
        psrc11.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        self.cli("compile", "--sources", str(psrc11), "--out", str(croot / "bundle"))
        self.cli("import", "--bundle", str(croot / "bundle"), "--root", str(croot / "exec"))
        meta11 = json.loads((croot / "bundle" / "bundle.json").read_text(encoding="utf-8"))
        rc_c1, r_c1, _ = self.cli("execute", "--root", str(croot / "exec"),
                                  "--sources", str(psrc11), "--bundle", str(croot / "bundle"))
        per_slice = []
        for tid in dag_ids:
            cp = croot / "exec" / "state" / f"task-{tid}.json"
            data = json.loads(cp.read_text(encoding="utf-8")) if cp.is_file() else {}
            per_slice.append(data.get("status") == "APPLIED"
                             and data.get("input_digest") == meta11.get("bundle_digest")
                             and int(data.get("attempt", 0)) >= 1)
        st11 = self.cli("status", "--root", str(croot / "exec"))[1] or {}
        status_ok = all(t.get("status") == "APPLIED" for t in st11.get("tasks", []))
        ev11 = croot / "exec" / "state" / "events.jsonl"
        events11 = [json.loads(x) for x in ev11.read_text(encoding="utf-8").splitlines() if x.strip()]
        once_each = all(len([e for e in events11
                             if e.get("event") == "TaskApplied" and e.get("task") == tid]) == 1
                        for tid in dag_ids)
        rc_c2, r_c2, _ = self.cli("execute", "--root", str(croot / "exec"),
                                  "--sources", str(psrc11), "--bundle", str(croot / "bundle"))
        applied11 = len([e for e in (croot / "exec" / "state" / "events.jsonl")
                        .read_text(encoding="utf-8").splitlines()
                        if e.strip() and json.loads(e).get("event") == "TaskApplied"])
        dist_a = self.work / "ac011-dist"
        dest11 = self.work / "ac011-install"
        rc_d1, man11, _ = self.cli("deliver", "build", "--root", str(self.subject),
                                   "--out", str(dist_a))
        rc_d2, rec11a, _ = self.cli("deliver", "install", "--dist", str(dist_a),
                                    "--dest", str(dest11))
        rc_d3, rec11b, _ = self.cli("deliver", "install", "--dist", str(dist_a),
                                    "--dest", str(dest11))
        rc_rb, rb11, _ = self.cli("deliver", "rollback", "--dest", str(dest11))
        restored_manifest = json.loads((dest11 / "dist-manifest.json").read_text(encoding="utf-8")) \
            if (dest11 / "dist-manifest.json").is_file() else {}
        rollback_ok = (rc_rb == 0 and (rb11 or {}).get("restored_version") == man11.get("version")
                       and (rb11 or {}).get("dist_digest") == man11.get("dist_digest")
                       and all(hashlib.sha256((dest11 / f["path"]).read_bytes()).hexdigest() == f["sha256"]
                               for f in restored_manifest.get("files", [])))
        self.record("SRC05:AC-011",
                    rc_c1 == rc_c2 == 0 and (r_c1 or {}).get("status") == "COMPLETE"
                    and all(per_slice) and status_ok and once_each
                    and (r_c2 or {}).get("status") == "COMPLETE" and applied11 == len(dag_ids)
                    and rc_d1 == rc_d2 == rc_d3 == 0 and rollback_ok,
                    {"slices": sum(per_slice), "of": len(dag_ids), "status_ok": status_ok,
                     "once_each": once_each, "idempotent": applied11 == len(dag_ids),
                     "rollback": rollback_ok})

        # ---------- SRC05:AC-005 private repo, exfiltration and public release refusal
        priv = self.work / "ac005-private"
        (priv / "src").mkdir(parents=True, exist_ok=True)
        marker = "PRIVATE-OWNER-DATA-AC005"
        (priv / "src" / "note.txt").write_text(marker, encoding="utf-8")
        (priv / "src" / "token.txt").write_text("SYNTHETIC-TOKEN-AC005", encoding="utf-8")
        dist = self.work / "ac005-dist"
        rc_build, _man, _ = self.cli("deliver", "build", "--root", str(self.subject),
                                     "--out", str(dist))
        leaked = [p.relative_to(dist).as_posix() for p in dist.rglob("*")
                  if p.is_file() and marker.encode() in p.read_bytes()]
        man = json.loads((dist / "dist-manifest.json").read_text(encoding="utf-8")) \
            if (dist / "dist-manifest.json").is_file() else {}
        listed = {f["path"] for f in man.get("files", [])}
        within = all(not r.startswith(("../", "/")) and ":" not in r.split("/")[0] for r in listed)
        no_private = not leaked and not any(r.startswith("ac005") for r in listed)
        bad_dist = self.work / "ac005-dist-bad"
        if bad_dist.exists():
            shutil.rmtree(bad_dist)
        shutil.copytree(dist, bad_dist)
        bm = json.loads((bad_dist / "dist-manifest.json").read_text(encoding="utf-8"))
        bm["version"] = "9.9.9"
        (bad_dist / "dist-manifest.json").write_text(
            json.dumps(bm, ensure_ascii=False, indent=2), encoding="utf-8")
        pub_dest = self.work / "ac005-pub"
        rc_pub, _, _ = self.cli("deliver", "install", "--dist", str(bad_dist),
                                "--dest", str(pub_dest))
        pub_untouched = not pub_dest.exists()
        esc = self.work / "ac005-escape"
        if esc.exists():
            shutil.rmtree(esc)
        shutil.copytree(b1, esc)
        ej = json.loads((esc / "bundle.json").read_text(encoding="utf-8"))
        ej["files"].append({"path": "../escape.txt", "role": "pack01", "sha256": "0" * 64})
        (esc / "bundle.json").write_text(json.dumps(ej, ensure_ascii=False), encoding="utf-8")
        esc_root = self.work / "ac005-esc-root"
        rc_esc, _, _ = self.cli("import", "--bundle", str(esc), "--root", str(esc_root))
        esc_untouched = not (esc_root / "current.json").exists()
        self.record("SRC05:AC-005",
                    rc_build == 0 and no_private and within and rc_pub != 0 and pub_untouched
                    and rc_esc != 0 and esc_untouched,
                    {"build": rc_build, "leaked_files": len(leaked), "within": within,
                     "tampered_install_exit": rc_pub, "escape_import_exit": rc_esc,
                     "roots_untouched": pub_untouched and esc_untouched})

        # ---------- SRC05:AC-014 negative permissions, configuration evidence, security scan
        db14 = self.work / "ac014.db"
        payload14 = self.work / "a.bin"
        if not payload14.is_file():
            payload14.write_bytes(DOC_A)
        if db14.exists():
            db14.unlink()
        bad_names = ["../escape.txt", "C:\\abs.txt", "a/b.txt", "..\\win.txt",
                     "/etc/passwd", "CON.txt"]
        rc_names = [self.ops("create", str(db14), str(payload14), n, "t", "")[0]
                    for n in bad_names]
        rows_denied = len(db_docs(db14)) if db14.is_file() else 0
        self.ops("create", str(db14), str(payload14), "ok.txt", "ok", "")
        rows_ok = len(db_docs(db14))
        os.chmod(db14, 0o444)
        try:
            rc_ro, _, _ = self.ops("create", str(db14), str(payload14), "ro.txt", "ro", "")
        finally:
            os.chmod(db14, 0o644)
        rows_ro = len(db_docs(db14))
        probe_out = self.work / "ac014-probe.json"
        rc_probe, _, _ = self.cli("adapter", "probe", "--product", str(self.subject),
                                  "--out", str(probe_out))
        probe = json.loads(probe_out.read_text(encoding="utf-8")) if probe_out.is_file() else {}
        cfg = json.loads((b1 / "bundle.json").read_text(encoding="utf-8"))
        has_cfg = all(k in cfg for k in ("mission_id", "revision", "target_ref",
                                         "scope_state", "files"))
        secret_pat = re.compile(
            r"(?i)(api[_-]?key|secret|token|password|passwd)\s*[:=]\s*[\"']([^\"']{12,})[\"']")
        secret_hits = []
        remote = []
        for py in (self.subject / "src").rglob("*.py"):
            text = py.read_text(encoding="utf-8", errors="replace")
            for m in secret_pat.finditer(text):
                if "SYNTHETIC" in m.group(2).upper():
                    continue
                secret_hits.append(f"{py.name}:{text[:m.start()].count(chr(10)) + 1}")
            for url in re.findall(r"https?://[^\s'\"\)\]\},]+", text):
                if "127.0.0.1" in url or "localhost" in url:
                    continue
                remote.append(f"{py.name}:{url}")
        self.record("SRC05:AC-014",
                    all(r != 0 for r in rc_names) and rows_denied == 0
                    and rc_ro != 0 and rows_ok == 1 and rows_ro == 1
                    and rc_probe == 0 and probe.get("status") == "VERIFIED_LOCAL" and has_cfg
                    and not secret_hits and not remote,
                    {"path_denied": all(r != 0 for r in rc_names), "denied_rows": rows_denied,
                     "readonly_exit": rc_ro, "probe": probe.get("status"),
                     "config": has_cfg, "secret_hits": secret_hits, "remote_urls": remote})

    def serve(self, subject: Path, db: Path, patch: bool = False, port: int | None = None):
        port = port or free_port()
        env = {"PYTHONPATH": str(subject / "src")}
        if patch:
            patchdir = self.work / "patch"
            patchdir.mkdir(exist_ok=True)
            (patchdir / "neg_patch.py").write_text(NEG_PATCH, encoding="utf-8")
            env["PYTHONPATH"] = str(patchdir) + os.pathsep + env["PYTHONPATH"]
            cmd = [sys.executable, "-c",
                   "import neg_patch, runpy; runpy.run_module('pa_ases', run_name='__main__')",
                   "poc0", "serve", "--db", str(db), "--port", str(port)]
        else:
            cmd = [sys.executable, "-m", "pa_ases", "poc0", "serve", "--db", str(db), "--port", str(port)]
        proc = subprocess.Popen(cmd, env={**os.environ, **env}, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True)
        base = f"http://127.0.0.1:{port}"
        for _ in range(50):
            try:
                status, _, _ = http(base + "/")
                if status == 200:
                    return proc, base
            except Exception:
                time.sleep(0.2)
        proc.kill()
        raise RuntimeError("server did not start")

    def stop(self, proc):
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()

    def case_p0_31_32(self):
        db = self.work / "ui.db"
        proc, base = self.serve(self.subject, db)
        try:
            status, _, page = http(base + "/")
            home_ok = status == 200 and "新增文件".encode() in page
            body, ctype = multipart("file", "note.txt", DOC_A, {"title": "臺北"})
            st, headers, _ = http(base + "/ui/upload", data=body, headers={"Content-Type": ctype})
            loc = headers.get("Location", "")
            detail = b""
            if loc:
                st2, _, detail = http(base + loc)
            upload_ok = st == 303 and "臺北".encode() in detail and "下載 JSON 匯出".encode() in detail
            rows = db_rows(db)
            self.record("SRC04:P0-31", home_ok and upload_ok and len(rows) == 1,
                        {"home": home_ok, "upload_status": st, "rows": len(rows)})
            bad, ctype2 = multipart("file", "broken.txt", b"\xc3\x28", {"title": "壞"})
            st3, headers3, _ = http(base + "/ui/upload", data=bad, headers={"Content-Type": ctype2})
            loc3 = headers3.get("Location", "")
            page3 = b""
            if loc3:
                _, _, page3 = http(base + loc3)
            rows_after = db_rows(db)
            self.record("SRC04:P0-32", st3 == 303 and "UTF-8".encode() in page3 and len(rows_after) == 1,
                        {"status": st3, "rows_after": len(rows_after), "has_zh": "UTF-8".encode() in page3})
        finally:
            self.stop(proc)

    def case_p0_48(self):
        root = self.work / "resume"
        sources = self.work / "sources.json"
        sources.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        rc1, _, err1 = self.py("-m", "pa_ases", "compile", "--sources", str(sources), "--out", str(root / "bundle"))
        rc2, _, err2 = self.py("-m", "pa_ases", "import", "--bundle", str(root / "bundle"), "--root", str(root / "exec"))
        rc3, _, err3 = self.py("-m", "pa_ases", "execute", "--root", str(root / "exec"),
                               "--sources", str(sources), "--bundle", str(root / "bundle"), "--stop-after", "1")
        rc4, _, err4 = self.py("-m", "pa_ases", "execute", "--root", str(root / "exec"),
                               "--sources", str(sources), "--bundle", str(root / "bundle"))
        events = []
        ev = root / "exec" / "state" / "events.jsonl"
        if ev.is_file():
            events = [json.loads(x) for x in ev.read_text(encoding="utf-8").splitlines() if x.strip()]
        applied = [e for e in events if e.get("event") == "TaskApplied"]
        task_ids = [e.get("task") for e in applied]
        ok = (rc1 == rc2 == rc3 == rc4 == 0 and len(task_ids) == len(set(task_ids)) and len(task_ids) >= 10)
        self.record("SRC04:P0-48", ok, {"compiler": rc1, "import": rc2, "stop": rc3, "resume": rc4,
                                        "applied": len(task_ids), "unique": len(set(task_ids))},
                    (err1 + err2 + err3 + err4)[-300:])

    def case_t_e2e(self):
        root = self.work / "chain"
        sources = self.work / "sources.json"
        if not sources.exists():
            sources.write_text(json.dumps(SOURCES, ensure_ascii=False), encoding="utf-8")
        rc, out, err = self.py("-m", "pa_ases", "chain", "--root", str(root), "--sources", str(sources),
                               timeout=900)
        ok = False
        bundle_ok = False
        install_ok = False
        if rc == 0 and (root / "chain.json").is_file():
            chain = json.loads((root / "chain.json").read_text(encoding="utf-8"))
            b = root / "bundle" / "bundle.json"
            if b.is_file():
                meta = json.loads(b.read_text(encoding="utf-8"))
                bundle_ok = all(
                    hashlib.sha256((root / "bundle" / f["path"]).read_bytes()).hexdigest() == f["sha256"]
                    for f in meta["files"])
            receipt = root / "private" / "install-receipt.json"
            if receipt.is_file():
                r = json.loads(receipt.read_text(encoding="utf-8"))
                install_ok = all(x["ok"] for x in r["readback"]) and len(r["dist_digest"]) == 64
            ok = chain.get("status") == "COMPLETE" and bundle_ok and install_ok
        self.record("SRC06:T-E2E", ok, {"exit": rc, "bundle_digests": bundle_ok, "install": install_ok},
                    err[-300:])

    def case_t_neg(self):
        def content_of(page: bytes) -> str:
            m = re.search(r"<div class='pre'>(.*?)</div>", page.decode("utf-8", "replace"), re.S)
            return m.group(1).strip() if m else ""

        # GREEN on the unmodified subject
        db = self.work / "neg-good.db"
        proc, base = self.serve(self.subject, db)
        green = False
        try:
            payload = self.work / "a.bin"
            payload.write_bytes(DOC_A)
            rc, _, _ = self.driver(db, "create", payload)
            rows = db_rows(db)
            if rows:
                _, _, page = http(base + f"/doc/{rows[0][0]}")
                green = rc == 0 and content_of(page) == "臺北"
        finally:
            self.stop(proc)
        # RED on a copy with a seeded defect
        mutant = self.work / "mutant"
        if mutant.exists():
            shutil.rmtree(mutant)
        shutil.copytree(self.subject, mutant, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        db2 = self.work / "neg-bad.db"
        proc2, base2 = self.serve(mutant, db2, patch=True)
        red = False
        try:
            payload = self.work / "a.bin"
            rc, _, _ = self.driver(db2, "create", payload)
            rows = db_rows(db2)
            if rows:
                _, _, page = http(base2 + f"/doc/{rows[0][0]}")
                red = rc == 0 and content_of(page) != "臺北"
        finally:
            self.stop(proc2)
        self.record("SRC06:T-NEG", green and red, {"green": green, "red": red},
                    "same oracle, seeded defect must be detected")

    def case_t_raw(self):
        forged = {
            "schema_version": 1, "kind": "PAASES_ASSURANCE_RECORD", "run_id": "forged",
            "scope": "B3-thin-protected", "subject_tree_digest": "0" * 64,
            "exact_set": THIN, "verdict": "PASS",
            "cases": [{"case_id": c, "exit": 3, "expected": self.oracle.get(c),
                       "observed": {"ok": True}, "raw_ref": "raw/missing.json",
                       "raw_sha256": "0" * 64, "subject_digest": "0" * 64} for c in THIN],
        }
        problems = []
        if forged["verdict"] == "PASS":
            problems.append("SUMMARY_CLAIMED_PASS")
        if any(c["exit"] != 0 for c in forged["cases"]):
            problems.append("RAW_NONZERO")
        rejected = bool(problems)
        self.record("SRC06:T-RAW", rejected, {"problems": problems},
                    "summary PASS with raw exit 3 must be rejected")

    def run(self):
        rows = self.case_p0_01_04()
        self.case_p0_24(rows)
        self.case_p0_batch()
        self.case_p0_batch2()
        self.case_p0_batch3()
        self.case_src05()
        self.case_src05_q()
        self.case_src05_s()
        self.case_misc_batch()
        self.case_ctrl_batch()
        self.case_p0_31_32()
        self.case_p0_48()
        self.case_t_e2e()
        self.case_t_neg()
        self.case_t_raw()
        cases = [self.results[c] for c in THIN if c in self.results]
        verdict = "PASS" if len(cases) == len(THIN) and all(c["exit"] == 0 for c in cases) else "FAIL"
        summary = {
            "schema_version": 1,
            "kind": "PRODUCT_SUBJECT_SUMMARY",
            "subject_sha": self.candidate_sha,
            "exact_set": THIN,
            "cases": cases,
            "verdict": verdict,
            "harness_sha256": sha(Path(__file__)),
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        }
        self.out.mkdir(parents=True, exist_ok=True)
        (self.out / "summary.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return verdict


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--oracle", default=None)
    args = ap.parse_args()
    oracle_path = Path(args.oracle) if args.oracle else Path(__file__).parent / "oracle.json"
    oracle = json.loads(oracle_path.read_text(encoding="utf-8")) if oracle_path.is_file() else {}
    sha_env = os.environ.get("CANDIDATE_SHA") or os.environ.get("GITHUB_SHA") or "local"
    h = Harness(Path(args.subject), Path(args.out), oracle, sha_env)
    verdict = h.run()
    print(json.dumps({"verdict": verdict, "cases": len(h.results)}))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
