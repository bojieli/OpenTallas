#!/usr/bin/env python3
"""S81-COLGEN-3 11-17 (S81-TYPES-R3 col relay class): relay depth from the real route, so no relay hop exceeds the 405-um reach.

Problem: the polyline relay chains of the col frames (u_y_rt_*, x2, lpl ... = ot_s81_rly / dsfd_rly_* leaves between two hard
cores) carry the as-built stage count n while the route between the two core pins, round the hard macros, is longer than
(n + 1) x 405 um (relay_mid.tcl OT_RELAY_POLY WARN: col_h10_r0_p1 746, col_h9_r0_p2 670, p4/p5 593, p6 485, p3/p1 478,
h10_r2 446 um).  Hops above the reach stop later in CTS / route.

What this does, per plan type (read-only on the bound module and the plan; writes only the plan key):
  1. core_conns_from_bind.trace(): every wiring path core.port <- ... <- core.port through relays / seams / kept delays with its
     existing stage count (stages_existing) and the stage instances on it (via);
  2. the route length L between the two core PINS (bit-wise, the longest bit of the bundle): shortest 4-neighbour path on a
     GRID_UM grid round every hard core grown by PAD_UM (relay_mid: 6.5 um, the stations avoid the same halos);
  3. stations needed = ceil(L / LIMIT) - 1  (every one of the stations + 1 hops <= LIMIT); extra = needed - stages_existing;
  4. extra > 0 on a path with a relay: row {"inst": the relay leaf nearest the sink, "port": "o", "D": extra}; on a DIRECT
     core-to-core wire (nothing relay-like on it): row {"inst": sink leaf, "port": its input, "side": "sink", "bits": [lo, hi],
     "D": extra} (bind puts the stages in front of those sink bits) -> plan
     partition_types[T].relay_depth, realised by bind.py as D relay-named stages (u_y_xd_*) after that output, declared per sink
     bit in bind_core_input_pipe.json (bind_verify, compiler / TOK).  Several paths through one relay: the largest D.
Cycles are the owner's pre-approved cost (S81-TYPES-R3 / COORD 11-17).  A path whose nearest-sink stage is not a relay leaf
(only seams / kept delays on it) is listed as `unfixed` -- never silently dropped.
FABLE-FIX-S81-BANKLEAF 11-18: (a) the leaf name of a row is the bound instance name (bind rel_of), with or without the content
instance (u_r0_u_cf / u_cf) -- macro-to-macro wires of the r0 bank leaves get sink rows like every other direct wire;
(b) a DIRECT core-to-core wire is measured as the flight between the pin centroids (the wire crosses the cores above
their obs_max; report key flight_measured lists every one whose round-the-halo length is over the reach); (c) sequencer <-> cfg
ROM read loops (fixed latency inside ot_s81_cfg7_seq) never get a row: report key read_loops, over the reach = `unfixed`
(core placement); (d) the direct sinks of the lane FIFO's xa / xb / x2 / cc carry ONE depth (report key aligned_groups), so
payload and control stay on the same edge.  Relay chains are unchanged (polyline round the halos, as relay_mid.tcl places them).
PAIR-DEPTH 12-25: all direct ports between one source core and one sink core get ONE added depth, the largest any of them needs;
independent streams of a pair are named with their reason in PAIR_STREAMS (report key pair_aligned lists every raised port).
Not covered: signals of DIFFERENT source cores that the sink uses together (bundle_depth_check.py lists them as joins).
usage: relay_depth.py PLAN.json TYPE_RE BOUND_DIR [--repo REPO] [--limit 405] [--out-plan OUT.json] [--report REPORT.json]
       BOUND_DIR holds <TYPE>_bound.sv or <TYPE>.sv (a bind out/rtl).  Without --out-plan nothing is written.
       relay_depth.py merge PLAN.json OUT.json REPORT.json ... [--equalise]   (rows of several --report runs, e.g. one per
       family, into a plan; --equalise = one row set per content module, the largest D; a measured type with no row loses its rows)"""
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import os as _os_cbc, sys as _sys_cbc
_sys_cbc.path.insert(0, _os_cbc.path.dirname(_os_cbc.path.abspath(__file__)))
import cbc_rules as _CBC  # noqa: E402  OWNER 11-20 #6: generator hop default (300 um), one knob for every die
from bound_modfile import bound_file  # C-RELAYDEPTH-MODNAME
LIMIT = _CBC.REACH_UM_PER_HOP
GRID_UM = 4.0
PAD_UM = 6.5
# a fixed-latency read loop: (source module, source port) -> (sink module, sink port); never pipelined by a row
# LI-ROMREAD 12-06 (main 5a5d504f9a6, +define+OT_S81_CFG7_LI): the latency-insensitive sequencers ot_s81_cfg7_seq_li / _li_bf /
# _li_bfp return a valid per ROM, so their read loops are NOT fixed-latency: the two patterns below no longer match them and
# the loops take ordinary sink rows (LI_LOOP: one forward depth per ROM, forward + return <= LI_LOOP_MAX).
READ_LOOP = ((re.compile(r"^ot_s81_cfg7_seq(?!_li)"), re.compile(r"^(a|ce\d+)$"), re.compile(r"^ot_rom_"), re.compile(r"^(addr_in|ce_in)$")),
             (re.compile(r"^ot_rom_"), re.compile(r"^rd_out$"), re.compile(r"^ot_s81_cfg7_seq(?!_li)"), re.compile(r"^q\d+$")),
             # FABLE-FIX-S81-SLICEC 11-20: the Engram gate core delays dd / copy internally by the FIXED latency of the two
             # norm cores (ot_s81sl_eg: egn.o_* -> egg.n_*, "a norm-pair valid mismatch is a sticky fault"); a stage on that
             # wire shifts the norms against dd inside egg.  Never a row; over the reach = core placement.
             (re.compile(r"^ot_s81sl_egn$"), re.compile(r"^o_(v|f|r)$"), re.compile(r"^ot_s81sl_egg$"), re.compile(r"^n_(v|f|rh|rk)$")),
             # S81 relay scan 12-25: ot_s81sl_vn_b takes the chain partial in the fixed slot vs[DC] of its own x-valid line
             # (cf[0] = c_v_q != vs[DC]: sticky fault, and the sum adds a wrong operand).  Equal stages on c_v and c_s are wrong too.
             (re.compile(r"^ot_s81sl_vn_a$"), re.compile(r"^c_[vs]$"), re.compile(r"^ot_s81sl_vn_b$"), re.compile(r"^c_[vs]$")))


# aligned source groups: (source module, ports whose direct sinks must carry one common depth)
# FABLE-FIX-S81-SLICEC 11-20 (plan_j3b: c1x_C t9 / t10 carried xr.eg_v D1, eg_c D1, eg_d D2 and iq_C t1 cap.cfg_d D1, cfg_v D2:
# the 810-um step fell between the pins of ONE valid / data bundle, so the data would land a cycle after its valid): every
# valid / data bundle of the slice-C hub cores is one group.  The entries of one module are separate groups (egg.g* against
# xr is one stream, xr.cfg_* against cap another); a port belongs to the first entry it matches.
ALIGN_GROUP = ((re.compile(r"^dsfd_cfifo_crs"), re.compile(r"^(xa|xb|x2|cc)$")),
               (re.compile(r"^ot_s81sl_egg$"), re.compile(r"^(g|g_c|g_v)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^cfg_(v|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^is_(v|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^c_(v|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^sw_(v|a|m|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^lo_(v|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^rb_(v|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^g_(v|c|d)$")),
               (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r"^x_(sv|si|s)$")))


# PAIR-DEPTH 12-25 (S81 gunit__t1: L0 -> L4 g_d / g_acc D1 with g_v / g_i at 0, L5 -> L4 hct5_b D1 with hct5_v at 0, L4 -> L5
# cw_d / cw_v D1 with cw_a at 0: each wire was measured alone and the shorter wires of one word fell under the limit, so valid and
# data landed on different cycles).  RULE: all direct ports between ONE source core and ONE sink core get one common added depth,
# the largest any of them needs, ports without a row included.  A port set below is a separate stream of its pair: it is aligned
# within itself and neither raises nor follows the rest.  Every entry carries its reason; an entry is added only after reading the
# receiver's RTL.  (source module, sink module, SINK port, reason)
GUNIT_LEAF = re.compile(r"^dsdv_gunit_l[0-5]$")
PAIR_STREAMS = (
    (GUNIT_LEAF, GUNIT_LEAF, re.compile(r"^r[ns]_i$"),
     "gunit rung: a feedthrough (dsdv_gunit_pass; L2: the vstop) whose edges the die lane counts; its beats meet the unit's own "
     "control rows only in scheduled slots, never as one word"),
    (GUNIT_LEAF, GUNIT_LEAF, re.compile(r"^(hf|rf|f3|f4|f5)$"),
     "sticky fault level into an OR of faults: joined to nothing"),
    (GUNIT_LEAF, GUNIT_LEAF, re.compile(r"^sid_i$"),
     "station id: static"),
    (re.compile(r"^dsdv_gunit_l4$"), re.compile(r"^dsdv_gunit_l5$"), re.compile(r"^(launch|mx_v|mx_i|mx_y|t_set|t_w|t_row|t_lm|t_sm)$"),
     "tail stream: launch, mixes and job fields are timed against each other only; cw writes tables between jobs"),
    (re.compile(r"^dsdv_gunit_l0$"), re.compile(r"^dsdv_gunit_l4$"), re.compile(r"^j_(v|set|w|row|lm|sm)$"),
     "job fields: loaded at the job's first beat and static during the job, long before the first group (g_*) is used with them"),
)


# OPUS-FIX-S81-SLICEC 11-20 (slice C class A, c1x_C t9 -1,422): HALF-CYCLE core faces.  A hop that starts at a core output
# launched on the falling edge, or ends at a core input that lands on the falling edge, has only part of a cycle; its share
# of a full 405-um hop is the weight below.  (module, port, side "out" | "in", weight)
#   xrt outputs: OLAT negedge flop, the pin leaves ~770 ps into the 833-ps cycle -> 0.1 (the first stage sits AT the pin)
#   xrt inputs : FACE_LAND=2 negedge pin flop -> 0.5;  egg / egn outputs: negedge output flop -> 0.5
# stations s on a path of L um: hops weigh w0 + (s - 1) + wl, so s = ceil(L / limit + 1 - w0 - wl) (w0 = wl = 1: the
# old ceil(L / limit) - 1).  relay_mid.tcl HALF sites the stages with the same weights (plan budgets.relay_mid_half_types).
HALF_FACE = ((re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r".*"), "out", 0.1),
             (re.compile(r"^ot_s81sl_xrt\d*$"), re.compile(r".*"), "in", 0.5),
             (re.compile(r"^ot_s81sl_eg[gn]$"), re.compile(r".*"), "out", 0.5))


def _half_w(mod, port, side):
    """hop weight of a (module, port) core face on `side` ("out" source / "in" sink): 1.0 = a full-cycle face"""
    for a, b, sd, w in HALF_FACE:
        if sd == side and a.search(mod or "") and b.search(port or ""):
            return w
    return 1.0


def stations_needed(length, limit, w0=1.0, wl=1.0):
    """stations so that every hop fits its share of the reach (weights w0 first hop, wl last hop)"""
    if length == float("inf"):
        return 0
    return max(0, math.ceil(length / limit + 1.0 - w0 - wl - 1e-9))


def pin_weight(plan, tn, cli=None):
    """CORE-PIN-RELAY-1930: the core-pin hop share of a type (relay_mid.tcl PIN: the first / last stage sits at the core pin,
    w x limit from it), None = the midpoint model.  --pin-w wins; else plan budgets.core_pin_relay (true / {"w"}) or
    budgets.core_pin_relay_types (types or unsplit base names) -> w (default 0.1 = 30 of 300 um)."""
    if cli is not None:
        return float(cli)
    b = (plan or {}).get("budgets") or {}
    v = b.get("core_pin_relay")
    per = list(b.get("core_pin_relay_types") or [])
    if v or tn in per or tn.split("__")[0] in per:
        return float(v.get("w", 0.1)) if isinstance(v, dict) else 0.1
    return None


def pin_stations(length, limit, w0, wl, pin_w):
    """stations with both core-pin ends seated (pin_w each, HALF weights kept as the lower bound) on a path over the limit;
    a path within the limit needs no stage (a short core-to-core wire is a hop)"""
    if pin_w is None or length == float("inf") or length <= limit:
        return stations_needed(length, limit, w0, wl)
    return stations_needed(length, limit, min(w0, pin_w), min(wl, pin_w))


def _align_group(src_mod, src_port):
    """index of the aligned group (source module, port) belongs to, None when it is in none"""
    for i, (a, b) in enumerate(ALIGN_GROUP):
        if a.search(src_mod) and b.search(src_port):
            return i
    return None


def pair_stream(src_mod, sink_mod, sink_port):
    """index of the PAIR_STREAMS entry a port belongs to, -1 = the common stream of its core pair"""
    for i, (a, b, c, _why) in enumerate(PAIR_STREAMS):
        if a.search(src_mod or "") and b.search(sink_mod or "") and c.search(sink_port or ""):
            return i
    return -1


LI_SEQ = re.compile(r"^ot_s81_cfg7_seq_li")
LI_LOOP_MAX = 50          # forward + return stages per ROM (boot-quiet window 63 edges, LI-ROMREAD)


def _li_loop(src_mod, src_port, sink_mod, sink_port):
    """'f' = a forward link of a latency-insensitive read loop (sequencer a / ce<k> -> ROM addr_in / ce_in: the links into one
    ROM carry ONE depth), 'r' = its return link (ROM rd_out -> sequencer q<k>), None = neither"""
    if LI_SEQ.search(src_mod) and re.search(r"^(a|ce\d+)$", src_port) and sink_mod.startswith("ot_rom_") and sink_port in ("addr_in", "ce_in"):
        return "f"
    if src_mod.startswith("ot_rom_") and src_port == "rd_out" and LI_SEQ.search(sink_mod) and re.search(r"^q\d+$", sink_port):
        return "r"
    return None


def _is_read_loop(src_mod, src_port, sink_mod, sink_port):
    return any(a.search(src_mod) and b.search(src_port) and c.search(sink_mod) and d.search(sink_port) for a, b, c, d in READ_LOOP)
D_MAX = 4          # --max-d
RELAY_MOD = re.compile(r"^(ot_s81_rly|dsfd_rly_\d+_[A-Z]+)$")
TRANSPORT_MOD = re.compile(r"^(ot_dp_dly|ot_dp_dly_keep)$")


def _pin_table(hc, plan_dir):
    """{port: {bit(str): (x, y)}} of one hard core in the type frame (origin + track offset + orient), None without pins"""
    import check as C
    if not (hc.get("pins") or hc.get("pins_file")):
        return None
    raw = C.core_pins(hc, plan_dir)
    tab = defaultdict(dict)
    cw, ch = hc["outline_um"]
    o = hc.get("orient", "R0")
    dx, dy = hc.get("track_offset_um", [0.0, 0.0])
    for nm, _ln, x, y in raw:
        pn, _, bit = nm.partition("[")
        tx, ty = C._orient_pt(o, cw, ch, x, y)
        tab[pn][bit.rstrip("]") or "0"] = (hc["origin_um"][0] + dx + tx, hc["origin_um"][1] + dy + ty)
    return tab


class Router:
    """4-neighbour A* on a uniform grid round the hard cores of one type"""

    def __init__(self, t, grid=GRID_UM, pad=PAD_UM):
        import numpy as np
        self.np = np
        self.g = grid
        w, h = t["outline_um"]
        self.nx, self.ny = int(math.ceil(w / grid)) + 1, int(math.ceil(h / grid)) + 1
        self.blk = np.zeros((self.nx, self.ny), dtype=bool)
        for hc in t.get("hard_cores", []):
            if "origin_um" not in hc or "outline_um" not in hc:
                continue
            dx, dy = hc.get("track_offset_um", [0.0, 0.0])
            x0, y0 = hc["origin_um"][0] + dx - pad, hc["origin_um"][1] + dy - pad
            x1, y1 = x0 + hc["outline_um"][0] + 2 * pad, y0 + hc["outline_um"][1] + 2 * pad
            self.blk[max(0, int(x0 // grid)):min(self.nx, int(x1 // grid) + 1),
                     max(0, int(y0 // grid)):min(self.ny, int(y1 // grid) + 1)] = True
        self.cache = {}

    def length(self, a, b):
        """route length (um) a -> b, +inf when closed"""
        key = (round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1))
        if key not in self.cache:
            self.cache[key] = self._astar(a, b)
        return self.cache[key]

    def _astar(self, a, b):
        import heapq
        g = self.g
        r = int(math.ceil(12.0 / g))            # a pin sits on a core edge: free the halo round the end points
        blk = self.blk.copy()

        def cell(p):
            return min(self.nx - 1, max(0, int(p[0] // g))), min(self.ny - 1, max(0, int(p[1] // g)))
        s, e = cell(a), cell(b)
        for cx, cy in (s, e):
            blk[max(0, cx - r):cx + r + 1, max(0, cy - r):cy + r + 1] = False
        best = {s: 0.0}
        pq = [(abs(s[0] - e[0]) + abs(s[1] - e[1]), 0.0, s)]
        while pq:
            _f, d, n = heapq.heappop(pq)
            if n == e:
                return d * g
            if d > best.get(n, 1e18):
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                m = (n[0] + dx, n[1] + dy)
                if not (0 <= m[0] < self.nx and 0 <= m[1] < self.ny) or blk[m]:
                    continue
                nd = d + 1
                if nd < best.get(m, 1e18):
                    best[m] = nd
                    heapq.heappush(pq, (nd + abs(m[0] - e[0]) + abs(m[1] - e[1]), nd, m))
        return float("inf")


def type_rows(plan, tn, text, repo=None, plan_dir=None, limit=LIMIT, netlist=None, macro_paths=None, pin_w=None, pair_align=True):
    """-> (relay_depth rows, report dict) for one type.  pin_w (CORE-PIN-RELAY-1930): stations for chains whose ends sit at
    the core pins (pin_stations), so relay_mid.tcl PIN can seat both ends within the hop limit.  pair_align: PAIR-DEPTH (False = the
    per-wire depths of before 12-25, only for the red control of the tests)"""
    import core_conns_from_bind as CC
    t = plan["partition_types"][tn]
    if pin_w is None:
        pin_w = pin_weight(plan, tn)          # CORE-PIN-RELAY-1930: the plan key reaches cbc_pass callers too
    res = CC.trace(plan, tn, text, repo)
    n_netlist = 0
    if netlist:
        # FABLE-FIX-S81-LEAF 11-19: cores nested in a wrapper the bound module keeps whole (S81 bk_sel u_core, HEAD u_core) are
        # not instances of the bound module, so the bound trace has no path for them.  The kit's synthesized netlist has every
        # core as an instance: add its core-to-core paths (buffer / flop chains only) for sink ports the bound trace missed.
        import core_conns_from_netlist as CN
        have = {(p["core"], p["port"]) for p in res["paths"] if p.get("dir") == "in" and "partner" in p}
        extra = [p for p in CN.trace(netlist, CN.plan_cores(plan, tn, macro_paths, repo))["paths"]
                 if (p["core"], p["port"]) not in have]
        res["paths"] = list(res["paths"]) + extra
        n_netlist = len(extra)
    hcs = {h["inst"]: h for h in t.get("hard_cores", [])}
    pins = {}
    router = Router(t)
    # one candidate per (partner pair, via): the longest bit
    rows, unfixed, seen, direct, srcdirect = {}, [], 0, {}, {}
    nopin = 0
    leaf_cache, loops, flight, agroup, aligned = {}, [], [], defaultdict(list), []
    pairs, paired = defaultdict(list), []       # PAIR-DEPTH: (source core, sink core, stream) -> links
    li_links = []           # (dir, rom core, sequencer core, sink leaf, sink port)

    def leaf_rel(core):
        """bound leaf name (bind rel_of: the instance of the type module minus its u_) of hard core `core`, None when the core
        is not an instance of the type module.  FABLE-FIX-S81-BANKLEAF 11-18: bind keeps the content instance in the leaf name
        of some types (col_h9_r0_p1/p2/p4/p5, col_h10_r0_p1/p4: u_u_r0_u_cf) and drops it in others (the _nx contents of
        col_h9_r0_p3/p6, r1, r2: u_u_cf).  Only the dropped form was tried, so every DIRECT macro-to-macro wire of the first
        group (515 paths, 440..1740 um) was reported `unfixed` as a sub-core although both ends are leaves with a port."""
        if core not in leaf_cache:
            cands = [core] + ([core.split(".", 1)[1]] if "." in core else [])
            hit = None
            for c_ in cands:
                n_ = re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9_]", "_", c_)).strip("_")
                if re.search(r"\n\s*\w+\s*(?:#\([^;]*?\))?\s*u_" + re.escape(n_) + r"\s*\(", text):
                    hit = n_
                    break
            if hit is None:     # indexed-name tier of core_conns_from_bind.match_hard_cores (QC tile u_t02 = bound u_u_t_0_2)
                bi = res.get("core_insts", {}).get(core, [])
                if len(bi) == 1 and bi[0].startswith("u_"):
                    hit = bi[0][2:]
            leaf_cache[core] = hit
        return leaf_cache[core]
    for p in res["paths"]:
        if p["dir"] != "in" or "partner" not in p:
            continue
        src_core, _, src_port = p["partner"].rpartition(".")
        if src_core not in hcs or p["core"] not in hcs:
            continue
        # relay_mid.tcl measures centroid(source pins) -> centroid(sink pins): the same here.  The row names the sink bit
        # ranges only, the source port is taken whole (its centroid)
        sp = pins.get(("tab", src_core))
        if sp is None:
            sp = pins.setdefault(("tab", src_core), _pin_table(hcs[src_core], plan_dir))
        sk = pins.get(("tab", p["core"]))
        if sk is None:
            sk = pins.setdefault(("tab", p["core"]), _pin_table(hcs[p["core"]], plan_dir))
        if not sp or not sk or src_port not in sp or p["port"] not in sk:
            nopin += 1
            continue
        spts = list(sp[src_port].values())
        kpts = [sk[p["port"]][str(bit)] for lo, hi in p["bit_ranges"] for bit in range(lo, hi + 1) if str(bit) in sk[p["port"]]]
        if not spts or not kpts:
            continue
        a = (sum(x for x, _ in spts) / len(spts), sum(y for _, y in spts) / len(spts))
        b = (sum(x for x, _ in kpts) / len(kpts), sum(y for _, y in kpts) / len(kpts))
        relay = [v for v in p["via"] if _is_relay_inst(text, v)]
        seen += 1
        if relay:
            # a relay chain: its stations are cells, relay_mid.tcl spreads them along the polyline round the core halos
            worst = router.length(a, b)
        else:
            # FABLE-FIX-S81-BANKLEAF 11-18, a DIRECT core-to-core wire: no cell on it, and every col hard core stops below
            # the routing top (obs_max M4..M6, MAX_ROUTING_LAYER M8), so the wire crosses the cores: its length is the flight
            # (Manhattan) between the pin centroids, not the path round the 6.5-um station halos (which closes the 22-um gaps
            # between the ROMs on the 4-um grid: u_s2.a -> u_c2_5.addr_in 408 um round, 254 um flight; u_e4.st -> u_t2.nf
            # 1736 um round, 227 um flight).  The round-the-halo length stays in the report (padded_um) for audit.
            worst = abs(a[0] - b[0]) + abs(a[1] - b[1])
            padded = router.length(a, b)
            loop = _is_read_loop(hcs[src_core].get("module", ""), src_port, hcs[p["core"]].get("module", ""), p["port"])
            gi = _align_group(hcs[src_core].get("module", ""), src_port)
            if gi is not None and leaf_rel(p["core"]) is not None:
                agroup[(src_core, gi)].append((leaf_rel(p["core"]), p["port"], p["bit_ranges"], round(worst, 1)))
            li = _li_loop(hcs[src_core].get("module", ""), src_port, hcs[p["core"]].get("module", ""), p["port"])
            if li:
                if li == "f" and leaf_rel(p["core"]) is not None:       # addr_in and ce_in of ONE ROM: one forward depth
                    agroup[(p["core"], "li_f")].append((leaf_rel(p["core"]), p["port"], p["bit_ranges"], round(worst, 1)))
                li_links.append((li, p["core"] if li == "f" else src_core, src_core if li == "f" else p["core"], leaf_rel(p["core"]), p["port"]))
            if loop or padded > limit:
                (loops if loop else flight).append(dict(
                    core=p["core"], port=p["port"], partner=p["partner"], path_um=round(worst, 1),
                    padded_um=None if padded == float("inf") else round(padded, 1)))
            if loop:
                # a sequencer <-> cfg ROM read loop has a FIXED latency inside the sequencer (ot_s81_cfg7_seq: a / ce out
                # flop -> ROM -> q in flop, capture DL edges later, bank select registered with the read): a stage on one
                # ROM's address, enable or data makes the sequencer capture the wrong word (tb_ot_s81_cfg7_seq + one stage
                # on ROM 5 / 6: FAIL).  Never a row; over the reach = a core placement item, listed as unfixed.
                if worst > limit:
                    unfixed.append(dict(core=p["core"], port=p["port"], partner=p["partner"], path_um=round(worst, 1), extra=0,
                                        reason="fixed-latency loop (cfg ROM read, Engram norm -> gate) over the reach: move "
                                               "the cores (core placement), a pipeline stage here is a functional error"))
                continue
        # PAIR-DEPTH: every measured link of the pair, also one that needs no stage of its own
        rk, rs_ = leaf_rel(p["core"]), None
        if relay:
            tgt = ("relay", relay[0][2:] if relay[0].startswith("u_") else relay[0])
        elif rk is not None:
            tgt = ("sink", rk)
        else:
            rs_ = leaf_rel(src_core)
            tgt = ("source", rs_) if rs_ is not None else ("none", None)
        pairs[(src_core, p["core"], pair_stream(hcs[src_core].get("module", ""), hcs[p["core"]].get("module", ""), p["port"]))].append(
            (tgt, p["port"], src_port, p["bit_ranges"], round(worst, 1), int(p["stages_existing"])))
        need = pin_stations(worst, limit, _half_w(hcs[src_core].get("module", ""), src_port, "out"),
                            _half_w(hcs[p["core"]].get("module", ""), p["port"], "in"), pin_w)
        extra = need - int(p["stages_existing"])
        if extra <= 0:
            continue
        if not relay:
            # a DIRECT core-to-core wire (nothing relay-like on it): stages in front of the sink input bits (side "sink"),
            # placed between the two pins by relay_mid.tcl like a relay chain
            rel = leaf_rel(p["core"])
            if rel is None:
                # the sink is a macro inside a bigger bound leaf (r0 ROM banks): no sink port to delay.  Delay the SOURCE leaf's
                # output port instead (every internal sink of that port gets the same D: a bank's ROMs stay aligned)
                srel = leaf_rel(src_core)
                if srel is not None:
                    cur = srcdirect.setdefault((srel, src_port), dict(D=0, path_um=0.0))
                    if extra > cur["D"]:
                        cur.update(D=extra, path_um=round(worst, 1))
                    continue
                unfixed.append(dict(core=p["core"], port=p["port"], partner=p["partner"], path_um=round(worst, 1),
                                    extra=extra, reason="neither end is a bound leaf of this type (sub-cores): no row; "
                                    "fix in the leaf: tools/s81_dv/frame_colrelay_depth.py form or core placement"))
                continue
            for lo, hi in p["bit_ranges"]:
                for bit in range(lo, hi + 1):
                    cur = direct.setdefault((rel, p["port"]), {})
                    if extra > cur.get(bit, (0, 0))[0]:
                        cur[bit] = (extra, round(worst, 1))
            continue
        rel = relay[0][2:] if relay[0].startswith("u_") else relay[0]       # via[0] = nearest the sink
        key = (rel, "o")
        r = rows.setdefault(key, dict(inst=rel, port="o", D=0, path_um=0.0, stages_existing=int(p["stages_existing"])))
        if extra > r["D"]:
            r.update(D=extra, path_um=round(worst, 1), stages_existing=int(p["stages_existing"]))
    # FABLE-FIX-S81-BANKLEAF 11-18, aligned source groups: the lane FIFO hands the frame its payload (xa, xb, x2) and the
    # control word (cc) of the SAME edge; a stage on one of them alone shifts payload against control for every consumer
    # behind.  When any link of the group needs D stages, every link of the group gets D: the frame sees one stream D edges
    # later (the same as a D-deeper landing), aligned as built.
    # PAIR-DEPTH 12-25: then every pair stream takes the largest depth of its links.  The two steps repeat until nothing moves (a
    # raised relay or source row can serve a second pair); depths only grow and never pass the largest one, so this ends.
    def align_sources():
        moved = False
        for (src_core, _gi), links in sorted(agroup.items(), key=repr):
            dmax = max((d for rel, port, _br, _l in links for d, _ in direct.get((rel, port), {}).values()), default=0)
            if not dmax:
                continue
            for rel, port, br, L in links:
                cur = direct.setdefault((rel, port), {})
                hit = [bit for lo, hi in br for bit in range(lo, hi + 1) if cur.get(bit, (0, 0))[0] < dmax]
                for bit in hit:
                    cur[bit] = (dmax, L)
                moved = moved or bool(hit)
                rec = dict(source=src_core, sink=rel, port=port, D=dmax, path_um=L)
                if rec not in aligned:
                    aligned.append(rec)
        return moved

    def link_depths(link):
        (kind, leaf), port, src_port, br, _l, _st = link
        if kind == "sink":
            cur = direct.get((leaf, port), {})
            return [cur.get(bit, (0, 0))[0] for lo, hi in br for bit in range(lo, hi + 1)]
        if kind == "relay":
            return [rows.get((leaf, "o"), {}).get("D", 0)]
        if kind == "source":
            return [srcdirect.get((leaf, src_port), {}).get("D", 0)]
        return [0]

    def align_pairs():
        moved = False
        for (src_core, sink_core, stream), links in sorted(pairs.items()):
            dmax = max(d for link in links for d in link_depths(link))
            if not dmax:
                continue
            for link in links:
                (kind, leaf), port, src_port, br, L, st = link
                have = min(link_depths(link))
                if have >= dmax:
                    continue
                if kind == "none":
                    continue
                if kind == "sink":
                    cur = direct.setdefault((leaf, port), {})
                    for lo, hi in br:
                        for bit in range(lo, hi + 1):
                            if cur.get(bit, (0, 0))[0] < dmax:
                                cur[bit] = (dmax, L)
                elif kind == "relay":
                    rows.setdefault((leaf, "o"), dict(inst=leaf, port="o", D=0, path_um=L, stages_existing=st))["D"] = dmax
                else:
                    srcdirect.setdefault((leaf, src_port), dict(D=0, path_um=L))["D"] = dmax
                paired.append(dict(source=src_core, sink=sink_core, port=port, was=have, D=dmax, path_um=L))
                moved = True
        return moved
    while True:
        moved = align_sources()
        if pair_align and align_pairs():
            moved = True
        if not moved:
            break
    if pair_align:
        for (src_core, sink_core, stream), links in sorted(pairs.items()):
            dmax = max(d for link in links for d in link_depths(link))
            for link in links:
                if dmax and link[0][0] == "none":
                    unfixed.append(dict(core=sink_core, port=link[1], partner=f"{src_core}.{link[2]}", path_um=link[4], extra=dmax,
                                        reason="PAIR-DEPTH: the other ports of this core pair carry stages, this one has no bound "
                                               "leaf to stage: it lands early (functional)"))
    # LI-ROMREAD: per ROM the forward depth Df (addr_in / ce_in, aligned above) and the return depth Dr (sequencer q<k>); the valid
    # leaf u_<seq>_rv<k> is a soft leaf the frame wires (its row is Df + Dr + 1 on rv<k>, or ce at Df and rv<k> at Dr): listed here
    li_loops = {}
    for d_, rom, seq, rel, port in li_links:
        e = li_loops.setdefault((seq, rom), dict(sequencer=seq, rom=rom, Df=0, Dr=0))
        dd = max((v[0] for v in direct.get((rel, port), {}).values()), default=0) if rel is not None else 0
        if d_ == "f":
            e["Df"] = max(e["Df"], dd)
        else:
            e["Dr"] = max(e["Dr"], dd)
            e["q"] = port
    for e in li_loops.values():
        if e["Df"] + e["Dr"] > LI_LOOP_MAX:
            unfixed.append(dict(core=e["rom"], partner=e["sequencer"], extra=e["Df"] + e["Dr"],
                                reason=f"latency-insensitive read loop needs {e['Df']} + {e['Dr']} stages > {LI_LOOP_MAX} (boot-quiet window)"))
    out = sorted(rows.values(), key=lambda r: r["inst"])
    for (rel, port), v in sorted(srcdirect.items()):
        out.append(dict(inst=rel, port=port, side="source", D=v["D"], path_um=v["path_um"], stages_existing=0))
    for (rel, port), per in sorted(direct.items()):
        runs, bits = [], sorted(per)
        for b in bits:
            d, L = per[b]
            if runs and runs[-1]["bits"][1] == b - 1 and runs[-1]["D"] == d:
                runs[-1]["bits"][1] = b
                runs[-1]["path_um"] = max(runs[-1]["path_um"], L)
            else:
                runs.append(dict(inst=rel, port=port, side="sink", bits=[b, b], D=d, path_um=L, stages_existing=0))
        out += runs
    for r in out:
        if r["D"] > D_MAX:
            unfixed.append(dict(inst=r["inst"], reason=f"D={r['D']} > {D_MAX} (--max-d; schema max 128)", path_um=r["path_um"]))
            r["D"] = D_MAX
    return out, dict(type=tn, paths_measured=seen, paths_traced=len(res["paths"]), paths_netlist=n_netlist, skipped_no_pins=nopin, rows=len(out), extra_cycles=sum(r["D"] for r in out), unfixed=unfixed,
                     read_loops=loops, flight_measured=flight, aligned_groups=aligned, pair_aligned=paired,
                     li_loops=sorted(li_loops.values(), key=lambda e: (e["sequencer"], e["rom"])),
                     inf_routes=sum(1 for v in router.cache.values() if v == float("inf")))


def row_changes(old, new):
    """added / removed rows and changed D against the rows the plan already has: cycles never move without a line in the output"""
    def key(rows):
        return {(r["inst"], r.get("port", "i" if r.get("side") == "sink" else "o"), r.get("side", "source"), str(r.get("bits") or "all")): int(r["D"])
                for r in rows or []}
    a, b = key(old), key(new)
    name = lambda k: f"{k[0]}.{k[1]}" + ("" if k[3] == "all" else k[3].replace(" ", ""))  # noqa: E731
    return dict(added=[f"{name(k)} D{b[k]}" for k in sorted(set(b) - set(a))], removed=[f"{name(k)} D{a[k]}" for k in sorted(set(a) - set(b))],
                changed=[f"{name(k)} D{a[k]}->D{b[k]}" for k in sorted(set(a) & set(b)) if a[k] != b[k]])


def blind_types(plan, reports):
    """RELAY-DEPTH-BLIND 11-19: types this run could not see.  A type with two or more hard cores that carry pin tables whose
    report measured 0 paths although the trace returned none either (no --repo: child sources not found) or every traced
    core-to-core path was dropped for a missing pin table (no --plan-dir).  A type whose paths were traced and measured, or
    that has fewer than two such cores, is not blind."""
    out = []
    for r in reports:
        t = plan["partition_types"].get(r.get("type"), {})
        cores = [h for h in t.get("hard_cores", []) if h.get("pins") or h.get("pins_file")]
        if r.get("error") or len(cores) < 2 or r.get("paths_measured"):
            continue
        if not r.get("paths_traced") or r.get("skipped_no_pins"):
            out.append(r["type"])
    return out


def _is_relay_inst(text, inst):
    m = re.search(r"\n\s*(\w+)\s*(?:#\([^;]*?\))?\s*" + re.escape(inst) + r"\s*\(", text)
    # CBC-RULES-1119 (COORD 11-19): the generic transport stages (ot_dp_dly / ot_dp_dly_keep, QC / KV / HEAD) are relay cells
    # too: a path through one is a relay chain, measured round the core halos like an S81 relay
    return bool(m and (RELAY_MOD.match(m.group(1)) or TRANSPORT_MOD.match(m.group(1))))


def apply_reports(plan, reports, equalise=False):
    """merge the rows_data of one or more --report files into plan (partition_types[T].relay_depth); returns rows written.
    equalise (FABLE-FIX-S81-BANKLEAF 11-18): every type that binds the same content module (col_h9_l4_lp_r0: p1/p2/p4/p5) gets
    the union of that module's rows at the largest D, so all frames of one master carry ONE depth per link and one compiler
    frame schedule covers them (tools/s81_dv/frame_schedule_asb.py refuses depths that differ between frame instances); a stage
    on the shorter copy of a link is only a flop.  Types without rows in the reports are left alone unless their module has rows."""
    n = 0
    pt = plan["partition_types"]
    per = {r["type"]: [dict(x) for x in r["rows_data"]] for rep in reports for r in rep if "rows_data" in r}
    if equalise:
        def mod(tn):
            c = pt[tn].get("contents") or []
            return c[0].get("module") if len(c) == 1 else None
        groups = defaultdict(dict)
        for tn, rows in per.items():
            for x in rows:
                k = (x["inst"], x["port"], x.get("side", "relay"), tuple(x.get("bits") or ()))
                cur = groups[mod(tn) or tn].setdefault(k, dict(x))
                if x["D"] > cur["D"] or (x["D"] == cur["D"] and x.get("path_um", 0) > cur.get("path_um", 0)):
                    cur.update(x)
        for g, rows in groups.items():
            runs = defaultdict(list)
            for (inst, port, side, bits) in rows:
                if side == "sink" and bits:
                    runs[(inst, port)].append(bits)
            for k, v in runs.items():
                v.sort()
                if any(a[1] >= b[0] for a, b in zip(v, v[1:])):
                    raise ValueError(f"equalise {g}: sink bit runs of {k[0]}.{k[1]} differ between types: {v}")
        for tn in list(per):
            g = mod(tn) or tn
            per[tn] = [dict(x) for _k, x in sorted(groups[g].items(), key=lambda kv: (kv[0][2] != "relay", kv[0]))]
    for tn, rows in per.items():
        if rows:
            pt[tn]["relay_depth"] = rows
            n += len(rows)
        elif "relay_depth" in pt[tn]:
            del pt[tn]["relay_depth"]             # a type the report measured clean must not keep stale rows
    return n


def main(argv):
    if len(argv) > 1 and argv[1] == "merge":          # relay_depth.py merge PLAN.json OUT.json REPORT.json [REPORT.json ...]
        plan = json.loads(Path(argv[2]).read_text())
        eq = "--equalise" in argv
        n = apply_reports(plan, [json.loads(Path(f).read_text()) for f in argv[4:] if f != "--equalise"], eq)
        Path(argv[3]).write_text(json.dumps(plan, indent=1))
        print(f"relay_depth merge: {n} rows into {argv[3]}{' (equalised per content module)' if eq else ''}")
        return 0
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("type_re")
    ap.add_argument("bound_dir")
    ap.add_argument("--repo")
    ap.add_argument("--plan-dir", help="directory the plan's pins_file / lef paths are relative to (default: the plan's)")
    ap.add_argument("--limit", type=float, default=LIMIT)
    ap.add_argument("--max-d", type=int, default=4, help="largest D of one row (COL-DIEFRAME 12-06: the radical 100-um channel form needs up to ~10 "
                    "at --limit 250; the schema takes 128); a row over it is capped and listed as unfixed")
    ap.add_argument("--out-plan")
    ap.add_argument("--report")
    ap.add_argument("--pin-w", type=float, help="CORE-PIN-RELAY-1930: seat both chain ends at their core pins (hop share, "
                                                 "e.g. 0.1); default from plan budgets.core_pin_relay(_types), else midpoint")
    ap.add_argument("--netlist-dir", help="DIR/<type>/1_2_yosys.v (+ bound_macro_paths.json) of each type's kit: adds the "
                                          "core-to-core paths of cores nested in a kept wrapper (core_conns_from_netlist)")
    a = ap.parse_args(argv[1:])
    global D_MAX
    D_MAX = a.max_d
    plan = json.loads(Path(a.plan).read_text())
    plan_dir = Path(a.plan_dir or Path(a.plan).resolve().parent)
    reports, cache = [], {}
    for tn in sorted(plan["partition_types"]):
        if not re.search(a.type_re, tn):
            continue
        f = bound_file(a.bound_dir, tn, plan["partition_types"][tn])
        if not f.is_file():
            reports.append(dict(type=tn, error="no bound module " + str(f)))
            continue
        t = plan["partition_types"][tn]
        # identical geometry + identical bound text -> identical rows (pv variants of one cl)
        pw = pin_weight(plan, tn, a.pin_w)
        geo = json.dumps([[h["inst"], h.get("origin_um"), h.get("orient"), h.get("module")] for h in t.get("hard_cores", [])]) + \
            str(hash(f.read_text())) + repr(pw)
        if geo in cache:
            rows, rep = cache[geo]
            rep = dict(rep, type=tn, reused=True)
        else:
            nl = Path(a.netlist_dir) / tn / "1_2_yosys.v" if a.netlist_dir else None
            mp = nl.parent / "bound_macro_paths.json" if nl else None
            rows, rep = type_rows(plan, tn, f.read_text(), a.repo, plan_dir, a.limit,
                                  netlist=nl.read_text() if nl and nl.is_file() else None,
                                  macro_paths=json.loads(mp.read_text()) if mp and mp.is_file() else None, pin_w=pw)
            cache[geo] = (rows, rep)
        rep = dict(rep, changes=row_changes(t.get("relay_depth"), rows))
        if a.out_plan and rows:
            t["relay_depth"] = [dict(r) for r in rows]
        reports.append(dict(rep, rows_data=rows))
    if a.out_plan:
        Path(a.out_plan).write_text(json.dumps(plan, indent=1))
    blind = blind_types(plan, reports)
    if blind:
        print(f"RELAY-DEPTH-BLIND: {len(blind)} type(s) with hard cores measured 0 core-to-core paths (child sources or pin "
              f"files not found: pass --repo and --plan-dir): {' '.join(blind[:6])}{' ...' if len(blind) > 6 else ''}", file=sys.stderr)
    if a.report:
        Path(a.report).write_text(json.dumps(reports, indent=1))
    for r in reports:
        if "error" in r:
            print(f"{r['type']}: {r['error']}")
        else:
            print(f"{r['type']}: {r['rows']} relay rows, +{r['extra_cycles']} stages, {r['paths_measured']} paths measured, "
                  f"unfixed {len(r['unfixed'])}{' (reused)' if r.get('reused') else ''}")
            for x in r["pair_aligned"]:
                print(f"  PAIR-DEPTH {r['type']}: {x['source']} -> {x['sink']}.{x['port']} raised D{x['was']} -> D{x['D']}")
            for what, rows in r["changes"].items():
                if rows and plan["partition_types"][r["type"]].get("relay_depth"):
                    print(f"  ROWS-{what.upper()} {r['type']} {len(rows)}: {', '.join(rows[:8])}{' ...' if len(rows) > 8 else ''}")
    return 3 if blind and not any(r.get("paths_measured") for r in reports) else 0      # a run that saw nothing is not a clean run


if __name__ == "__main__":
    sys.exit(main(sys.argv))
