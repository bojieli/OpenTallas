#!/usr/bin/env python3
"""WIRE-PIPE (TOOL-WIREPIPE, FABLE-TOOLING T7 / #9, owner 11-28 via COORD): timing-driven stage counts for long buses.

The generators decide stage counts from a flat geometric reach (cbc_rules.REACH_UM_PER_HOP 300 um, gate 405 um).  That
rule encodes slew-driven buffering (757 ps / 405 um = 1.87 ps/um) and ignores what sits at the two ends of a leg (a hard
core's clock-to-pin delay, a capture pin's input delay).  This tool replaces the flat reach by a delay budget:

    leg budget  B = period - setup_uncertainty - clk2q - setup - station_fixed - target_slack     (ps)
    leg delay   d = src_extra + k(layers) * detour * L + dst_extra                                 (ps)
    internal stages needed on a chain of length L with n movable stages (equal-delay split, positions are TOOL-STAGEBAL's):
        n = ceil(d / B) - 1            ('logic' when src_extra or dst_extra alone exceeds B: no stage count fixes it)

COUNT, not POSITION: TOOL-STAGEBAL (stage_balance.py) moves the stages after global placement; this tool decides how many
there are.  Its report (need_stages per group, placed) is an input here (--placed), and each emitted chain carries seed
sites at equal arc length that the balancer is free to move.

Subcommands
  solve PLAN [--calib CAL.json] [--types RE] [--placed TYPE=STAGEBAL.json ...] [--ops OUT.json] [--ledger LEDGER.json]
        [--apply OUT_PLAN.json] [--kinds ft,ist,relay]
        Every ft slot (per-bit chains, die_hop_scan.type_tables), internal station chain (from_um -> regs_um -> to_um) and
        relay_depth row (path_um) of the selected types (closed over their families) gets a timing count.  Siblings carry
        one delta (the max): one family (type name up to '__') x ft slot name / internal-station core class
        (kit_istations.core_class) or launch bundle stem / relay (inst, side, valid-data bundle stem).  Latency groups are
        aligned by the receiver pads (Plan.lane_pads), not by coupling slots; check refuses a group that stops aligning.
        Only ADDS stages (closure first); an over-staged chain is reported (surplus), never reduced.  A placed TOOL-STAGEBAL
        report (--placed) raises the need of the plan legs its groups map onto.
        Emission (plan_ops.v1, REPLACE ops with old values, so `row_gate.py --row ops:OPS.json` applies them and NORMALIZE
        reprices): plain internal-station chains only; the new stages go at the L-route midpoints of the longest hops,
        existing sites kept.  ft slots and relay_depth rows are COUNT ONLY: their generators own legal per-bit sites and
        bundle / read-loop alignment, so the ledger gives the timing reach to run them with (ft restage --limit R,
        relay_depth.py --limit R).  A sibling set with any count-only or logic-bound member emits nothing (all or none).
  check BASE_PLAN NEW_PLAN [--frozen L1,L2] [--strict-loops] [--lfcs-restaged] [--out REC.json]
        Lag-labelling legality (Leiserson-Saxe) of a stage-count change:
          - the diff touches only stage keys (ft stations / regs / bit sites, internal-station regs, relay_depth, latency);
          - no lane / slot / chain loses a stage; plan latency rows vs as-built cycles (PRICE warnings until NORMALIZE);
          - per lane as-built delta (Plan.lane_latency: natural + receiver pad); every latency group still arrives at one
            depth (ERROR otherwise), no NEW bus_pads conflict, no NEW landed-window violation, frozen lanes unmoved;
          - lags: integer r(node) with delta = r(dst) - r(src) on EVERY lane (die IO ends are per-lane nodes); a conflict
            is classified from the constraint-forest path: feedback loop (a directed cycle) or reconvergent paths.  ERROR inside one latency
            group, ERROR for loops under --strict-loops, else WARN (cycles are owner pre-approved; the compiler / token sim
            takes the repriced table);
          - type-internal: added internal stations are core-to-core contracts the lane table does not price: ERROR on S81
            leaves unless --lfcs-restaged (LF_CS class depth is a netlist nibble, adv_depth_vs_rtl (1)), WARN elsewhere;
            relay_depth changes WARN (READ_LOOP / ALIGN_GROUP proven only by relay_depth.py; internal_pipe_ack refresh);
            bundle_depth_check new findings ERROR.
        Exit 0 LEGAL, 1 ILLEGAL.
  paths RPT [--geo GEO] [--calib CAL.json] [--out REC.json]
        Placed / CTS / GRT DB evidence (wire_pipe_paths.tcl: report_checks -format full of the worst endpoints + per-path
        geometry).  Per path: clk2q, logic arcs, wire+buffer delay w, R = required - launch; stages needed
        n = ceil(w / (R - target - clk2q - logic)) - 1 (LOGIC when the logic alone misses).  Paths are grouped per
        (start, end) bus key (bits and indices stripped) = one sibling set; the ledger feeds solve / the generator steps.
  reach [--calib CAL.json] [--layers M4,M5] [--src-ps X] [--dst-ps Y]
        Print the timing reach (um per hop) of one leg class: the --limit generators can read instead of 300 / 405.

Calibration JSON (defaults = CALIB below): period_ps, setup_unc_ps, clk2q_ps, setup_ps, station_fixed_ps, target_slack_ps,
detour, ps_per_um {layer or "default": ps/um on the placement / routed model}, core_out_ps, core_in_ps (extra delay at a
hard-core pin end), status, source (provenance text).  Default: PILOT-TOOLPLACE r1 0.72 ps/um on the routed path x detour
1.15 (TOOL-STAGEBAL Manhattan p50 0.62 / p90 0.79 on t12), M6/M7 scaled by sqrt(rc) (12.2 ohm/um 0.111 fF/um vs 28.8 /
0.140): an ESTIMATE until PILOT-TOOLPLACE publishes its per-layer table.
Limits: the linear model assumes a repeated wire.  A leg that must cross a hard macro unbuffered is quadratic in its
crossing length (about 0.38 r c L^2: 1.5 ns at 1000 um on M2-M5) and is not modelled; those legs show up in placed data.
"""
import argparse
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import bound_modfile as BMF  # noqa: E402  C-RELAYDEPTH-MODNAME (not a pinned generator)

CALIB = {
    "period_ps": 833.0,
    "setup_unc_ps": 60.0,
    "clk2q_ps": 72.0,
    "setup_ps": 20.0,
    "station_fixed_ps": 30.0,
    "target_slack_ps": 0.0,
    "detour": 1.15,
    "ps_per_um": {"default": 0.72, "M2": 0.72, "M3": 0.72, "M4": 0.72, "M5": 0.72, "M6": 0.42, "M7": 0.42},
    "status": "estimate",
    "core_out_ps": 0.0,
    "core_in_ps": 0.0,
    "source": "PILOT-TOOLPLACE r1 0.72 ps/um on the routed path (t12 c085, 11-28 23:22; TOOL-STAGEBAL Manhattan p50 0.62 / "
              "p90 0.79) x detour 1.15; M6/M7 = 0.72 x sqrt(rc) ratio 0.58 from setRC_rcx.tcl (estimate until the "
              "PILOT-TOOLPLACE per-layer table)",
}

BUNDLE_PORT = re.compile(r"^(?P<stem>.+?)_(?P<sfx>v|d|c|a|m|s|sv|si)$")
FAMILY_SFX = re.compile(r"__.*$")
LOGIC = "logic"


# ---------------------------------------------------------------- delay model

def load_calib(path=None, over=None):
    c = json.loads(json.dumps(CALIB))
    if path:
        d = json.loads(Path(path).read_text())
        for k, v in d.items():
            if k == "ps_per_um" and isinstance(v, dict):
                c["ps_per_um"].update(v)
            else:
                c[k] = v
    for k, v in (over or {}).items():
        c[k] = v
    return c


def budget_ps(c):
    """per-leg wire budget (ps) of a station-to-station leg"""
    return (float(c["period_ps"]) - float(c["setup_unc_ps"]) - float(c["clk2q_ps"]) - float(c["setup_ps"])
            - float(c["station_fixed_ps"]) - float(c["target_slack_ps"]))


def k_ps_per_um(c, layers=None):
    """ps/um of a repeated wire on the slowest of the declared layers (a bus is only as fast as its worst layer)"""
    tab = c["ps_per_um"]
    if not layers:
        return float(tab["default"])
    return max(float(tab.get(str(l), tab["default"])) for l in layers)


def reach_um(c, layers=None, src_ps=0.0, dst_ps=0.0):
    """longest single leg (um) that meets the budget; 0 when the ends alone exceed it"""
    room = budget_ps(c) - src_ps - dst_ps
    if room <= 0:
        return 0.0
    return room / (k_ps_per_um(c, layers) * float(c.get("detour", 1.0)))


def stages_needed(L_um, c, layers=None, src_ps=0.0, dst_ps=0.0):
    """internal stages a chain of total length L needs (equal-delay split, end extras on the first / last leg).
    -> int, or LOGIC when an end extra alone exceeds the budget (no stage count closes it)."""
    B = budget_ps(c)
    if B <= 0 or src_ps >= B or dst_ps >= B:
        return LOGIC
    kd = k_ps_per_um(c, layers) * float(c.get("detour", 1.0))
    d = src_ps + kd * float(L_um) + dst_ps
    n = max(0, int(math.ceil(d / B - 1e-9)) - 1)
    # the first and last legs carry the end extras: grow n until both fit (equal wire split)
    while True:
        seg = kd * float(L_um) / (n + 1)
        if seg + max(src_ps, dst_ps) <= B + 1e-9:
            return n
        if n >= 64:
            return LOGIC
        n += 1


def hop_need(need, L_um, c):
    """geometric hop rule (LEG405 / CBC 405 um hops): with c["hop_limit_um"] set, a chain of length L needs at least
    ceil(L / limit) - 1 internal stages so equal-arc stages keep every hop <= limit; timing need otherwise."""
    if c.get("hop_limit_um") and need != LOGIC:
        return max(int(need), math.ceil(float(L_um) / float(c["hop_limit_um"]) - 1e-9) - 1)
    return need


def plan_hop_limit(raw):
    """the die's hop law: die.reach_um of the plan (405 um on every current die); None when the plan has none"""
    d = raw.get("die")
    v = d.get("reach_um") if isinstance(d, dict) else None
    return float(v) if v else None


def chain_length(pts):
    return sum(abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1))


def point_at(pts, d):
    """point at Manhattan arc length d along the polyline pts"""
    acc = 0.0
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        seg = abs(b[0] - a[0]) + abs(b[1] - a[1])
        if d <= acc + seg + 1e-9 or i == len(pts) - 2:
            f = 0.0 if seg <= 0 else min(max((d - acc) / seg, 0.0), 1.0)
            return [round(a[0] + (b[0] - a[0]) * f, 4), round(a[1] + (b[1] - a[1]) * f, 4)]
        acc += seg
    return [round(pts[-1][0], 4), round(pts[-1][1], 4)]


def seed_sites(pts, n):
    """n stage seeds at equal arc length along the chain polyline (the balancer moves them)"""
    L = chain_length(pts)
    return [point_at(pts, L * j / (n + 1)) for j in range(1, n + 1)]


# ---------------------------------------------------------------- sibling sets

class UF:
    def __init__(self):
        self.p = {}

    def find(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[max(ra, rb)] = min(ra, rb)


def family(tn):
    """type family key: the name without layout-hash / variant / leaf-index suffixes"""
    return FAMILY_SFX.sub("", tn)


def solve_siblings(legs, sib_pairs):
    """legs: {key: {"need": int|LOGIC, "have": int}}; sib_pairs: [(key_a, key_b)] that must carry one delta.
    Every sibling set gets delta = max over its members of max(0, need - have) (LOGIC members do not raise it);
    -> {key: delta}, {key: set_id}"""
    uf = UF()
    for k in legs:
        uf.find(k)
    for a, b in sib_pairs:
        if a in legs and b in legs:
            uf.union(a, b)
    best = defaultdict(int)
    for k, r in legs.items():
        if r["need"] == LOGIC:
            continue
        best[uf.find(k)] = max(best[uf.find(k)], max(0, int(r["need"]) - int(r["have"])))
    return {k: best[uf.find(k)] for k in legs}, {k: uf.find(k) for k in legs}


def lane_leg_map(P, legs, lanes):
    """{lane: [ft leg key per crossing]} for the given lanes (a lane crossing two partitions of one type through one slot
    lists that leg twice: each crossing adds the slot's stations)"""
    out = {}
    for lid in lanes:
        if lid not in P.lanes:
            continue
        ks = []
        for part, slot, _, _ in P.lane_crossings(lid):
            if slot:
                k = (P.parts[part]["type"], "ft", slot)
                if k in legs:
                    ks.append(k)
        out[lid] = ks
    return out


def column_equalise(lane_legs, legs, delta, sset, groups, max_iter=64):
    """COLUMN-EQUAL sibling sets (KV PV column law, PROP-LEG405 / COORD 11-29): every lane group (the y_valid + fault flag lanes
    of one PV column, pv_flag_groups.json) must add ONE cycle count, so the column keeps one depth.  A lane adds the sum of the
    deltas of the ft legs it crosses.  Each short lane is padded on its longest crossed leg that is not logic-bound; the pad
    raises that leg's whole sibling set (all or none), so a raised set can lengthen lanes of other groups: iterate to a
    fixpoint (deltas only grow; a group still unequal after max_iter, or with a lane that crosses no padable leg, is
    reported, never silently dropped).  delta is updated in place.  -> report {group: {...}}"""
    members = defaultdict(list)
    for k, sid in sset.items():
        members[sid].append(k)

    def lane_add(lid):
        return sum(delta.get(k, 0) for k in lane_legs.get(lid, []))

    rep = {}
    for _ in range(max_iter):
        moved = False
        for g, lanes in sorted(groups.items()):
            adds = {l: lane_add(l) for l in lanes if l in lane_legs}
            if len(adds) < 2 or len(set(adds.values())) == 1:
                continue
            top = max(adds.values())
            for l, d in sorted(adds.items()):
                if d == top:
                    continue
                cand = [k for k in lane_legs[l] if legs[k]["need"] != LOGIC]
                if not cand:
                    rep[g] = {"status": "UNPADDABLE", "lane": l, "adds": adds}
                    continue
                k = max(cand, key=lambda x: (float(legs[x].get("L_um") or 0.0), str(x)))
                times = lane_legs[l].count(k)
                inc = -(-(top - d) // times)
                new = delta.get(k, 0) + inc
                for m in members[sset[k]]:
                    if delta.get(m, 0) < new:
                        delta[m] = new
                        legs[m]["column_pad"] = g
                moved = True
        if not moved:
            break
    for g, lanes in sorted(groups.items()):
        adds = {l: lane_add(l) for l in lanes if l in lane_legs}
        missing = [l for l in lanes if l not in lane_legs]
        st = rep.get(g, {}).get("status") if len(set(adds.values())) > 1 else None
        rep[g] = {"status": st or ("EQUAL" if len(set(adds.values())) <= 1 else "UNEQUAL"), "adds": adds,
                  **({"missing_lanes": missing} if missing else {})}
    return rep


# ---------------------------------------------------------------- lag labelling (Leiserson-Saxe on the lane graph)

class LagUF:
    """weighted union-find: r(x) - r(root) = off[x]; constraint r(b) - r(a) = w"""

    def __init__(self):
        self.p, self.off = {}, {}

    def find(self, x):
        if x not in self.p:
            self.p[x], self.off[x] = x, 0
            return x, 0
        path, o = [], 0
        y = x
        while self.p[y] != y:
            path.append(y)
            y = self.p[y]
        root = y
        acc = 0
        for z in reversed(path):           # compress, accumulating offsets from the root down
            acc += self.off[z]
            self.off[z] = acc
            self.p[z] = root
        return root, self.off[x] if x != root else 0

    def relate(self, a, b, w):
        """add r(b) - r(a) = w; -> None when consistent, else the existing difference"""
        ra, oa = self.find(a)
        rb, ob = self.find(b)
        if ra == rb:
            return None if ob - oa == w else ob - oa
        # r(b) = r(a) + w  ->  r(rb) + ob = r(ra) + oa + w
        self.p[rb], self.off[rb] = ra, oa + w - ob
        return None


def _forest_path(adj, a, b):
    """unique path a -> b in the constraint forest: [(lid, forward)] (forward = traversed in the lane's direction)"""
    prev = {a: None}
    q = [a]
    while q:
        x = q.pop()
        if x == b:
            break
        for y, lid, fwd in adj.get(x, ()):
            if y not in prev:
                prev[y] = (x, lid, fwd)
                q.append(y)
    if b not in prev:
        return []
    out = []
    y = b
    while prev[y] is not None:
        x, lid, fwd = prev[y]
        out.append((lid, fwd))
        y = x
    return out[::-1]


def lag_check(lanes, groups=(), frozen=(), strict_loops=False, max_report=400):
    """Leiserson-Saxe lag labelling on the lane graph.
    lanes: {lid: {"src": node, "dst": node, "d": as-built delta cycles}} (die IO ends are per-lane nodes, so a die input
    and a die output are never the same vertex); groups: [(name, kind, [lids], window)].
    A change is a pure retiming (cycle-equivalent up to I/O latency) iff integer lags r exist with d = r(dst) - r(src) on
    EVERY lane.  Each lane is related in turn (weighted union-find); a lane whose ends are already related by a different
    difference is a conflict, classified from the forest path between its ends: all backward = a feedback loop whose
    round trip grew, else reconvergent paths.
    -> (errors, warnings, lags {node: r})"""
    errs, warns = [], []
    for lid in sorted(set(frozen)):
        if lid not in lanes:
            warns.append(f"FROZEN lane {lid} is not a lane of the plan (check the list)")
        elif lanes[lid]["d"]:
            errs.append(f"FROZEN lane {lid} moves by {lanes[lid]['d']:+d} cycles (pair-image / contract lane)")
    ingroup = defaultdict(set)
    for name, kind, lids, win in groups:
        ds = {l: lanes[l]["d"] for l in lids if l in lanes}
        for l in lids:
            ingroup[l].add(name)
        if len(set(ds.values())) > 1:
            spread = max(ds.values()) - min(ds.values())
            msg = (f"GROUP {name} ({kind}): as-built lane deltas differ {dict(sorted(ds.items())[:6])}"
                   f"{' ...' if len(ds) > 6 else ''} (spread {spread}): the group no longer arrives at one depth")
            if kind == "landed":
                msg += f"; landing window margin {(win or 4) - 1}"
            errs.append(msg)
    luf = LagUF()
    adj = defaultdict(list)
    nconf = 0
    for lid in sorted(lanes, key=lambda l: (lanes[l]["d"] == 0, l)):     # changed lanes first: they set the lags
        r = lanes[lid]
        if r["src"] == r["dst"]:
            if r["d"]:
                (errs if strict_loops else warns).append(f"LOOP lane {lid}: self loop on {r['src']} grows {r['d']:+d}")
            continue
        merge = luf.find(r["src"])[0] != luf.find(r["dst"])[0]
        have = luf.relate(r["src"], r["dst"], r["d"])
        if have is None:
            if merge:                                  # forest edge: the unique path between two related nodes
                adj[r["src"]].append((r["dst"], lid, True))
                adj[r["dst"]].append((r["src"], lid, False))
            continue
        nconf += 1
        if nconf > max_report:
            continue
        path = _forest_path(adj, r["src"], r["dst"])
        fw = [f for _, f in path]
        # cycle = this lane u->v + the forest path back v~>u: a directed cycle (path u~>v all backward) is a feedback
        # loop; any forward edge means two directed paths meet (reconvergence)
        how = "feedback loop round trip" if fw and not any(fw) else "reconvergent path"
        via = ",".join(l for l, _ in path[:6]) + (" ..." if len(path) > 6 else "")
        msg = (f"LAG lane {lid} {r['src']}->{r['dst']} delta {r['d']:+d} but the lags via [{via}] give {have:+d} ({how}): "
               "not a pure retiming")
        shared = set(ingroup.get(lid, ())) & set().union(*[ingroup.get(l, set()) for l, _ in path]) if path else set()
        if shared:
            errs.append(msg + f" inside latency group {sorted(shared)[0]}")
        elif how == "feedback loop round trip" and strict_loops:
            errs.append(msg)
        else:
            warns.append(msg + " (the compiler / token sim must take the repriced lane table)")
    if nconf > max_report:
        warns.append(f"LAG {nconf - max_report} more conflicts not listed")
    lags = {}
    for x in list(luf.p):
        lags[x] = luf.find(x)[1]
    return errs, warns, lags


# ---------------------------------------------------------------- plan adapters (need the die_plan tool tree)

def _plan(raw, path):
    import schema as S
    return S.Plan(raw, Path(path) if path else None)


def _slot_have(raw, tn, s):
    """internal stages a slot already has = stations - 1 + built extras + cross-tap latches (lane_natural's count)"""
    import schema as S
    sn = s["name"]
    return (int(s.get("stations", 1)) - 1 + S.built_station_extra(raw, tn, sn) + len(S.ft_hop_xtap(raw, tn, sn)))


def ft_legs(P, raw, tn, c):
    """{(tn, 'ft', slot): leg record} from the per-bit station chains (kit ground truth, die_hop_scan.type_tables).
    COUNT ONLY: the per-bit legal sites of a new count come from the ft restage step run with --limit = reach_um."""
    import die_hop_scan as H
    out = {}
    t = P.types[tn]
    if not t.get("ft_slots"):
        return out
    try:
        pins, chains = H.type_tables(P, tn)
    except Exception as e:                 # a slot form the scanner does not model: listed, never dropped
        for i, s in enumerate(t["ft_slots"]):
            out[(tn, "ft", s["name"])] = {"need": LOGIC, "have": 0, "index": i, "emit": "none",
                                          "why": f"type_tables: {type(e).__name__}: {e}"[:200]}
        return out
    for i, s in enumerate(t["ft_slots"]):
        sn = s["name"]
        po = pins.get(sn + "_o", {})
        worst, wbit, wpts = -1.0, None, None
        for bit, st in chains.get(sn, {}).items():
            if bit not in po:
                continue
            pts = [list(p[:2]) for p in st] + [list(H.input_site(po[bit]))]
            L = chain_length(pts)
            if L > worst:
                worst, wbit, wpts = L, bit, pts
        if wpts is None:
            continue
        layers = s.get("layers")
        hop = max(abs(wpts[j + 1][0] - wpts[j][0]) + abs(wpts[j + 1][1] - wpts[j][1]) for j in range(len(wpts) - 1))
        need = stages_needed(worst, c, layers)
        need = hop_need(need, worst, c)                   # geometric hop rule (LEG405): equal-arc stages keep every hop <= limit
        out[(tn, "ft", sn)] = {"need": need, "have": _slot_have(raw, tn, s), "L_um": round(worst, 1),
                               "bit": wbit, "layers": layers, "index": i, "stations": int(s.get("stations", 1)),
                               "reach_um": round(reach_um(c, layers), 1), "worst_hop_um": round(hop, 1),
                               "hop_over_reach": hop > reach_um(c, layers), "emit": "ft-restage"}
    return out


LFCS_TYPE = re.compile(r"^ot_s81sl_(kv_)?leaf__")


def lfcs_reason(e):
    """why an S81 leaf core-class chain is count-only here.  cs (vn_a.c_s -> vn_b.c_s) has NO RTL realisation:
    stage_lfcs_netlist never stages it and the strict bind's LF_CS_DEPTH gate fails a planned cs station, so its fix is core
    placement.  The other classes are realised by the die netlist nibble (stage_lfcs_netlist.py --update / full stage with
    the --vp-xr / --vp-sr contracts), which belongs to the S81 integrator's netlist-of-record row."""
    try:
        import kit_istations as KI
        cl = KI.core_class(e)[0]
    except Exception:
        cl = None
    if cl == "cs":
        return "s81-leaf LF_CS cs: no RTL realises a cs station (LF_CS_DEPTH gate); fix = core placement"
    return f"s81-leaf LF_CS {cl}: stage_lfcs_netlist.py on the netlist of record in the same row"
IST_EXACT_KEYS = ("bit_route", "bit_sites_um", "face_bit_sites_um", "leaf_um", "or_groups", "sites", "bit_site_cell_um",
                  "serial_k", "bits_parallel", "core_bits")


def ist_legs(t, tn, c):
    """{(tn, 'ist', index): leg record} from internal_stations chains.  Only plain rows (no per-bit / exact / float /
    or_groups form) are emittable; the others are counted and flagged count-only."""
    out = {}
    for i, e in enumerate(t.get("internal_stations") or []):
        if not e.get("from_um") or not e.get("to_um"):
            continue
        pts = [e["from_um"]] + [r[:2] for r in e.get("regs_um", [])] + [e["to_um"]]
        L = chain_length(pts)
        la, ca = str(e.get("launch", "")), str(e.get("capture", ""))
        src = float(c.get("core_out_ps", 0.0)) if (la.startswith("core:") or la.startswith("u_")) else 0.0
        dst = float(c.get("core_in_ps", 0.0)) if ca and not ca.startswith("face") else 0.0
        exact = [k for k in IST_EXACT_KEYS if k in e]
        if LFCS_TYPE.match(tn):                # S81 leaf LF_CS depth is bound by the die netlist nibble (check_plans refuses it)
            exact.append(lfcs_reason(e))
        out[(tn, "ist", i)] = {"need": hop_need(stages_needed(L, c, None, src, dst), L, c), "have": len(e.get("regs_um", [])),
                               "L_um": round(L, 1), "bits": e.get("bits"), "conn": e.get("conn"), "launch": la,
                               "capture": ca, "index": i,
                               "emit": "ops" if not exact else f"count-only (form keys {','.join(exact)})"}
    return out


def relay_legs(t, tn, c):
    """relay_depth rows: COUNT ONLY.  relay_depth.py is the emitter (READ_LOOP, ALIGN_GROUP by source module, missing
    bundle rows, --equalise per content module); run it with --limit reach_um."""
    out = {}
    for i, r in enumerate(t.get("relay_depth") or []):
        if r.get("path_um") is None:
            continue
        have = int(r.get("stages_existing", 0)) + int(r.get("D", 0))
        out[(tn, "relay", i)] = {"need": hop_need(stages_needed(float(r["path_um"]), c), r["path_um"], c), "have": have,
                                 "L_um": r["path_um"],
                                 "inst": r.get("inst"), "port": r.get("port"), "side": r.get("side", "source"),
                                 "index": i, "D": int(r.get("D", 0)), "emit": "relay-D"}
    return out


def ist_sibling_key(e):
    try:
        import kit_istations as KI
        cl, _, lane = KI.core_class(e)
        if cl:
            return ("class", cl)
    except Exception:
        pass
    la = str(e.get("launch", e.get("conn", "").split("|")[0]))
    ca = str(e.get("capture", e.get("conn", "").split("|")[-1]))
    ms = BUNDLE_PORT.match(la.rsplit(".", 1)[-1])
    return ("bundle", la.rsplit(".", 1)[0] + "." + (ms["stem"] if ms else la.rsplit(".", 1)[-1]), ca.rsplit(".", 1)[0])


def sibling_pairs(raw, legs):
    """pairs of leg keys that must carry one delta: one type family (name up to the first '__') x
    ft slot name / internal-station core class or bundle stem / relay (inst, side, bundle stem).  Latency groups are NOT
    coupled here: the receiver pads (Plan.lane_pads) align a group, and check() refuses a group that stops aligning."""
    pairs = []
    by = defaultdict(list)
    for key in legs:
        tn, kind, ix = key
        t = raw["partition_types"][tn]
        fam = family(tn)
        if kind == "ft":
            by[("ft", fam, ix)].append(key)
        elif kind == "ist":
            by[("ist", fam) + ist_sibling_key(t["internal_stations"][legs[key]["index"]])].append(key)
        elif kind == "relay":
            r = t["relay_depth"][legs[key]["index"]]
            m = BUNDLE_PORT.match(str(r.get("port", "")))
            by[("relay", fam, r.get("inst"), r.get("side", "source"), m["stem"] if m else r.get("port"))].append(key)
    for ks in by.values():
        ks = sorted(set(ks), key=str)
        pairs += [(ks[0], k) for k in ks[1:]]
    return pairs


def placed_needs(specs):
    """TOOL-STAGEBAL report(s), each given as TYPE=PATH (a placed report is evidence for ONE type only) -> groups that still
    need stages after balancing (need_stages > 0 or 'logic').  Reset relay groups are TOOL-RESET's (T2: the reset tree
    depth) and are listed, never counted here."""
    out = []
    for spec in specs or []:
        tn, sep, p = str(spec).partition("=")
        if not sep or not tn:
            raise SystemExit(f"--placed {spec}: give TYPE=STAGEBAL.json (a placed report is evidence for one type)")
        R = json.loads(Path(p).read_text())
        for g in R.get("groups", []):
            ns = g.get("need_stages")
            if ns == LOGIC or (isinstance(ns, int) and ns > 0):
                out.append({"group": g["group"], "kind": g.get("kind"), "need": ns, "bits": g.get("bits"),
                            "after_ps": g.get("after_ps"), "reset_relay": bool(g.get("reset_relay")), "report": p,
                            "type": tn, "owner": "TOOL-RESET" if g.get("reset_relay") else None})
    return out


def match_placed(raw, legs, placed):
    """map a placed group onto plan legs: 'ist:<bus>' = internal station chains launched by face bus <bus> (exact),
    'cst:<class>' = internal stations of core class <class>.  Other kinds (st<j>/lst<j> ft stages, relay) stay unmapped
    in the ledger (never dropped); their count goes to the ft restage / relay_depth step."""
    out = []
    for g in placed:
        kind = str(g.get("kind") or "")
        hits = []
        for k in legs:
            if k[1] != "ist" or k[0] != g["type"]:
                continue
            e = raw["partition_types"][k[0]]["internal_stations"][legs[k]["index"]]
            if kind.startswith("ist:") and (e.get("launch") == "face bus " + kind[4:] or e.get("conn") == "bus:" + kind[4:]):
                hits.append(k)
            elif kind.startswith("cst:") and ist_sibling_key(e) == ("class", kind[4:]):
                hits.append(k)
        out.append(dict(g, plan_keys=[[str(k[0]), k[1], k[2]] for k in hits]))
    return out


def family_closure(raw, type_re):
    """types matching type_re plus every member of their families (a sibling set is never truncated by the filter)"""
    if not type_re:
        return sorted(raw["partition_types"])
    rx = re.compile(type_re)
    fams = {family(t) for t in raw["partition_types"] if rx.search(t)}
    return sorted(t for t in raw["partition_types"] if family(t) in fams)


def solve(raw, plan_path, c, type_re=None, kinds=("ft", "ist", "relay"), placed=None, equal_lanes=None):
    P = _plan(raw, plan_path) if "ft" in kinds else None
    legs = {}
    for tn in family_closure(raw, type_re):
        t = raw["partition_types"][tn]
        if "ft" in kinds:
            legs.update(ft_legs(P, raw, tn, c))
        if "ist" in kinds:
            legs.update(ist_legs(t, tn, c))
        if "relay" in kinds:
            legs.update(relay_legs(t, tn, c))
    pm = match_placed(raw, legs, placed_needs(placed))
    for g in pm:                                    # placed demand raises the mapped plan legs' need
        if isinstance(g["need"], int) and not g.get("reset_relay"):
            for k in g["plan_keys"]:
                k = (k[0], k[1], k[2])
                if k in legs and legs[k]["need"] != LOGIC:
                    legs[k]["need"] = max(int(legs[k]["need"]), int(legs[k]["have"]) + g["need"])
                    legs[k]["placed"] = g["group"]
    delta, sset = solve_siblings(legs, sibling_pairs(raw, legs))
    if equal_lanes and P is not None:           # column-equal sibling sets (PV column law): equal adds per lane group
        lanes = sorted({l for v in equal_lanes.values() for l in v})
        solve.column_report = column_equalise(lane_leg_map(P, legs, lanes), legs, delta, sset, equal_lanes)
    else:
        solve.column_report = {}
    # a sibling set emits all or nothing: any count-only / LOGIC member makes the whole set count-only
    blocked = {sset[k] for k, r in legs.items() if delta.get(k) and (r.get("emit") not in EMITTABLE or r["need"] == LOGIC)}
    for k, r in legs.items():
        if sset[k] in blocked and delta.get(k):
            r["emit_blocked"] = "sibling set has a count-only or logic-bound member: emit through the generator step"
    return P, legs, delta, sset, pm


def in_core(p, boxes):
    """strictly inside a hard-core box (name, x0, y0, x1, y1): plan_gate_pre GEOM-STATION-IN-CORE"""
    return any(x0 < p[0] < x1 and y0 < p[1] < y1 for _inst, x0, y0, x1, y1 in boxes)


def hop_site(a, b, boxes=(), limit=None):
    """seed point at the middle of the L route a -> b, outside every hard core.  Horizontal leg first, unless that point is
    inside a core (a core pin sits just inside the core edge, so the horizontal-first corner runs through the core): then
    vertical first, up the channel (same arc length).  Both inside: the nearest clear arc position that keeps the hops
    within limit.  None clear: the horizontal-first midpoint, which check_plans / PRE refuse."""
    L = abs(b[0] - a[0]) + abs(b[1] - a[1])
    routes = ([a, [b[0], a[1]], b], [a, [a[0], b[1]], b])
    reach = L / 2.0 if limit is None else max(0.0, min(L / 2.0, float(limit) - L / 2.0))
    offs = [0.0] + [s * k for k in range(1, int(reach) + 1) for s in (-1.0, 1.0)]
    for o in offs:
        for route in routes:
            p = point_at(route, L / 2.0 + o)
            if not in_core(p, boxes):
                return p
    return point_at(routes[0], L / 2.0)


def new_in_core(base_raw, new_raw):
    """station sites new_raw puts inside their type's own hard cores that base_raw did not have (the gate's own rule)"""
    import plan_gate_pre as PGP
    had = {(tn, name, xy) for tn, name, xy, _i, _b in PGP.geom_overlaps(base_raw)}
    return [(tn, name, xy, inst) for tn, name, xy, inst, _b in PGP.geom_overlaps(new_raw) if (tn, name, xy) not in had]


def split_longest(pts, n, boxes=(), limit=None):
    """insert n stage sites into the chain pts (from, regs..., to): each goes at the L-route midpoint of the currently
    longest hop, outside the type's hard cores (hop_site).  Existing sites are kept (they were legal); new ones are seeds
    the balancer / legaliser moves."""
    pts = [list(p[:2]) for p in pts]
    for _ in range(n):
        j = max(range(len(pts) - 1), key=lambda i: abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]))
        a, b = pts[j], pts[j + 1]
        pts.insert(j + 1, hop_site(a, b, boxes, limit))
    return pts


EMITTABLE = ("ops", "relay-D", "ft-restage")


def _core_boxes(t):
    if not t.get("hard_cores"):
        return []
    import plan_gate_pre as PGP
    return PGP.core_boxes(t)


def emit_ops(raw, legs, delta, kinds=("ist",), plan_path=None, limit=None, ledger=None):
    """plan_ops.v1 REPLACE ops (old checked; row_gate.py ops: accepts only replace).
    ist: plain internal-station chains get the new stages at the longest hops (existing sites kept).
    relay (kinds has "relay"): relay_depth row D += delta (bind realises D u_y_xd stages; bundles moved together by solve).
    ft (kinds has "ft", needs plan_path): ft_restage re-sites the slot's per-bit stations at equal arc length on legal row
    sites with at least delta added stations (every hop <= limit), and adds the stations to the crossing lanes'
    stations / cycles / natural; emitted as whole-slot and lane-row replaces.  The ft ledger goes to ledger["ft"]."""
    ops = []
    ft_min = {}
    for key in sorted(legs, key=str):
        d = delta.get(key, 0)
        r = legs[key]
        if d <= 0 or r.get("emit") not in EMITTABLE or r.get("emit_blocked") or r["need"] == LOGIC:
            continue
        tn, kind, ix = key
        if kind == "relay":
            if "relay" in kinds:
                ops.append({"op": "replace", "path": f"/partition_types/{tn}/relay_depth/{r['index']}/D",
                            "old": raw["partition_types"][tn]["relay_depth"][r["index"]].get("D", 0),
                            "value": int(r.get("D", 0)) + d})
            continue
        if kind == "ft":
            if "ft" in kinds:
                ft_min[f"{tn}:{ix}"] = d
            continue
        if r.get("emit") != "ops":
            continue
        tn, kind, ix = key
        e = raw["partition_types"][tn]["internal_stations"][r["index"]]
        regs = e.get("regs_um", [])
        t = raw["partition_types"][tn]
        boxes = [] if t.get("hard") else _core_boxes(t)
        chain = split_longest([e["from_um"]] + [q[:2] for q in regs] + [e["to_um"]], d, boxes, limit)
        ops.append({"op": "replace", "path": f"/partition_types/{tn}/internal_stations/{r['index']}/regs_um",
                    "old": regs, "value": chain[1:-1]})
    if ft_min:
        import copy
        new = copy.deepcopy(raw)
        want = {}
        for k in ft_min:
            tn, _, sn = k.partition(":")
            want.setdefault(tn, set()).add(sn)
        led = ft_restage(new, plan_path, want, float(limit or 405.0), max_add=max(ft_min.values()) + 2, min_add=ft_min)
        if ledger is not None:
            ledger["ft"] = led
        for tn in sorted(want):
            for i, (a, b) in enumerate(zip(raw["partition_types"][tn]["ft_slots"], new["partition_types"][tn]["ft_slots"])):
                if a != b:
                    ops.append({"op": "replace", "path": f"/partition_types/{tn}/ft_slots/{i}", "old": a, "value": b})
        la, lb = raw["latency"]["lanes"], new["latency"]["lanes"]
        for lid in sorted(lb):
            if la.get(lid) != lb[lid]:
                ops.append({"op": "replace", "path": f"/latency/lanes/{_esc(lid)}", "old": la.get(lid), "value": lb[lid]})
    return ops


def _esc(k):
    return str(k).replace("~", "~0").replace("/", "~1")


def reprice_lane(row, add, crossings):
    """`add` stations in a slot cost add cycles at EVERY crossing (KV L663: hgi_v7 ft4 six times + v8 ft4 + v6 ft8 = +8
    live stations, priced +3 when each slot counted once: bind LANE_LATENCY 41 != table 36)"""
    if row is None:
        return
    for f in ("stations", "cycles", "natural"):
        if f in row:
            row[f] = int(row[f]) + add * crossings


def ft_restage(raw, plan_path, want, limit, max_add=3, freeze=(), freeze_limit=405.0, freeze_maxadd=0, freeze_allow=None,
               accept_um=0.0, min_add=None, log=None):
    """ft slot re-stage (C-LEG405; ported from PROP-LEG405's ft_restage380b.py, KV-INT-R3/HUB 11-27, with TOOL-WIREPIPE's
    --min-add / --accept-um / --freeze-maxadd extensions).  In place on raw -> ledger.

    want {type: set(slot names) (empty = every slot)}.  Per slot whose per-bit chain [in pin site, stations S1..S(k-1), out
    pin site] (die_hop_scan.type_tables, the kit's ground truth) has a hop > limit, or that min_add {"T:slot": n} names:
    the k-1+add internal stages are re-sited per bit at equal arc length along the bit's own chain, each snapped to a free
    legal row site (RowAllocator: placement_boxes + keep-off, clock-buffer halos, reserved clock rects, relay seats and every
    other slot's bit sites reserved); add runs min_add..max_add until every hop <= limit.  Each added station is +1 on
    stations / cycles / natural of every lane crossing the slot (ft_seam_fix.slot_lanes).  regs_um[0] is kept, regs_um[j]
    = the stage's middle-bit site.  Windows, pins, outlines, cores and other slots never change.  Slots crossed by a lane in
    freeze use freeze_limit and add up to freeze_allow.get("T:slot", freeze_maxadd).  A slot already <= accept_um that
    cannot reach limit is kept.  Full-stage / explicit_stage0 / siteless slots are listed (why), never changed."""
    import numpy as np
    root = str(Path(__file__).resolve().parents[2])
    if root not in sys.path:
        sys.path.insert(0, root)
    import schema as S
    import check as C
    import die_hop_scan as H
    import ft_seam_fix as SF
    from ft_full_stage import load as full_load
    from placement_obstacles import placement_boxes
    from tools.die_trial.legal_sites import RowAllocator
    from ft_nudge import KEEPOFF, CELL_DEFAULT, clock_points
    FRZ = set(freeze or ())
    FALLOW = dict(freeze_allow or {})
    MINADD = dict(min_add or {})
    log = log or (lambda *a: None)
    pp = Path(plan_path)
    led = dict(limit=limit, freeze=sorted(FRZ), freeze_limit=freeze_limit, slots=[], lanes={})
    lat0 = json.loads(json.dumps(raw["latency"]["lanes"]))

    def plen(seq):
        return [0.0] + list(np.cumsum([H.md(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]))

    def point_at_(seq, cum, d):
        for i in range(len(seq) - 1):
            if d <= cum[i + 1] + 1e-9 or i == len(seq) - 2:
                seg = cum[i + 1] - cum[i]
                f = 0.0 if seg <= 0 else min(max((d - cum[i]) / seg, 0.0), 1.0)
                p, q = np.array(seq[i], float), np.array(seq[i + 1], float)
                return p + (q - p) * f

    for tn in sorted(want):
        t = raw["partition_types"][tn]
        P = S.Plan(raw, pp)
        pins, chains = H.type_tables(P, tn)
        full = full_load(P, tn)
        w, h = t["outline_um"]
        macro = list(placement_boxes(t).values())
        boxes = [(x0 - KEEPOFF, y0 - KEEPOFF, x1 + KEEPOFF, y1 + KEEPOFF) for x0, y0, x1, y1 in macro]
        hh = C.CLOCK_BUF_HALO_UM + 0.01
        boxes += [(q[0] - hh - CELL_DEFAULT[0], q[1] - hh - CELL_DEFAULT[1], q[0] + hh, q[1] + hh) for q in clock_points(t)]
        for r in (t.get("clock") or {}).get("reserved_sites_um") or []:
            if r.get("rect_um"):
                x0, y0, x1, y1 = r["rect_um"]
                boxes.append((x0 - KEEPOFF, y0 - KEEPOFF, x1 + KEEPOFF, y1 + KEEPOFF))
        for s in [s for s in t["ft_slots"] if not want[tn] or s["name"] in want[tn]]:
            sn = s["name"]
            k = int(s["stations"])
            po, pi = pins[sn + "_o"], pins[sn + "_i"]
            rec = dict(type=tn, slot=sn, stations_before=k, width=s.get("width"))
            hitf = sorted(FRZ & set(SF.slot_lanes(S.Plan(raw, pp), tn, sn))) if FRZ else []
            LIM = freeze_limit if hitf else limit
            MAXADD = FALLOW.get(tn + ":" + sn, freeze_maxadd) if hitf else max_add
            if hitf:
                rec["frozen_lanes"], rec["limit"] = hitf, LIM
            seqs = {}
            for bit, st in chains[sn].items():
                bp_ = po.get(bit) or pi[bit]
                seqs[bit] = list(st) + [H.input_site(bp_)]
            worst0 = max(H.md(q[i], q[i + 1]) for q in seqs.values() for i in range(len(q) - 1))
            rec["worst_before"] = round(worst0, 1)
            MIN = MINADD.get(tn + ":" + sn, 0)
            MAXADD = max(MAXADD, MIN)
            if worst0 <= LIM + 1e-6 and not MIN:
                continue
            if sn in full or not s.get("bit_sites_um") or len(s["bit_sites_um"]) != k - 1 or s.get("explicit_stage0"):
                rec["why"] = "not a plain bit-site slot (full-stage / explicit_stage0 / siteless): left unchanged"
                led["slots"].append(rec)
                log(tn, sn, rec["why"])
                continue
            cw, ch = s.get("bit_site_cell_um", CELL_DEFAULT)
            nb = len(s["bit_sites_um"][0])
            done = None
            for add in range(MIN, MAXADD + 1):
                alloc = RowAllocator((4.32, 4.32, w - 4.32, h - 4.32), blocked=boxes, cell_size=CELL_DEFAULT,
                                     column_pitch=2.16, row_pitch=.27, origin=(4.32, 4.32))
                for x in t["ft_slots"]:
                    if x is s:
                        continue
                    c2 = x.get("bit_site_cell_um", CELL_DEFAULT)
                    for stg in x.get("bit_sites_um") or []:
                        for bx, by in stg:
                            alloc.reserve_rectangle((bx, by, bx + c2[0], by + c2[1]))
                for v in (t.get("relay_sites") or {}).values():
                    if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(z, (int, float)) for z in v):
                        alloc.reserve_rectangle((v[0] - 1.0, v[1] - 0.3, v[0] + 1.0, v[1] + 0.3))
                n_int = k - 1 + add
                stages = [[None] * nb for _ in range(n_int)]
                worst, bad = 0.0, None
                for bit in range(nb):
                    seq = seqs[bit]
                    cum = plen(seq)
                    L = cum[-1]
                    prev = np.array(seq[0], float)
                    got = []
                    for j in range(1, n_int + 1):
                        tgt = point_at_(seq, cum, L * j / (n_int + 1))
                        best = None
                        for rad in (6.0, 20.0, 45.0, 90.0):
                            try:
                                best = alloc.allocate(tgt, 1, max_radius_um=rad)[0][0]
                                break
                            except ValueError:
                                continue
                        if best is None:
                            bad = f"bit {bit} stage {j}: no legal site within 90 um of {np.round(tgt, 1).tolist()}"
                            break
                        worst = max(worst, H.md(prev, best))
                        got.append(best)
                        prev = best
                    if bad:
                        break
                    worst = max(worst, H.md(prev, seq[-1]))
                    for j, q in enumerate(got):
                        stages[j][bit] = [round(float(q[0] - cw / 2), 4), round(float(q[1] - ch / 2), 4)]
                if bad is None and worst <= LIM + 1e-6:
                    done = (add, stages, worst)
                    break
                rec.setdefault("tries", []).append(dict(add=add, worst=round(worst, 1), why=bad))
            if done is None and not MIN and worst0 <= accept_um + 1e-6:
                rec["kept"] = f"within {accept_um} um ({worst0:.1f}); the {LIM} aim is not reachable: unchanged"
                led["slots"].append(rec)
                continue
            if done is None:
                rec["why"] = f"+{MAXADD} stations do not reach {LIM} um"
                led["slots"].append(rec)
                log(tn, sn, rec["worst_before"], "FAIL", rec["tries"][-1])
                continue
            add, stages, worst = done
            regs = s["regs_um"]
            mid = nb // 2
            s["bit_sites_um"] = stages
            s["regs_um"] = [regs[0]] + [[round(stg[mid][0] + cw / 2, 4), round(stg[mid][1] + ch / 2, 4)] for stg in stages]
            s["stations"] = k + add
            s["note"] = (s.get("note", "") + " | TOOL-WIREPIPE ft_restage (C-LEG405, PROP-LEG405 ft_restage380): every "
                         "planned per-bit station hop <= %g um (was %.1f), +%d station(s)" % (LIM, worst0, add)).strip(" |")
            P2 = S.Plan(raw, pp) if add else None
            lids = SF.slot_lanes(P2, tn, sn) if add else []
            for lid in lids:
                reprice_lane(raw["latency"]["lanes"].get(lid), add, SF.slot_crossings(P2, lid, tn, sn))
            rec.update(stations_after=k + add, added=add, worst_after=round(worst, 1), lanes=lids)
            led["slots"].append(rec)
            log(tn, sn, rec["worst_before"], "->", rec["worst_after"], "+%d" % add, "lanes", len(lids))
    led["latency_delta"] = {l: [lat0[l].get("cycles"), raw["latency"]["lanes"][l].get("cycles")]
                            for l in raw["latency"]["lanes"] if lat0.get(l) != raw["latency"]["lanes"][l]}
    return led


STAGE_KEYS = (re.compile(r"^/partition_types/[^/]+/ft_slots/\d+/(stations|regs_um|bit_sites_um|note)(/|$)"),
              re.compile(r"^/partition_types/[^/]+/internal_stations/\d+/(regs_um|bit_sites_um|note)(/|$)"),
              re.compile(r"^/partition_types/[^/]+/relay_depth(/|$)"),
              re.compile(r"^/latency/"), re.compile(r"^/note$"))


def json_diff(a, b, path="", out=None, cap=2000):
    """changed JSON-pointer paths (containers of unequal length are reported at the container)"""
    out = [] if out is None else out
    if len(out) >= cap:
        return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{path}/{k}")
            elif a[k] != b[k]:
                json_diff(a[k], b[k], f"{path}/{k}", out, cap)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                json_diff(x, y, f"{path}/{i}", out, cap)
    elif a != b:
        out.append(path)
    return out


def lane_table(P):
    import schema as S
    out = {}
    for lid in P.lanes:
        ln = P.lanes[lid]
        a, b = P.ports[ln["ports"][0]], P.ports[ln["ports"][-1]]
        src = a["src"]["part"] if a["src"]["part"] != S.DIE_PART else f"@in:{lid}"
        dst = b["dst"]["part"] if b["dst"]["part"] != S.DIE_PART else f"@out:{lid}"
        lat = P.lane_latency(lid)
        out[lid] = {"src": src, "dst": dst, "cycles": lat["cycles"], "natural": lat["natural"]}
    return out


def check_plans(base_raw, new_raw, base_path=None, new_path=None, frozen=(), strict_loops=False, lfcs_restaged=False):
    import bundle_depth_check as BD
    errs, warns = [], []
    for pth in json_diff(base_raw, new_raw):
        if not any(rx.search(pth) for rx in STAGE_KEYS):
            errs.append(f"NONSTAGE change at {pth} (a stage-count row changes only station / relay / latency keys)")
    PB, PN = _plan(base_raw, base_path), _plan(new_raw, new_path)
    tb, tn_ = lane_table(PB), lane_table(PN)
    lanes = {}
    for lid in sorted(set(tb) | set(tn_)):
        if lid not in tb or lid not in tn_:
            errs.append(f"LANE SET {lid} {'added' if lid not in tb else 'removed'} (a stage-count row never changes lanes)")
            continue
        d = tn_[lid]["cycles"] - tb[lid]["cycles"]
        lanes[lid] = {"src": tn_[lid]["src"], "dst": tn_[lid]["dst"], "d": d}
        if tn_[lid]["natural"] < tb[lid]["natural"]:
            errs.append(f"NEGATIVE lane {lid} natural {tb[lid]['natural']} -> {tn_[lid]['natural']}: not an added stage")
        row = ((new_raw.get("latency") or {}).get("lanes") or {}).get(lid)
        if row is not None and row.get("cycles") is not None and int(row["cycles"]) != tn_[lid]["cycles"]:
            warns.append(f"PRICE lane {lid}: latency table {row['cycles']} != as-built {tn_[lid]['cycles']} "
                         "(row_gate NORMALIZE reprices; LATCHECK fails if it does not)")
    # per-slot: never fewer stations
    for tn in sorted(set(base_raw["partition_types"]) & set(new_raw["partition_types"])):
        sb = {s["name"]: int(s.get("stations", 1)) for s in base_raw["partition_types"][tn].get("ft_slots", [])}
        for s in new_raw["partition_types"][tn].get("ft_slots", []):
            if s["name"] in sb and int(s.get("stations", 1)) < sb[s["name"]]:
                errs.append(f"NEGATIVE slot {tn}.{s['name']} stations {sb[s['name']]} -> {s.get('stations')}")
        ib = base_raw["partition_types"][tn].get("internal_stations") or []
        inn = new_raw["partition_types"][tn].get("internal_stations") or []
        for i, (x, y) in enumerate(zip(ib, inn)):
            dn = len(y.get("regs_um", [])) - len(x.get("regs_um", []))
            if dn < 0:
                errs.append(f"NEGATIVE internal station {tn}[{i}] {len(x.get('regs_um', []))} -> {len(y.get('regs_um', []))}")
            elif dn > 0:
                msg = (f"TYPE-INTERNAL {tn} internal_stations[{i}] {x.get('launch')} -> {x.get('capture')} +{dn} cycle(s): "
                       "a core-to-core contract the lane table does not price")
                if re.match(r"^ot_s81sl_(kv_)?leaf__", tn) and not lfcs_restaged:
                    errs.append(msg + "; S81 leaf LF_CS class depth is bound by the die netlist nibble "
                                "(adv_depth_vs_rtl (1)): restage it (stage_lfcs_netlist.py) in the same row, then pass "
                                "--lfcs-restaged")
                else:
                    warns.append(msg + "; the bind declares it per sink (bind_core_input_pipe.json, compiler / TOK)")
        rb = base_raw["partition_types"][tn].get("relay_depth") or []
        rn = new_raw["partition_types"][tn].get("relay_depth") or []
        if rb != rn:
            warns.append(f"RELAY {tn}: relay_depth rows changed: READ_LOOP / ALIGN_GROUP are proven only when "
                         "relay_depth.py emitted them; latency.internal_pipe_ack must be refreshed (lane_asbuilt_latency)")
    groups = [(n, k, l, next((g.get("window", 4) for g in new_raw.get("latency_groups", []) if g["name"] == n), 4))
              for n, k, l in PN.latency_groups()]
    e2, w2, lags = lag_check(lanes, groups, frozen, strict_loops)
    errs += e2
    warns += w2
    _, bad_b = PB.bus_pads()
    _, bad_n = PN.bus_pads()
    for m in sorted(set(bad_n) - set(bad_b)):
        errs.append("BUSPAD " + m)
    for m in sorted(set(PN.landed_skew()) - set(PB.landed_skew())):
        errs.append("LANDED " + m)
    for m in sorted(set(BD.check(new_raw)) - set(BD.check(base_raw))):
        errs.append(m)
    for tn, name, xy, inst in new_in_core(base_raw, new_raw):
        errs.append(f"IN-CORE type {tn}: {name} at ({xy[0]:g}, {xy[1]:g}) lies inside hard core {inst} (GEOM-STATION-IN-CORE)")
    moved = {l: r["d"] for l, r in lanes.items() if r["d"]}
    return errs, warns, moved, lags


# ---------------------------------------------------------------- placed paths (wire_pipe_paths.tcl extract)

_PIN_LINE = re.compile(r"^\s*(?:[-+0-9.eE]+\s+)*?(?P<incr>[-+0-9.eE]+)\s+(?P<time>[-+0-9.eE]+)\s+[\^v]\s+(?P<pin>\S+)\s+\((?P<cell>[^)]+)\)")
_BUFCELL = re.compile(r"^(BUF|INV|HB)[A-Za-z0-9_]*_ASAP7")
_FLOPCELL = re.compile(r"^(DFF|DHL|DLL|SDF|ASYNC_DFF|ICG)", re.I)
_BITS = re.compile(r"(\\?\[[0-9]+\\?\])+")


def parse_report(text):
    """report_checks -format full text -> [path dict]: start, end, slack, launch_ps (data-path start time at the launch
    clock pin), arrival, required, clk2q, logic_ps (non-buffer cell arcs after the launch flop), n_logic, wire_ps (net arcs +
    buffer arcs), n_buf"""
    out = []
    cur = None
    for line in text.splitlines():
        m = re.match(r"^\s*Startpoint:\s+(\S+)", line)
        if m:
            cur = {"start": m.group(1), "pins": []}
            out.append(cur)
            continue
        if cur is None:
            continue
        m = re.match(r"^\s*Endpoint:\s+(\S+)", line)
        if m:
            cur["end"] = m.group(1)
            continue
        m = re.match(r"^\s*(?:[-+0-9.eE]+\s+)*?([-+0-9.eE]+)\s+[-+0-9.eE]+\s+clock network delay", line)
        if m:
            cur.setdefault("clk_lat", []).append(float(m.group(1)))
            continue
        m = re.match(r"^\s*([-+0-9.eE]+)\s+data arrival time", line)
        if m and "arrival" not in cur:
            cur["arrival"] = float(m.group(1))
            cur["done_data"] = True
            continue
        m = re.match(r"^\s*([-+0-9.eE]+)\s+data required time", line)
        if m:
            cur["required"] = float(m.group(1))
            continue
        m = re.match(r"^\s*([-+0-9.eE]+)\s+slack", line)
        if m:
            cur["slack"] = float(m.group(1))
            continue
        if cur.get("done_data"):
            continue
        m = _PIN_LINE.match(line)
        if m:
            pin = m.group("pin")
            cur["pins"].append((float(m.group("incr")), float(m.group("time")), pin, m.group("cell")))
    recs = []
    for c in out:
        if "slack" not in c or "arrival" not in c or "required" not in c or len(c["pins"]) < 2:
            continue
        pins = c["pins"]
        launch = pins[0][1]
        clk2q = logic = wire = 0.0
        nl = nb = 0
        insts = [p[2].rsplit("/", 1)[0] for p in pins]
        # with -fields input_pins a cell arc is two consecutive lines of one instance; without it every line is net + cell
        split = any(insts[j] == insts[j - 1] for j in range(2, len(insts)))
        for j, (incr, t, pin, cell) in enumerate(pins[1:], 1):
            same = insts[j] == insts[j - 1]
            if j == 1 or (split and j == 2 and same and insts[j] == insts[0]):
                clk2q += incr                               # launch flop CK -> Q
            elif cell in ("in", "out") or _BUFCELL.match(cell) or j == len(pins) - 1:
                wire += incr                                # repeaters, port / endpoint pin legs
                nb += bool(_BUFCELL.match(cell)) and (same or not split)
            elif split and not same:
                wire += incr                                # net arc into a logic cell
            else:
                logic += incr                               # logic cell arc (net arc folded in without input_pins)
                nl += 1
        lat = c.get("clk_lat") or []
        skew = round(lat[1] - lat[0], 2) if len(lat) >= 2 else 0.0
        recs.append({"skew_ps": skew, "start": c["start"], "end": c.get("end", "?"), "slack": c["slack"], "launch_ps": launch,
                     "arrival": c["arrival"], "required": c["required"], "clk2q": round(clk2q, 2),
                     "logic_ps": round(logic, 2), "n_logic": nl, "wire_ps": round(wire, 2), "n_buf": nb})
    return recs


def parse_geo(text):
    g = {}
    for line in text.splitlines():
        f = line.split()
        if len(f) >= 10 and f[0] == "GEO":
            g[int(f[1])] = {"path_um": float(f[2]), "span_um": float(f[3]), "hop_um": float(f[4]), "stages": int(f[5]),
                            "from": [float(f[6]), float(f[7])], "to": [float(f[8]), float(f[9])]}
            if len(f) >= 13 and f[10] == "LOADS":      # the launch flop's own final loads and their bbox half-perimeter
                g[int(f[1])].update(launch_loads=int(f[11]), launch_bbox_um=float(f[12]))
    return g


def path_stages(rec, c):
    """stages a placed path needs: its wire+buffer delay w split over n+1 legs, logic and clk2q kept in one leg:
    clk2q + logic + w / (n + 1) <= R - target  with R = required - launch.  LOGIC when clk2q + logic alone exceed it."""
    R = rec["required"] - rec["launch_ps"] - float(c.get("target_slack_ps", 0.0))
    room = R - rec["clk2q"] - rec["logic_ps"]
    if rec["slack"] >= -float(c.get("accept_slack_ps", 42.0)) and rec["slack"] >= float(c.get("target_slack_ps", 0.0)):
        return 0
    if room <= 0:
        return LOGIC
    w = max(rec["wire_ps"], 0.0)
    return max(0, int(math.ceil(w / room - 1e-9)) - 1)


def path_stages_noskew(rec, c):
    """the same count with the capture clock no earlier than the launch clock: a path that needs a stage only because
    its capture clock arrives early is a clock (tap / insertion) problem, not a wire-pipelining one"""
    if rec.get("skew_ps", 0.0) >= 0:
        return path_stages(rec, c)
    return path_stages(dict(rec, required=rec["required"] - rec["skew_ps"], slack=rec["slack"] - rec["skew_ps"]), c)


# path classes (FABLE-TOOLING-R2 rank 14): what limits a failing placed path, and the tool that owns that limiter
CLASS_OWNER = {
    "skew-bound": "clock: capture clock early (taps / insertion; TOOL-PROTO skew verdict, PROP-CLKTAPS)",
    "logic-depth-bound": "logic depth: retime / RTL (TOOL-RETIME) - no wire or stage change closes it",
    "stage-order-bound": "plan station order: the kit wires stage 0 at the far end (kit_istations out-bus order; TOOL-WIREPIPE row)",
    "fanout-bound": "register fan-out: duplicate the driver (TOOL-REGDUP)",
    "driver-placement-bound": "driver / station seat: path detour over span (TOOL-STAGEBAL move)",
    "stage-bound": "pipeline count: span too long even on the fastest layer (TOOL-WIREPIPE solve)",
    "layer-bound": "routing layer: closes on M6/M7, not on M2-M5 (TOOL-ORPATCH layer promotion)",
    "repair-bound": "buffering: fits at its span and layer, the repair left it slow (stock repair / TOOL-ORPATCH)",
}
CLASS_ORDER = tuple(CLASS_OWNER)
# what TOOL-REGDUP's automatic mode acts on (regdup.tcl RD_FANOUT / RD_BBOX_UM defaults, checked by test_wire_pipe)
REGDUP_FANOUT, REGDUP_BBOX_UM = 64, 300.0


def ist_bus_of(name):
    """the plan bus of a kit station / face register instance (u_ist_<bus>_<j>, u_bout_<bus>, u_bin_<bus>), else None"""
    inst = _BITS.sub("", name.rsplit("/", 1)[0] if "/" in name else name)
    m = re.search(r"(?:^|[./])u_ist_(.+)_[0-9]+(?:[./]|$)", inst) or re.search(r"(?:^|[./])u_b(?:out|in)_([A-Za-z0-9_]+?)(?:[./]|$)", inst)
    return m.group(1) if m else None


def classify(rec, c, fanout=0, reversed_buses=(), fanout_min=32, detour_max=1.5, load_spread_um=None, spread_min_um=300.0):
    """one failing placed path -> (class, why).  Checked in this order: skew, logic depth, station order, fan-out, driver
    placement (detour), stage count (span over the fastest layer), layer (span closes only on M6/M7), repair."""
    acc = -float(c.get("accept_slack_ps", 42.0))
    if rec["slack"] >= acc:
        return "ok", f"slack {rec['slack']:.1f}"
    skew = rec.get("skew_ps", 0.0)
    if skew < 0 and rec["slack"] - skew >= acc:
        return "skew-bound", f"capture clock {-skew:.0f} ps early; slack at equal clocks {rec['slack'] - skew:.1f}"
    R = rec["required"] - rec["launch_ps"] - min(skew, 0.0) - float(c.get("target_slack_ps", 0.0))
    room = R - rec["clk2q"] - rec["logic_ps"]
    if room <= 0 or rec["logic_ps"] > 0.5 * R:
        return "logic-depth-bound", f"clk2q+logic {rec['clk2q'] + rec['logic_ps']:.0f} of {R:.0f} ps ({rec['n_logic']} cells)"
    rb = {ist_bus_of(rec["start"]), ist_bus_of(rec["end"])} & set(reversed_buses)
    if rb:
        return "stage-order-bound", f"bus {sorted(rb)[0]} station order reversed in the kit"
    cone = fanout >= fanout_min and (load_spread_um is None or load_spread_um >= spread_min_um)
    nl = rec.get("launch_loads")
    if cone and nl is not None and (nl < REGDUP_FANOUT or rec.get("launch_bbox_um", 0.0) < REGDUP_BBOX_UM):
        # C-REGDUP-NOOP-ON-FANOUT: many failing endpoints, but the flop itself drives few / clustered loads
        cls, why = classify(rec, c, 0, reversed_buses, fanout_min, detour_max, None, spread_min_um)
        return cls, (f"{why}; cone fan-out to {fanout} failing endpoints, the flop itself drives {nl} loads in "
                     f"{rec.get('launch_bbox_um', 0.0):.0f} um (not a register-duplication case)")
    if cone:
        return "fanout-bound", (f"driver {bus_key(rec['start'])} reaches {fanout} failing endpoints"
                                + (f" spread {load_spread_um:.0f} um" if load_spread_um is not None else ""))
    span, path = rec.get("span_um", 0.0), rec.get("path_um", 0.0)
    tab = c["ps_per_um"]
    k_lo = float(tab["default"])
    k_hi = min(float(v) for v in tab.values())
    if span > 0 and path / max(span, 1.0) >= detour_max and span * k_lo * float(c.get("detour", 1.15)) <= room:
        return "driver-placement-bound", f"path {path:.0f} um over span {span:.0f} um closes at the span ({span * k_lo * float(c.get('detour', 1.15)):.0f} <= {room:.0f} ps)"
    if span > 0 and span * k_hi > room:
        return "stage-bound", f"span {span:.0f} um x {k_hi} ps/um = {span * k_hi:.0f} > {room:.0f} ps even on the fastest layer"
    if span > 0 and span * k_lo * float(c.get("detour", 1.15)) > room:
        return "layer-bound", f"span {span:.0f} um: {span * k_lo * float(c.get('detour', 1.15)):.0f} ps on M2-M5 > {room:.0f}, {span * k_hi:.0f} on M6/M7"
    return "repair-bound", f"wire {rec['wire_ps']:.0f} ps over {path:.0f} um ({rec['n_buf']} buf) with {room:.0f} ps of room"


def bus_key(name):
    """placed group key of a start / end pin: instance path without bus bits, station / relay indices and cell pin"""
    inst = name.rsplit("/", 1)[0] if "/" in name else name
    inst = _BITS.sub("", inst)
    inst = re.sub(r"__rtap_clk_t[0-9]+$", "", inst)          # per-tap reset-copy suffix: one relay group
    inst = re.sub(r"_[0-9]+(?=(_|$))", "_N", inst)
    return inst


def paths_ledger(rpt_text, geo_text, c, reversed_buses=(), fanout_min=32):
    recs = parse_report(rpt_text)
    geo = parse_geo(geo_text) if geo_text else {}
    fan, ends_xy = {}, {}
    for i, r in enumerate(recs):
        fan.setdefault(bus_key(r["start"]), set()).add(r["end"])
        if i in geo:
            ends_xy.setdefault(bus_key(r["start"]), []).append(geo[i]["to"])
    spread = {k: (max(p[0] for p in v) - min(p[0] for p in v) + max(p[1] for p in v) - min(p[1] for p in v)) for k, v in ends_xy.items()}
    groups = {}
    for i, r in enumerate(recs):
        r.update(geo.get(i, {}))
        k0 = bus_key(r["start"])
        r["class"], r["why"] = classify(r, c, len(fan.get(k0, ())), reversed_buses, fanout_min, load_spread_um=spread.get(k0))
        r["need"] = path_stages(r, c)
        r["need_noskew"] = path_stages_noskew(r, c)
        r["kind"] = ("zero-logic" if r["n_logic"] == 0 else "logic") if r["need"] != LOGIC else "logic-bound"
        if r["need"] != LOGIC and r["need"] and r["need_noskew"] == 0:
            r["kind"] = "skew-bound"
        k = (bus_key(r["start"]), bus_key(r["end"]))
        g = groups.setdefault(k, {"start": k[0], "end": k[1], "paths": 0, "worst_slack": 0.0, "need": 0, "logic_bound": 0,
                                  "worst_span_um": 0.0, "worst_path_um": 0.0, "zero_logic": 0, "skew_bound": 0,
                                  "worst_skew_ps": 0.0, "need_noskew": 0, "classes": {}})
        g["classes"][r["class"]] = g["classes"].get(r["class"], 0) + 1
        if r["slack"] <= g["worst_slack"]:
            g["class"], g["why"] = r["class"], r["why"]
        g["paths"] += 1
        g["worst_slack"] = min(g["worst_slack"], r["slack"])
        g["worst_span_um"] = max(g["worst_span_um"], r.get("span_um", 0.0))
        g["worst_path_um"] = max(g["worst_path_um"], r.get("path_um", 0.0))
        g["zero_logic"] += r["n_logic"] == 0
        g["skew_bound"] += r["kind"] == "skew-bound"
        g["worst_skew_ps"] = min(g["worst_skew_ps"], r.get("skew_ps", 0.0))
        if r["need_noskew"] != LOGIC:
            g["need_noskew"] = max(g["need_noskew"], r["need_noskew"])
        if r["need"] == LOGIC:
            g["logic_bound"] += 1
        else:
            g["need"] = max(g["need"], r["need"])
    gl = sorted(groups.values(), key=lambda g: g["worst_slack"])
    return recs, gl


def cmd_paths(a):
    c = load_calib(a.calib)
    rpt = Path(a.rpt).read_text()
    geo = Path(a.geo).read_text() if a.geo and Path(a.geo).exists() else ""
    rev = [x for x in (a.reversed_buses or "").split(",") if x]
    if a.order_scan:
        for ln in Path(a.order_scan).read_text().splitlines():
            f = ln.split()
            if len(f) > 3 and f[0] == "REVERSED" and (not a.type or f[1] == a.type):
                rev.append(f[3])
    recs, gl = paths_ledger(rpt, geo, c, rev, a.fanout_min)
    by_cls = {}
    for g in gl:
        k = g.get("class", "ok")
        e = by_cls.setdefault(k, {"groups": 0, "paths": 0, "worst_slack": 0.0, "owner": CLASS_OWNER.get(k, "")})
        e["groups"] += 1; e["paths"] += g["paths"]; e["worst_slack"] = min(e["worst_slack"], g["worst_slack"])
    path_cls = {}
    for r in recs:
        path_cls[r["class"]] = path_cls.get(r["class"], 0) + 1
    n_stage = sum(1 for g in gl if g["need"] and not g["logic_bound"])
    n_wire = sum(1 for g in gl if g["need_noskew"] and not g["logic_bound"])
    rec = {"schema": "wire_pipe.paths.v2", "rpt": a.rpt, "calib": c, "paths": len(recs), "type": a.type or "",
           "reversed_buses": sorted(set(rev)), "classes": by_cls, "path_classes": path_cls,
           "groups": gl, "path_rows": recs[: a.keep],
           "summary": {"paths": len(recs), "groups": len(gl), "groups_need_stage": n_stage,
                       "groups_need_stage_without_skew": n_wire,
                       "groups_skew_bound": sum(1 for g in gl if g["skew_bound"] and not g["need_noskew"]),
                       "groups_logic_bound": sum(1 for g in gl if g["logic_bound"]),
                       "groups_zero_logic": sum(1 for g in gl if g["zero_logic"] == g["paths"]),
                       "stages_max": max([g["need"] for g in gl] or [0]),
                       "detour_p50": (sorted(r["path_um"] / r["span_um"] for r in recs if r.get("span_um", 0) > 50)
                                      or [None])[len([1 for r in recs if r.get("span_um", 0) > 50]) // 2]}}
    if a.out:
        Path(a.out).write_text(json.dumps(rec, indent=1) + "\n")
    s = rec["summary"]
    print(f"WIREPIPE-PATHS paths {s['paths']} groups {s['groups']} need_stage {s['groups_need_stage']} (max +{s['stages_max']}) "
          f"wire-only {s['groups_need_stage_without_skew']} skew_bound {s['groups_skew_bound']} "
          f"logic_bound {s['groups_logic_bound']} zero_logic_groups {s['groups_zero_logic']} detour_p50 {s['detour_p50']}")
    for k in sorted(by_cls, key=lambda k: by_cls[k]["worst_slack"]):
        e = by_cls[k]
        print(f"  CLASS {k:23s} groups {e['groups']:4d} paths {path_cls.get(k, 0):5d} worst {e['worst_slack']:9.2f}  -> {e['owner']}")
    for g in gl[: a.show]:
        print(f"  {g['worst_slack']:9.2f} [{g.get('class')}] {g.get('why', '')}\n            need {g['need']} noskew {g['need_noskew']} skew {g['worst_skew_ps']:.0f} "
              f"lb {g['logic_bound']} paths {g['paths']} zl {g['zero_logic']} "
              f"span {g['worst_span_um']:.0f} path {g['worst_path_um']:.0f}  {g['start']} -> {g['end']}")
    return 0


# ---------------------------------------------------------------- core-pin ingress (C-PC-INGRESS, KV-INT-R3 / FABLE-FLOW-0447 1.11)

def ingress_equalise(items):
    """one D per connected {bus, core.port} component (all or none, like the sibling sets): a bus keeps ONE latency to every
    core it feeds, and a core port fed by several buses keeps its bits aligned.  items: [dict(bus, core, port, D, ...)];
    sets it["D"] to the component max in place and it["D_own"] to the leg's own need.  -> {component id: D}"""
    par = {}

    def f(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for it in items:
        a, b = f(("bus", it["bus"])), f(("port", it["core"], it["port"]))
        if a != b:
            par[a] = b
    best = defaultdict(int)
    for it in items:
        best[f(("bus", it["bus"]))] = max(best[f(("bus", it["bus"]))], int(it["D"]))
    comp = {}
    for it in items:
        r = f(("bus", it["bus"]))
        it["D_own"], it["D"] = int(it["D"]), best[r]
        it["group"] = comp.setdefault(r, len(comp))
    return {comp[r]: d for r, d in best.items()}


def ingress_type(P, plan, tn, text, plan_dir, limit=None, pin_w=None, repo=None):
    """core-pin ingress legs of one type: every bound path face bus -> (u_bin face flop, wiring) -> hard-core input pin
    (core_conns_from_bind.trace 'bus' paths, the ones relay_depth skips).  Measured like relay_depth's direct wires: the
    flight between the bus face-pin centroid and the sink core-pin centroid of the path's bits (round-the-halo length kept
    as padded_um); stations = relay_depth.pin_stations (face flop = full-cycle launch, the core input's HALF weight, the
    type's core-pin seat weight); extra = stations - stages_existing.  Rows are relay_depth sink rows (bind puts D stages
    in front of those core input bits, relay_mid.tcl seats them between the pins).  -> (rows, report)"""
    import core_conns_from_bind as CC
    import relay_depth as RD
    import street_lanes as SL
    limit = RD.LIMIT if limit is None else float(limit)
    t = plan["partition_types"][tn]
    if pin_w is None:
        pin_w = RD.pin_weight(plan, tn)
    res = CC.trace(plan, tn, text, repo, id_cells=True)    # lane pad -> position-ID plan cell -> core pin (pc__pc, KV-PCIN)
    hcs = {h["inst"]: h for h in t.get("hard_cores", [])}
    bpins = SL.pins_by_bus(P, tn)
    router = RD.Router(t)
    tabs, items, skipped = {}, [], []
    for p in res["paths"]:
        if p.get("dir") != "in" or "bus" not in p or p["core"] not in hcs:
            continue
        if p["core"] not in tabs:
            tabs[p["core"]] = RD._pin_table(hcs[p["core"]], plan_dir)
        tab = tabs[p["core"]]
        sp = [(v[0], v[1]) for v in (bpins.get(p["bus"]) or {}).values()]
        kp = [tab[p["port"]][str(b)] for lo, hi in p["bit_ranges"] for b in range(lo, hi + 1)
              if tab and p["port"] in tab and str(b) in tab[p["port"]]]
        if not sp or not kp:
            skipped.append(dict(core=p["core"], port=p["port"], bus=p["bus"],
                                why="no bus face pins" if not sp else "no core pin table"))
            continue
        a = (sum(x for x, _ in sp) / len(sp), sum(y for _, y in sp) / len(sp))
        b = (sum(x for x, _ in kp) / len(kp), sum(y for _, y in kp) / len(kp))
        far = max(abs(x - bx) + abs(y - by) for x, y in sp for bx, by in kp[:: max(1, len(kp) // 16)])
        L = abs(a[0] - b[0]) + abs(a[1] - b[1])
        pad = router.length(a, b)
        need = RD.pin_stations(L, limit, 1.0, RD._half_w(hcs[p["core"]].get("module", ""), p["port"], "in"), pin_w)
        items.append(dict(core=p["core"], port=p["port"], bus=p["bus"], bits=[p["bit_ranges"][0][0], p["bit_ranges"][-1][1]],
                          bit_ranges=p["bit_ranges"], path_um=round(L, 1), worst_bit_um=round(far, 1),
                          padded_um=None if pad == float("inf") else round(pad, 1),
                          stages_existing=int(p["stages_existing"]), need=need,
                          D=max(0, need - int(p["stages_existing"]))))
    ingress_equalise(items)

    def rel(core):
        n_ = re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9_]", "_", core)).strip("_")
        return n_ if re.search(r"\n\s*\w+\s*(?:#\([^;]*?\))?\s*u_" + re.escape(n_) + r"\s*\(", text) else None
    rows, unfixed = [], []
    for it in items:
        if it["D"] <= 0:
            continue
        r = rel(it["core"])
        if r is None:
            unfixed.append(dict(it, why="sink core is not a leaf instance of the bound module"))
            continue
        for lo, hi in it["bit_ranges"]:
            rows.append(dict(inst=r, port=it["port"], side="sink", bits=[lo, hi], D=it["D"], path_um=it["path_um"],
                             stages_existing=it["stages_existing"], ingress_bus=it["bus"]))
    rep = dict(type=tn, kind="core_ingress", limit=limit, pin_w=pin_w, paths_measured=len(items), skipped=skipped,
               legs=items, unfixed=unfixed, rows=len(rows), extra_cycles=max([r["D"] for r in rows] or [0]),
               bus_cycles={it["bus"]: it["D"] for it in items if it["D"]})
    return rows, rep


def ingress_repo(plan_path, repo=None):
    """the tree whose physical/ LEFs give the hard-core pin directions: --repo, else OT_REPO_ROOT, else the tree that holds the
    plan (<tree>/physical/die_plan/...).  A sparse tools clone has no LEFs, and the trace then measures nothing."""
    import os
    if repo:
        return str(repo)
    if os.environ.get("OT_REPO_ROOT"):
        return os.environ["OT_REPO_ROOT"]
    a = os.path.abspath(str(plan_path))
    k = a.find(os.sep + "physical" + os.sep)
    return a[:k] if k > 0 else str(HERE.parents[1])


def ingress_equal_ports(reports, ports):
    """one stage count per named sink port across ALL reports (every core, every type): a port whose arrival the receiver
    expects together (kv pc cores' PHY return pc__pi: unequal per-core D would skew the four PCs) takes the largest D, also on
    bit runs that measured 0.  Rewrites each report's ingress rows in rows_data, extra_cycles and bus_cycles.  -> {port: D}"""
    top = {}
    for rep in reports:
        for it in rep.get("legs") or []:
            if it["port"] in ports:
                top[it["port"]] = max(top.get(it["port"], 0), it["D"])
    for rep in reports:
        legs = [it for it in rep.get("legs") or [] if top.get(it["port"], 0) > 0]
        if not legs:
            continue
        keep = [r for r in rep["rows_data"] if not ("ingress_bus" in r and r.get("port") in top)]
        for it in legs:
            it["D_own_measured"], it["D"] = it["D"], top[it["port"]]
            rep["bus_cycles"][it["bus"]] = max(rep["bus_cycles"].get(it["bus"], 0), it["D"])
            for lo, hi in it["bit_ranges"]:
                keep.append(dict(inst=it["core"], port=it["port"], side="sink", bits=[lo, hi], D=it["D"], path_um=it["path_um"],
                                 stages_existing=it["stages_existing"], ingress_bus=it["bus"]))
        rep["rows_data"] = keep
        rep["extra_cycles"] = max([rep.get("extra_cycles") or 0] + [it["D"] for it in legs])
    return top


def ingress_reports(plan_path, type_re, bound_dir, limit=None, pin_w=None, repo=None, plan_dir=None, with_relay=True,
                    equal_ports=()):
    """per matching type: the core-pin ingress rows UNION relay_depth.type_rows (core-to-core) rows, as one relay_depth report
    (relay_depth.py merge replaces a type's whole relay_depth set, so ingress rows must travel with the core-to-core ones).
    A sink bit run claimed by both is an error row in `overlap`.  -> [report]"""
    import schema as S
    import relay_depth as RD
    raw = json.loads(Path(plan_path).read_text())
    P = S.Plan(raw, Path(plan_path))
    pdir = Path(plan_dir or Path(plan_path).resolve().parent)
    repo = ingress_repo(plan_path, repo)
    out = []
    for tn in sorted(raw["partition_types"]):
        if not re.search(type_re, tn):
            continue
        f = BMF.bound_file(bound_dir, tn, raw["partition_types"][tn])     # C-RELAYDEPTH-MODNAME: kv3_pc_v3 -> kv3_pc_v3_part.sv
        if not f.is_file():
            out.append(dict(type=tn, error=f"no bound module {f}"))
            continue
        nolef = [h["inst"] for h in raw["partition_types"][tn].get("hard_cores", [])
                 if h.get("lef") and not (Path(h["lef"]) if Path(h["lef"]).is_absolute() else Path(repo) / h["lef"]).is_file()]
        if nolef:                                # no LEF -> no pin directions -> the trace sees 0 legs (KV-PCIN 11-29: 0 rows, no error)
            out.append(dict(type=tn, error=f"hard-core LEF not under repo {repo}: {', '.join(nolef[:4])} (give --repo <plan tree>)"))
            continue
        text = f.read_text()
        rows, rep = ingress_type(P, raw, tn, text, pdir, limit, pin_w, repo)
        rrows = []
        if with_relay:
            rrows, rrep = RD.type_rows(raw, tn, text, repo, pdir, RD.LIMIT if limit is None else float(limit),
                                       pin_w=RD.pin_weight(raw, tn, pin_w))
            rep["relay_rows"] = len(rrows)
            rep["relay_extra_cycles"] = rrep.get("extra_cycles")
        overlap = []
        for r in rows:
            for q in rrows:
                if q.get("side") == "sink" and q["inst"] == r["inst"] and q.get("port") == r["port"]:
                    lo, hi = q.get("bits") or [0, 10 ** 9]
                    if lo <= r["bits"][1] and r["bits"][0] <= hi:
                        overlap.append(dict(inst=r["inst"], port=r["port"], ingress=r["bits"], relay=[lo, hi]))
        rep["overlap"] = overlap
        rep["rows_data"] = [dict(q) for q in rrows] + [dict(r) for r in rows]
        out.append(rep)
    if equal_ports:
        ingress_equal_ports(out, set(equal_ports))
    return out


# ---------------------------------------------------------------- station order (C-IST-ORDER)

def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def order_scan(raw, type_re=None, edge_tol_um=30.0):
    """plain out-bus internal_stations rows whose regs_um list the FACE side first.  kit_istations wires stage 0 right after
    the leaf launch and sites it at regs_um[0]; it reverses regs_um only for a row launched at 'face bus' (KW-FIX-27).  A row
    launched in the core but written face-first (istation_respace from_um = face) gets every station on the wrong end:
    the first and last legs carry the whole length (S81 seqhost__t1 unit_o4: planned 267 um hops, kit-wired 1069 um).
    -> [{type, index, bus, bits, stages, planned_max_um, wired_hops_um}]"""
    rx = re.compile(type_re) if type_re else None
    out = []
    for tn, t in (raw.get("partition_types") or {}).items():
        if rx and not rx.search(tn):
            continue
        buses = t.get("buses") or {}
        bl = {b.get("name"): b for b in buses} if isinstance(buses, list) else buses
        ol = t.get("outline_um") or [0, 0]
        for i, e in enumerate(t.get("internal_stations") or []):
            conn = str(e.get("conn", ""))
            b = bl.get(conn[4:]) if conn.startswith("bus:") else None
            regs = e.get("regs_um") or []
            if (not isinstance(b, dict) or b.get("dir") != "out" or len(regs) < 2 or not e.get("from_um") or not e.get("to_um")
                    or str(e.get("launch", "")).startswith("face bus") or any(k in e for k in IST_EXACT_KEYS + ("join",))):
                continue
            side = str(b.get("face") or "")[:1]
            if side not in ("N", "S", "E", "W") or not ol or not ol[0]:
                continue
            edge = lambda p: {"W": p[0], "E": ol[0] - p[0], "S": p[1], "N": ol[1] - p[1]}[side]
            a, z = e["from_um"], e["to_um"]
            face, leaf = (a, z) if edge(a) <= edge(z) else (z, a)
            if edge(face) > edge_tol_um or _man(regs[0], face) >= _man(regs[-1], face):
                continue
            hops = [_man(leaf, regs[0])] + [_man(regs[k], regs[k + 1]) for k in range(len(regs) - 1)] + [_man(regs[-1], face)]
            planned = [_man(face, regs[0])] + hops[1:-1] + [_man(regs[-1], leaf)]
            out.append({"type": tn, "index": i, "bus": conn[4:], "bits": b.get("width", e.get("bits")), "stages": len(regs),
                        "planned_max_um": round(max(planned), 1), "wired_hops_um": [round(h, 1) for h in hops],
                        "op": {"op": "replace", "path": f"/partition_types/{tn}/internal_stations/{i}/regs_um", "old": regs,
                               "value": regs[::-1]}})
    return out


def cmd_order(a):
    raw = json.loads(Path(a.plan).read_text())
    rows = order_scan(raw, a.types or None)
    for r in rows:
        print(f"REVERSED {r['type']} ist[{r['index']}] {r['bus']} bits {r['bits']} stages {r['stages']} kit-wired hops "
              f"{[round(h) for h in r['wired_hops_um']]} (planned max {r['planned_max_um']:.0f})")
    print(f"WIREPIPE-ORDER rows {len(rows)} types {len({r['type'] for r in rows})}")
    if a.out:
        Path(a.out).write_text(json.dumps({"schema": "wire_pipe.order.v1", "plan": a.plan, "rows": rows,
                                           "ops": [r["op"] for r in rows]}, indent=1) + "\n")
    return 0


# ---------------------------------------------------------------- CLI

def cmd_solve(a):
    c = load_calib(a.calib)
    if a.hop_limit:
        c["hop_limit_um"] = float(a.hop_limit)
    raw = json.loads(Path(a.plan).read_text())
    if not a.hop_limit and plan_hop_limit(raw):        # the die's hop law (die.reach_um, 405 um) unless --hop-limit names one
        c["hop_limit_um"] = plan_hop_limit(raw)
    kinds = tuple(x for x in a.kinds.split(",") if x)
    eq = json.loads(Path(a.equal_lanes).read_text()) if a.equal_lanes else None
    P, legs, delta, sset, pm = solve(raw, a.plan, c, a.types, kinds, a.placed, eq)
    colrep = solve.column_report
    
    ftled = {}
    ops = emit_ops(raw, legs, delta, kinds, a.plan, c.get("hop_limit_um") or reach_um(c), ftled)
    rows = []
    for k in sorted(legs, key=str):
        r = dict(legs[k])
        r.update(type=k[0], kind=k[1], key=str(k[2]), delta=delta.get(k, 0), sibling_set=str(sset[k]))
        if r["need"] != LOGIC and int(r["need"]) < int(r["have"]):
            r["surplus"] = int(r["have"]) - int(r["need"])
        rows.append(r)
    added = sum(1 for r in rows if r["delta"] > 0)
    gens = sorted({r["emit"] for r in rows if r["delta"] > 0 and (r.get("emit") != "ops" or r.get("emit_blocked"))})
    logic = [r for r in rows if r["need"] == LOGIC]
    led = {"schema": "wire_pipe.ledger.v1", "plan": a.plan, "calib": c, "budget_ps": budget_ps(c),
           "reach_um": {"default": round(reach_um(c), 1), "M6M7": round(reach_um(c, ["M6", "M7"]), 1)},
           "legs": rows, "placed": pm, "ops": len(ops),
           "summary": {"legs": len(rows), "legs_add": added, "stations_added_max": max([r["delta"] for r in rows] or [0]),
                       "logic_bound": len(logic), "surplus_legs": sum(1 for r in rows if r.get("surplus")),
                       "surplus_stages": sum(r.get("surplus", 0) for r in rows),
                       "placed_need": len(pm), "placed_unmapped": sum(1 for g in pm if not g["plan_keys"]),
                       "generator_steps": gens,
                       "column_groups": len(colrep),
                       "column_unequal": sorted(g for g, r in colrep.items() if r["status"] != "EQUAL")},
           "columns": colrep, "ft_restage": ftled.get("ft")}
    if a.bound:                                  # C-PC-INGRESS: core-pin ingress legs (bound module needed)
        ing = ingress_reports(a.plan, a.types or ".", a.bound, a.ingress_limit, a.pin_w, a.repo, a.plan_dir,
                              not a.ingress_only, equal_ports=a.ingress_equal_port)
        led["ingress"] = [{k: v for k, v in r.items() if k != "rows_data"} for r in ing]
        s0 = led["summary"]
        s0["ingress_types"] = len(ing)
        s0["ingress_legs"] = sum(r.get("paths_measured", 0) for r in ing)
        s0["ingress_rows"] = sum(r.get("rows", 0) for r in ing)
        s0["ingress_max_D"] = max([r.get("extra_cycles", 0) for r in ing] or [0])
        s0["ingress_overlap"] = sum(len(r.get("overlap", [])) for r in ing)
        s0["ingress_errors"] = [r["type"] for r in ing if "error" in r]
        if a.ingress_report:
            Path(a.ingress_report).write_text(json.dumps(ing, indent=1) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(led, indent=1) + "\n")
    if a.ops:
        Path(a.ops).write_text(json.dumps({"schema": "plan_ops.v1", "tool": "wire_pipe.py", "ops": ops}, indent=1) + "\n")
    if a.apply:
        import apply_ops as AO
        ap, sk, st, stale = AO.apply(raw, [o for o in ops])
        Path(a.apply).write_text(json.dumps(raw, indent=1) + "\n")
        print(f"APPLY applied {ap} stale {st} {stale[:5]}")
        if st:
            return 1
    s = led["summary"]
    print(f"WIREPIPE budget {budget_ps(c):.0f} ps reach {led['reach_um']['default']} um (M6/M7 {led['reach_um']['M6M7']}) "
          f"legs {s['legs']} add {s['legs_add']} (max +{s['stations_added_max']}) logic {s['logic_bound']} surplus "
          f"{s['surplus_legs']} ({s['surplus_stages']} stages) placed_need {s['placed_need']} unmapped {s['placed_unmapped']} ops {len(ops)}")
    if a.bound:
        print(f"WIREPIPE ingress types {s['ingress_types']} legs {s['ingress_legs']} rows {s['ingress_rows']} "
              f"max +{s['ingress_max_D']} overlap {s['ingress_overlap']} errors {len(s['ingress_errors'])}")
    if colrep:
        print(f"WIREPIPE columns {len(colrep)} unequal {len(s['column_unequal'])} padded legs "
              f"{sum(1 for r in rows if r.get('column_pad'))} {s['column_unequal'][:8]}")
    return 0


def cmd_check(a):
    base = json.loads(Path(a.base).read_text())
    new = json.loads(Path(a.new).read_text())
    errs, warns, moved, lags = check_plans(base, new, a.base, a.new, [x for x in a.frozen.split(",") if x], a.strict_loops,
                                           a.lfcs_restaged)
    for w in warns[:200]:
        print("WARN", w)
    for e in errs[:200]:
        print("ERROR", e)
    rec = {"schema": "wire_pipe.check.v1", "base": a.base, "new": a.new, "legal": not errs, "errors": errs,
           "warnings": warns, "lanes_moved": moved, "lags": {k: v for k, v in lags.items() if v}}
    if a.out:
        Path(a.out).write_text(json.dumps(rec, indent=1) + "\n")
    print(f"WIREPIPE-CHECK {'LEGAL' if not errs else 'ILLEGAL'} lanes_moved {len(moved)} errors {len(errs)} warnings {len(warns)}")
    return 0 if not errs else 1


def cmd_reach(a):
    c = load_calib(a.calib)
    layers = [x for x in (a.layers or "").split(",") if x] or None
    print(f"REACH {reach_um(c, layers, a.src_ps, a.dst_ps):.1f} um budget {budget_ps(c):.1f} ps "
          f"k {k_ps_per_um(c, layers):.3f} ps/um")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("solve")
    s.add_argument("plan")
    s.add_argument("--calib")
    s.add_argument("--types")
    s.add_argument("--kinds", default="ft,ist,relay")
    s.add_argument("--placed", action="append", default=[])
    s.add_argument("--ops")
    s.add_argument("--ledger")
    s.add_argument("--apply")
    s.add_argument("--bound", help="C-PC-INGRESS: bind out/rtl dir (<type>.sv): also measure core-pin ingress legs (face bus "
                                   "-> hard-core input) and emit relay_depth sink rows (with the core-to-core rows) to --ingress-report")
    s.add_argument("--ingress-report", help="relay_depth-format report (relay_depth.py merge PLAN OUT REPORT applies it)")
    s.add_argument("--ingress-equal-port", action="append", default=[], help="sink port that takes ONE ingress D across all cores / types (repeatable)")
    s.add_argument("--ingress-limit", type=float, help="hop limit for ingress legs (default relay_depth.LIMIT)")
    s.add_argument("--ingress-only", action="store_true", help="omit relay_depth's core-to-core rows from the report")
    s.add_argument("--pin-w", type=float, help="core-pin seat weight (default plan budgets.core_pin_relay)")
    s.add_argument("--repo")
    s.add_argument("--plan-dir")
    s.add_argument("--hop-limit", type=float, help="ft legs also need ceil(L / UM) - 1 stages (geometric hop rule, e.g. 380 / 405)")
    s.add_argument("--equal-lanes", help="JSON {group: [lane ids]}: every group adds one cycle count (PV column law, "
                                         "e.g. PROP-LEG405 pv_flag_groups.json); short lanes are padded on their longest leg")
    k = sub.add_parser("check")
    k.add_argument("base")
    k.add_argument("new")
    k.add_argument("--frozen", default="")
    k.add_argument("--strict-loops", action="store_true")
    k.add_argument("--lfcs-restaged", action="store_true")
    k.add_argument("--out")
    q = sub.add_parser("paths")
    q.add_argument("rpt")
    q.add_argument("--geo")
    q.add_argument("--calib")
    q.add_argument("--out")
    q.add_argument("--keep", type=int, default=500)
    q.add_argument("--show", type=int, default=25)
    q.add_argument("--type", default="", help="plan type of the report (scopes --order-scan rows)")
    q.add_argument("--order-scan", help="wire_pipe order output: its REVERSED buses of --type classify as stage-order-bound")
    q.add_argument("--reversed-buses", default="", help="comma list of reversed out buses")
    q.add_argument("--fanout-min", type=int, default=32, help="failing endpoints of one driver that make it fanout-bound")
    o = sub.add_parser("order", help="out-bus internal_stations whose regs_um run face-first while the kit sites stage 0 at the leaf side")
    o.add_argument("plan")
    o.add_argument("--types", default="", help="regex on type names")
    o.add_argument("--out", help="JSON: rows + REPLACE ops (regs_um reversed; count, from/to and latency unchanged)")
    r = sub.add_parser("reach")
    r.add_argument("--calib")
    r.add_argument("--layers")
    r.add_argument("--src-ps", type=float, default=0.0)
    r.add_argument("--dst-ps", type=float, default=0.0)
    a = ap.parse_args(argv)
    return {"solve": cmd_solve, "check": cmd_check, "reach": cmd_reach, "paths": cmd_paths, "order": cmd_order}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
