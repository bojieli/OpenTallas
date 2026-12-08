#!/usr/bin/env python3
"""die_wire_reach_gate GUIDE [--reach M4=405,...] [--json OUT]: a die signal wire must fit one clock cycle.

G0 checks planned lanes only; it cannot see the wires the die route actually needs (S81 12-08: 17,416 single 518 um column nets on
M5 / M7 with G0 reach 0 over).  This gate reads the die global-route guide and fails closed.
  used(net) = sum over layers of routed length / reach(layer); FAIL when used > 1.  A layer without a reach value counts at the
  smallest listed reach.  Defaults = the plan reach table (results/arch/die_reach_m89_1022.json): M2-M7 405 um, M8 1001, M9 1013.
Forwarded clocks (nets *cland_clk*) use the unbuffered-slew table: M2-M7 400 um, M8-M10 500 um.
Not judged here (counted and printed): die clock nets (ck_*), die reset nets (own gate), provisional boundary ports (pst_*, *rst_start_raw*, and every name in --provisional:
no wire is designed yet; they are listed as OPEN, never as passing).  Exit 0 PASS, 1 FAIL, 2 no signal net."""
import argparse
import collections
import json
import re
import sys

REACH = {"M2": 405.0, "M3": 405.0, "M4": 405.0, "M5": 405.0, "M6": 405.0, "M7": 405.0, "M8": 1001.2, "M9": 1012.8}
RESET = re.compile(r"^rstw?_|(^|_)a?rst_n|_rst_o_|^arst")
PROVISIONAL = re.compile(r"^pst_|rst_start_raw")
FWD_CLOCK = re.compile(r"cland_(mon_)?clk|^fclk_")
# source-forwarded clocks: unbuffered receiver slew, not data reach (KV-AREA-SYSIO 12-08, OpenSTA SS, BUFx12 -> BUFx4: M7 400 um 240 ps,
# M9 500 um 268 ps, library max transition 320 ps)
CLOCK_REACH = {"M2": 400.0, "M3": 400.0, "M4": 400.0, "M5": 400.0, "M6": 400.0, "M7": 400.0, "M8": 500.0, "M9": 500.0, "M10": 500.0}


def read_guide(lines):
    """{net: {layer: um}} (guide units nm); a box's wire is its long side minus its short side"""
    name, out = None, {}
    for line in lines:
        s = line.split()
        if len(s) == 1:
            if s[0] not in "()":
                name = s[0]
                out.setdefault(name, collections.Counter())
        elif len(s) == 5 and name is not None:
            x0, y0, x1, y1 = (int(v) for v in s[:4])
            d = abs((x1 - x0) - (y1 - y0))
            if d:
                out[name][s[4]] += d / 1000.0
    return out


def kind(net, provisional=()):
    if PROVISIONAL.search(net) or net in provisional or re.sub(r"\[\d+\]$", "", net) in provisional:
        return "provisional"
    if net.startswith("ck_"):
        return "clock"
    if RESET.search(net):
        return "reset"
    return "signal"


def judge(nets, reach=REACH, provisional=()):
    low = min(reach.values())
    over, counts = [], collections.Counter()
    for n, layers in nets.items():
        k = kind(n, provisional)
        counts[k] += 1
        if k != "signal":
            continue
        if FWD_CLOCK.search(n):
            counts["forwarded_clock"] += 1
            used = sum(v / CLOCK_REACH.get(l, 400.0) for l, v in layers.items())
        else:
            used = sum(v / reach.get(l, low) for l, v in layers.items())
        if used > 1.0 + 1e-9:
            over.append((used, sum(layers.values()), n, dict(layers)))
    over.sort(reverse=True)
    verdict = "NONE" if not counts["signal"] else ("FAIL" if over else "PASS")
    return dict(schema="opentallas.die_wire_reach_gate.v1", verdict=verdict, counts=dict(counts), over=len(over),
                over_max_um=round(max((o[1] for o in over), default=0.0), 1),
                worst=[dict(net=n, used=round(u, 2), um=round(t, 1), layers={l: round(v, 1) for l, v in ls.items()})
                       for u, t, n, ls in over[:20]], reach_um=reach)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("guide")
    ap.add_argument("--reach", help="layer=um,... overrides")
    ap.add_argument("--json")
    ap.add_argument("--provisional", help="file of provisional boundary port names, one per line (die kit grt/landing_boundary_ports.txt): "
                    "ports with only a placeholder pin; counted as OPEN, not judged")
    a = ap.parse_args(argv)
    reach = dict(REACH)
    for kv in (a.reach or "").split(","):
        if kv:
            k, v = kv.split("=")
            reach[k] = float(v)
    with open(a.guide) as f:
        r = judge(read_guide(f), reach, set(open(a.provisional).read().split()) if a.provisional else ())
    if a.json:
        with open(a.json, "w") as f:
            json.dump(r, f, indent=1)
    c = r["counts"]
    print("DIE_WIRE_REACH %s signal nets %d over reach %d (max %.0f um) | not judged here: clock %d reset %d | OPEN provisional boundary ports %d"
          % (r["verdict"], c.get("signal", 0), r["over"], r["over_max_um"], c.get("clock", 0), c.get("reset", 0), c.get("provisional", 0)))
    for w in r["worst"][:5]:
        print("   ", w["net"], w["um"], "um", w["layers"])
    return {"PASS": 0, "FAIL": 1, "NONE": 2}[r["verdict"]]


if __name__ == "__main__":
    sys.exit(main())
