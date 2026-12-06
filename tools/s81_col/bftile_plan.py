#!/usr/bin/env python3
"""bftile_plan.py BASE_MINI.json TILE_BOUND.sv OUT.json: mini plan of one BFTILE form (TILES2-BFT 12-06).

BASE = the signed h9_r2 BFTILE mini plan (REDESIGN-COL/bftile/plan/mini.final.json): same 13 hard cores, same placement, same clock tap plan.  What changes per form is
the boundary: the kit ports of the emitted tile (bftile_wrap.py: xai_i xbi_i cc_i pl_i fr_i in; qa_o qb_o qp_o cc_o lane_w_o lane_e_o so_o out; the reset is the kit port arst_n),
so buses / contents bind / die ports / lanes / latency lanes are regenerated from the emitted module header, windows spread over a wide band of the S edge (RADICAL: 4 x the h9_r2
window, 0.2 um per bit instead of 0.1), and relay_rank_sites (seats of relays that only exist in the h9_r2 RTL) are dropped.
  python3 bftile_plan.py BASE TILE_BOUND OUT [--x0 300 --x1 866]"""
import json, re, sys

TYPE = "ot_s81_bftile__t1"
ORDER = ["lane_w_o", "xai_i", "xbi_i", "cc_i", "pl_i", "fr_i", "qa_o", "qb_o", "qp_o", "cc_o", "so_o", "lane_e_o"]


def tile_ports(text):
    """-> {name: (dir, width)} of the emitted ..._bound module header, excluding clk and rst_i (the kit reset is arst_n, the clock is the tap plan)"""
    hdr = text[text.index("module "):text.index("\n);")]
    out = {}
    for d, w, n in re.findall(r"(input|output)\s+wire\s*(?:\[(\d+):0\])?\s*(\w+)", hdr):
        if n not in ("clk", "rst_i"):
            out[n] = ("in" if d == "input" else "out", int(w) + 1 if w else 1)
    return out


def make(base, ports, x0=300.0, x1=866.0):
    names = [n for n in ORDER if n in ports]
    assert set(names) == set(ports), (sorted(ports), names)
    small = sum(1 for n in names if ports[n][1] <= 20)
    tot = sum(ports[n][1] for n in names if ports[n][1] > 20)
    gap = 0.1
    per = (x1 - x0 - gap * (len(names) - 1) - 1.6 * small) / tot
    buses, x = [], x0
    for n in names:
        d, w = ports[n]
        wd = w * per if w > 20 else 1.6
        buses.append(dict(dir=d, face="S", kind="data", layers=["M7", "M5", "M3"], name=n, order="lsb_low", width=w, window_um=[round(x, 3), round(x + wd, 3)]))
        x += wd + gap
    p = json.loads(json.dumps(base))
    t = p["partition_types"][TYPE]
    t["buses"] = buses
    t["relay_rank_sites"] = {}
    bind = {"clk": "clk"}
    bind.update({n: "bus:" + n for n in names})
    t["contents"][0]["bind"] = bind
    pl, ln, lat = [], [], {}
    for n in names:
        d, w = ports[n]
        src, dst = ({"part": "@die", "bus": n}, {"part": "bf0", "bus": n}) if d == "in" else ({"part": "bf0", "bus": n}, {"part": "@die", "bus": n})
        pl.append({"id": "p_" + n, "kind": "data", "width": w, "src": src, "dst": dst})
        ln.append({"id": "l_" + n, "ports": ["p_" + n], "fixed_cycles": 0})
        lat["l_" + n] = {"cycles": 1, "stations": 0, "boundary": 1, "faces": 1, "fixed": 0, "natural": 1, "pad": 0, "param": "LAT_L_" + n.upper()}
    p["ports"], p["lanes"], p["latency"] = pl, ln, {"lanes": lat}
    t["note"] = "TILES2-BFT 12-06: BFTILE form plan derived from the h9_r2 BFTILE mini plan (same cores / placement / taps); boundary regenerated from the emitted tile"
    return p


if __name__ == "__main__":
    a = sys.argv[1:]
    x0 = float(a[a.index("--x0") + 1]) if "--x0" in a else 300.0
    x1 = float(a[a.index("--x1") + 1]) if "--x1" in a else 866.0
    base = json.load(open(a[0])); ports = tile_ports(open(a[1]).read())
    json.dump(make(base, ports, x0, x1), open(a[2], "w"), indent=1)
    print("buses", len(ports), "bits", sum(w for _, w in ports.values()))
