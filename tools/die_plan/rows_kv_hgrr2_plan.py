#!/usr/bin/env python3
"""KV-HGRR2 part B 12-03: opt-in plan row for the hg bound-wrapper setup misses (one clock over 0.9-1.5 mm of wire).

Usage (row_gate script row, stacked on K3HGR; independent of the HGV3 seat row and the leaf-RTL rows):
  rows_kv_hgrr2_plan.py PLAN_IN PLAN_OUT REPORT [ASBUILT [PARTS]]
  --row "script:.../rows_kv_hgrr2_plan.py::{in} {out} {report} <the gate's --asbuilt path, tree-relative>"
PARTS = comma list (default all but leaf): bins,krsp,kf,rls,si,soft,efault,leaf.  kf reprices lanes (+1, needs --types all); the others add no
lane cycle.  Run from the tree root (hard-core LEFs are tree-relative).  Every kv3_hg_v* type is treated by the same rules.

Delay model (TT post-place, KV-HGRR measurements): hop_ps = clk->Q + K * um + capture.  K = 0.60 nominal, 0.63 for the
threshold (measured 0.55-0.63 on buffered runs).  Budget = 833 + 42 (gate) ps.  Capture into a hard-core pin = macro
clock tree - library setup of the STA reports (q0 s2/s3 63 ps, rsp_data 134, si 149).  L_max = (875 - clkq - cap) / K.

  bins   u_bin_i_{head,hst}..fts_s_b.q[34]: seat between the landing band (launch) and the ectl q0 s3/s2 pins at the free
         point whose WORSE hop is smallest, both distances measured through the streets (no path over a hard core).
         A hop over L_max would need +1 stage: the row then refuses and names the bus and the hop.
  krsp   u_lpad_i_slg_Q_N_krsp.q[1..1024] (rsp_data[k-1], the shared last pad flop of 2-3 ectl columns): FIRM at the
         street point with the smallest worst pin distance (the KV-HG-CDE LPADFENCE form, there for v1p5 only; a type
         that already has the keys keeps them).  0 cycles; r[0..4] stay (their hops are checked).
  kf     ectl q0 fault -> face: over L_max -> one native station on out bus o_ectl_Q_N_kf near the path midpoint,
         +1 declared cycle on every lane leaving that bus (sticky fault status: no token-path cycle).
  rls    reg_leaf_split: a copy whose consumer pin group lies BEHIND another hard core (both L routes cross it) gets
         that pin pattern moved to its own copy, sited in the street at the pins.  0 cycles, + one register bank.
  si     u_ep.si[k] shared by ectl q1 and q3 (compact_si is a prefix: q1 si[282:0], q3 si[536:0]; k < 25 also feed q0 / q2
         and are left).  GPL leaves them between the macros beside the q1 pins, and the q3 net then runs down into the
         street under the ectl row and back up (866 um path, -44..-83 ps).  One seat block in that street balancing the D
         side (measured u_ep.qq cluster) and both pin sides.  No copy: all three legs close from one site.  0 cycles.
  soft   reset tail r6.q between the four ectl rst_n pins; u_head0_u_score.u_rof.q toward its head0_e0 kt pins;
         kv3_hg_v3 ep.g_ch[1].u_chain.y between its cc.q cone and the zo face.  0 cycles.
  Not seated on purpose: ep.rq -> u_e* (the A3 leaf part gives the write side its own rqw_q copy, one sink cluster),
  ep.jd_q (measured met, KV-HGV3), ftg ti_b -> rls_a (453 ps slew on the launch pin: a repair defect, not a seat).
  efault asbuilt.efault_stage also covers the hg types (the exclusion was lane ownership, not a technical limit: D27 row
         r6 11-20 staged "every non-hg type; hg / hgi: FABLE-FIX-KV-HGI", which never added its row).  Monitor path only:
         fault seen D cycles later, 0 lane cycles.
"""
import collections
import copy
import json
import math
import os
import re
import stat
import sys
from pathlib import Path

K_NOM, K_PESS = 0.60, 0.63
BUDGET = 833.0 + 42.0
CLKQ_FF, CLKQ_RING, CLKQ_MACRO, SETUP_FF = 76.0, 55.0, 130.0, 24.0
CAP_Q0S, CAP_RSP, CAP_SI = 63.0, 134.0, 149.0
GRID = 2.16
CW, CH = 1.404, 0.27                     # flop seat cell of the bit-site rows
SITE_CLEAR = 1.0                         # seats stay this far from a hard core
PARTS = ("bins", "krsp", "kf", "rls", "si", "soft", "efault")
# part `leaf` (integrator): seats for the flops the merged hg leaves add; only valid on a tree whose ep leaf the combined row
# (rows_kv_hgrr2.py) has rewritten, so it is never in the default part list
ALL_PARTS = PARTS + ("leaf",)
BINS = (("i_head_Q_N_N__u_fts_s_b", "s3"), ("i_hst_Q_N_N_sN_s_b", "s2"))
KRSP = "i_slg_Q_N_krsp"
KF = "o_ectl_Q_N_kf"
# krsp_q[k] = rsp_data[k-1]; slices of qkd_ectlk_columns (gen_ectlk_pc.py): core -> (first, last) rsp_data bit; the LEF pins
# keep the wrapper bit index (q1: rsp_data[256..1023])
SLICES = {"ectl_q0": (0, 511), "ectl_q1": (256, 1023), "ectl_q2": (0, 767), "ectl_q3": (512, 1023)}
SI_BITS = range(25, 283)
EP = "u_astk_u_strip_u_strip_g_ep_p_u_ep"
SI_KEY = EP + ".si[{}]"
R6_KEY = "u_rs_ri_astk_u_strip_g_er_chain_u_er_g_owner_p_u_owner_rst_n_r6.q"
SCORE_KEY = "u_head0_u_score.u_rof.q[{}]"
Y_KEY = EP + ".g_ch[1].u_chain.y[{}]"
# Soft-logic ends the plan does not site: medians read from the 3_place DBs of kv3_hg_v1p6 and kv3_hg_v3 (K3 hg-relay
# placements, netlist dump 12-03; record physical/die_plan/qwen_kvsys/hgrr2_1203/B/anchors.json).  Every type but v3 takes
# the v1p6 figures (same ep leaf face split).
ANCHORS = {
    "default": dict(si_d=(598.0, 1258.0), rs_r=(641.0, 1030.0), score_sb=(281.0, 585.0), score_pf=(68.0, 749.0)),
    "kv3_hg_v3": dict(si_d=(455.0, 1317.0), rs_r=(642.0, 854.0), score_sb=(277.0, 590.0), score_pf=(68.0, 642.0),
                      y_cc=(256.0, 586.0), y_out=(69.0, 1515.0)),
}
# zero-wire logic inside a soft leg (ps), read off the STA reports
LOGIC_SI_D, LOGIC_SCORE, LOGIC_Y = 150.0, 170.0, 350.0
# soft ends of the leaf seats: medians of the launch / capture flops on the failing paths of the K3 placements (epyc9
# KV-HGRR/out/{v3,v1p2,v1p3r838,v1p6,r889}/path_xy.tsv; u_sa seq regs r889; kv3_hg_v1p3__r81da466fe so_q from KV-HGRR2 A3;
# kv3_hg_v3 valid_out = the KV-HGV3 seat).  Types without a figure take `default`.  The macro and face ends are plan geometry.
LEAF_ANCHORS = {
    "default": dict(so_wd=(540.0, 995.0), sa=(599.0, 1132.0), valid=(301.0, 805.0), xo0=(913.0, 1229.0)),
    "kv3_hg_v1__r889141819": dict(so_wd=(514.0, 985.0)),
    "kv3_hg_v1p2": dict(so_wd=(652.0, 953.0)),
    "kv3_hg_v1p3__r81da466fe": dict(so_wd=(581.0, 905.0)),
    "kv3_hg_v1p6": dict(so_wd=(624.0, 997.0)),
    "kv3_hg_v3": dict(so_wd=(332.0, 819.0), valid=(318.0, 606.0), xo0=(139.0, 1226.0)),
}
CAP_SRAM = 100.0                          # capture into the leaf's score SRAM pins (setup less clock arrival)
LOGIC_SCW, LOGIC_SA, LOGIC_RCE, LOGIC_SE, LOGIC_XO = 40.0, 150.0, 40.0, 150.0, 100.0
LEAF_MARKS = ("HGRR2-A1", "HGRR2-A3", "scw_d", "se_fq", "k_sc")
EP_RTL = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
HG_EFAULT_OLD, HG_EFAULT_NEW = "kv3_(?!hg|pv).*", "kv3_(?!hgi|pv).*"


def lmax(clkq, cap, k=K_PESS):
    return (BUDGET - clkq - cap) / k


def hop_ps(um, clkq, cap, k=K_NOM):
    return clkq + k * um + cap


def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def hg_types(plan):
    return sorted(t for t in plan["partition_types"] if t.startswith("kv3_hg_v"))


# ---------------- geometry from the plan and the LEFs ----------------
def lef_pins(path):
    txt = Path(path).read_text()
    out = {}
    for m in re.finditer(r"^\s*PIN\s+(\S+)\s*\n(.*?)^\s*END\s+\1\s*$", txt, re.S | re.M):
        r = re.search(r"RECT\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", m.group(2))
        if r:
            x0, y0, x1, y1 = map(float, r.groups())
            out[m.group(1)] = ((x0 + x1) / 2.0, (y0 + y1) / 2.0)
    return out


def orient_xy(o, x, y, w, h):
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[o]


class Geo:
    def __init__(self, t, lefs=None, root="."):
        self.t = t
        self.W, self.H = t["outline_um"][:2]
        self.cores = {h["inst"]: h for h in t.get("hard_cores", [])}
        self.boxes = {n: (h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0],
                          h["origin_um"][1] + h["outline_um"][1]) for n, h in self.cores.items()}
        self.lefs = {} if lefs is None else lefs
        self.root = Path(root)

    def pins(self, core):
        h = self.cores[core]
        rel = h["lef"]
        if rel not in self.lefs:
            self.lefs[rel] = lef_pins(self.root / rel)
        ox, oy = h["origin_um"]
        w, hh = h["outline_um"]
        out = {}
        for n, (x, y) in self.lefs[rel].items():
            px, py = orient_xy(h.get("orient", "R0"), x, y, w, hh)
            out[n] = (ox + px, oy + py)
        return out

    def pin(self, core, name):
        p = self.pins(core)
        if name not in p:
            raise ValueError(f"{core}: LEF pin {name} not found")
        return p[name]

    def blocked(self, x, y, clear=SITE_CLEAR):
        if not (clear <= x <= self.W - clear and clear <= y <= self.H - clear):
            return True
        return any(b[0] - clear < x < b[2] + clear and b[1] - clear < y < b[3] + clear for b in self.boxes.values())

    # street (geodesic) Manhattan distance: breadth-first over the grid cells outside every hard core
    def _grid(self):
        if not hasattr(self, "_g"):
            nx, ny = int(self.W / GRID) + 1, int(self.H / GRID) + 1
            free = bytearray(b"\x01") * (nx * ny)
            for b in self.boxes.values():
                for j in range(max(0, int(math.floor(b[1] / GRID)) + 1), min(ny, int(math.ceil(b[3] / GRID)))):
                    for i in range(max(0, int(math.floor(b[0] / GRID)) + 1), min(nx, int(math.ceil(b[2] / GRID)))):
                        free[j * nx + i] = 0
            self._g = (nx, ny, free)
        return self._g

    def street_dist(self, src):
        """distance (um) from point src to every free grid cell; a src on a core edge starts at the nearest free cells"""
        nx, ny, free = self._grid()
        INF = float("inf")
        d = [INF] * (nx * ny)
        ci, cj = int(round(src[0] / GRID)), int(round(src[1] / GRID))
        seeds = []
        for r in range(0, 130):         # a pin inside a macro (rst_n) starts at the nearest street ring
            for dj in range(-r, r + 1):
                for di in range(-r, r + 1):
                    i, j = ci + di, cj + dj
                    if max(abs(di), abs(dj)) == r and 0 <= i < nx and 0 <= j < ny and free[j * nx + i]:
                        seeds.append((md((i * GRID, j * GRID), src), j * nx + i))
            if seeds:
                break
        if not seeds:
            raise ValueError(f"no street cell near {src}")
        import heapq
        q = []
        for v, n in seeds:
            if v < d[n]:
                d[n] = v
                heapq.heappush(q, (v, n))
        while q:
            v, n = heapq.heappop(q)
            if v > d[n]:
                continue
            i, j = n % nx, n // nx
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < nx and 0 <= b < ny:
                    m = b * nx + a
                    if free[m] and v + GRID < d[m]:
                        d[m] = v + GRID
                        heapq.heappush(q, (v + GRID, m))
        return d

    def at(self, dist, p):
        """a street_dist() field read at the free cell nearest p"""
        nx, ny, free = self._grid()
        ci, cj = int(round(p[0] / GRID)), int(round(p[1] / GRID))
        near = [(md((i * GRID, j * GRID), p), dist[j * nx + i]) for j in range(max(0, cj - 8), min(ny, cj + 9))
                for i in range(max(0, ci - 8), min(nx, ci + 9)) if free[j * nx + i] and dist[j * nx + i] != float("inf")]
        if not near:
            raise ValueError(f"no street cell near {p}")
        off, v = min(near)
        return v + off

    def cells(self):
        nx, ny, free = self._grid()
        for j in range(ny):
            for i in range(nx):
                if free[j * nx + i] and not self.blocked(i * GRID, j * GRID):
                    yield j * nx + i, (i * GRID, j * GRID)


class Occupancy:
    """seat cells taken by the plan's own sites (relay_sites, station banks) and by this row"""

    def __init__(self, geo):
        self.geo = geo
        self.used = collections.defaultdict(list)
        t = geo.t
        for v in (t.get("relay_sites") or {}).values():
            self.add(v)
        for s in (t.get("ft_slots") or []) + (t.get("internal_stations") or []):
            for bank in s.get("bit_sites_um") or []:
                for v in bank:
                    self.add(v)

    def add(self, v):
        self.used[int(v[1] // CH)].append(float(v[0]))

    def free(self, x, y):
        if self.geo.blocked(x, y) or self.geo.blocked(x + CW / 2, y):
            return False
        return all(abs(x - u) >= CW - 1e-6 for u in self.used.get(int(y // CH), ()))

    def take(self, x, y, span=200):
        """the free seat cell nearest (x, y): rows of CH, columns of CW"""
        x0, y0 = round(x / 0.054) * 0.054, (math.floor(y / CH) + 0.5) * CH
        best = None
        for dc in range(0, span):
            if best is not None and dc * CW >= best[0]:
                break
            for dr in range(0, 40):
                cost = dc * CW + dr * CH
                if best is not None and cost >= best[0]:
                    break
                for sx in {dc, -dc}:
                    for sr in {dr, -dr}:
                        p = (x0 + sx * CW, y0 + sr * CH)
                        if self.free(*p) and (best is None or cost < best[0]):
                            best = (cost, p)
        if best is None:
            raise ValueError(f"no free seat near ({x:.1f}, {y:.1f})")
        p = [round(best[1][0], 3), round(best[1][1], 3)]
        self.add(p)
        return p


def set_seat(t, key, site):
    sites = t.setdefault("relay_sites", {})
    if key in sites:
        raise ValueError(f"{key} already seated at {sites[key]}")
    sites[key] = site


def best_point(geo, cache, terms):
    """terms = [(far point, clkq_ps, capture_ps incl. logic)]: the free street cell whose worst leg (nominal ps, street
    distance) is smallest -> (point, [street um per term])"""
    key = (tuple((tuple(p), a, b) for p, a, b in terms), tuple(sorted(geo.boxes.values())))
    if key not in cache:
        ds = [geo.street_dist(p) for p, _a, _b in terms]
        # legs within 10 ps of each other are equal: then the shortest total wire (no seat beyond its sinks)
        best = min(geo.cells(), key=lambda c: (round(max(hop_ps(d[c[0]], a, b) for d, (_p, a, b) in zip(ds, terms)) / 10.0),
                                              sum(d[c[0]] for d in ds)))
        cache[key] = (best[1], [d[best[0]] for d in ds])
    return cache[key]


def pess(um, term):
    return round(hop_ps(um, term[1], term[2], K_PESS))


# ---------------- parts ----------------
def part_bins(t, geo, occ, cache):
    bands = (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {})
    rep = {}
    for bus, port in BINS:
        if bus not in bands:
            raise ValueError(f"no landing band for {bus}")
        r = bands[bus]["rect_um"]
        a = ((r[0] + r[2]) / 2.0, (r[1] + r[3]) / 2.0)
        width = next(b["width"] for b in t["buses"] if b["name"] == bus)
        pins = [geo.pin("ectl_q0", f"{port}[{i}]") for i in range(width)]
        b = (sum(p[0] for p in pins) / width, sum(p[1] for p in pins) / width)
        key = (a, b, tuple(sorted(geo.boxes.values())))
        if key not in cache:
            da, db = geo.street_dist(a), geo.street_dist(b)
            best = min(geo.cells(), key=lambda c: (max(hop_ps(da[c[0]], CLKQ_RING, SETUP_FF), hop_ps(db[c[0]], CLKQ_FF, CAP_Q0S)),
                                                  da[c[0]] + db[c[0]]))
            cache[key] = (best[1], da[best[0]], db[best[0]], md(a, b))
        p, d1, d2, direct = cache[key]
        h1, h2 = hop_ps(d1, CLKQ_RING, SETUP_FF), hop_ps(d2, CLKQ_FF, CAP_Q0S)
        ok = d1 <= lmax(CLKQ_RING, SETUP_FF) and d2 <= lmax(CLKQ_FF, CAP_Q0S)
        if not ok:
            raise ValueError(f"{bus}: seat cannot close, hops {d1:.0f} / {d2:.0f} um (L_max {lmax(CLKQ_RING, SETUP_FF):.0f} / "
                             f"{lmax(CLKQ_FF, CAP_Q0S):.0f}): needs +1 stage on {bus} with its sibling lanes")
        seats = {}
        for i in range(width):
            s = occ.take(p[0] + (i // 17) * 2 * CW, p[1] + (i % 17 - 8) * 2 * CH)
            set_seat(t, f"u_bin_{bus}.q[{i}]", s)
            seats[i] = s
        w1 = max(md(a, s) - md(a, p) for s in seats.values())
        w2 = max(md(b, s) - md(b, p) for s in seats.values())
        rep[bus] = dict(launch_um=[round(v, 1) for v in a], pin_um=[round(v, 1) for v in b], direct_um=round(direct),
                        seat_um=[round(v, 1) for v in p], seats=width, hop_um=[round(d1), round(d2)],
                        hop_ps_nom=[round(h1), round(h2)],
                        hop_ps_pess=[round(hop_ps(d1 + w1, CLKQ_RING, SETUP_FF, K_PESS)), round(hop_ps(d2 + w2, CLKQ_FF, CAP_Q0S, K_PESS))],
                        budget_ps=BUDGET, cycles=0)
    return rep


def x_streets(geo, y0, y1):
    """free x intervals over the whole y span [y0, y1]"""
    blk = sorted((b[0] - SITE_CLEAR, b[2] + SITE_CLEAR) for b in geo.boxes.values() if b[1] < y1 and b[3] > y0)
    out, x = [], SITE_CLEAR
    for a, b in blk:
        if a - x > 2 * CW:
            out.append((x, a))
        x = max(x, b)
    if geo.W - SITE_CLEAR - x > 2 * CW:
        out.append((x, geo.W - SITE_CLEAR))
    return out


def minmax_x(streets, pins, y):
    """(worst L1, x, y) of the street point with the smallest worst distance to pins"""
    xs = [p[0] for p in pins]
    mid = (min(xs) + max(xs)) / 2.0
    best = None
    for a, b in streets:
        x = min(max(mid, a + CW), b - CW)
        w = max(md((x, y), p) for p in pins)
        if best is None or w < best[0]:
            best = (w, x, y)
    return best


def krsp_pins(geo):
    pp = {c: geo.pins(c) for c in SLICES}
    out = {}
    for k in range(1, 1025):
        pins = {c: pp[c][f"rsp_data[{k - 1}]"] for c, (lo, hi) in SLICES.items() if lo <= k - 1 <= hi}
        out[k] = pins
    return out


def part_krsp(t, geo, occ, cache):
    key = "u_lpad_" + KRSP + ".q[{}]"
    pins = krsp_pins(geo)
    sites = t.get("relay_sites") or {}
    limit = lmax(CLKQ_FF, CAP_RSP)
    have = [k for k in pins if key.format(k) in sites]
    if have and len(have) != len(pins):
        raise ValueError(f"partial krsp tail seats present ({len(have)}/{len(pins)})")
    seats = {}
    if have:
        seats = {k: sites[key.format(k)] for k in pins}
    else:
        ally = [p[1] for v in pins.values() for p in v.values()]
        streets = x_streets(geo, min(ally), max(ally))
        for k, v in sorted(pins.items()):
            pts = list(v.values())
            y = sum(p[1] for p in pts) / len(pts)
            w, x, y = minmax_x(streets, pts, y)
            seats[k] = occ.take(x, y)
            set_seat(t, key.format(k), seats[k])
    worst = max(md(seats[k], p) for k in pins for p in pins[k].values())
    if worst > limit:
        raise ValueError(f"krsp tail: worst flop->pin {worst:.0f} um > {limit:.0f}: needs per-core tail copies")
    street = 0.0
    for c in SLICES:
        ks = [k for k in pins if c in pins[k]]
        cen = (sum(pins[k][c][0] for k in ks) / len(ks), sum(pins[k][c][1] for k in ks) / len(ks))
        ck = ("krsp", cen, tuple(sorted(geo.boxes.values())))
        if ck not in cache:
            cache[ck] = geo.street_dist(cen)
        for k in ks[::16]:
            street = max(street, geo.at(cache[ck], seats[k]) + md(pins[k][c], cen))
    if street > limit:
        raise ValueError(f"krsp tail: street run to a consumer pin {street:.0f} um > {limit:.0f}: needs per-core tail copies")
    rows = [r for r in t.get("internal_stations", []) if r.get("conn") == "bus:" + KRSP]
    w = sum(r["bits"] for r in rows)
    n = len(rows[0]["regs_um"])
    cen = [tuple(sum(r["regs_um"][j][a] * r["bits"] for r in rows) / w for a in (0, 1)) for j in range(n)]
    chain = [tuple(rows[0]["from_um"])] + cen
    hops = [round(md(p, q)) for p, q in zip(chain, chain[1:])]
    tail_in = max(md(cen[-1], s) for s in seats.values())
    ff = lmax(CLKQ_FF, SETUP_FF)
    if max(hops + [tail_in]) > ff:
        raise ValueError(f"krsp r chain hop {max(hops + [tail_in]):.0f} um > {ff:.0f}: re-spread r[]")
    return dict(kept=bool(have), seats=0 if have else len(seats), columns=sorted({int(s[0] // 10) * 10 for s in seats.values()}),
                max_pin_um=round(worst), max_street_um=round(street), max_pin_ps_pess=round(hop_ps(worst, CLKQ_FF, CAP_RSP, K_PESS)), L_max_um=round(limit),
                r_hops_um=hops, r4_to_q_um=round(tail_in), r_respread=False, cycles=0)


def part_kf(plan, tn, geo, face_pt):
    t = plan["partition_types"][tn]
    rows = t.setdefault("internal_stations", [])
    if any(r.get("conn") == "bus:" + KF for r in rows):
        raise ValueError(f"{tn}: bus {KF} already stationed")
    a = geo.pin("ectl_q0", "fault[0]")
    b = face_pt(tn, KF)
    direct = md(a, b)
    limit = lmax(CLKQ_MACRO, SETUP_FF)
    if direct <= limit:
        return dict(stationed=False, direct_um=round(direct), L_max_um=round(limit))
    da, db = geo.street_dist(a), geo.street_dist(b)
    best = min(geo.cells(), key=lambda c: (max(hop_ps(da[c[0]], CLKQ_MACRO, SETUP_FF), hop_ps(db[c[0]], CLKQ_FF, SETUP_FF)),
                                          da[c[0]] + db[c[0]]))
    p, d1, d2 = [round(v, 2) for v in best[1]], da[best[0]], db[best[0]]
    if d1 > limit or d2 > lmax(CLKQ_FF, SETUP_FF):
        raise ValueError(f"{tn}: kf one station not enough ({d1:.0f} / {d2:.0f} um)")
    rows.append({"bits": 1, "capture": "face bus " + KF, "conn": "bus:" + KF, "from_um": [round(v, 3) for v in a],
                 "launch": "core ectl_q0.fault", "regs_um": [p], "to_um": [round(v, 3) for v in b],
                 "note": f"KV-HGRR2-B 12-03: q0 fault -> face {direct:.0f} um (-103..-125 ps at 3_place), one station, +1 fault lane cycle"})
    return dict(stationed=True, direct_um=round(direct), station_um=p, hop_um=[round(d1), round(d2)],
                hop_ps_pess=[round(hop_ps(d1, CLKQ_MACRO, SETUP_FF, K_PESS)), round(hop_ps(d2, CLKQ_FF, SETUP_FF, K_PESS))])


def kf_lanes(plan, types):
    """lane ids fed by the kf out bus of an instance of `types`; every port of such a lane must be that bus"""
    parts = plan["partitions"]
    items = parts.items() if isinstance(parts, dict) else ((p["name"], p) for p in parts)
    insts = {n for n, p in items if p.get("type") in types}
    ports = {p["id"] for p in plan["ports"] if p["src"].get("bus") == KF and p["src"].get("part") in insts}
    ids = []
    for lane in plan["lanes"]:
        hit = ports & set(lane["ports"])
        if hit:
            if set(lane["ports"]) - ports:
                raise ValueError(f"lane {lane['id']}: mixes the hg {KF} bus with other ports")
            ids.append(lane["id"])
    if not ids:
        raise ValueError(f"no lane leaves {KF} of {types}")
    return ids


def price_kf(plan, ids):
    groups = []
    gl = plan.get("latency_groups") or []
    for g in (gl.values() if isinstance(gl, dict) else gl):
        s = json.dumps(g)
        hit = [i for i in ids if re.search(r'"%s"' % re.escape(str(i)), s)]
        if hit:
            groups.append(dict(group=g.get("name", g.get("id")) if isinstance(g, dict) else None, hit=len(hit)))
    for lane in plan["lanes"]:
        if lane["id"] in ids:
            lane["fixed_cycles"] = int(lane.get("fixed_cycles") or 0) + 1
            lane["note"] = lane.get("note", "") + " | KV-HGRR2-B +1 ectl fault station"
    for i in ids:
        lat = plan["latency"]["lanes"][i]
        for k in ("fixed", "natural", "cycles"):
            lat[k] += 1
    return groups


def crosses(geo, p, q, skip):
    """both L routes p -> q pass through a hard core other than `skip`"""
    def lseg(a, c, b, box):
        eps = 1e-3
        def one(u, v):
            x0, x1 = sorted((u[0], v[0])); y0, y1 = sorted((u[1], v[1]))
            return x0 - eps < box[2] and x1 + eps > box[0] and y0 - eps < box[3] and y1 + eps > box[1]
        return one(a, c) or one(c, b)
    for c in ((q[0], p[1]), (p[0], q[1])):
        if not any(lseg(p, c, q, box) for n, box in geo.boxes.items() if n != skip):
            return False
    return True


def pattern_pins(geo, pat):
    """(consumer core, [pin points]) of a reg_leaf_split pin pattern '<u_core>.<port glob>'"""
    import fnmatch
    inst, port = pat.split(".", 1)
    core = inst[2:] if inst.startswith("u_") else inst
    if core not in geo.cores:
        return None, []
    return core, [v for n, v in geo.pins(core).items() if fnmatch.fnmatch(re.sub(r"\[\d+\]$", "", n), port)
                  and not re.search(r"(clk|rst_n)$", re.sub(r"\[\d+\]$", "", n))]


def street_point(geo, pins):
    """the free point just off the face carrying `pins` (their centroid), in the street there"""
    cx = sum(p[0] for p in pins) / len(pins); cy = sum(p[1] for p in pins) / len(pins)
    for d in [40 + 2 * i for i in range(0, 80)] + [38 - 2 * i for i in range(0, 18)]:
        for q in ((cx, cy + d), (cx, cy - d)):
            if not geo.blocked(*q, clear=8.0):
                return q
    raise ValueError(f"no street point near ({cx:.0f}, {cy:.0f})")


def part_rls(t, geo):
    rep = []
    for row in t.get("reg_leaf_split") or []:
        add = []
        for c in row["copies"]:
            keep = []
            for pat in c["pins"]:
                core, pins = pattern_pins(geo, pat)
                if not pins or len(c["pins"]) < 2:
                    keep.append(pat)
                    continue
                cen = (sum(p[0] for p in pins) / len(pins), sum(p[1] for p in pins) / len(pins))
                far = md(c["site_um"], cen)
                # approach point just outside the consumer face, so the consumer itself never counts
                if far > 300.0 and crosses(geo, tuple(c["site_um"]), cen, core):
                    site = street_point(geo, pins)
                    add.append((pat, c, [round(site[0], 2), round(site[1], 2)], far, max(md(site, p) for p in pins)))
                else:
                    keep.append(pat)
            if len(keep) != len(c["pins"]):
                if not keep:
                    keep = c["pins"]
                    add = [a for a in add if a[1] is not c]
                c["pins"] = keep
        for pat, c, site, far, worst in add:
            used = {x["name"] for x in row["copies"]}
            name = next(n for n in "defghijk" if n not in used)
            row["copies"].append({"name": name, "pins": [pat], "site_um": site})
            rep.append(dict(leaf=row["leaf"], from_copy=c["name"], new_copy=name, pins=pat, old_um=round(far),
                            site_um=site, new_max_pin_um=round(worst), cycles=0))
    return rep


def part_si(tn, t, geo, occ, cache):
    anc = ANCHORS.get(tn, ANCHORS["default"])
    q = {c: geo.pins(c) for c in ("ectl_q1", "ectl_q3")}
    cen = {c: (sum(p[f"si[{k}]"][0] for k in SI_BITS) / len(SI_BITS), sum(p[f"si[{k}]"][1] for k in SI_BITS) / len(SI_BITS))
           for c, p in q.items()}
    terms = [(anc["si_d"], CLKQ_FF, SETUP_FF + LOGIC_SI_D), (cen["ectl_q1"], CLKQ_FF, CAP_SI), (cen["ectl_q3"], CLKQ_FF, CAP_SI)]
    p, d = best_point(geo, cache, terms)
    worst = [pess(u, x) for u, x in zip(d, terms)]
    if max(worst) > BUDGET:
        raise ValueError(f"{tn} si: no single seat closes D / q1 / q3 ({worst} ps): needs a q3 copy")
    for i, k in enumerate(SI_BITS):
        set_seat(t, SI_KEY.format(k), occ.take(p[0] + (i % 12 - 6) * CW, p[1] - (i // 12) * 2 * CH))
    return dict(seats=len(SI_BITS), seat_um=[round(v, 1) for v in p], street_um=dict(d=round(d[0]), q1=round(d[1]), q3=round(d[2])),
                ps_pess=dict(d=worst[0], q1=worst[1], q3=worst[2]), copies=0, cycles=0)


def part_soft(tn, t, geo, occ, cache):
    """single flops / small banks GPL leaves far from their far end: one seat each, 0 cycles"""
    anc = ANCHORS.get(tn, ANCHORS["default"])
    rep = {}

    def seat(name, keys, terms):
        p, d = best_point(geo, cache, terms)
        worst = [pess(u, x) for u, x in zip(d, terms)]
        if max(worst) > BUDGET:
            raise ValueError(f"{tn} {name}: no seat closes ({worst} ps > {BUDGET:.0f})")
        for i, k in enumerate(keys):
            set_seat(t, k, occ.take(p[0] + (i % 8) * CW, p[1] + (i // 8) * 2 * CH))
        rep[name] = dict(seats=len(keys), seat_um=[round(v, 1) for v in p], street_um=[round(u) for u in d],
                         ps_pess=worst, cycles=0)
    # reset tail last stage: one flop, the reset pins of all four ectl columns (form-N entry of the plan not in these kits)
    pins = [geo.pin(c, "rst_n[0]") for c in SLICES]
    seat("rs_r6", [R6_KEY], [(anc["rs_r"], CLKQ_FF, SETUP_FF)] + [(q, CLKQ_FF, CAP_SI) for q in (pins[0], pins[-1])])
    # head0 score reduce flops: e0 kt pins -> AND -> u_rof -> hst0_s1.s_b, pack fault from the score leaf pad
    kt = [v for n, v in geo.pins("head0_e0").items() if re.match(r"u_kt__(g_f|sc_f)(\[\d+\])?$", n)]
    if not kt:
        raise ValueError(f"{tn}: head0_e0 has no u_kt__g_f / sc_f pins")
    far = max(kt, key=lambda v: md(v, anc["score_sb"]))
    seat("score_rof", [SCORE_KEY.format(i) for i in range(2)],
         [(far, CLKQ_FF, SETUP_FF + LOGIC_SCORE), (anc["score_sb"], CLKQ_FF, SETUP_FF),
          (anc["score_pf"], CLKQ_FF, SETUP_FF + LOGIC_SCORE)])
    if "y_cc" in anc:            # kv3_hg_v3 chain 1 only: y beside the zo face, its 21-cell OR cone 0.7 mm away
        seat("y_ch1", [Y_KEY.format(i) for i in range(64)],
             [(anc["y_cc"], CLKQ_RING, SETUP_FF + LOGIC_Y), (anc["y_out"], CLKQ_FF, SETUP_FF)])
    return rep


def leaf_geo(t, lefs, root):
    """the type's geometry with the leaf's own placed macros (contents[].physical_parts) as blockages too"""
    extra = [dict(inst=q["physical_inst"], lef=q["lef"], origin_um=q["origin_um"], outline_um=q["outline_um"],
                  orient=q.get("orient", "R0")) for c in t.get("contents", []) for q in c.get("physical_parts", [])]
    t2 = dict(t, hard_cores=list(t.get("hard_cores", [])) + extra)       # shares relay_sites with t
    return Geo(t2, lefs, root)


def part_leaf(tn, t, lefs, root, cache):
    """seats of the merged hg ep leaf's new flops, on the way from their (soft) source to their sink: the score-memory write
    stage scw_* and the sequencer's SRAM-side copies toward u_sc0 / u_sc1 (macro pins from plan geometry + LEF), the fault
    stage se_fq between the chain valid_out and xo[0].  0 cycles beyond the ones the leaf already declares."""
    anc = dict(LEAF_ANCHORS["default"], **LEAF_ANCHORS.get(tn, {}))
    t.setdefault("relay_sites", {})
    geo = leaf_geo(t, lefs, root)
    occ = Occupancy(geo)
    sc = {}
    for m in ("u_sc0", "u_sc1"):
        n = [c for c in geo.cores if c.endswith(EP + "." + m)]
        if len(n) != 1:
            raise ValueError(f"{tn}: score memory {m} not found among the ep physical parts")
        sc[m] = n[0]

    def centroid(core, rx):
        pts = [v for n, v in geo.pins(core).items() if re.fullmatch(rx, n)]
        if not pts:
            raise ValueError(f"{core}: no LEF pin matches {rx}")
        return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

    rep = {}

    def seat(name, keys, terms, cols):
        p, d = best_point(geo, cache, terms)
        worst = [pess(u, x) for u, x in zip(d, terms)]
        if max(worst) > BUDGET:
            raise ValueError(f"{tn} {name}: no seat closes ({worst} ps > {BUDGET:.0f}): needs another stage")
        rows = (len(keys) + cols - 1) // cols
        for i, k in enumerate(keys):
            set_seat(t, EP + "." + k, occ.take(p[0] + (i % cols - cols // 2) * CW, p[1] + (i // cols - rows // 2) * 2 * CH))
        rep[name] = dict(seats=len(keys), seat_um=[round(v, 1) for v in p], sources_sinks_um=[[round(v) for v in x[0]] for x in terms],
                         street_um=[round(u) for u in d], ps_pess=worst, cycles=0)

    w = r"(wd_in\[\d+\]|w_addr_in\[\d+\]|w_ce_in)"
    seat("scw", [f"scw_d[{i}]" for i in range(128)] + [f"scw_a[{i}]" for i in range(8)] + ["scw_v0", "scw_v1"],
         [(anc["so_wd"], CLKQ_FF, SETUP_FF + LOGIC_SCW)] + [(centroid(sc[m], w), CLKQ_FF, CAP_SRAM) for m in ("u_sc0", "u_sc1")], 12)
    r = r"(r_addr_in\[\d+\]|r_ce_in)"
    seat("sa_copies", ["u_sa.v_sc", "u_sa.g_sc"] + [f"u_sa.gam_sc[{i}]" for i in range(4)] + [f"u_sa.k_sc[{i}]" for i in range(4)],
         [(anc["sa"], CLKQ_FF, SETUP_FF + LOGIC_SA)] + [(centroid(sc[m], r), CLKQ_FF, CAP_SRAM + LOGIC_RCE) for m in ("u_sc0", "u_sc1")], 5)
    seat("se_fq", ["se_fq"], [(anc["valid"], CLKQ_FF, SETUP_FF + LOGIC_SE), (anc["xo0"], CLKQ_FF, SETUP_FF + LOGIC_XO)], 1)
    return rep


def efault_apply(ab, plan, plan_cells, face_pt):
    """-> (new as-built, per-type report); stock bind_efault_stage law, hg types added to the live key"""
    import bind_efault_stage as ES
    import bind_pad_tail_split as TS
    import ft_seam_fix as SF
    ab = copy.deepcopy(ab)
    key = ab.get(ES.KEY)
    if not key or HG_EFAULT_OLD not in key["types"]:
        raise ValueError(f"asbuilt.{ES.KEY}.types {key and key.get('types')}: expected {HG_EFAULT_OLD}")
    key["types"] = [HG_EFAULT_NEW if x == HG_EFAULT_OLD else x for x in key["types"]]
    sites = key.setdefault("sites", {})
    if not isinstance(sites, dict):
        raise ValueError("efault_stage.sites is a file; expected inline")
    cfg = ES.config({ES.KEY: dict(key, sites={})})
    rep = {}
    for tn in hg_types(plan):
        pt = next((x for x in sorted(plan_cells, key=len, reverse=True) if tn == x or tn.startswith(x + "__")), None)
        cell = ((plan_cells.get(pt) or {}).get("cells") or {}).get("u_efault")
        if cell is None:
            rep[tn] = dict(skipped="no u_efault plan cell")
            continue
        t = plan["partition_types"][tn]
        row, src = {}, {}
        for e in cell["conns"]["eq"]:
            b = e["epoch"]
            if TS.src_xy(t, b) is None and b not in src:
                src[b] = [round(v, 3) for v in face_pt(tn, b)]
        if src:
            row["src_um"] = src
        fb = [c["bus"] for c in cell["conns"].get("fault", []) if "bus" in c]
        if fb:
            W, H = t["outline_um"][:2]
            x, y = face_pt(tn, fb[0])
            row["at_um"] = [round(min(max(x, 30.0), W - 30.0), 3), round(min(max(y, 30.0), H - 30.0), 3)]
        if row:
            sites[tn] = {"u_efault": row}
        boxes = [tuple(float(v) for v in b) for b in SF.macro_boxes(t)]
        r = ES.plan_cell(cfg, pt, "u_efault", cell, lambda b: TS.src_xy(t, b), {"u_efault": row}, boxes)
        rep[tn] = dict(depth=r["depth"], age=[r["age_old"], r["age_new"]], at_um=r["at_um"], max_hop_um=r["max_hop_um"],
                       flops=r["depth"] * len(r["chains"]), fault_bus=fb, lane_cycles=0)
    return ab, rep


def apply(plan, parts=PARTS, face_pt=None, lefs=None, root="."):
    plan = copy.deepcopy(plan)
    types = hg_types(plan)
    if not types:
        raise ValueError("no kv3_hg_v* type")
    rep = {"row": "KV-HGRR2-B", "parts": list(parts), "types": {t: {} for t in types}}
    lefs = {} if lefs is None else lefs
    cache = {}
    kfs = []
    for tn in types:
        t = plan["partition_types"][tn]
        geo = Geo(t, lefs, root)
        occ = Occupancy(geo)
        r = rep["types"][tn]
        if "bins" in parts:
            r["bins"] = part_bins(t, geo, occ, cache)
        if "krsp" in parts:
            r["krsp"] = part_krsp(t, geo, occ, cache)
        if "si" in parts:
            r["si"] = part_si(tn, t, geo, occ, cache)
        if "soft" in parts:
            r["soft"] = part_soft(tn, t, geo, occ, cache)
        if "rls" in parts:
            r["rls"] = part_rls(t, geo)
        if "leaf" in parts:                     # after the other seats: they are taken cells
            r["leaf"] = part_leaf(tn, t, lefs, root, cache)
        if "kf" in parts:
            r["kf"] = part_kf(plan, tn, geo, face_pt)
            if r["kf"]["stationed"]:
                kfs.append(tn)
    if kfs:
        ids = kf_lanes(plan, set(kfs))
        groups = price_kf(plan, ids)
        rep["kf"] = dict(types=len(kfs), lanes_plus_1=ids, latency_groups_touched=groups,
                         price="sticky ectl fault status lanes: +1 cycle on first-fault visibility, 0 token-path cycles")
    return plan, rep


def _replace(path, text):
    """new inode in a copy-on-write tree: never write through a link into the source tree"""
    path.parent.chmod(path.parent.stat().st_mode | stat.S_IWUSR)
    tmp = path.with_name(path.name + ".rowtmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def face_fn(plan):
    import check as C
    import schema as S
    P = S.Plan(copy.deepcopy(plan))
    cache = {}

    def f(tn, bus):
        if tn not in cache:
            cache[tn] = C._bus_targets(P, tn)
        if bus not in cache[tn]:
            raise ValueError(f"{tn}: no face point for bus {bus}")
        return tuple(cache[tn][bus][1])
    return f


def main(argv):
    if len(argv) not in (3, 4, 5):
        print(__doc__, file=sys.stderr)
        return 2
    src, dst, report = argv[:3]
    asb = argv[3] if len(argv) > 3 else None
    parts = tuple(argv[4].split(",")) if len(argv) > 4 else PARTS
    if not parts or set(parts) - set(ALL_PARTS):
        raise SystemExit(f"KV-HGRR2-B: unknown parts; one of {ALL_PARTS}")
    if "leaf" in parts:
        text = Path(EP_RTL).read_text()
        if any(x not in text for x in LEAF_MARKS):
            raise SystemExit(f"KV-HGRR2-B: part leaf: {EP_RTL} is not the merged hg leaf (stack on rows_kv_hgrr2.py)")
    if "efault" in parts and not asb:
        raise SystemExit("KV-HGRR2-B: part efault needs the as-built path (4th argument)")
    sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS") or str(Path("tools/die_plan").resolve()))
    base = json.loads(Path(src).read_text())
    need_face = {"kf", "efault"} & set(parts)
    face = face_fn(base) if need_face else None
    plan, rep = apply(base, tuple(p for p in parts if p != "efault"), face)
    new_ab = None
    if "efault" in parts:
        ab = json.loads(Path(asb).read_text())
        cells = json.loads(Path(ab["plan_cells"]).read_text())["types"]
        new_ab, rep["efault"] = efault_apply(ab, plan, cells, face)
        rep["parts"] = list(parts)
    # everything computed and checked before anything is written
    Path(dst).write_text(json.dumps(plan, indent=1) + "\n")
    if new_ab is not None:
        _replace(Path(asb), json.dumps(new_ab, indent=1) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    t0 = sorted(rep["types"])[0]
    print(json.dumps({"row": rep["row"], "parts": rep["parts"], "sample": t0, "kf_lanes": len(rep.get("kf", {}).get("lanes_plus_1", []))}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
