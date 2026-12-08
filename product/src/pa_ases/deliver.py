"""Private distribution build, install, readback and rollback (S10)."""

from __future__ import annotations

import shutil
import time
from pathlib import Path

from . import __version__, CORE_VERSION
from .bundle import validate_bundle
from .util import PaAsesError, canonical_json, now_iso, read_json, sha256_bytes, sha256_file, write_json

MANIFEST = "dist-manifest.json"
DIST_CONTENT_SKIP = {"dist_digest", "content_digest", "created_at"}


def content_dist_digest(manifest: dict) -> str:
    """Stable distribution identity; legacy ``dist_digest`` is unchanged."""
    return sha256_bytes(canonical_json(
        {k: v for k, v in manifest.items() if k not in DIST_CONTENT_SKIP}).encode("utf-8"))


def _rename(src: Path, dst: Path, attempts: int = 40) -> None:
    """Rename with bounded retries for transient Windows handle locks."""
    for index in range(attempts):
        try:
            src.rename(dst)
            return
        except PermissionError:
            if index == attempts - 1:
                raise
            time.sleep(0.05)


def _rmtree(path: Path, attempts: int = 40) -> None:
    for index in range(attempts):
        try:
            shutil.rmtree(path)
            return
        except OSError:
            if index == attempts - 1:
                raise
            time.sleep(0.05)


def build_dist(product_root: Path, out_dir: Path) -> dict:
    product_root = Path(product_root)
    out_dir = Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    included = []
    for rel_root in ("core", "src", "delivery"):
        src = product_root / rel_root
        if not src.exists():
            continue
        for path in sorted(src.rglob("*")):
            if not path.is_file():
                continue
            if "__pycache__" in path.parts:
                continue
            rel = path.relative_to(product_root).as_posix()
            dst = out_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dst)
            included.append({"path": rel, "sha256": sha256_file(dst), "bytes": dst.stat().st_size})
    # User-facing launchers referenced by START-HERE.md must exist in the
    # installed distribution, not only in the source checkout.
    for path in sorted((product_root / "scripts").glob("*.ps1")):
        rel = path.relative_to(product_root).as_posix()
        dst = out_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dst)
        included.append({"path": rel, "sha256": sha256_file(dst), "bytes": dst.stat().st_size})
    manifest = {
        "schema_version": 1,
        "product": "PA-ASES GPT 首版",
        "version": __version__,
        "core_version": CORE_VERSION,
        "files": included,
        "file_count": len(included),
        "created_at": now_iso(),
    }
    manifest["content_digest"] = content_dist_digest(manifest)
    manifest["dist_digest"] = sha256_bytes(canonical_json(manifest).encode("utf-8"))
    write_json(out_dir / MANIFEST, manifest)
    return manifest


def install(dist_dir: Path, dest: Path) -> dict:
    dist_dir = Path(dist_dir)
    manifest = read_json(dist_dir / MANIFEST)
    body = {k: v for k, v in manifest.items() if k != "dist_digest"}
    if sha256_bytes(canonical_json(body).encode("utf-8")) != manifest.get("dist_digest"):
        raise PaAsesError("DIGEST_MISMATCH", "發行包 digest 不符，拒絕安裝")
    for item in manifest["files"]:
        if sha256_file(dist_dir / item["path"]) != item["sha256"]:
            raise PaAsesError("DIGEST_MISMATCH", f"發行包成員不符 {item['path']}")
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    staging = dest.parent / f".{dest.name}.stage"
    if staging.exists():
        _rmtree(staging)
    shutil.copytree(dist_dir, staging)
    previous = None
    if dest.exists():
        previous = dest.parent / f"{dest.name}.lkg"
        if previous.exists():
            _rmtree(previous)
        _rename(dest, previous)
    _rename(staging, dest)
    readback = []
    for item in manifest["files"]:
        ok = sha256_file(dest / item["path"]) == item["sha256"]
        readback.append({"path": item["path"], "ok": ok})
    if not all(r["ok"] for r in readback):
        raise PaAsesError("STORAGE_FAILED", "安裝讀回失敗")
    receipt = {
        "schema_version": 1,
        "kind": "PAASES_INSTALL_RECEIPT",
        "version": manifest["version"],
        "core_version": manifest["core_version"],
        "dist_digest": manifest["dist_digest"],
        "installed_at": now_iso(),
        "dest": str(dest),
        "previous_lkg": str(previous) if previous else None,
        "readback": readback,
        "file_count": len(readback),
    }
    write_json(dest / "install-receipt.json", receipt)
    return receipt


def rollback(dest: Path) -> dict:
    dest = Path(dest)
    previous = dest.parent / f"{dest.name}.lkg"
    if not previous.exists():
        raise PaAsesError("NOT_FOUND", "沒有可回復的上一版")
    failed = dest.parent / f"{dest.name}.failed-{int(time.time())}"
    _rename(dest, failed)
    _rename(previous, dest)
    manifest = read_json(dest / MANIFEST)
    return {"restored_version": manifest["version"], "dist_digest": manifest["dist_digest"],
            "kept_failed": str(failed), "at": now_iso()}


def verify_install(dest: Path) -> dict:
    """Re-adjudicate an installed tree against its own manifest (CTRL01:PB-G06)."""
    dest = Path(dest)
    manifest_path = dest / MANIFEST
    if not manifest_path.is_file():
        return {"ok": False, "problem": "MANIFEST_MISSING", "version": None, "bad": []}
    manifest = read_json(manifest_path)
    body = {k: v for k, v in manifest.items() if k != "dist_digest"}
    if sha256_bytes(canonical_json(body).encode("utf-8")) != manifest.get("dist_digest"):
        return {"ok": False, "problem": "MANIFEST_DIGEST",
                "version": manifest.get("version"), "bad": []}
    bad = []
    for item in manifest.get("files", []):
        target = dest / item["path"]
        if not target.is_file() or sha256_file(target) != item["sha256"]:
            bad.append(item["path"])
    return {"ok": not bad, "problem": None if not bad else "FILE_DIGEST",
            "version": manifest.get("version"), "bad": bad,
            "file_count": len(manifest.get("files", []))}
