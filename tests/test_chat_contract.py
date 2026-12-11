"""The Chat skill and the receiver must agree on the four PACK filenames.

R47: the skill described "four PACKs" without naming them, while
``delivery/tools/chat_bundle.py`` requires canonical paths.  A Chat that followed
the skill literally produced ``packs/01-intent.md`` and the receiver refused the
whole bundle.  This test pins the contract in both places.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKS = [
    "packs/01-intent-outcomes.md",
    "packs/02-domain-requirements.md",
    "packs/03-architecture-contracts.md",
    "packs/04-implementation-verification.md",
]


def test_skill_names_the_receiver_paths():
    skill = (ROOT / "core" / "skills" / "blueprint-compile" / "SKILL.md").read_text(
        encoding="utf-8")
    for path in PACKS:
        assert path in skill, path
    assert "dag.tsv" in skill


def test_receiver_and_compiler_use_the_same_paths():
    receiver = (ROOT / "delivery" / "tools" / "chat_bundle.py").read_text(encoding="utf-8")
    compiler = (ROOT / "src" / "pa_ases" / "bundle.py").read_text(encoding="utf-8")
    for path in PACKS:
        assert path in receiver, path
        assert path in compiler, path
