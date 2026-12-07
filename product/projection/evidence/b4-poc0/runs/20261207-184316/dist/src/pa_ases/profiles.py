"""Method routing (SRC06:T-ROUTE): unknown profiles are never downgraded."""

from __future__ import annotations

from .util import PaAsesError

ROUTES = {
    "research-only": {"level": "lite", "install_sdd_cli": False, "construct": False},
    "micro": {"level": "lite", "install_sdd_cli": True, "construct": True},
    "standard": {"level": "standard", "install_sdd_cli": True, "construct": True},
    "complex": {"level": "assured", "install_sdd_cli": True, "construct": True},
    "ai-native": {"level": "assured", "install_sdd_cli": True, "construct": True,
                  "extra": ["product-ai-edd"]},
    "quant": {"level": "assured", "install_sdd_cli": True, "construct": True,
              "extra": ["quant-gate"]},
    "semantic": {"level": "assured", "install_sdd_cli": True, "construct": True,
                 "extra": ["semantic-gate"]},
}


def select_profile(name: str) -> dict:
    key = (name or "").strip().lower()
    if key not in ROUTES:
        raise PaAsesError("SCHEMA_UNSUPPORTED", f"未定義的 profile：{name}")
    route = dict(ROUTES[key])
    route["profile"] = key
    return route
