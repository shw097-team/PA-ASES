"""Build the two private skills-only plugins in Agent Plugins 1.0 format."""

from __future__ import annotations

import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "plugin-dist"

PLUGINS = {
    "pa-ases-blueprint-compiler": {
        "displayName": "PA-ASES Blueprint Compiler",
        "shortDescription": "Compile chats into build packs",
        "longDescription": ("Turns an Owner's multi-turn chat, attachments and decisions into "
                            "four PACK documents, a digest-bound bundle and a DAG, with explicit "
                            "DISCOVERY / COMPILE / REVISE modes."),
        "category": "Developer Tools",
        "defaultPrompt": "Compile my requirements into a PA-ASES blueprint bundle.",
        "version": "0.3.0",
        "skills": [("blueprint-compile", "core/skills/blueprint-compile/SKILL.md")],
        "refs": ["core/policies/authority.md", "core/policies/qualification.md", "core/manifest.json"],
    },
    "pa-ases-fde-stack": {
        "displayName": "PA-ASES FDE Stack",
        "shortDescription": "Autonomous build and assurance",
        "longDescription": ("Runs the PA-ASES builder loop: DAG execution with checkpoints, "
                            "exact-set assurance that rejects tampered or stale evidence, and "
                            "private delivery with LKG rollback."),
        "category": "Developer Tools",
        "defaultPrompt": "Run fde-execute on the imported bundle and report the next READY slice.",
        "version": "0.1.0",
        "skills": [
            ("fde-execute", "core/skills/fde-execute/SKILL.md"),
            ("fde-assure", "core/skills/fde-assure/SKILL.md"),
            ("fde-deliver", "core/skills/fde-deliver/SKILL.md"),
        ],
        "refs": ["core/policies/effects.md", "core/policies/authority.md",
                 "core/policies/qualification.md", "core/manifest.json"],
    },
}


def frontmatter_ok(path: Path) -> tuple[bool, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return False, "missing frontmatter"
    body = text.split("---", 2)
    if len(body) < 3:
        return False, "unterminated frontmatter"
    fm = body[1]
    return ("name:" in fm and "description:" in fm), fm.strip()[:80]


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for name, spec in PLUGINS.items():
        pdir = OUT / name
        (pdir / "skills").mkdir(parents=True)
        (pdir / "references").mkdir()
        manifest = {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            "name": name,
            "version": spec.get("version", "0.1.0"),
            "description": spec["longDescription"],
            "author": {"name": "PA-ASES Owner"},
            "extensions": {
                "com.openai": {
                    "interface": {
                        "displayName": spec["displayName"],
                        "shortDescription": spec["shortDescription"],
                        "longDescription": spec["longDescription"],
                        "developerName": "PA-ASES Owner",
                        "category": spec["category"],
                        "capabilities": [],
                        "defaultPrompt": spec["defaultPrompt"],
                    }
                }
            },
        }
        (pdir / "plugin.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for skill_name, rel in spec["skills"]:
            src = ROOT / rel
            dst = pdir / "skills" / skill_name / "SKILL.md"
            dst.parent.mkdir(parents=True, exist_ok=True)
            text = src.read_text(encoding="utf-8")
            text = text.replace(f"name: {skill_name}", f"name: {skill_name}", 1)
            dst.write_text(text, encoding="utf-8")
            agent_dir = src.parent / "agents"
            if agent_dir.is_dir():
                shutil.copytree(agent_dir, dst.parent / "agents")
            ok, detail = frontmatter_ok(dst)
            if not ok:
                print(f"INVALID {dst}: {detail}")
                return 1
        for rel in spec["refs"]:
            src = ROOT / rel
            dst = pdir / "references" / Path(rel).name
            shutil.copy2(src, dst)
        archive = OUT / f"{name}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(pdir.rglob("*")):
                if p.is_file():
                    zf.write(p, (Path(name) / p.relative_to(pdir)).as_posix())
        json.loads((pdir / "plugin.json").read_text(encoding="utf-8"))
        print(f"built {name}: skills={len(spec['skills'])} files="
              f"{sum(1 for _ in pdir.rglob('*') if _.is_file())} zip={archive.stat().st_size}B")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
