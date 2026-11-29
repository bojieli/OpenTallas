#!/usr/bin/env python3
"""QC-R3-STAV1 11-29 row STA-BTRESP (class C-LEG405, RC-QC-10/11): seat the btab response and write legs of every st_a type
within the 405 um budget, with 0 cycles, no RTL change, no define change.

Cause (D r002d plan 80b8f75a4394 and the live 77f2 place-only probe slw_st_a_v2__clf4365a62 placed_scan.tsv): the btab SRAM stack
sits between u_r1 and u_r2 (y 587..842) and STA-BTSEAT seated every bt_q capture flop g_read[g].q[i] at the stack W face.  Region
u_r<r> reads bt_q[32r+31:32r] (pins bt_q_p, E face), so the 32 bits of u_r0 (g 0,1) and of u_r3 (g 6,7) are 560..600 um from
their seats (placed 517 / 499 um, 5 repeaters, est 642 / 619 ps, plan_row none).  The write leg u_bin_b_tw_data_i/q[29+b, 1077+b,
1079] -> rq_addr[2..8] / rq_kind[0..1] / rq_we is 391..471 um on the same family (placed 462..469).  u_r0 and u_r3 pins are ~1000 um
apart, so no single seat reaches both: the fix is a per-bit seat at the midpoint (the capture flop is a flop, so each half is a
single-cycle hop of <= 300 um; the AND-OR pick in front of it is combinational and short).

Row, per sle_st_a_* / slw_st_a_* type (11):
  * relay_sites g_read[g].q[i] for g in (0, 1) -> block next to u_r0 and g in (6, 7) -> block next to u_r3: new block anchor chosen on
    a legal grid (no hard core + halo, no other relay site, no clock tap / reset consumer site, inside the outline) minimising the worst
    of (old seat -> new seat) and (new seat -> its bt_q_p pin); asserted <= LIMIT (default 380 um, 25 um under the 405 rule for the
    pin / gate offset).
  * relay_sites rq_we, rq_kind[0..1], rq_addr[2..8] (the 10 write-leg flops, only on types whose worst bin -> seat leg exceeds
    405 um): one block minimising the worst of (bin seat -> rq seat) and (rq seat -> west edge centre of the four SRAM macros).
Keys, names, defines, BT_LAT, masters and pins are not touched: only the values of existing relay_sites keys change.  u_sel, rq_re,
rq_word, rq_lo/hi and g_read q of regions u_r1 / u_r2 (<= 325 um) are left as they are.

usage: qc_sta_btresp_row.py IN OUT REPORT [--pins-dir DIR] [--limit UM]"""
import argparse
import hashlib
import json
import math
import os
import re
import sys

FAM = re.compile(r"^(sle|slw)_st_a_v")
PRE = "u_u_btab.u_bt.u_core"
RQ = "u_u_btab.u_bt"
PX, PY = 1.08, 0.27                 # seat pitch used by STA-BTSEAT / STA-BTLAT3
BIT_OF = {  # b_tw_data_i bit feeding each write-leg flop (kit netlist slw_st_a_v2__clf4365a62, 1_synth_odb.v)
    **{f"rq_addr[{b}]": 29 + b for b in range(2, 9)}, "rq_kind[0]": 1077, "rq_kind[1]": 1078, "rq_we": 1079}
RESP_REGIONS = (("u_r0", (0, 1)), ("u_r3", (6, 7)))   # (region, g_read slots): bt_q[32r+i] = g_read[(32r+i)//16].q[(32r+i)%16]


def L1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def r3(v):
    return [round(v[0], 3), round(v[1], 3)]


def pts(o, out, lim):
    """every [x, y] number pair or {x, y} / tap_um under o that falls in the outline (conservative collision set)"""
    if isinstance(o, dict):
        for k, v in o.items():
            pts(v, out, lim)
        if "x" in o and "y" in o and all(isinstance(o[k], (int, float)) for k in "xy"):
            out.append((o["x"], o["y"]))
    elif isinstance(o, list):
        if len(o) == 2 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in o):
            if -1 <= o[0] <= lim[0] + 1 and -1 <= o[1] <= lim[1] + 1:
                out.append((o[0], o[1]))
        else:
            for v in o:
                pts(v, out, lim)


class Obst:
    def __init__(self, t, skip_keys):
        self.out = t["outline_um"]
        self.rects = []
        for h in t.get("hard_cores", []):
            w, hh = h["outline_um"]
            if str(h.get("orient", "R0")) in ("R90", "R270", "MXR90", "MYR90"):
                w, hh = hh, w
            m = max(float(h.get("halo_um", 0.0)), 1.0) + 0.6
            x, y = h["origin_um"]
            self.rects.append((x - m, y - m, x + w + m, y + hh + m))
        self.cell = 4.0
        self.grid = {}
        allp = []
        for k, v in t.get("relay_sites", {}).items():
            if k not in skip_keys:
                allp.append((v[0], v[1]))
        for sect in ("clock", "reset"):
            pts(t.get(sect, {}), allp, self.out)
        for p in allp:
            self.grid.setdefault((int(p[0] // self.cell), int(p[1] // self.cell)), []).append(p)

    def free(self, x0, y0, x1, y1, m=1.6):
        if x0 < 6 or y0 < 6 or x1 > self.out[0] - 6 or y1 > self.out[1] - 6:
            return False
        for r in self.rects:
            if x1 + m > r[0] and x0 - m < r[2] and y1 + m > r[1] and y0 - m < r[3]:
                return False
        for gx in range(int((x0 - m) // self.cell), int((x1 + m) // self.cell) + 1):
            for gy in range(int((y0 - m) // self.cell), int((y1 + m) // self.cell) + 1):
                for p in self.grid.get((gx, gy), ()):
                    if x0 - m <= p[0] <= x1 + m and y0 - m <= p[1] <= y1 + m:
                        return False
        return True


def sites(anchor, n, cols):
    return [(anchor[0] + PX * (i % cols), anchor[1] + PY * (i // cols)) for i in range(n)]


def search(ob, ideal, n, cols, cost, radius=170.0):
    """min-cost legal anchor (x, y) of an n-flop block; coarse scan then local refine"""
    rows = (n + cols - 1) // cols
    w, h = PX * (cols - 1), PY * (rows - 1)
    best = None

    def scan(cx, cy, rad, sx, sy):
        nonlocal best
        x = cx - rad
        while x <= cx + rad:
            y = cy - rad
            while y <= cy + rad:
                if ob.free(x, y, x + w, y + h):
                    c = cost(sites((x, y), n, cols))
                    key = (c, L1((x, y), ideal))
                    if best is None or key < best[0]:
                        best = (key, (x, y))
                y += sy
            x += sx

    scan(ideal[0], ideal[1], radius, 4.32, 2.16)
    if best is None:
        return None
    scan(best[1][0], best[1][1], 6.0, PX, PY * 2)
    return best[1], best[0][0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("rep")
    ap.add_argument("--pins-dir")
    ap.add_argument("--limit", type=float, default=380.0)
    a = ap.parse_args()
    raw = open(a.src, "rb").read()
    q = json.loads(raw)
    pins_dir = a.pins_dir or os.path.dirname(os.path.abspath(a.src))
    pinc = {}
    rep = {"row": "STA-BTRESP", "base_sha256": hashlib.sha256(raw).hexdigest(), "limit_um": a.limit, "types": {}}
    sta = sorted(tn for tn in q["partition_types"] if FAM.match(tn))
    assert len(sta) == 11, sta
    for tn in sta:
        t = q["partition_types"][tn]
        rs = t["relay_sites"]
        cores = {h["inst"]: h for h in t["hard_cores"] if re.fullmatch(r"u_r[0-3]", h["inst"])}
        assert len(cores) == 4, (tn, sorted(cores))
        pf = cores["u_r0"]["pins_file"]
        if pf not in pinc:
            d = json.load(open(os.path.join(pins_dir, pf)))
            pinc[pf] = {x["name"]: x for x in (d["pins"] if isinstance(d, dict) else d)}
        pin = pinc[pf]
        banks = [h for h in t["hard_cores"] if h["inst"].startswith(f"u_bound.{PRE}.g_btb[")]
        assert len(banks) == 4, tn
        wedge = [(h["origin_um"][0], h["origin_um"][1] + h["outline_um"][1] / 2.0) for h in banks]
        ent = rep["types"].setdefault(tn, {})
        moved = {}
        # ---- response blocks
        for inst, gs in RESP_REGIONS:
            c = cores[inst]
            r = int(inst[3])
            keys = [f"{PRE}.g_read[{(32 * r + i) // 16}].q[{(32 * r + i) % 16}]" for i in range(32)]
            assert {int(k.split("[")[1].split("]")[0]) for k in keys} == set(gs), (tn, inst)
            old = [tuple(rs[k]) for k in keys]
            pp = [(c["origin_um"][0] + pin[f"bt_q_p[{i}]"]["x"], c["origin_um"][1] + pin[f"bt_q_p[{i}]"]["y"]) for i in range(32)]
            before = max(L1(o, p) for o, p in zip(old, pp))
            ob = Obst(t, set(keys))
            mid = (sum((o[0] + p[0]) / 2 for o, p in zip(old, pp)) / 32, sum((o[1] + p[1]) / 2 for o, p in zip(old, pp)) / 32)
            cost = lambda S, old=old, pp=pp: max(max(L1(o, s), L1(s, p)) for o, s, p in zip(old, S, pp))   # noqa: E731
            res = search(ob, (mid[0] - PX * 3.5, mid[1] - PY * 1.5), 32, 8, cost)
            assert res, (tn, inst, "no legal block")
            anc, worst = res
            assert worst <= a.limit, (tn, inst, worst)
            for k, s in zip(keys, sites(anc, 32, 8)):
                moved[k] = r3(s)
            ent[inst] = {"before_max_um": round(before, 1), "anchor": r3(anc), "after_max_um": round(worst, 1), "bits": 32}
        # ---- write leg
        binc = {n: rs.get(f"u_bin_b_tw_data_i/q[{b}]") for n, b in BIT_OF.items()}
        assert all(binc.values()), (tn, [n for n, v in binc.items() if not v])
        names = list(BIT_OF)
        cur = [tuple(rs[f"{RQ}.{n}"]) for n in names]
        wbefore = max(L1(tuple(binc[n]), c) for n, c in zip(names, cur))
        wbefore2 = max(L1(c, w) for c in cur for w in wedge)
        ent["write"] = {"before_max_um": round(max(wbefore, wbefore2), 1)}
        if max(wbefore, wbefore2) > 405.0:
            ob = Obst(t, {f"{RQ}.{n}" for n in names})
            bins = [tuple(binc[n]) for n in names]
            cost = lambda S: max(max(L1(b, s) for b, s in zip(bins, S)), max(L1(s, w) for s in S for w in wedge))   # noqa: E731
            bc = (sum(b[0] for b in bins) / 10, sum(b[1] for b in bins) / 10)
            wc = (sum(w[0] for w in wedge) / 4, sum(w[1] for w in wedge) / 4)
            res = search(ob, ((bc[0] + wc[0]) / 2, (bc[1] + wc[1]) / 2), 10, 5, cost, radius=140.0)
            assert res, (tn, "write", "no legal block")
            anc, worst = res
            assert worst <= a.limit, (tn, "write", worst)
            for n, s in zip(names, sites(anc, 10, 5)):
                moved[f"{RQ}.{n}"] = r3(s)
            ent["write"].update(anchor=r3(anc), after_max_um=round(worst, 1), moved=10)
        else:
            ent["write"]["moved"] = 0
        clash = [k for k in moved if k not in rs]
        assert not clash, (tn, clash[:3])
        rs.update(moved)
        ent["relay_sites_changed"] = len(moved)
    json.dump(q, open(a.dst, "w"), indent=1, ensure_ascii=False)
    open(a.dst, "a").write("\n")
    json.dump(rep, open(a.rep, "w"), indent=1)
    print("STA-BTRESP", sum(v["relay_sites_changed"] for v in rep["types"].values()), "relay_sites values moved on", len(sta), "types")


if __name__ == "__main__":
    main()
