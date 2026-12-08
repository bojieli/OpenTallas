#!/usr/bin/env python3
"""rows_kv_fclk_tap.py PLAN_IN PLAN_OUT REPORT [--min-um 405]   (KV-AREA SYS-IO 12-08)

A forwarded landing clock is declared twice on its sink type: clock.landing_contract.pins[port].xy_um (beside the data it clocks)
and clock.edge_clocks[port].tap_um (where the block view puts the pin).  Where they differ by more than --min-um the die wire runs
that far unbuffered (KV plan: 8 clocks, hub_Wo 5 and io_cor_v1 3, 810-1,153 um; receiver slew 0.8-2.0 ns).  The row moves tap_um to
the landing pin site.  Every sink type it changes must be rebuilt (its clock pin moves); nothing else changes."""
import argparse
import json
import sys
from pathlib import Path


def apply(plan, min_um=405.0):
    moved = []
    for tn, t in plan["partition_types"].items():
        clock = t.get("clock") or {}
        pins = {p["name"]: p.get("xy_um") for p in (clock.get("landing_contract") or {}).get("pins", [])}
        for e in clock.get("edge_clocks") or []:
            tap, pin = e.get("tap_um"), pins.get(e.get("port"))
            if tap and pin:
                d = abs(tap[0] - pin[0]) + abs(tap[1] - pin[1])
                if d > min_um:
                    e["tap_um"] = [pin[0], pin[1]]
                    moved.append(dict(type=tn, port=e["port"], from_um=tap, to_um=e["tap_um"], moved_um=round(d, 1)))
    return plan, moved


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--min-um", type=float, default=405.0)
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    plan, moved = apply(json.loads(Path(a.plan_in).read_text()), a.min_um)
    Path(a.plan_out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    types = sorted({m["type"] for m in moved})
    Path(a.report).write_text(json.dumps(dict(row="KV-FCLK-TAP", moved=moved, types_to_rebuild=types), indent=1) + "\n")
    print("KV_FCLK_TAP moved", len(moved), "types to rebuild", types)


if __name__ == "__main__":
    main()
