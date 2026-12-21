#!/usr/bin/env python3
"""Inventory IO-HOLD obligations for every instance of a receiver type.

    python3 -I io_hold_scope.py PLAN TYPE KIT/sdc_lint.json [--sta DIE_STA.json]

Read-only diagnostic. With --sta, exit 2 for missing or failing groups. Without
--sta, exit 0 means the inventory was generated. This never produces a parent
receipt. Seam labels and reported view hashes cannot prove the identity of a
routed parent, the receiver kit, or the timing inputs on disk.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_rtl
import io_hold_parent as parent
import schema
import sdc_lint
from io_hold_qualification import plan_digest


def inventory(plan, receiver, lint):
    if receiver not in plan.types:
        raise ValueError(f"unknown receiver type {receiver}")
    limits = sdc_lint._io_hold_ctx(plan, receiver).get("hold_in_min_ports_ps")
    if not limits or limits != lint.get("hold_in_min_ports_ps"):
        raise ValueError("missing or mismatched IO-HOLD input limits")
    rings = parent._plan_ring_clocks(plan, receiver)
    sources = {}
    for port in plan.ports.values():
        dst = port["dst"]
        key = dst["part"], gen_rtl.sv_id(dst["bus"])
        sources.setdefault(key, []).append(port["src"]["part"])

    if len({gen_rtl.sv_id(n) for n in plan.parts}) != len(plan.parts):
        raise ValueError('ambiguous instance names')
    rows = []
    for name, inst in sorted(plan.parts.items()):
        if inst["type"] != receiver:
            continue
        for bus, limit in sorted(limits.items()):
            # The data and implicit control inputs of a landing ring share
            # a sender and a forwarded write clock. Require a unique plan
            # crossing for that data bus, even if STA omits the entire ring.
            clock = rings.get(bus)
            data = clock.removeprefix("fclk_in_") if clock else bus
            src = sources.get((name, data), [])
            if len(src) != 1 or src[0] not in plan.parts:
                raise ValueError(f"{name}/{bus} has no unique partition sender for {data}")
            rows.append(dict(src=gen_rtl.sv_id(src[0]), dst=gen_rtl.sv_id(name),
                             bus=bus, clock=clock, in_min_ps=limit))
    if not rows:
        raise ValueError("no receiver instances")
    return rows


def review(plan, receiver, lint, sta=None):
    rows = inventory(plan, receiver, lint)
    report = dict(schema="opentallas.io_hold_scope.v1", die=plan.name, type=receiver,
                  plan_sha256=plan_digest(plan.raw), groups=rows, diagnostic_only=True,
                  sta_checked=sta is not None)
    if sta is None:
        return report
    modules = {gen_rtl.sv_id(n): plan.types[p["type"]]["module"] for n, p in plan.parts.items()}
    bound = sta.get("instances") or {}
    buses = sorted(lint["hold_in_min_ports_ps"])
    clocks = parent._plan_ring_clocks(plan, receiver)
    for dst in sorted({r["dst"] for r in rows}):
        checked = parent.check(plan, sta, core_receiver=dst, core_type=receiver, core_ports=buses,
                               core_module=modules[dst], ring_clocks=clocks)
        for row in rows:
            if row["dst"] != dst:
                continue
            matches = [r for r in checked["ports"] if r["sv_bus"] == row["bus"]]
            if any(bound.get(i) != modules[i] for i in (row["src"], dst)):
                row["issue"] = "missing or mismatched parent instance"
            elif len(matches) != 1 or matches[0]["src"] != row["src"]:
                row["issue"] = "missing, extra or incorrect seam sender"
            elif matches[0]["status"] != "PASS":
                row["issue"] = matches[0]["why"]
    report["issues"] = sum("issue" in r for r in rows)
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan", type=Path)
    ap.add_argument("receiver")
    ap.add_argument("lint", type=Path)
    ap.add_argument("--sta", type=Path)
    a = ap.parse_args()
    try:
        p = schema.Plan(json.loads(a.plan.read_text()), a.plan)
        sta = json.loads(a.sta.read_text()) if a.sta else None
        if a.sta and not isinstance(sta, dict):
            ap.error("die STA input must be a JSON object")
        result = review(p, a.receiver, json.loads(a.lint.read_text()), sta)
    except (KeyError, ValueError, OSError) as exc:
        ap.error(str(exc))
    print(json.dumps(result, indent=2))
    return 2 if result.get("issues") else 0


if __name__ == "__main__":
    sys.exit(main())
