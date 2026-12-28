#!/usr/bin/env python3
"""landing_wire_len: die wire length of every landing's forwarded clock, START and data wire, from the plan alone.

usage: landing_wire_len.py PLAN.json --out OUT.tsv [--diff-um 100] [--ps-per-um 0.65]
                           [--spec-in RING.json --spec-out RING2.json --corner TT=0.60,0.70 ...]

A landing (count-aligned crossing) sends its data with a forwarded clock and a START.  The die wire of the clock runs from the real pin
place of fclk_out_* to that of fclk_in_*; both may lie inside the block (clock.edge_clocks.tap_um, else clock.landing_contract.pins), so its
length is not the gap between the blocks.  The data bits run straight across the gap at the port's window.  Delay that clock and data (or
clock and START) have in common cancels at the capture flop; only the difference counts.  Lengths are Manhattan over the relays of the edge.
A pin with no place in the plan is an error, never length 0.
--spec-out writes the fwd_wires of die_sta_related.py --ca-ring: per block pair and corner the least and the largest delay over its
landings, and fwd_wire_ports with each landing's own; early,late ps per um as given by --corner (no built-in value).  A corner with a
missing, negative or non-finite value, or with early above late, is refused (exit 2) before anything is written.
exit: 0 no landing over --diff-um, 1 at least one, 2 a pin place or partner edge is missing (all are listed)."""
import argparse
import json
import math
import sys


def place(orient, w, h, x, y):
    try:
        return {"R0": (x, y), "R180": (w - x, h - y), "MX": (x, h - y), "MY": (w - x, y)}[orient or "R0"]
    except KeyError:
        raise ValueError(f"orientation {orient} is not handled")


def pins(t):
    """{pin: (x, y)} of a type, block frame: edge_clocks.tap_um before the landing contract's own place (as kit and die draw it)"""
    ck = t.get("clock") or {}
    out = {p["name"]: tuple(p["xy_um"]) for p in (ck.get("landing_contract") or {}).get("pins") or [] if p.get("xy_um")}
    out.update({e["port"]: tuple(e["tap_um"]) for e in ck.get("edge_clocks") or [] if e.get("tap_um")})
    return out


class Die:
    def __init__(self, plan):
        self.types = plan["partition_types"]
        self.parts = {p["name"]: p for p in plan["partitions"]}
        self.pins = {}

    def xy(self, end):
        p = self.parts[end["part"]]
        tn = p["type"]
        if tn not in self.pins:
            self.pins[tn] = pins(self.types[tn])
        at = self.pins[tn].get(end["bus"])
        if at is None:
            raise LookupError(f"{end['part']}.{end['bus']} (type {tn}): no pin place in the plan")
        x, y = place(p.get("orient"), *self.types[tn]["outline_um"], *at)
        return p["origin_um"][0] + x, p["origin_um"][1] + y

    def box(self, part):
        p = self.parts[part]
        w, h = self.types[p["type"]]["outline_um"]
        return p["origin_um"][0], p["origin_um"][1], p["origin_um"][0] + w, p["origin_um"][1] + h

    def edge_um(self, e):
        pts = [self.xy(e["src"])] + [tuple(r["xy_um"]) for r in e.get("relays") or []] + [self.xy(e["dst"])]
        hops = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])]
        return sum(hops), max(hops), len(hops) - 1

    def gap_um(self, port):
        """straight data wire: the free space between the two blocks along the port's direction"""
        a, b = self.box(port["src"]["part"]), self.box(port["dst"]["part"])
        k = 0 if port["face"] in "EW" else 1
        return max(a[k] - b[k + 2], b[k] - a[k + 2], 0.0)


def rows(plan):
    d = Die(plan)
    edges = {e["id"]: e for e in plan["clock"]["landing_network"]["edges"]}
    ports = {p["id"]: p for p in plan["ports"]}
    out, err = [], []
    for eid, e in edges.items():
        if not eid.startswith("cland_clk__"):
            continue
        k = eid[len("cland_clk__"):]
        st, port = edges.get("cland_start__" + k), ports.get(k)
        if st is None or port is None:
            err.append(f"{eid}: no {'START edge' if st is None else 'data port'} of the same name")
            continue
        try:
            c, s = d.edge_um(e), d.edge_um(st)
        except LookupError as x:
            err.append(f"{eid}: {x.args[0]}")
            continue
        g = d.gap_um(port)
        out.append(dict(id=k, src=e["src"]["part"], src_type=d.parts[e["src"]["part"]]["type"], dst=e["dst"]["part"],
                        dst_type=d.parts[e["dst"]["part"]]["type"], clock_um=c[0], clock_relays=c[2], start_um=s[0], start_relays=s[2],
                        data_um=g, clock_minus_data_um=c[0] - g, clock_minus_start_um=c[0] - s[0]))
    return out, err


def corner(text):
    """NAME=EARLY,LATE -> (name, text of the pair); 0 <= early <= late, both finite: a reversed pair would make the check optimistic"""
    name, eq, v = text.partition("=")
    try:
        lo, hi = (float(x) for x in v.split(","))
    except ValueError:
        lo = hi = math.nan
    if not name or not eq or not (0 <= lo <= hi < math.inf):
        raise argparse.ArgumentTypeError(f"{text!r}: NAME=EARLY,LATE needs two finite values with 0 <= EARLY <= LATE")
    return name, v


def fwd_wires(R, corners, by_port=False):
    out = {}
    for name, v in corners.items():
        lo, hi = (float(x) for x in v.split(","))
        for r in R:
            c = out.setdefault(r["id"] if by_port else f"{r['src']}->{r['dst']}", {})
            e, l = r["clock_um"] * lo, r["clock_um"] * hi
            p = c.get(name, [e, l])
            c[name] = [round(min(p[0], e), 1), round(max(p[1], l), 1)]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--diff-um", type=float, default=100.0)
    ap.add_argument("--ps-per-um", type=float, default=0.65, help="repeated wire, plan_timing_audit.PS_PER_UM")
    ap.add_argument("--spec-in")
    ap.add_argument("--spec-out")
    ap.add_argument("--corner", action="append", type=corner, default=[], metavar="NAME=EARLY,LATE")
    a = ap.parse_args(argv)
    if bool(a.spec_out) != bool(a.corner):
        ap.error("--spec-out and --corner go together")
    cs = dict(a.corner)
    if len(cs) != len(a.corner):
        ap.error("--corner names a corner twice")
    try:
        R, err = rows(json.load(open(a.plan)))
    except (OSError, ValueError, KeyError) as x:
        print(f"LANDING-WIRE: cannot judge: {type(x).__name__}: {x}")
        return 2
    R.sort(key=lambda r: -max(abs(r["clock_minus_data_um"]), abs(r["clock_minus_start_um"])))
    cols = list(R[0]) if R else []
    with open(a.out, "w") as f:
        f.write("\t".join(cols + ["clock_minus_data_ps", "clock_minus_start_ps"]) + "\n")
        for r in R:
            f.write("\t".join(f"{r[c]:.1f}" if isinstance(r[c], float) else str(r[c]) for c in cols)
                    + f"\t{r['clock_minus_data_um'] * a.ps_per_um:.0f}\t{r['clock_minus_start_um'] * a.ps_per_um:.0f}\n")
    for x in err:
        print("LANDING-WIRE MISSING", x)
    if a.spec_out:
        spec = json.load(open(a.spec_in)) if a.spec_in else {}
        spec["fwd_wires"], spec["fwd_wire_ports"] = fwd_wires(R, cs), fwd_wires(R, cs, by_port=True)
        with open(a.spec_out, "w") as f:
            json.dump(spec, f, indent=1)
    nd = sum(abs(r["clock_minus_data_um"]) > a.diff_um for r in R)
    ns = sum(abs(r["clock_minus_start_um"]) > a.diff_um for r in R)
    print(f"LANDING-WIRE landings={len(R)} missing={len(err)} clock-data>{a.diff_um:g}um={nd} clock-START>{a.diff_um:g}um={ns}")
    return 2 if err or not R else int(bool(nd or ns))


if __name__ == "__main__":
    sys.exit(main())
