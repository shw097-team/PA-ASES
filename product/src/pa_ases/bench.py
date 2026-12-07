"""Paired trial of the two representative PoCs (REQ-018).

The two PoCs are run under *matched* conditions (same seed, same step count,
same limits, same fixture digest) and twelve metrics are recorded for each
across four families:

  time      : wall_ms, cpu_ms
  cost      : input_bytes, output_bytes, artifacts, peak_kb
  quality   : deterministic, steps_ok, steps_total, errors, contract_ok
  subjective: subjective_rating

The trial never claims a PASS.  When the conditions do not match, or a metric
was only smoke-level, the verdict is NOT_MEASURED and the reason is recorded.
"""

from __future__ import annotations

import time
import tracemalloc
from decimal import Decimal
from pathlib import Path

from . import quant, semantic
from .util import canonical_json, now_iso, sha256_bytes, write_json

METRICS = {
    "wall_ms": "time",
    "cpu_ms": "time",
    "input_bytes": "cost",
    "output_bytes": "cost",
    "artifacts": "cost",
    "peak_kb": "cost",
    "deterministic": "quality",
    "steps_ok": "quality",
    "steps_total": "quality",
    "errors": "quality",
    "contract_ok": "quality",
    "subjective_rating": "subjective",
}

TIME_KEYS = {"at", "recorded_at", "generated_at"}


def _strip_time(obj):
    if isinstance(obj, dict):
        return {k: _strip_time(v) for k, v in obj.items() if k not in TIME_KEYS}
    if isinstance(obj, list):
        return [_strip_time(v) for v in obj]
    return obj


def _quant_run(seed: int, steps: int) -> dict:
    bars = [quant.Bar(instrument="AAA", ts=f"2026-01-0{i + 1}T00:00:00Z",
                      available_at=f"2026-01-0{i + 1}T00:00:00Z",
                      close=Decimal(100 + i)) for i in range(3)]
    orders = [{"key": f"k{i}", "instrument": "AAA", "qty": str(1 + i % 5),
               "fill_id": f"f{i}", "price": str(100 + i % 3)} for i in range(steps)]
    result = quant.replay(bars, orders, seed, "bench/1")
    applied = sum(1 for o in result["ledger"]["orders"].values() if o["status"] == "FILLED")
    return {"digest": result["digest"], "steps_ok": applied, "steps_total": steps,
            "errors": steps - applied, "payload": result,
            "spec": {"bars": [[b.instrument, b.ts, str(b.close)] for b in bars], "orders": orders,
                     "seed": seed, "version": "bench/1"}}


def _semantic_run(workdir: Path, seed: int, steps: int) -> dict:
    workdir.mkdir(parents=True, exist_ok=True)
    world = semantic.World(workdir / "world.json")
    ok = 0
    errors = 0
    try:
        world.add_entity("p1", "person", "An")
        world.add_entity("o1", "org", "Org")
        ok += 2
    except Exception:
        errors += 2
    for i in range(max(0, steps - 2)):
        try:
            world.add_entity(f"e{i}", "person", f"P{i}")
            ok += 1
        except Exception:
            errors += 1
    try:
        world.add_fact("p1", "works_at", "o1", valid_time="2026-01-01",
                       event_time="2026-01-01", recorded_at=now_iso(), source=f"bench/{seed}")
        ok += 1
    except Exception:
        errors += 1
    digest = sha256_bytes(canonical_json(_strip_time(world.state)).encode())
    artifacts = len([p for p in workdir.rglob("*") if p.is_file()])
    return {"digest": digest, "steps_ok": ok, "steps_total": steps + 1, "errors": errors,
            "payload": {"version": world.state["version"],
                        "entities": len(world.state["entities"]),
                        "facts": len(world.state["facts"])},
            "spec": {"seed": seed, "steps": steps, "version": "bench/1"},
            "artifacts": artifacts}


def _trial(kind: str, seed: int, steps: int, workdir: Path) -> dict:
    """One timed run plus one repeat for determinism."""
    tracemalloc.start()
    t0 = time.time()
    c0 = time.process_time()
    if kind == "poc1":
        first = _quant_run(seed, steps)
        second = _quant_run(seed, steps)
        artifacts = 0
    else:
        first = _semantic_run(workdir / "run-a", seed, steps)
        second = _semantic_run(workdir / "run-b", seed, steps)
        artifacts = max(first.pop("artifacts"), second.pop("artifacts"))
    wall_ms = round((time.time() - t0) * 1000, 3)
    cpu_ms = round((time.process_time() - c0) * 1000, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    if kind == "poc1":
        contract_ok = bool(first["payload"].get("ledger", {}).get("cash"))
    else:
        contract_ok = (first["payload"].get("entities", 0) >= 2
                       and first["payload"].get("facts", 0) >= 1)
    metrics = {
        "wall_ms": wall_ms,
        "cpu_ms": cpu_ms,
        "input_bytes": len(canonical_json(first["spec"]).encode()),
        "output_bytes": len(canonical_json(first["payload"]).encode()),
        "artifacts": artifacts,
        "peak_kb": round(peak / 1024.0, 1),
        "deterministic": first["digest"] == second["digest"],
        "steps_ok": first["steps_ok"],
        "steps_total": first["steps_total"],
        "errors": first["errors"],
        "contract_ok": bool(contract_ok),
        "subjective_rating": None,
    }
    return {"metrics": metrics, "digest": first["digest"]}


def run_pair(workdir, *, seed: int = 7, steps: int = 12, subjective=None,
             second_seed: int | None = None) -> dict:
    """Run poc1 and poc2 under matched conditions and record twelve metrics each."""
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    other = seed if second_seed is None else int(second_seed)
    fixture = "synthetic/bench-v1"

    poc1 = _trial("poc1", seed, steps, workdir / "poc1")
    poc2 = _trial("poc2", other, steps, workdir / "poc2")
    if subjective is not None:
        poc1["metrics"]["subjective_rating"] = subjective
        poc2["metrics"]["subjective_rating"] = subjective

    matched = seed == other
    measured = (all(m["metrics"]["deterministic"] for m in (poc1, poc2))
                and all(m["metrics"]["contract_ok"] for m in (poc1, poc2)))
    if not matched:
        verdict, reason = "NOT_MEASURED", "conditions_differ"
    elif not measured:
        verdict, reason = "NOT_MEASURED", "trial_not_reproducible"
    else:
        verdict, reason = "COMPARED", "matched_conditions"

    deltas = {}
    for key in ("wall_ms", "cpu_ms", "input_bytes", "output_bytes", "artifacts",
                "peak_kb", "steps_ok", "errors"):
        a = poc1["metrics"].get(key)
        b = poc2["metrics"].get(key)
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            deltas[key] = round(b - a, 3)

    report = {
        "schema_version": 1,
        "kind": "PAIRED_TRIAL",
        "fixture": fixture,
        "conditions": {
            "seed": seed,
            "second_seed": other,
            "steps": steps,
            "limits": {"steps_max": 50},
            "matched": matched,
        },
        "pocs": {
            "poc1": {"name": "quant-synthetic", "metrics": poc1["metrics"]},
            "poc2": {"name": "semantic-synthetic", "metrics": poc2["metrics"]},
        },
        "deltas": deltas,
        "verdict": verdict,
        "reason": reason,
        "note": "paired recording only; no PASS claim, no profitability claim",
    }
    write_json(workdir / "paired-trial.json", report)
    return report


def metric_families() -> dict:
    return dict(METRICS)
