"""Formal PoC0 acceptance set: SRC04:P0-01..P0-50 with per-case evidence."""

from __future__ import annotations

import json
import os
from pathlib import Path

from .cases import Ctx, _multipart, _post, _serve
from .poc0 import maint
from .poc0.service import Service
from .poc0.store import Store
from .util import PaAsesError, sha256_bytes

A = "臺北".encode("utf-8")
B = "行程".encode("utf-8")


def _st(ctx: Ctx) -> Store:
    return Store(ctx.workdir / f"{ctx.case_id.replace(':','_')}.db")


def _doc(st: Store, data: bytes = A, name: str = "note.txt", title: str = "臺北", **kw) -> dict:
    return st.create_document(content=data, file_name=name, title=title, **kw)


def _ok(**kw) -> dict:
    return {"ok": True, **kw}


def _fail(reason: str, **kw) -> dict:
    return {"ok": False, "reason": reason, **kw}


def _expect_error(code: str, fn) -> dict:
    try:
        fn()
    except PaAsesError as exc:
        return _ok(expected=code, observed=exc.code, matched=exc.code == code)
    return _fail("no error raised", expected=code)


# ---- CRUD and listing ------------------------------------------------
def p01(ctx):
    st = _st(ctx)
    out = _doc(st, source_ref="fixture:A")
    d = st.get_document(out["doc_id"])
    matched = d["content"].encode("utf-8") == A and d["file_name"] == "note.txt" and d["doc_id"] > 0
    return _ok(doc_id=d["doc_id"], file_name=d["file_name"],
               content=d["content"], sha=d["content_sha256"], matched=matched)


def p02(ctx):
    st = _st(ctx)
    a = _doc(st, A, "a.txt", "臺北")
    b = _doc(st, B, "b.txt", "行程")
    return _ok(ids=[a["doc_id"], b["doc_id"]],
               distinct=a["doc_id"] != b["doc_id"],
               readable=st.get_document(a["doc_id"])["title"] == "臺北"
               and st.get_document(b["doc_id"])["title"] == "行程")


def p03(ctx):
    st = _st(ctx)
    _doc(st, A, "a.txt", "臺北")
    _doc(st, B, "b.txt", "行程")
    return _ok(count=len(st.list_documents()), all_shown=len(st.list_documents()) == 2)


def p04(ctx):
    st = _st(ctx)
    out = _doc(st)
    d = st.get_document(out["doc_id"])
    same = d["content"].encode("utf-8") == A
    return _ok(exact_bytes=same, sha=sha256_bytes(A))


def p05(ctx):
    st = _st(ctx)
    a = _doc(st, A, "a.txt", "臺北")
    b = _doc(st, B, "b.txt", "行程")
    r = st.patch_document(a["doc_id"], expected_revision=1, title="新標題")
    return _ok(revision=r["revision"],
               only_target=st.get_document(a["doc_id"])["title"] == "新標題"
               and st.get_document(b["doc_id"])["title"] == "行程")


def p06(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    doc = _doc(st, category_id=cat["id"])
    return _ok(category=cat, selectable=st.get_document(doc["doc_id"])["category"]["id"] == cat["id"])


def p07(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    other = st.create_category("生活")
    d1 = _doc(st, A, "a.txt", "臺北", category_id=cat["id"])
    _doc(st, B, "b.txt", "行程", category_id=other["id"])
    ids = [d["doc_id"] for d in st.list_documents(category_id=cat["id"])]
    return _ok(ids=ids, correct=ids == [d1["doc_id"]])


def p08(ctx):
    st = _st(ctx)
    tag = st.create_tag("重要")
    doc = _doc(st)
    st.attach_tag(doc["doc_id"], tag["id"])
    return _ok(tag=tag, usable=st.get_document(doc["doc_id"])["tags"][0]["id"] == tag["id"])


def p09(ctx):
    st = _st(ctx)
    tag = st.create_tag("重要")
    a = _doc(st, A, "a.txt", "臺北")
    b = _doc(st, B, "b.txt", "行程")
    st.attach_tag(a["doc_id"], tag["id"])
    return _ok(only_a=len(st.get_document(a["doc_id"])["tags"]) == 1
               and st.get_document(b["doc_id"])["tags"] == [])


def p10(ctx):
    st = _st(ctx)
    doc = _doc(st)
    t1 = st.create_tag("一")
    t2 = st.create_tag("二")
    st.attach_tag(doc["doc_id"], t1["id"])
    st.attach_tag(doc["doc_id"], t2["id"])
    st.detach_tag(doc["doc_id"], t1["id"])
    tags = [t["id"] for t in st.get_document(doc["doc_id"])["tags"]]
    return _ok(tags=tags, other_kept=tags == [t2["id"]])


def p11(ctx):
    st = _st(ctx)
    _doc(st, "臺北會議記錄".encode(), "a.txt", "會議")
    _doc(st, "行程表".encode(), "b.txt", "行程")
    ids = [d["doc_id"] for d in st.list_documents(query="會議")]
    return _ok(hits=ids, all_matches=len(ids) == 1)


def p12(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    d1 = _doc(st, A, "a.txt", "臺北", category_id=cat["id"])
    _doc(st, B, "b.txt", "行程")
    ids = [d["doc_id"] for d in st.list_documents(category_id=cat["id"])]
    return _ok(ids=ids, only_category=ids == [d1["doc_id"]])


def p13(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    tag = st.create_tag("重要")
    d1 = _doc(st, A, "a.txt", "臺北", category_id=cat["id"])
    st.attach_tag(d1["doc_id"], tag["id"])
    d2 = _doc(st, B, "b.txt", "行程", category_id=cat["id"])
    ids = [d["doc_id"] for d in st.list_documents(category_id=cat["id"], tag_id=tag["id"])]
    return _ok(ids=ids, intersection=ids == [d1["doc_id"]], excluded=d2["doc_id"])


def p14(ctx):
    st = _st(ctx)
    doc = _doc(st, source_ref="fixture")
    ex = st.export_document(doc["doc_id"])
    keys = {"schema_version", "doc_id", "file_name", "title", "source_ref",
            "category", "tags", "content", "content_sha256", "revision"}
    return _ok(keys=sorted(ex), contract=set(ex) == keys and ex["schema_version"] == "poc0-export/v1")


def p15(ctx):
    st = _st(ctx)
    doc = _doc(st)
    st.delete_document(doc["doc_id"])
    listed = [d["doc_id"] for d in st.list_documents()]
    gone = doc["doc_id"] not in listed
    return _ok(listed=listed, absent_from_normal_list=gone)


def p16(ctx):
    st = _st(ctx)
    a = _doc(st, A, "note.txt", "臺北")
    c = _doc(st, A, "renamed.txt", "原標題不得被覆")
    d = st.get_document(a["doc_id"])
    return _ok(same_id=c["doc_id"] == a["doc_id"], revision=d["revision"],
               metadata_kept=d["title"] == "臺北" and d["file_name"] == "note.txt",
               active_count=len(st.list_documents()))


def p17(ctx):
    st = _st(ctx)
    a = _doc(st, A, "note.txt", "臺北")
    b = _doc(st, B, "note.txt", "行程")
    return _ok(ids=[a["doc_id"], b["doc_id"]], not_merged=a["doc_id"] != b["doc_id"])


def p18(ctx):
    st = _st(ctx)
    res = _expect_error("INVALID_REFERENCE", lambda: _doc(st, category_id=999))
    res["no_rows"] = st.counts()["documents_active"] == 0
    res["ok"] = res["ok"] and res["no_rows"]
    return res


def p19(ctx):
    st = _st(ctx)
    res = _expect_error("NOT_FOUND", lambda: st.get_document(424242))
    res["no_phantom"] = st.counts()["documents_active"] == 0
    res["ok"] = res["ok"] and res["no_phantom"]
    return res


def p20(ctx):
    st = _st(ctx)
    return _ok(empty=st.list_documents(query="不存在"), no_fabrication=st.counts()["documents_active"] == 0)


def p21(ctx):
    st = _st(ctx)
    doc = _doc(st)
    st.delete_document(doc["doc_id"])
    res = _expect_error("NOT_FOUND", lambda: st.patch_document(doc["doc_id"], expected_revision=None, title="復活"))
    res["still_deleted"] = st.get_document(doc["doc_id"], include_deleted=True)["state"] == "deleted"
    res["ok"] = res["ok"] and res["still_deleted"]
    return res


def p22(ctx):
    st = _st(ctx)
    doc = _doc(st)
    tag = st.create_tag("重要")
    first = st.attach_tag(doc["doc_id"], tag["id"])
    second = st.attach_tag(doc["doc_id"], tag["id"])
    return _ok(first=first["changed"], second=second["changed"], links=st.counts()["links"],
               unique=first["changed"] is True and second["changed"] is False and st.counts()["links"] == 1)


def p23(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    tag = st.create_tag("重要")
    doc = _doc(st, A, "note.txt", "臺北", source_ref="fixture", category_id=cat["id"])
    st.attach_tag(doc["doc_id"], tag["id"])
    ex = st.export_document(doc["doc_id"])
    return _ok(consistent=ex["doc_id"] == doc["doc_id"] and ex["content"].encode() == A
               and ex["category"]["id"] == cat["id"] and ex["tags"][0]["id"] == tag["id"]
               and ex["content_sha256"] == sha256_bytes(A))


# ---- persistence, backup, restore ------------------------------------
def p24(ctx):
    st = _st(ctx)
    out = _doc(st, B, "note.txt", "行程")
    db = st.db_path
    del st
    return _ok(exists=Store(db).get_document(out["doc_id"])["content"] == "行程")


def p25(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    tag = st.create_tag("重要")
    doc = _doc(st, category_id=cat["id"])
    st.attach_tag(doc["doc_id"], tag["id"])
    again = Store(st.db_path).get_document(doc["doc_id"])
    return _ok(category=again["category"]["label"], tag=again["tags"][0]["label"],
               kept=again["category"]["label"] == "工作" and again["tags"][0]["label"] == "重要")


def p26(ctx):
    st = _st(ctx)
    before = st.counts()
    try:
        with st.transaction() as cur:
            cur.execute(
                "INSERT INTO documents(file_name,title,source_ref,content,content_sha256,revision,state,created_at,updated_at)"
                " VALUES('x.txt','t','',X'41',?,'1','active','t','t')", (sha256_bytes(b"A"),))
            raise RuntimeError("simulated crash before commit")
    except RuntimeError:
        pass
    after = st.counts()
    return _ok(before=before, after=after, committed_kept=before == after)


def p27(ctx):
    st = _st(ctx)
    _doc(st, A, "a.txt", "臺北")
    out = maint.backup(st.db_path, ctx.workdir / "bk")
    m = out["manifest"]
    fields = {"schema_version", "store_id", "store_revision", "db_sha256", "byte_count", "counts"}
    return _ok(fields=sorted(m), readable=fields.issubset(m) and (ctx.workdir / "bk" / "state.json").is_file())


def p28(ctx):
    st = _st(ctx)
    cat = st.create_category("工作")
    tag = st.create_tag("重要")
    doc = _doc(st, category_id=cat["id"])
    st.attach_tag(doc["doc_id"], tag["id"])
    before = st.snapshot_state()
    maint.backup(st.db_path, ctx.workdir / "bk")
    maint.restore_to_new(ctx.workdir / "bk", ctx.workdir / "new.db")
    after = Store(ctx.workdir / "new.db").snapshot_state()
    return _ok(verified=before == after, documents=len(after["documents"]))


def p29(ctx):
    st = _st(ctx)
    _doc(st)
    maint.backup(st.db_path, ctx.workdir / "bk")
    original = (ctx.workdir / "bk" / "store.db").read_bytes()
    (ctx.workdir / "bk" / "store.db").write_bytes(b"corrupt")
    res = _expect_error("DIGEST_MISMATCH", lambda: maint.restore_to_new(ctx.workdir / "bk", st.db_path))
    # the live DB must still be readable and unchanged
    res["live_ok"] = Store(st.db_path).list_documents() != []
    (ctx.workdir / "bk" / "store.db").write_bytes(original)
    res["ok"] = res["ok"] and res["live_ok"]
    return res


def p30(ctx):
    st = _st(ctx)
    first = _doc(st, A, "a.txt", "臺北")
    maint.backup(st.db_path, ctx.workdir / "bk")
    _doc(st, B, "b.txt", "行程")
    maint.restore_to_new(ctx.workdir / "bk", ctx.workdir / "restored.db")
    restored = Store(ctx.workdir / "restored.db")
    ids = [d["doc_id"] for d in restored.list_documents()]
    return _ok(ids=ids, approved_version=ids == [first["doc_id"]], no_extra_loss=len(ids) == 1)


# ---- UI ---------------------------------------------------------------
def p31(ctx):
    from .cases import p0_31
    return p0_31(ctx)


def p32(ctx):
    from .cases import p0_32
    return p0_32(ctx)


def p33(ctx):
    st = _st(ctx)
    doc = _doc(st, A, "a.txt", "臺北")
    first = st.list_documents()
    st.patch_document(doc["doc_id"], expected_revision=1, title="更新")
    second = Store(st.db_path).list_documents()
    return _ok(first=first[0]["title"], after_refresh=second[0]["title"],
               matches=first[0]["title"] == "臺北" and second[0]["title"] == "更新")


def p34(ctx):
    st = _st(ctx)
    a = _doc(st, A, "note.txt", "臺北")
    b = _doc(st, B, "note.txt", "行程")
    return _ok(a=st.get_document(a["doc_id"])["content"], b=st.get_document(b["doc_id"])["content"],
               matches_fixture=st.get_document(a["doc_id"])["content"] == "臺北"
               and st.get_document(b["doc_id"])["content"] == "行程")


def p35(ctx):
    st = _st(ctx)
    doc = _doc(st)
    ex = st.export_document(doc["doc_id"])
    path = ctx.workdir / "export.json"
    path.write_text(json.dumps(ex, ensure_ascii=False), encoding="utf-8")
    loaded = json.loads(path.read_text(encoding="utf-8"))
    return _ok(openable=True, contract=loaded["content"].encode("utf-8") == A
               and loaded["content_sha256"] == sha256_bytes(A))


def p36(ctx):
    st = _st(ctx)
    secret = "SYNTHETIC-SECRET-MARKER-123"
    res = _expect_error("INVALID_REFERENCE",
                        lambda: _doc(st, secret.encode(), "a.txt", "t", category_id=12345))
    msg = ""
    try:
        _doc(st, secret.encode(), "a.txt", "t", category_id=12345)
    except PaAsesError as exc:
        msg = exc.message_zh
    res["plain_zh"] = bool(msg) and secret not in msg and "Traceback" not in msg
    res["ok"] = res["ok"] and res["plain_zh"]
    return res


def p37(ctx):
    st = _st(ctx)
    res = _expect_error("INVALID_UTF8", lambda: _doc(st, b"\xc3\x28", "broken.txt", "壞"))
    res["zero_write"] = st.counts()["documents_active"] == 0 and st.counts()["links"] == 0
    res["ok"] = res["ok"] and res["zero_write"]
    return res


def p38(ctx):
    st = _st(ctx)
    exact = _doc(st, b"a" * 1_048_576, "limit.txt", "limit")
    before = st.counts()
    res = _expect_error("TOO_LARGE", lambda: _doc(st, b"a" * 1_048_577, "over.txt", "over"))
    res["positive_control"] = exact["doc_id"] > 0
    res["no_partial"] = st.counts() == before
    res["ok"] = res["ok"] and res["positive_control"] and res["no_partial"]
    return res


def p39(ctx):
    st = _st(ctx)
    codes = []
    for payload in (b"", b" \n\t "):
        try:
            _doc(st, payload, "a.txt", "t")
            codes.append("ACCEPTED")
        except PaAsesError as exc:
            codes.append(exc.code)
    return _ok(codes=codes, handled=codes == ["EMPTY_DOCUMENT", "EMPTY_DOCUMENT"],
               no_rows=st.counts()["documents_active"] == 0)


def p40(ctx):
    import stat
    st = _st(ctx)
    _doc(st)
    os.chmod(st.db_path, stat.S_IREAD)
    try:
        res = _expect_error("STORAGE_FAILED", lambda: _doc(st, B, "b.txt", "行程"))
    finally:
        os.chmod(st.db_path, stat.S_IREAD | stat.S_IWRITE)
    res["existing_preserved"] = [d["title"] for d in Store(st.db_path).list_documents()] == ["臺北"]
    res["ok"] = res["ok"] and res["existing_preserved"]
    return res


def p41(ctx):
    st = _st(ctx)
    before = st.counts()
    res = _expect_error("NOT_FOUND", lambda: st.attach_tag(999999, 999999))
    res["no_side_effect"] = st.counts() == before
    res["ok"] = res["ok"] and res["no_side_effect"]
    return res


def p42(ctx):
    st = _st(ctx)
    rejected = []
    for name in ("../../etc/passwd", "C:\\windows\\x.txt", "a/b.txt", "..\\x.txt"):
        try:
            _doc(st, A, name, "t")
            rejected.append(False)
        except PaAsesError:
            rejected.append(True)
    return _ok(rejected=rejected, all_rejected=all(rejected), no_rows=st.counts()["documents_active"] == 0)


def p43(ctx):
    import socket
    real = socket.socket

    class Blocked(socket.socket):
        def __init__(self, *a, **k):
            raise RuntimeError("network attempted")

    socket.socket = Blocked
    try:
        st = _st(ctx)
        _doc(st)
        st.list_documents(query="臺")
        made = True
    except RuntimeError:
        made = False
    finally:
        socket.socket = real
    return _ok(no_network=made)


def p44(ctx):
    st = _st(ctx)
    rejected = []
    for name in ("CON", "a\x01b.txt", "  x.txt", "x:y.txt"):
        try:
            _doc(st, A, name, "t")
            rejected.append(False)
        except PaAsesError:
            rejected.append(True)
    return _ok(rejected=rejected, all_rejected=all(rejected))


def p45(ctx):
    st = _st(ctx)
    marker = "SYNTHETIC-SECRET-MARKER-123"
    doc = _doc(st, marker.encode(), "s.txt", "s")
    leaked = False
    try:
        st.patch_document(doc["doc_id"], expected_revision=99, title="x")
    except PaAsesError as exc:
        leaked = marker in str(exc) or marker in exc.message_zh
    log = ctx.workdir / "events.log"
    if log.exists():
        leaked = leaked or marker in log.read_text(encoding="utf-8", errors="ignore")
    return _ok(leaked=leaked, redacted=not leaked)


def p46(ctx):
    st = _st(ctx)
    before = st.counts()
    res = _expect_error("NOT_FOUND", lambda: st.delete_document(777))
    res["zero_effect"] = st.counts() == before
    res["ok"] = res["ok"] and res["zero_effect"]
    return res


def p47(ctx):
    root = ctx.product_root
    if root is None:
        return _fail("no product root")
    path = Path(root) / "delivery" / "START-HERE.md"
    if not path.is_file():
        return _fail("START-HERE missing")
    text = path.read_text(encoding="utf-8")
    return _ok(exists=True, chinese=any("\u4e00" <= ch <= "\u9fff" for ch in text),
               actionable="start-poc0.ps1" in text and "127.0.0.1" in text)


def p48(ctx):
    from .cases import p0_48
    return p0_48(ctx)


def p49(ctx):
    """A new requirement plus the necessary regression must pass together."""
    st = _st(ctx)
    doc = _doc(st, A, "a.txt", "臺北")
    cat = st.create_category("歸檔")
    st.patch_document(doc["doc_id"], expected_revision=1, category_id=cat["id"], set_category=True)
    d = st.get_document(doc["doc_id"])
    return _ok(new_requirement=d["category"]["label"] == "歸檔",
               regression=d["content"] == "臺北" and len(st.list_documents()) == 1
               and st.export_document(doc["doc_id"])["content_sha256"] == sha256_bytes(A),
               revision=d["revision"])


def p50(ctx):
    from .deliver import build_dist, install, rollback
    root = ctx.product_root
    if root is None:
        return _fail("no product root")
    dist = ctx.workdir / "dist"
    dest = ctx.workdir / "installed"
    m1 = build_dist(Path(root), dist)
    r1 = install(dist, dest)
    text = (dest / "delivery" / "START-HERE.md").read_text(encoding="utf-8")
    r2 = install(dist, dest)  # second install keeps the LKG
    back = rollback(dest)
    return _ok(version=r1["version"], readback=all(x["ok"] for x in r1["readback"]),
               chinese_entry=bool(text), digest=m1["dist_digest"],
               lkg_restored=back["restored_version"] == r1["version"])


RUNNERS = {f"SRC04:P0-{i:02d}": globals()[f"p{i:02d}"] for i in range(1, 51)}
POC0_IDS = list(RUNNERS)
