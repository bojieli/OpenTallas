#!/usr/bin/env python3
"""rows_kv_fclk_tap.py PLAN_IN PLAN_OUT REPORT [--min-um 400] [--check-only]   (KV-AREA SYS-IO 12-08)

A forwarded landing clock is declared twice on its sink type: clock.landing_contract.pins[port].xy_um (beside the data it clocks)
and clock.edge_clocks[port].tap_um (where the block view puts the pin).  Where they differ by more than --min-um the die wire runs
that far unbuffered (KV plan: 8 clocks, hub_Wo 5 and io_cor_v1 3, 810-1,153 um; receiver slew 0.8-2.0 ns).  The row moves tap_um to
the landing pin site.  Every sink type it changes must be rebuilt (its clock pin moves); nothing else changes."""
import argparse
import json
import sys
from pathlib import Path


LIMIT_UM = 400.0          # unbuffered forwarded clock, M5-M7 (500 on M8-M10); agreed with the die assembly lane 12-08


def die_xy(plan, part, xy):
    w, h = plan["partition_types"][part["type"]]["outline_um"]
    x, y = xy
    o = part.get("orient", "R0")
    if o in ("MY", "R180"):
        x = w - x
    if o in ("MX", "R180"):
        y = h - y
    return (part["origin_um"][0] + x, part["origin_um"][1] + y)


def check(plan, limit=LIMIT_UM):
    """self-check of a finished plan, trusting nothing the row did: (a) every forwarded clock sink tap against its own landing pin,
    (b) every landing_network clock edge, source pin to sink tap through its declared relays, in die coordinates.  -> dict"""
    types = plan["partition_types"]
    pins, taps = {}, {}
    for tn, t in types.items():
        clock = t.get("clock") or {}
        pins[tn] = {p["name"]: p.get("xy_um") for p in (clock.get("landing_contract") or {}).get("pins", [])}
        taps[tn] = {e.get("port"): e.get("tap_um") for e in clock.get("edge_clocks") or []}
    sinks, far_sinks = 0, []
    for tn in types:
        for port, tap in taps[tn].items():
            pin = pins[tn].get(port)
            if tap and pin:
                sinks += 1
                d = abs(tap[0] - pin[0]) + abs(tap[1] - pin[1])
                if d > limit:
                    far_sinks.append(dict(type=tn, port=port, um=round(d, 1)))
    parts = {p["name"]: p for p in plan.get("partitions", [])}
    edges, far_edges, unresolved = 0, [], 0
    for e in ((plan.get("clock") or {}).get("landing_network") or {}).get("edges", []):
        if e.get("kind") != "clock":
            continue
        s, d = parts.get(e["src"].get("part")), parts.get(e["dst"].get("part"))
        a = s and pins[s["type"]].get(e["src"].get("bus"))
        b = d and (taps[d["type"]].get(e["dst"].get("bus")) or pins[d["type"]].get(e["dst"].get("bus")))
        if not a or not b:
            unresolved += 1
            continue
        edges += 1
        # a declared forwarded-clock relay (die coordinates) splits the wire: judge the longest segment
        pts = [die_xy(plan, s, a)] + [r["xy_um"] for r in e.get("relays") or [] if r.get("xy_um")] + [die_xy(plan, d, b)]
        length = max(abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in zip(pts, pts[1:]))
        if length > limit:
            far_edges.append(dict(edge=e["id"], src=s["name"], dst=d["name"], um=round(length, 1)))
    return dict(limit_um=limit, sinks=sinks, far_sinks=far_sinks, clock_edges=edges, far_edges=far_edges, unresolved_edges=unresolved)


def apply(plan, min_um=LIMIT_UM):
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
    ap.add_argument("--min-um", type=float, default=LIMIT_UM)
    ap.add_argument("--check-only", action="store_true", help="self-check PLAN_IN; PLAN_OUT is not written")
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    plan = json.loads(Path(a.plan_in).read_text())
    moved = []
    if not a.check_only:
        plan, moved = apply(plan, a.min_um)
        Path(a.plan_out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    types = sorted({m["type"] for m in moved})
    c = check(plan, a.min_um)
    Path(a.report).write_text(json.dumps(dict(row="KV-FCLK-TAP", moved=moved, types_to_rebuild=types, self_check=c), indent=1) + "\n")
    print("KV_FCLK_TAP moved", len(moved), "types to rebuild", types)
    print("KV_FCLK_TAP self-check limit %g um: sink taps %d far %d | clock edges %d far %d unresolved %d" % (
        c["limit_um"], c["sinks"], len(c["far_sinks"]), c["clock_edges"], len(c["far_edges"]), c["unresolved_edges"]))
    if c["far_sinks"] or c["far_edges"] or not c["sinks"]:
        raise SystemExit("KV_FCLK_TAP self-check FAILED: " + json.dumps((c["far_sinks"] + c["far_edges"])[:5]))


if __name__ == "__main__":
    main()
