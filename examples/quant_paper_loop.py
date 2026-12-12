"""Minimal representative Quant slice: point-in-time, risk PEP, paper ledger.

Synthetic data only.  No broker, no live key, no market-data claim.  The point
is a deterministic, inspectable paper loop that uses the product's own quant
core rather than a mock.
"""
from __future__ import annotations

import argparse
import json
from decimal import Decimal
from pathlib import Path

from pa_ases import quant


def bars() -> list[quant.Bar]:
    return [
        quant.Bar("A", "2026-01-01", "2026-01-01T15:00", Decimal("100")),
        quant.Bar("A", "2026-01-02", "2026-01-02T15:00", Decimal("103")),
        quant.Bar("A", "2026-01-03", "2026-01-03T18:00", Decimal("120")),  # late
        quant.Bar("B", "2026-01-02", "2026-01-02T15:00", Decimal("50")),
        quant.Bar("B", "2026-01-03", "2026-01-03T15:00", Decimal("49")),
        quant.Bar("C", "2026-01-03", "2026-01-03T15:00", Decimal("10")),
    ]


def run(decision_at: str = "2026-01-03T16:00") -> dict:
    universe = quant.universe_asof([
        {"instrument": "A", "listed_at": "2026-01-01"},
        {"instrument": "B", "listed_at": "2026-01-01"},
        {"instrument": "C", "listed_at": "2026-01-04"},
        {"instrument": "D", "listed_at": "2026-01-01", "delisted_at": "2026-01-02"},
    ], decision_at)
    pit = quant.point_in_time(bars(), decision_at)
    pep = quant.RiskPEP(max_qty=Decimal("100"), max_notional=Decimal("20000"))
    ledger = quant.Ledger(cash=Decimal("100000"))
    cost = quant.CostModel()
    refusals: list[dict] = []
    last: dict[str, Decimal] = {}
    for instrument in universe["included"]:
        series = [b for b in pit if b.instrument == instrument]
        if len(series) < 2:
            continue
        last[instrument] = series[-1].close
        if series[-1].close <= series[-2].close:
            continue
        order = quant.Order(key=f"mom-{instrument}-{decision_at}", instrument=instrument,
                            qty=Decimal("10"))
        decision = pep.check(order, series[-1].close)
        if decision["code"] != "ALLOW":
            refusals.append({"instrument": instrument, **decision})
            continue
        ledger.submit(order)
        ledger.apply_fill(order.key, f"fill-{instrument}-1", order.qty,
                          series[-1].close, cost)
    # A deliberately over-sized order must be refused before any effect.
    big = quant.Order(key="too-big", instrument="A", qty=Decimal("1000"))
    refusals.append({"instrument": "A", **pep.check(big, Decimal("100"))})
    session = quant.PaperSession()
    live = session.live_order("A", "10", "100")
    live_pep = pep.check(quant.Order(key="live-key", instrument="A", qty=Decimal("1")),
                         Decimal("100"), has_live_key=True)
    value = ledger.cash + sum(qty * last.get(sym, Decimal(0))
                              for sym, qty in ledger.positions.items())
    replay_orders = [
        {"key": f"mom-{i}-{decision_at}", "instrument": i, "qty": "10", "fill_id": f"fill-{i}-1",
         "price": str(last[i])}
        for i in sorted(last) if any(o.key.startswith(f"mom-{i}-") for o in ledger.orders.values())
    ]
    first = quant.replay(bars(), replay_orders, seed=7, version="paper-2026-12-12")
    second = quant.replay(bars(), replay_orders, seed=7, version="paper-2026-12-12")
    windows = quant.check_sample_windows(
        ("2026-01-01", "2026-01-10"), ("2026-01-11", "2026-01-20"),
        ("2026-01-21", "2026-01-31"))
    return {
        "schema_version": 1,
        "kind": "QUANT_PAPER_SLICE",
        "mode": "paper",
        "decision_at": decision_at,
        "universe": universe,
        "visible_bars": [[b.instrument, b.ts, b.available_at, str(b.close)] for b in pit],
        "orders": {k: {"status": o.status, "fills": len(o.fills)}
                   for k, o in sorted(ledger.orders.items())},
        "positions": {k: str(v) for k, v in sorted(ledger.positions.items())},
        "cash": str(ledger.cash),
        "paper_value": str(value),
        "refusals": refusals,
        "live_refused": (live["code"] == "NO_LIVE_AUTH"
                         and live_pep["code"] == "NO_LIVE_AUTH"),
        "live_pep": live_pep,
        "deterministic_digest": first["digest"],
        "digest_reproduced": first["digest"] == second["digest"],
        "windows": windows,
        "limits": ["synthetic bars", "no broker", "no live authorization",
                   "no profitability claim"],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--decision-at", default="2026-01-03T16:00")
    args = ap.parse_args(argv)
    out = run(args.decision_at)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8", newline="\n")
    print(json.dumps({"digest": out["deterministic_digest"],
                      "orders": len(out["orders"]),
                      "refusals": len(out["refusals"]),
                      "live_refused": out["live_refused"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
