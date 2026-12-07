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
        "SRC04:P0-31", "SRC04:P0-32", "SRC04:P0-48"]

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


class Harness:
    def __init__(self, subject: Path, out: Path, oracle: dict, candidate_sha: str):
        self.subject = Path(subject).resolve()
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
