#!/usr/bin/env python3
"""OWNER RESET RULE (BRIEFING "OWNER DECISIONS" 2026-10-24 #2, amended by DECISION 13): pipeline reset like data.  THE
reset tool of every die.

CURRENT MODE = reset.release "wavefront" (OWNER DECISION 13, 2026-10-24 21:31; supersedes "equal depth to every tap"):
  * region = the WHOLE die: ONE root 2-flop synchroniser (ot_dp_rsync_s<N> u_rst_root) in the root partition (the one at
    the die rst_n pin, or reset.root_part); its async input = die rst_n = the only reset false path.  Every partition of
    the root's TYPE carries the synchroniser as its entry (uniform per type; at the others it sees a synchronous input).
  * NEIGHBOUR WAVEFRONT: every soft partition registers its incoming reset (arst_n -> pin register u_rst_in, interior
    pin at the type's IN site) and re-drives registered outs rst_o_<k> (interior pins at face sites, one relay each) to
    its neighbours; inside the partition an equal-depth relay tree (hops <= relay_um) reaches every clock tap and every
    rst_o.  Pins are uniform per type (the union of the sites any instance uses); the die top only wires a parent's
    rst_o_<k> to a child's arst_n (die hop <= hop_um, M8/M9), no die-top relays, no per-instance variants.
  * wf_solve picks per type the IN site (face midpoints, corners, face sites; reset.in_sites overrides) and per partition
    the parent (Dijkstra on release cycles + local search; objective: every partition within hop, then the latest
    release).  Hard partitions are leaves (their reset tap = IN; reset.depth clocks to release, default 1).
  * PUBLISHED OFFSETS (`reset_tree.py offsets PLAN.json [--out J]`): per partition the release cycle = clocks after the
    die rst_n deasserts at which its taps (and rst_o) release: root N + K_root, child release(parent) + entry + K
    (entry 1, or N for the root's type).  test_reset_wavefront.py checks the table against a simulation of the
    generated die.  The static schedule starts with an explicit start broadcast after reset (decision 13c); only
    control state is reset (13d).

LEGACY MODE "pipelined" (decision 2 as first written; G0 warns it is superseded):

Rule: exactly ONE root 2-flop reset synchroniser per die REGION (its async input is the only reset false path / CDC).
From it the synchronised reset travels as a SYNCHRONOUS signal through relay flops every <= 405 um (the data reach
rule), with EQUAL depth to every clock tap, so every block releases on the same known cycle.  Local flops use the
delivered reset with normal timed recovery/removal (or as a sync reset).  Assertion is synchronous too (the clock runs
at boot).  No recovery waivers.

Plan switch: reset.release "pipelined" (plan level; "counted" = the legacy per-tap asynchronous synchronisers).
  reset.relay_um     relay reach (default 405).  Trees are PLANNED at relay_um - MARGIN_UM (legalisation slack) and
                     CHECKED at relay_um (planned here, placed in the kit's reset_tree.tcl report).
  reset.part_depth   the partition reset contract K: relay stages from the partition's reset entry stage to every
                     clock tap, the SAME for every type of the plan (default: the deepest type's own tree depth).  A
                     replicated type then has one kit whatever its die position; the die tree pads per instance.
  reset.regions      [{name, parts?, root_um?}]: die regions (default ONE region = the whole die).  `parts` = member
                     partitions (default: every partition not listed in another region); `root_um` = the region's
                     root synchroniser site in the die frame (default: the die rst_n pin at the clock spine root,
                     gen_phys.die_root_pins).

Partition (kit) structure, per type (gen_rtl for generated kits, kit_rsync for bound kits):
  entry stage at the arst_n pin: ot_dp_rrelay u_rst_in, a plain pin register -- arst_n is a SYNCHRONOUS input (the die
  reset tree's last relay drives it; timed under the kit IO budget like any data pin; NO synchroniser, NO false path)
  -> rst_root_n -> relay tree ot_dp_rrelay u_rrl_<k>: shortest-hop tree over the clock taps, intermediate relays on
     the x-then-y L path (pushed off hard cores / macros), pads at the taps, depth exactly K at every tap -> rst_n_t<i>.
  Leaf contents take the tap nearest the outline centre (rst_n = rst_n_t<c>); boundary flops / ft stations their
  nearest tap (gen_rtl rsel, reset_taps.tcl after FIRM placement).
  Release at every tap: 1 + K clocks after the arst_n pin.
  (Interim, kit_rsync on a plan that is NOT pipelined: entry "sync" = ot_dp_rsync_s<N> u_rst_root at the pin, i.e. a
  region per partition; the partition's own depth.  Not the die-region rule: use only until the plan switches.)

Die level (the die top RTL and `reset_tree.py die`): per region ONE root synchroniser ot_dp_rsync_s<N> at root_um
(async input = the die rst_n pin: the region's only reset false path), then a die relay tree over the member
partitions' arst_n pins (die frame, same builder, hops <= relay_um) with equal depth E.  Every tap of the region is
released N + E + 1 + K clocks after rst_n deasserts.  HOSTING (OPEN): the die has no std-cell rows of its own
(partitions abut), so the root synchroniser and the die relays must sit inside partitions; `reset_tree.py die`
reports, per partition instance and type, the die relays falling in its outline.  The die top RTL instantiates them
at die level (functional model; exact boot cycles for benches).

usage (any form takes --release wavefront|pipelined to price a plan that has not switched yet):
       reset_tree.py offsets PLAN.json [--out J]    -> wavefront: per-partition release cycles (compiler / benches)
       reset_tree.py type PLAN.json TYPE            -> the type's tree summary (entry, depth, relays, boot cycles)
       reset_tree.py die  PLAN.json [--out J]       -> die regions: root, die depth E, hosting per partition, boot cycles
       reset_tree.py all  PLAN.json                 -> every type (G0 rule check) + die summary
       reset_tree.py render PLAN.json TYPE [--png F] [--release pipelined]   -> review picture of the type's tree"""
import heapq
import json
import os
import math
import re
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema as S  # noqa: E402
import cbc_rules as _CBC  # noqa: E402  CBC rule 4: reset hop cap (cbc_rules.reset_hop_cap_um)

REACH_UM = 405.0        # owner rule: relay flops every <= 405 um
# RESET-SLEW (REACH-FIX-2 11-12, COORD): the longest reset relay hop ONE relay stage (its INVx3 output driver) drives
# within the 320 ps max-slew rule at TT and FF with 20 % margin, from 141 measured routed reset relay nets in 6 HEAD
# kits (rp17 k17 wshim_tx / eshim_rx, w10 eshim_rx, hb4k eshim_tx, ctlk hd_ctl): worst wire term over nets >= 150 um
# k = 0.0093 TT / 0.0103 FF ps/um^2 on top of the driver slew (p90 102 TT / 65 FF ps): sqrt((320/1.2 - drv) / k) =
# 133 TT / 140 FF -> 130 um.  All 4 measured violators (350-418 ps) were single-driver segments of 186-219 um.
# A plan opts in with reset.relay_rule "slew_safe" (die default for relay_um, a type's reset.relay_um only tightens).
SLEW_SAFE_RELAY_UM = 130.0
MARGIN_UM = 25.0        # planning slack under the reach (row / site snapping, ff_put_near spiral, macro push-off)
CLEAR_UM = 4.32         # relay sites stay this far off hard cores / macro leaves (one std-cell row + halo)


class ResetError(Exception):
    pass


# ----------------------------------------------------------------------------------------------- plan settings
def pipelined(P):
    return P.reset.get("release") == "pipelined"


def relay_um(P, tn=None):
    """die reset relay reach (reset.relay_um, default 405); with tn, partition_types[tn].reset.relay_um may only
    TIGHTEN it for that type (REACH-FIX-2 11-12, HEAD-95 rp18: hd_spn_wshim_rx u_rrl_14 -> u_rrl_17 334.8 um on a
    380-um plan reach -> 250 puts one more relay on that hop; reach is set by this fixed script, not by hand)"""
    die = float(P.reset.get("relay_um", SLEW_SAFE_RELAY_UM if P.reset.get("relay_rule") == "slew_safe" else REACH_UM))
    if P.reset.get("relay_rule") == "slew_safe":
        die = min(die, SLEW_SAFE_RELAY_UM)
    cap = _CBC.reset_hop_cap_um(plan=P)  # CBC rule 4 (OWNER 11-20): every reset hop <= 300 um by default, any plan value;
    #                                      a bound plan's own reset.reach_cap_um (BOUND-PLAN-CAP) wins over default and env
    if tn is None:
        return min(die, cap)
    t = (P.types.get(tn) or {}).get("reset") or {}
    v = t.get("relay_um")
    if v is None:
        return min(die, cap)
    v = float(v)
    if not (MARGIN_UM < v <= die):
        raise ResetError(f"type {tn}: reset.relay_um {v:g} must be in ({MARGIN_UM:g}, die relay_um {die:g}]")
    return min(v, cap)


def plan_margin_um(P, tn):
    """per-type relay planning slack (CB-REFLOOR 11-25, cbf_q00_s2: planned max hop 275.0 placed 300.8 > 300): the type tree
    is PLANNED at relay_um - plan_margin_um and still CHECKED at relay_um.  partition_types[tn].reset.plan_margin_um may only
    WIDEN the default MARGIN_UM (more relays, never a looser check); it must leave a positive planning reach."""
    v = ((P.types.get(tn) or {}).get("reset") or {}).get("plan_margin_um")
    if v is None:
        return MARGIN_UM
    v = float(v); reach = relay_um(P, tn)
    if not (MARGIN_UM <= v < reach):
        raise ResetError(f"type {tn}: reset.plan_margin_um {v:g} must be in [{MARGIN_UM:g}, relay_um {reach:g})")
    return v


def sync_stages(P, tn=None):
    t = P.types[tn] if tn else {}
    return int((t.get("reset", {}) or {}).get("sync_stages", P.reset.get("sync_stages", 2)))


def die_root_um(P):
    """the die rst_n pin (gen_phys.die_root_pins: at the clock spine root)."""
    import gen_phys
    for name, _L, x, y in gen_phys.die_root_pins(P):
        if name == "rst_n":
            return (x, y)
    return (P.W / 2, P.H / 2)


# ----------------------------------------------------------------------------------------------- die reset pad
# PATH-KV DECISION 10-25 14:19 + CLOCK-RESET amendments A/B (14:32): ONE external reset pad per die IS the die reset
# root pin.  reset.source.pad names a die_io entry {kind die_root_pad, iface reset, part = the root partition, rect over
# the gen_phys.die_root_pins 'rst_n' pin, pad_port = the as-built top port}.  The raw pad has exactly these loads, all in
# the root partition: the root synchroniser u_rst_root async input (the ONLY digital reset false path) and the declared
# analog loads (reset.source.analog_loads, e.g. the PLL por_n: the clock source cannot be synchronised to itself).
# The PLL lock (reset.source.lock {inst, pin, stable_cycles}) enters through its own 2-flop synchroniser + lock-stable
# counter (ot_dp_lockq u_rst_lockq) and qualifies the root release SYNCHRONOUSLY (sticky: a later loss of lock is HOST
# status, never a die reset); no combinational por_n & locked.  Every other leaf input on the pad, and every leaf
# input matching reset.source.por_pins, is rebound by the binder to its partition's delivered wavefront reset (and its
# type must be start_role bootstrap: a power-on reset cannot wait for START).  tools/die_plan/por_gate.py checks it.
LOCKQ_EXTRA = 3        # ot_dp_lockq: 2 lock-synchroniser stages + the qualifier flop on top of STABLE counted cycles


def die_io_entries(P):
    """the plan's die.io windows, else the PLANDIR/die_io.json sidecar (check.py rule: the plan's die.io wins)."""
    io = P.die.get("io")
    if io:
        return io
    if getattr(P, "path", None) is not None:
        sc = Path(P.path).resolve().parent / "die_io.json"
        if sc.is_file():
            return json.loads(sc.read_text())
    return []


def pad_spec(P):
    """None, or the declared die reset pad: {pad, port, io, analog_loads, por_pins, lock}."""
    src = P.reset.get("source") or {}
    if not src.get("pad"):
        return None
    io = next((w for w in die_io_entries(P) if w.get("name") == src["pad"]), None)
    return dict(pad=src["pad"], port=(io or {}).get("pad_port", src["pad"]), io=io,
                analog_loads=list(src.get("analog_loads", [])), por_pins=src.get("por_pins"),
                lock=src.get("lock"))


def die_reset_port(P):
    """the die / bound-top reset input: the as-built pad port of a declared pad, else rst_n."""
    ps = pad_spec(P)
    return ps["port"] if ps else "rst_n"


# QC-RSTCNT 11-24 (COORD; RESET-HOLD-SWEEP needed holds QC 78 / S81 292 / HEAD 113 clk): a die WITHOUT a PLL lock (clocks
# are pins, root = ot_dp_rsync_s2 on rst_n) gets the same root counter in a host-independent form: reset.source.hold
# {stable_cycles} = the SAME ot_dp_lockq u_rst_lockq after u_rst_root with its qualifier TIED high (HOLD_TIED).  It
# counts stable_cycles RUNNING clocks after the synchronised rst_n release (no clock, no count: the release always
# follows clocks running), then releases rst_root_n synchronously, so every partition release shifts by the same
# stable_cycles + LOCKQ_EXTRA and the die holds every core reset that long whatever the host does.  Same cell, same tool
# path (lock_stages -> wavefront entry, release offsets, bind, gen_phys checks) as the KV PLL lock form.
HOLD_TIED = "1'b1"


def hold_spec(P):
    """None, or the declared host-independent root stable counter reset.source.hold {stable_cycles[, note]}."""
    h = (P.reset.get("source") or {}).get("hold")
    return dict(h) if h else None


def root_qualifier(P):
    """the root release qualifier ot_dp_lockq u_rst_lockq: {inst, pin, stable} of the declared PLL lock (pad plans), or
    {inst None, pin None, tied True, stable} of reset.source.hold, else None."""
    ps = pad_spec(P)
    if ps and ps.get("lock"):
        lk = ps["lock"]
        return dict(inst=lk.get("inst"), pin=lk.get("pin"), stable=int(lk.get("stable_cycles", 16)))
    h = hold_spec(P)
    if h:
        return dict(inst=None, pin=None, tied=True, stable=int(h.get("stable_cycles", 0)))
    return None


def lock_stages(P):
    """root-entry stages added by the root qualifier ot_dp_lockq (PLL lock or tied hold counter): 0 without one."""
    q = root_qualifier(P)
    return q["stable"] + LOCKQ_EXTRA if q else 0


def check_hold(P):
    """G0 errors of a declared root stable counter reset.source.hold (empty when none is declared)."""
    h = hold_spec(P)
    if h is None:
        return []
    errs = []
    sc = h.get("stable_cycles")
    if type(sc) is not int or sc < 1:
        errs.append(f"reset.source.hold.stable_cycles {sc!r}: an integer >= 1 (running clocks counted after rst_n release)")
    ps = pad_spec(P)
    if ps and ps.get("lock"):
        errs.append("reset.source.hold with reset.source.lock: ONE root qualifier per die (raise lock.stable_cycles "
                    "instead)")
    if not wavefront(P):
        errs.append("reset.source.hold needs reset.release wavefront (one die root entry)")
    return errs


def pad_false_path_pins(P, tn):
    """root type of a pad plan: the ONLY pins the raw pad may reach (kit SDC set_false_path -from arst_n -to them)."""
    ps = pad_spec(P)
    if not ps or not wavefront(P) or tn != wf_solve(P)["root_type"]:
        return []
    return ["u_rst_root/async_rst_n"] + [f"{a['inst']}/{a['pin']}" for a in ps["analog_loads"]]


def check_pad(P):
    """G0 errors of a declared die reset pad (empty when none is declared)."""
    ps = pad_spec(P)
    if ps is None:
        return []
    errs = []
    w = ps["io"]
    if w is None:
        return [f"reset.source.pad {ps['pad']}: no die_io entry of that name"]
    if w.get("kind") != "die_root_pad" or w.get("iface") != "reset":
        errs.append(f"reset pad {w['name']}: kind {w.get('kind')} / iface {w.get('iface')}, expected die_root_pad / reset")
    pads = [x["name"] for x in die_io_entries(P) if x.get("kind") == "die_root_pad" or x.get("iface") == "reset"]
    if pads != [w["name"]]:
        errs.append(f"die reset pads {pads}: exactly ONE external reset pad per die (two async reset inputs = two "
                    "reset false paths)")
    if not wavefront(P):
        errs.append("reset.source.pad needs reset.release wavefront")
        return errs
    root = wf_solve(P)["root"]
    if w.get("part") != root:
        errs.append(f"reset pad {w['name']}: part {w.get('part')} is not the reset root partition {root}")
    x, y = die_root_um(P)
    r = w["rect_um"]
    if not (r[0] - 1e-6 <= x <= r[2] + 1e-6 and r[1] - 1e-6 <= y <= r[3] + 1e-6):
        errs.append(f"reset pad {w['name']}: rect {r} does not cover the die rst_n root pin ({x:.3f}, {y:.3f})")
    if not ps["analog_loads"]:
        errs.append(f"reset pad {w['name']}: reset.source.analog_loads empty (declare the PLL por_n, or drop the pad)")
    for a in ps["analog_loads"]:
        if not (isinstance(a, dict) and a.get("inst") and a.get("pin")):
            errs.append(f"reset pad analog load {a}: needs inst + pin")
    lk = ps.get("lock")
    if ps["analog_loads"] and not (lk and lk.get("inst") and lk.get("pin")):
        errs.append("reset.source.lock {inst, pin} missing: the PLL lock must qualify the root release through its "
                    "own synchroniser (CLOCK-RESET amendment A), never a combinational por_n & locked")
    if lk and int(lk.get("stable_cycles", 16)) < 1:
        errs.append("reset.source.lock.stable_cycles must be >= 1")
    return errs


def regions(P):
    """[{name, parts, root_um}] covering every partition exactly once."""
    allp = list(P.parts)
    regs = P.reset.get("regions")
    if not regs:
        return [dict(name="die", parts=allp, root_um=die_root_um(P))]
    out, seen = [], set()
    for r in regs:
        seen |= set(r.get("parts") or [])
    rest = [n for n in allp if n not in seen]
    for r in regs:
        parts = list(r.get("parts") or rest)
        out.append(dict(name=r["name"], parts=parts, root_um=tuple(r.get("root_um") or die_root_um(P))))
    return out


# ----------------------------------------------------------------------------------------------- geometry
def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def _hops(a, b, reach):
    return max(1, math.ceil(_man(a, b) / reach - 1e-9))


def _lpath(a, b, n):
    """n interior points at equal spacing on the x-then-y L path a -> b."""
    L = _man(a, b)
    dx = abs(b[0] - a[0])
    pts = []
    for j in range(1, n + 1):
        s = L * j / (n + 1)
        if s <= dx:
            pts.append((a[0] + math.copysign(s, b[0] - a[0]), a[1]))
        else:
            pts.append((b[0], a[1] + math.copysign(s - dx, b[1] - a[1])))
    return pts


def _lef_origin_boxes(t, clear=CLEAR_UM):
    """Pre-74080dbb8 reset obstacle model (hard cores + LEF'd contents at their raw plan origin).

    Opt-in per type (`reset.obstacle_model: "lef_origin"`) for frozen plans whose published reset
    relay graphs / landing collector_tree snapshots were solved with it (KV plan_c, DIE-KV-61 11-02):
    reproduces the as-planned relay graph exactly instead of re-solving it under a frozen plan."""
    out = []
    for c in list(t.get("hard_cores", []) or []) + [c for c in t.get("contents", []) or [] if c.get("lef")]:
        if "origin_um" not in c or "outline_um" not in c:
            continue
        (ox, oy), (cw, ch) = c["origin_um"], c["outline_um"]
        if c.get("orient") in ("R90", "R270", "MXR90", "MYR90"):
            cw, ch = ch, cw
        out.append((ox - clear, oy - clear, ox + cw + clear, oy + ch + clear))
    return out


def blockages(t, clear=CLEAR_UM):
    """Canonical placed obstacle union with the unchanged reset clearance.

    Match clock / G0 / physical placement: apply core track offsets once,
    retain reuse leaves without LEFs, and keep split-container streets open.
    """
    if ((t.get("reset") or {}).get("obstacle_model")) == "lef_origin":
        out = _lef_origin_boxes(t, clear)
    else:
        from placement_obstacles import placement_boxes
        out = list(placement_boxes(t, halo=clear).values())
    # Analog/isolated-PG keepouts are uniform per type, shared with the clock
    # planner. Reset relay cells and wavefront port sites must not reoccupy a
    # domain from which the plan has removed clock taps.
    for x0, y0, x1, y1 in (t.get("clock", {}) or {}).get("keepouts_um", []):
        halo = max(clear, 8.64)
        out.append((x0 - halo, y0 - halo, x1 + halo, y1 + halo))
    return out


ROW_UM = 0.27           # one ASAP7 std-cell row (stack direction y)
CELL_W_UM = 1.08        # a relay flop (DFFHQN, 20 tracks): the free run along the row must hold it


_SITE_RULE = []        # BOUND-SITE-RULE (HEAD-PLAN-R16 11-20): stack of plan reset.relay_site_rule values in force


class site_rule:
    """BOUND-SITE-RULE (HEAD-PLAN-R16 11-20, FABLE-PD-HEAD-2040 RC2): the relay site test a plan's trees were BOUND with.
    plan reset.relay_site_rule "interior" = the pre-42eeacf87f strict-interior test (a site is free when it is inside box_out
    and in no grown blockage's interior); absent / "legal" = the legal-site test of 42eeacf87f.  Bisect 11-20 (HEAD r13r
    rows, cap 405, 14 tool snapshots 385f61b5..ec4936598992): 42eeacf87f alone re-solves 11 of 26 HEAD trees (hd_tile depth
    4 -> 5, 10 signed types), every other commit 0.  A bound plan keeps its sites; new binds get the legal-site rule."""

    def __init__(self, P):
        self.rule = ((getattr(P, "reset", None) or {}).get("relay_site_rule") or "legal")

    def __enter__(self):
        _SITE_RULE.append(self.rule)
        return self

    def __exit__(self, *exc):
        _SITE_RULE.pop()
        return False


def _free(p, boxes, box_out):
    """a LEGAL relay site: inside box_out, outside every (grown) blockage, and with a free row-high run (ROW_UM, y) and a
    free cell-wide run (CELL_W_UM, x) through it.  RESET-RELAY-GEN-R2 11-21 (S81-DIE-R4, col_h9_r0_p3 cl0cd90c0e): rst_rl_137
    sat at (219.6, 1093.0) in the 8.70 um channel between u_ha and u_hb; the blockages grown by CLEAR_UM = 4.32 leave a
    0.06 um sliver, which the strict-interior test called free but holds no row, so OT_CLAND found no site."""
    x, y = p
    x0, y0, x1, y1 = box_out
    # Grown blockage faces are legal (the full CLEAR_UM is already included).
    # Decimal abutting faces can differ by binary roundoff, e.g. 816.48
    # versus 816.4799999999999. This tolerance is far below one physical DBU.
    eps = 1e-9
    if not (x0-eps <= x <= x1+eps and y0-eps <= y <= y1+eps):
        return False
    if _SITE_RULE and _SITE_RULE[-1] == "interior":
        return not any(a+eps < x < c-eps and b+eps < y < d-eps for a, b, c, d in boxes)
    ylo, yhi, xlo, xhi = y0, y1, x0, x1
    for a, b, c, d in boxes:
        in_x, in_y = a+eps < x < c-eps, b+eps < y < d-eps
        if in_x and in_y:
            return False
        if in_x:                                  # a box above / below on this column bounds the y run
            if b >= y - eps:
                yhi = min(yhi, b)
            elif d <= y + eps:
                ylo = max(ylo, d)
        if in_y:                                  # a box E / W on this row bounds the x run
            if a >= x - eps:
                xhi = min(xhi, a)
            elif c <= x + eps:
                xlo = max(xlo, c)
    return yhi - ylo >= ROW_UM - eps and xhi - xlo >= CELL_W_UM - eps


def _edge_ok(p, q, boxes):
    """one of the two L routes p -> q stays outside every blockage (a relay hop is a wire: a hard core obstructs it;
    KV-PLAN2 10-25).  _seg_hits is defined with the WALL helpers below."""
    for m in ((q[0], p[1]), (p[0], q[1])):
        if not _seg_hits(p, m, boxes) and not _seg_hits(m, q, boxes):
            return True
    return False


def _crosses(nodes, root, boxes):
    for nd in nodes:
        u = nd["par"]
        if not _edge_ok(root if u is None or u < 0 else nodes[u]["xy"], nd["xy"], boxes):
            return True
    return False


def push_off(p, boxes, box_out, step=2.16):
    """nearest point outside every blockage and inside box_out: candidates are the projections onto the faces of the
    boxes holding the point (repeated while a projection lands in another box), nearest free one wins."""
    if not boxes or _free(p, boxes, box_out):
        return p
    x0o, y0o, x1o, y1o = box_out

    def clampo(q):
        return (min(max(q[0], x0o), x1o), min(max(q[1], y0o), y1o))
    # Project onto the legal grown face itself. An extra epsilon can land
    # inside the opposite halo when two cores leave exactly 2*CLEAR_UM.
    eps = 0.0
    seen, front, best = set(), [p], None
    for _ in range(6):
        nxt = []
        for q in front:
            for a, b, c, d in boxes:
                if not (a < q[0] < c and b < q[1] < d):
                    continue
                for r in ((a - eps, q[1]), (c + eps, q[1]), (q[0], b - eps), (q[0], d + eps)):
                    r = clampo((round(r[0], 4), round(r[1], 4)))
                    if r in seen:
                        continue
                    seen.add(r)
                    if _free(r, boxes, box_out):
                        dd = _man(p, r)
                        if best is None or (dd, r) < best:
                            best = (dd, r)
                    else:
                        nxt.append(r)
        # A free projection from this layer may be much farther than a point
        # reached through another overlapping box. Keep exploring blocked
        # projections before choosing the nearest legal candidate.
        front = nxt
        if not front:
            break
    if best is not None:
        return best[1]
    # fully tiled blockages (no channel between abutting cores): nearest free point of an 8.64 um scan
    best = None
    st = 8.64
    nx, ny = int((x1o - x0o) / st) + 1, int((y1o - y0o) / st) + 1
    for j in range(ny):
        for i in range(nx):
            q = (x0o + i * st, y0o + j * st)
            dd = _man(p, q)
            if (best is None or dd < best[0]) and _free(q, boxes, box_out):
                best = (dd, q)
    return best[1] if best else p


def _nearby_reset_pin_site(pin, boxes, bounds, reach):
    """Find the closest legal site from obstacle-face intersections.

    A blocked projection on all four sides can hide a site off both axes.
    Search the intersection candidates only for core pin sites whose stock
    projection is unreachable. Existing legal projections stay unchanged.
    """
    x, y = pin
    x0, y0, x1, y1 = bounds
    xs, ys = {x, x0, x1}, {y, y0, y1}
    for left, bottom, right, top in boxes:
        if left <= x + reach and right >= x - reach and bottom <= y + reach and top >= y - reach:
            xs.update((left, right))
            ys.update((bottom, top))
    best = None
    for qx in xs:
        for qy in ys:
            site = (qx, qy)
            distance = _man(pin, site)
            pick = (distance, site)
            if distance <= reach + 1e-6 and (best is None or pick < best) and _free(site, boxes, bounds):
                best = pick
    return None if best is None else best[1]


def _seg_hits(p, q, walls):
    """the axis-parallel segment p -> q runs through the interior of a wall box."""
    lx, hx = min(p[0], q[0]), max(p[0], q[0])
    ly, hy = min(p[1], q[1]), max(p[1], q[1])
    return any(lx < c and hx > a and ly < d and hy > b for a, b, c, d in walls)


def _lfree(a, b, walls):
    """a wall-free L route a -> b exists (x-then-y or y-then-x): the hop routes at its Manhattan length."""
    if not walls:
        return True
    for k in ((b[0], a[1]), (a[0], b[1])):
        if not _seg_hits(a, k, walls) and not _seg_hits(k, b, walls):
            return True
    return False


def walls(P, tn):
    """WIRE walls of a type (CLOCK-RESET 10-25, S81 col_h9_r1 u_rrl_73 -> 74): blockages whose routing obstruction
    reaches the type's top signal layer (S81 ROM elem / BF col views: LEF OBS M1-M7 under MAX_ROUTING_LAYER M7).  A
    partition wire cannot cross them on any layer it owns (M8/M9 are the die's: BRIEFING decision 12), so a relay hop
    over one is a ~2x detour in the kit, not its planned Manhattan length.  Same obstruction convention as the G2 /
    PROTO probe (g2.probe_blockages obs_max).  Un-grown core outlines: relay sites already keep CLEAR_UM off them."""
    import g2                                  # lazy: g2 -> gen_phys -> reset_tree
    t = P.types[tn]
    top = int(P.type_top_layer(tn)[1:])
    out = []
    for c in g2.probe_blockages(t, P.type_top_layer(tn)):
        if "origin_um" not in c or "outline_um" not in c or int(str(c.get("obs_max", "M5"))[1:]) < top:
            continue
        (ox, oy), (cw, ch) = c["origin_um"], c["outline_um"]
        if c.get("orient") in ("R90", "R270", "MXR90", "MYR90"):
            cw, ch = ch, cw
        out.append((ox, oy, ox + cw, oy + ch))
    return out


def walled_hops(nodes, root, walls):
    """hops (child node, parent xy) with no wall-free L route."""
    out = []
    for v, nd in enumerate(nodes):
        pu = root if nd["par"] < 0 else nodes[nd["par"]]["xy"]
        if not _lfree(nd["xy"], pu, walls):
            out.append(v)
    return out



# ------------------------------------------------------------------- crossing-hop re-site (DQ85-SUL0 11-06, class rule)
# QC su_l0 (slw_su_l0__cl76fb247e vA/vB, GRT-0116): after the lane bus was split, ALL 1880 overflow gcells were 4 reset
# relay hops that ran straight over a lane macro (OBS M1-M6; only M7 open, not a wall()), 470 gcells each: u_rrl_35 /
# u_rrl_39 / u_rrl_26 / u_srl_26.  One such net alone reproduces the 470 overflow (probe, PDN and M5/M6 OBS removed).
# Rule: a relay hop with no L route outside every grown blockage moves the free relays of its chain (single-child,
# not at a tap) onto an obstacle-avoiding rectilinear route from the fixed anchor above to the fixed node below.  The
# graph, names, nets, depths and kinds stay; only xy changes; every hop stays <= plan reach.
def _route(a, b, boxes, box_out, cap=250000, faces=None):
    """shortest rectilinear path a -> b outside the interior of every box (Hanan grid of the box faces, `faces` when
    given; ties: fewer bends), collinear points merged.  None when no path exists or the grid exceeds `cap` points."""
    fb = boxes if faces is None else faces
    xs = sorted({a[0], b[0]} | {v for bx in fb for v in (bx[0], bx[2])} | ({box_out[0], box_out[2]} if box_out else set()))
    ys = sorted({a[1], b[1]} | {v for bx in fb for v in (bx[1], bx[3])} | ({box_out[1], box_out[3]} if box_out else set()))
    if box_out:
        xs = [x for x in xs if box_out[0] - 1e-9 <= x <= box_out[2] + 1e-9]
        ys = [y for y in ys if box_out[1] - 1e-9 <= y <= box_out[3] + 1e-9]
    if len(xs) * len(ys) > cap:
        return None
    xi, yi = {x: i for i, x in enumerate(xs)}, {y: j for j, y in enumerate(ys)}
    if a[0] not in xi or a[1] not in yi or b[0] not in xi or b[1] not in yi:
        return None
    s0, t0 = (xi[a[0]], yi[a[1]]), (xi[b[0]], yi[b[1]])
    # BIND-SPEED-1124 #2 (S81 C10 bind: 1.8 ks of 2.9 ks _bind_through_landings in _seg_hits): the same test as _seg_hits(p, q,
    # boxes) per grid edge, against only the boxes whose open interval spans the edge's row / column, once per edge.
    rows, cols, memo = {}, {}, {}

    def blocked(u, v):
        k = (u, v) if u <= v else (v, u)
        r = memo.get(k)
        if r is None:
            if u[1] == v[1]:                         # horizontal: ly == hy == y, so ly < d and hy > b is b < y < d
                lst = rows.get(u[1])
                if lst is None:
                    y = ys[u[1]]
                    lst = rows[u[1]] = [(bx[0], bx[2]) for bx in boxes if y < bx[3] and y > bx[1]]
                lo, hi = min(xs[u[0]], xs[v[0]]), max(xs[u[0]], xs[v[0]])
            else:                                    # vertical: a < x < c
                lst = cols.get(u[0])
                if lst is None:
                    x = xs[u[0]]
                    lst = cols[u[0]] = [(bx[1], bx[3]) for bx in boxes if x < bx[2] and x > bx[0]]
                lo, hi = min(ys[u[1]], ys[v[1]]), max(ys[u[1]], ys[v[1]])
            r = memo[k] = any(lo < c and hi > a_ for a_, c in lst)
        return r
    dist = {(s0, -1): (0.0, 0)}
    prev = {}
    pq = [(0.0, 0, s0, -1)]
    while pq:
        d, nb, u, dr = heapq.heappop(pq)
        if dist.get((u, dr), (1e30, 0)) < (d, nb):
            continue
        if u == t0:
            path, k = [], (u, dr)
            while k in prev or k[0] == s0:
                path.append((xs[k[0][0]], ys[k[0][1]]))
                if k not in prev:
                    break
                k = prev[k]
            path = path[::-1]
            out = [path[0]]
            for k2, pt in enumerate(path[1:], 1):
                if pt == out[-1]:
                    continue
                if (len(out) >= 2 and k2 < len(path) and
                        ((out[-2][0] == out[-1][0] == pt[0]) or (out[-2][1] == out[-1][1] == pt[1]))):
                    out[-1] = pt                         # collinear: extend the segment
                else:
                    out.append(pt)
            return out
        for nd, (di, dj) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
            v = (u[0] + di, u[1] + dj)
            if not (0 <= v[0] < len(xs) and 0 <= v[1] < len(ys)):
                continue
            if blocked(u, v):
                continue
            p, q = (xs[u[0]], ys[u[1]]), (xs[v[0]], ys[v[1]])
            c = (d + _man(p, q), nb + (dr >= 0 and dr // 2 != nd // 2))
            if c < dist.get((v, nd), (1e30, 0)):
                dist[(v, nd)] = c
                prev[(v, nd)] = (u, dr)
                heapq.heappush(pq, (c[0], c[1], v, nd))
    return None


def _walk(path, s):
    """the point at arc length s along polyline path, and the index of the segment holding it."""
    for i in range(len(path) - 1):
        L = _man(path[i], path[i + 1])
        if s <= L + 1e-9:
            f = 0.0 if L == 0 else s / L
            return (path[i][0] + f * (path[i + 1][0] - path[i][0]), path[i][1] + f * (path[i + 1][1] - path[i][1])), i
        s -= L
    return path[-1], len(path) - 2


def _place_on(path, n, reach):
    """n relay sites on path (anchor path[0] -> fixed path[-1]) so that every one of the n+1 hops is a sub-path of
    <= 1 bend (an L route the path proves free) and <= the smallest feasible per-hop length <= reach; None if the
    path needs more than n+1 such hops."""
    cum = [0.0]
    for i in range(len(path) - 1):
        cum.append(cum[-1] + _man(path[i], path[i + 1]))
    L = cum[-1]

    def greedy(r):
        out, s = [], 0.0
        while L - s > r + 1e-9:
            _, i = _walk(path, s + 1e-9)
            lim = cum[min(i + 2, len(path) - 1)]         # <= 1 bend: stay within the next two segments
            s2 = min(s + r, lim)
            if s2 <= s + 1e-9:
                return None
            out.append(s2)
            s = s2
        return out
    lo, hi = L / (n + 1), float(reach)
    g = greedy(hi)
    if g is None or len(g) > n:
        return None
    for _ in range(40):                                 # smallest per-hop length that still fits n relays
        mid = (lo + hi) / 2
        gm = greedy(mid)
        if gm is not None and len(gm) <= n:
            hi, g = mid, gm
        else:
            lo = mid
    pts = [tuple(round(c, 4) for c in _walk(path, s)[0]) for s in g]
    while len(pts) < n:                                 # spare relays co-site at the fixed end (pads)
        pts.append(tuple(path[-1]))
    return pts


def crossing_hops(T, boxes):
    """relay names whose hop from its driver has no L route outside every box."""
    xy = {r["q"]: r["xy"] for r in T["relays"]}
    root = next((r["d"] for r in T["relays"] if r["d"].endswith("rst_root_n")), None)
    if root is not None:
        xy[root] = T["root"]
    return [r["name"] for r in T["relays"] if r["d"] in xy and not _edge_ok(tuple(xy[r["d"]]), tuple(r["xy"]), boxes)]


def rounded_obstacle_faces(boxes):
    """Keep a relay on a rounded blockage face outside the blockage interior."""
    faces = [tuple(round(v, 4) for v in bx) for bx in boxes]
    interiors = [(a + 1e-6, b + 1e-6, c - 1e-6, d - 1e-6) for a, b, c, d in faces]
    return faces, interiors


def resite_crossing(T, boxes, box_out=None, reach=None):
    """the class rule above on an assigned tree T (in place on a copy).  Returns (T, moves {name: [old, new]},
    unresolved [name]).  A tree without crossing hops comes back unchanged (byte-identical)."""
    import copy
    if not boxes:
        return T, {}, []
    # grown faces are legal (relays sit ON them); decimal faces differ by binary roundoff (997.932 vs 997.9319999)
    faces, boxes = rounded_obstacle_faces(boxes)
    bad = crossing_hops(T, boxes)
    if not bad:
        return T, {}, []
    T = copy.deepcopy(T)
    reach = float(reach or T.get("plan_reach_um") or T.get("reach_um") or REACH_UM - MARGIN_UM)
    by_q = {r["q"]: r for r in T["relays"]}
    by_n = {r["name"]: r for r in T["relays"]}
    kids = {}
    for r in T["relays"]:
        kids.setdefault(r["d"], []).append(r)

    def movable(r):
        return r.get("tap") is None and len(kids.get(r["q"], [])) == 1

    moves, unresolved, done = {}, [], set()
    for name in bad:
        if name in done:
            continue
        r = by_n[name]
        chain = []                                       # free relays between the anchor and the fixed node
        up = by_q.get(r["d"])
        while up is not None and movable(up):
            chain.insert(0, up)
            up = by_q.get(up["d"])
        anchor = tuple(T["root"]) if up is None else tuple(up["xy"])
        low = r
        while movable(low):
            chain.append(low)
            low = kids[low["q"]][0]
        fixed = tuple(low["xy"])
        path = _route(anchor, fixed, boxes, box_out, faces=faces)
        sites = _place_on(path, len(chain), reach) if path else None
        if sites is None:
            unresolved.append(name)
            continue
        for rr, xy in zip(chain, sites):
            if tuple(rr["xy"]) != tuple(xy):
                moves[rr["name"]] = [list(rr["xy"]), list(xy)]
                rr["xy"] = list(xy)
            done.add(rr["name"])
        done.add(low["name"])
    xy = {r["q"]: r["xy"] for r in T["relays"]}
    root = next((r["d"] for r in T["relays"] if r["d"].endswith("rst_root_n")), None)
    if root is not None:
        xy[root] = T["root"]
    T["max_hop_um"] = round(max(_man(xy[r["d"]], r["xy"]) for r in T["relays"] if r["d"] in xy), 1)
    unresolved = sorted(set(unresolved) | set(crossing_hops(T, boxes)))
    if moves:
        T["resited_crossing"] = len(moves)
    return T, moves, unresolved


def native_resite_sites(tree, boxes, box_out=None, paths=None):
    """the class rule for a CAPTURED native tree (bound_native_reset.json, gen_phys native contract): it is never
    re-solved, so the rule is applied as a sites-only bound_reset_placement overlay (bound_reset_contract.placement):
    {native instance: [x, y]} for every moved u_rrl_<k> and its run / raw copies (u_srl_<k>, u_rrl_<k>_r), filtered
    to `paths` (the native instance IDs) when given.  Returns (sites, unresolved)."""
    _, moves, unresolved = resite_crossing(tree, boxes, box_out)
    sites = {}
    for n, (_, xy) in moves.items():
        for m in (n, n.replace("u_rrl", "u_srl", 1), n + "_r"):
            if paths is None or m in paths:
                sites[m] = [round(xy[0], 4), round(xy[1], 4)]
    return sites, unresolved


def resite_type(P, tn, T):
    """plan hook: reset.relay_resite_crossing (opt-in per plan, DEFAULT OFF: absent/false = the pre-11-06 trees; COORD
    11-06 19:2x asked for it on the QC non-signed types only, so the QC plan sets it true).  reset.relay_resite_skip_types [type] keeps the listed (signed-off) types byte-identical: their
    tree object comes back untouched.  A tree without a crossing comes back unchanged anyway."""
    if not P.reset.get("relay_resite_crossing", False) or tn in (P.reset.get("relay_resite_skip_types") or ()):
        return T
    t = P.types[tn]
    w, h = t["outline_um"]
    T2, moves, unresolved = resite_crossing(T, blockages(t), (CLEAR_UM, CLEAR_UM, w - CLEAR_UM, h - CLEAR_UM))
    if moves and T2["max_hop_um"] > T2.get("reach_um", REACH_UM) + 1e-6:
        return T                                         # never trade a crossing for an over-reach hop
    return T2


# ----------------------------------------------------------------------------------------------- the tree
def build(taps, root_xy, depth=None, reach=REACH_UM, margin=MARGIN_UM, boxes=(), box_out=None, prefix="", walls=(),
          avoid_cores=False):
    """taps [(name, x, y)] (tap index = list index); root_xy = the entry stage (reset pin).
    Topology: a shortest-hop tree over the taps (ties: fewer intermediate relays, then shorter wire) with intermediate
    relays on the x-then-y L path, pushed off `boxes`; when a push-off breaks the reach, a shortest-hop tree over a
    grid of free relay sites (wires may cross blockages that leave the top signal layer open -- never a wall() --, relays may not).  Equal depth: every tap is padded to D =
    max(own depth, `depth`); pads go as HIGH in the tree as possible (on the edge into the subtree that has slack), so
    one pad serves every tap below it.
    Returns {root, depth, own_depth, relays[{name, xy, d, q, depth, tap, kind}], reach_um, max_hop_um, ...}."""
    topo = topology(taps, root_xy, reach, margin, boxes, box_out, walls, avoid_cores)
    return assign(topo, depth, prefix)


def topology(taps, root_xy, reach=REACH_UM, margin=MARGIN_UM, boxes=(), box_out=None, walls=(), avoid_cores=False,
             column=None):
    """the depth-independent part of build(): relay sites and parents.  A tap (or the entry) over a blockage gets its
    relay site at the nearest free point (tap_offset_um records how far).  `walls` (see walls()): every hop must have
    a wall-free L route, else the grid topology routes around them; a remaining walled hop fails closed."""
    if not taps:
        raise ResetError("reset tree: no taps")
    root = (float(root_xy[0]), float(root_xy[1]))
    pts = [(float(x), float(y)) for _, x, y in taps]
    off = 0.0
    if box_out is not None and boxes:
        root = push_off(root, boxes, box_out)
        sites = [push_off(p, boxes, box_out) for p in pts]
        off = max(_man(a, b) for a, b in zip(pts, sites))
        pts = sites
    plan_reach = reach - margin
    walls = list(walls or ())
    if column is not None:
        nodes, method = _topo_column(pts, root, column, plan_reach, boxes, box_out), "column"
    else:
        nodes, method = _topo_taps(pts, root, plan_reach, boxes, box_out), "taps"
    # WALL rule (CLOCK-RESET 10-25): never a hop without a wall-free L route.  avoid_cores (plan reset.relay_avoid_cores,
    # KV-PLAN2 10-25): no hop whose both L routes cross ANY blockage (G2 kv3_pc: rrl_13 -> rrl_14 straight through
    # kvpc0, 1272 M3 overflow)
    hb = boxes if avoid_cores else ()
    if column is None and ((_maxhop(nodes, root) > reach + 1e-6 and boxes) or walled_hops(nodes, root, walls)
                           or (hb and _crosses(nodes, root, hb))):
        nodes, method = _topo_grid(pts, root, plan_reach, boxes, box_out, walls=walls, hop_boxes=hb), "grid"
    bad = walled_hops(nodes, root, walls)
    if bad:
        raise ResetError(f"reset tree: {len(bad)} relay hop(s) cross a wall (blockage closed to the top signal layer) "
                         f"with no wall-free L route, e.g. node {bad[0]} at {nodes[bad[0]]['xy']}")
    return dict(nodes=nodes, root=root, ntap=len(pts), reach=reach, plan_reach=plan_reach, method=method,
                taps=[n for n, _, _ in taps], tap_offset_um=round(off, 1), walls=len(walls))


def assign(topo, depth=None, prefix="", pad_spread=False, boxes=(), box_out=None, walls=(), site_names=False):
    geometry = dict(boxes=boxes, box_out=box_out, walls=walls) if pad_spread else None
    T = _assign(topo["nodes"], topo["root"], topo["ntap"], depth, prefix, geometry, site_names)
    reach = topo["reach"]
    T.update(reach_um=reach, plan_reach_um=topo["plan_reach"], topology=topo["method"], taps=list(topo["taps"]),
             tap_offset_um=topo["tap_offset_um"])
    if T["max_hop_um"] > reach + 1e-6:
        raise ResetError(f"reset tree: max hop {T['max_hop_um']} um > {reach:g} um (no relay site within reach)")
    return T


def _maxhop(nodes, root):
    return max(_man(nodes[v]["xy"], root if nodes[v]["par"] < 0 else nodes[nodes[v]["par"]]["xy"])
               for v in range(len(nodes)))


def _topo_taps(pts, root, reach, boxes, box_out):
    """nodes [{xy, par (-1 = root), tap (index or None)}]: taps first (node i = tap i), then wire relays."""
    n = len(pts)
    dist = {-1: (0, 0, 0.0)}
    par = {}
    pq = [(0, 0, 0.0, -1)]
    done = set()
    while pq:
        h, nw, w, u = heapq.heappop(pq)
        if u in done:
            continue
        done.add(u)
        pu = root if u < 0 else pts[u]
        for v in range(n):
            if v in done:
                continue
            e = _hops(pu, pts[v], reach)
            c = (h + e, nw + e - 1, w + _man(pu, pts[v]))
            if v not in dist or c < dist[v]:
                dist[v] = c
                par[v] = u
                heapq.heappush(pq, c + (v,))
    nodes = [dict(xy=pts[v], par=None, tap=v) for v in range(n)]
    for v in sorted(range(n), key=lambda v: dist[v]):
        u = par[v]
        pu = root if u < 0 else pts[u]
        prev = u
        for p in _lpath(pu, pts[v], _hops(pu, pts[v], reach) - 1):
            if box_out is not None:
                p = push_off(p, boxes, box_out)
            nodes.append(dict(xy=p, par=prev, tap=None))
            prev = len(nodes) - 1
        nodes[v]["par"] = prev
    return nodes


def _topo_column(pts, root, column, reach, boxes, box_out):
    """reset column (column_spec): a straight relay chain from the entry along column['axis'] on the entry line, with a
    relay at each end of the data sinks' along band (column['band']) so the empty outline past the band is trunk only,
    out to column['end'] (the exit line end, reached by an L from the last chain relay) or the band end; relays every
    <= reach.  Every tap hangs off the chain node that gives it the fewest hops (then the least wire), with
    reach-limited L relays on the branch.  Nodes as _topo_taps."""
    n = len(pts)
    k = 1 if column["axis"] == "y" else 0                      # along-axis coordinate index
    a0 = root[k]
    end = column.get("end")
    b0, b1 = column.get("band") or (min(p[k] for p in pts), max(p[k] for p in pts))
    if end is not None:
        a1 = end[k]
    else:
        a1 = b1 if abs(b1 - a0) >= abs(b0 - a0) else b0
    lo, hi = sorted((a0, a1))
    stops = [a0] + sorted({min(max(b, lo), hi) for b in (b0, b1)} - {a0, a1}, key=lambda v: abs(v - a0)) + [a1]
    nodes = [dict(xy=pts[v], par=None, tap=v) for v in range(n)]
    chain = [(-1, root, 0)]
    prev, depth = -1, 0
    line = lambda a: (root[0], a) if k == 1 else (a, root[1])
    for i in range(1, len(stops)):
        s0, s1 = stops[i - 1], stops[i]
        m = max(1, math.ceil(abs(s1 - s0) / reach - 1e-9))
        last = i == len(stops) - 1 and end is not None       # the exit end itself is a tap (o<k>), not a chain relay
        for j in range(1, m + (0 if last else 1)):
            p = line(s0 + (s1 - s0) * j / m)
            if box_out is not None and boxes:
                p = push_off(p, boxes, box_out)
            nodes.append(dict(xy=p, par=prev, tap=None))
            prev = len(nodes) - 1
            depth += 1
            chain.append((prev, p, depth))
    for v in range(n):
        u, pu, du = min(chain, key=lambda c: (c[2] + _hops(c[1], pts[v], reach), _man(c[1], pts[v]), c[2]))
        par = u
        for p in _lpath(pu, pts[v], _hops(pu, pts[v], reach) - 1):
            if box_out is not None and boxes:
                p = push_off(p, boxes, box_out)
            nodes.append(dict(xy=p, par=par, tap=None))
            par = len(nodes) - 1
        nodes[v]["par"] = par
    return nodes


def _topo_grid(pts, root, reach, boxes, box_out, pitch=None, walls=(), hop_boxes=()):
    """shortest-hop tree over the taps + a grid of free relay sites (pitch um); ties: fewer hops, then less wire."""
    x0, y0, x1, y1 = box_out
    pitch = pitch or max(21.6, reach / 4)
    while (x1 - x0) * (y1 - y0) / pitch ** 2 > 3000:
        pitch *= 1.5
    grid = []
    nx, ny = int((x1 - x0) / pitch) + 1, int((y1 - y0) / pitch) + 1
    for j in range(ny):
        for i in range(nx):
            q = (x0 + i * pitch, y0 + j * pitch)
            if _free(q, boxes, box_out):
                grid.append(q)
    # thin channels between abutting blockages / along the outline: sites ON every blockage edge (the blockages are
    # grown by CLEAR_UM, so an edge point is CLEAR_UM off the core; two cores 2 x CLEAR_UM apart share that line)
    eps = 0.0
    for a, b, c, d in list(boxes) + [(x0 - 2 * eps, y0 - 2 * eps, x1 + 2 * eps, y1 + 2 * eps)]:
        for t in range(int(max(c - a, d - b) / pitch) + 2):
            for q in ((min(a + t * pitch, c), b - eps), (min(a + t * pitch, c), d + eps),
                      (a - eps, min(b + t * pitch, d)), (c + eps, min(b + t * pitch, d))):
                if box_out is not None and not (x0 <= q[0] <= x1 and y0 <= q[1] <= y1):
                    q = (min(max(q[0], x0), x1), min(max(q[1], y0), y1))
                if _free(q, boxes, box_out):
                    grid.append(q)
    grid = sorted(set(grid))
    allp = list(pts) + grid               # node index: taps first
    cell = reach
    buckets = {}
    for k, q in enumerate(allp):
        buckets.setdefault((int(q[0] // cell), int(q[1] // cell)), []).append(k)

    def near(q):
        cx, cy = int(q[0] // cell), int(q[1] // cell)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for k in buckets.get((cx + dx, cy + dy), ()):
                    if _man(q, allp[k]) <= reach and _lfree(q, allp[k], walls) and _edge_ok(q, allp[k], hop_boxes):
                        yield k
    dist = {}
    par = {}
    pq = [(0, 0.0, -1)]
    best = {-1: (0, 0.0)}
    while pq:
        h, w, u = heapq.heappop(pq)
        if u in dist:
            continue
        dist[u] = (h, w)
        pu = root if u < 0 else allp[u]
        for v in near(pu):
            if v in dist:
                continue
            c = (h + 1, w + _man(pu, allp[v]))
            if v not in best or c < best[v]:
                best[v] = c
                par[v] = u
                heapq.heappush(pq, c + (v,))
    miss = [v for v in range(len(pts)) if v not in dist]
    if miss:
        raise ResetError(f"reset tree: taps {miss[:5]} unreachable through free relay sites within {reach:g} um")
    nodes = [dict(xy=pts[v], par=None, tap=v) for v in range(len(pts))]
    gid = {}
    for v in range(len(pts)):
        chain, u = [], par[v]
        while u >= 0 and u >= len(pts) and u not in gid:
            chain.append(u)
            u = par[u]
        top = u if u < len(pts) else gid[u]            # a tap (or -1) or an already-made grid node
        for g in reversed(chain):
            nodes.append(dict(xy=allp[g], par=top, tap=None))
            gid[g] = top = len(nodes) - 1
        u = par[v]
        nodes[v]["par"] = u if u < len(pts) else gid[u]
    return nodes


def _pad_sites(p, q, count, boxes=(), box_out=None, walls=()):
    """Latency-neutral pad sites on a legal incoming L path; short/blocked remainder stays at q.

    Never push an interpolated point through a macro: a candidate route is accepted
    only if its wires avoid walls and every new site is outside all placement boxes.
    """
    if not count:
        return []
    if box_out is None:
        box_out = (-math.inf, -math.inf, math.inf, math.inf)
    length = _man(p, q)
    movable = min(count, max(0, int(length // 20) - 1))
    if not movable:
        return [q] * count
    for corner in ((q[0], p[1]), (p[0], q[1])):
        if _seg_hits(p, corner, walls) or _seg_hits(corner, q, walls):
            continue
        a = _man(p, corner)
        sites = []
        for j in range(1, movable + 1):
            d = length * j / (movable + 1)
            u, v, at = (p, corner, d) if d <= a else (corner, q, d-a)
            seg = _man(u, v)
            t = at / seg if seg else 0
            sites.append((u[0] + t*(v[0]-u[0]), u[1] + t*(v[1]-u[1])))
        if all(_free(xy, boxes, box_out) for xy in sites):
            return sites + [q] * (count-movable)
    return [q] * count


def site_relay_id(xy, dep, used):
    """RELAY-SITES (TYPE-SAFE-5 11-09): relay number from where the relay is, not from its visit order.  A tap re-bin
    used to renumber every later relay, so plan raw_reset names went stale (QC 'writer START raw reset rst_rl_228 has no
    registered wavefront driver') and two different trees could hold different relays under one name (t35/t71 collector
    rst_rl_235, rst_rl_45).  Still decimal, so the rst_rl_<n> / u_rrl_<n> patterns in the flow keep matching."""
    seed = f"{round(xy[0] * 10)}:{round(xy[1] * 10)}:{dep}"
    v = zlib.crc32(seed.encode())
    while v in used:                       # relays sharing a site and depth, in preorder
        seed += "+"
        v = zlib.crc32(seed.encode())
    used.add(v)
    return v


def _assign(nodes, root, ntap, depth, prefix, pad_geometry=None, site_names=False):
    """relay names / nets / depths with shared pads: D = max(structural depth, depth)."""
    kids = {}
    for v, nd in enumerate(nodes):
        kids.setdefault(nd["par"], []).append(v)
    order, st = [], [-1]
    while st:                                  # preorder from the root
        u = st.pop()
        if u >= 0:
            order.append(u)
        st += sorted(kids.get(u, []), reverse=True)
    sdep = {-1: 0}
    for v in order:
        sdep[v] = sdep[nodes[v]["par"]] + 1
    H = {}
    for v in reversed(order):                  # remaining structural relays below v to its deepest tap
        H[v] = max([1 + H[c] for c in kids.get(v, [])] + [0])
    own = max(sdep[v] for v in range(ntap))
    D = max(own, int(depth or 0))
    relays, net, k, arr = [], {-1: f"{prefix}rst_root_n"}, 0, {-1: 0}
    tap_own_net = {}
    used = set()

    def add(xy, d, kind, tap, dep, last_tap=None):
        nonlocal k
        n = site_relay_id(xy, dep, used) if site_names else k
        q = f"{prefix}rst_n_t{last_tap}" if last_tap is not None else f"{prefix}rst_rl_{n}"
        relays.append(dict(name=f"{prefix}u_rrl_{n}", xy=xy, d=d, q=q, depth=dep, tap=tap, kind=kind))
        k += 1
        return q
    for v in order:
        nd = nodes[v]
        u = nd["par"]
        src, a = net[u], arr[u]
        slack = D - (a + 1) - H[v]
        tapv = nd["tap"]
        padxy = [nd["xy"]] * slack
        if pad_geometry is not None:
            pxy = root if u < 0 else nodes[u]["xy"]
            padxy = _pad_sites(pxy, nd["xy"], slack, **pad_geometry)
        for xy_pad in padxy:                   # shared pads keep the exact same depth and topology
            a += 1
            src = add(xy_pad, src, "pad", tapv, a)
        a += 1
        leaf_done = tapv is not None and a == D
        q = add(nd["xy"], src, "tap" if tapv is not None else "wire", tapv, a, tapv if leaf_done else None)
        net[v], arr[v] = q, a
        if tapv is not None and not leaf_done:    # an interior tap: its own output padded to D at the tap
            s2 = q
            for j in range(a + 1, D + 1):
                s2 = add(nd["xy"], s2, "pad", tapv, j, tapv if j == D else None)
            tap_own_net[tapv] = s2
    xy = {r["q"]: r["xy"] for r in relays}
    xy[f"{prefix}rst_root_n"] = root
    maxhop = max(_man(xy[r["d"]], r["xy"]) for r in relays)
    return dict(root=root, depth=D, own_depth=own, relays=relays, max_hop_um=round(maxhop, 1),
                tap_depth={v: sdep[v] for v in range(ntap)},
                n_tree=sum(r["kind"] != "pad" for r in relays), n_pad=sum(r["kind"] == "pad" for r in relays))


def verify(T):
    """structural rule check of a built tree: [errors]."""
    errs = []
    drv = {T["relays"][0]["d"]} if T["relays"] else set()
    qs = {}
    for r in T["relays"]:
        if r["q"] in qs:
            errs.append(f"net {r['q']} driven twice")
        qs[r["q"]] = r
    root_net = next((r["d"] for r in T["relays"] if r["d"].endswith("rst_root_n")), None)
    for r in T["relays"]:
        if r["d"] != root_net and r["d"] not in qs:
            errs.append(f"{r['name']}: input {r['d']} has no driver")
    # depth along the driver chain, equal at every tap
    def dep(net):
        n = 0
        while net != root_net:
            net = qs[net]["d"]
            n += 1
        return n
    taps = list(range(len(T["taps"])))
    for v in taps:
        net = next((r["q"] for r in T["relays"] if r["q"].endswith(f"rst_n_t{v}")), None)
        if net is None:
            errs.append(f"tap {v}: no rst_n_t{v}")
        elif dep(net) != T["depth"]:
            errs.append(f"tap {v}: depth {dep(net)} != {T['depth']}")
    for c in T.get("core_resets", []):
        q = qs.get(f"rst_n_t{c['tap']}")
        if q is None or _man(q["xy"], c["pin_um"]) > T["reach_um"]:
            errs.append(f"hard-core reset {c['inst']}.{c['pin']}: missing or over-reach relay")
    del drv
    try:
        pin_root_copies(T)
        pin_start_copies(T)
    except ResetError as exc:
        errs.append(str(exc))
    if T["max_hop_um"] > T["reach_um"] + 1e-6:
        errs.append(f"max hop {T['max_hop_um']} > {T['reach_um']}")
    return errs


# ----------------------------------------------------------------------------------------------- per type
_TAPS = {}


def _taps(P, tn):
    """The tap sites the RESET solve reads: type.reset.consumer_sites_um when the plan carries it, else the clock taps.

    RESET-KEY 11-19 (FABLE-FIX-S81-LEAF): the reset tree hangs one terminal relay rst_n_t<k> on every clock tap, numbers the
    collector outs after them and sites its face / corner / START relays around them, and gen phys refuses a kit whose solve
    differs from the tree captured at bind.  So every added clock tap (tap cap / sink-region rows) was a reset change that
    needed a new bind.  consumer_sites_um = [[name, x, y], ...] is the clock-tap view of the plan the type was BOUND on
    (reach_fix writes it when it appends taps): the reset solve, its indices and its sites then stay as bound while the
    clock tap table grows.  The clock side (ports, landings, tap split) reads _clock_taps.  No key: _taps is _clock_taps."""
    frozen = P.types[tn].get("reset", {}).get("consumer_sites_um")
    if frozen:
        return [(str(n), float(x), float(y)) for n, x, y in frozen]
    return _clock_taps(P, tn)


def _clock_taps(P, tn):
    """Geometry-only explicit endpoints, otherwise schema.tap_grid, memoised per Plan.
    The entry retains P, preventing identity reuse; full explicit sink budgets stay
    in schema.tap_grid/taps.explicit_taps after reset/START positions are solved.
    """
    e = _TAPS.get((id(P), tn))
    if e is None or e[0] is not P:
        if P.types[tn].get("clock", {}).get("tap_mode") == "explicit":
            import taps
            # Control topology must exist before its sink census can be
            # assigned. This geometry phase cannot qualify clock capacity.
            sites = taps.explicit_tap_sites(P, tn)
        elif P.types[tn].get("clock", {}).get("tap_mode") == "grid+explicit":
            import taps
            sites = taps.grid_explicit_sites(P, tn)     # geometry only, as explicit
        else:
            # clock.view_taps = the real clock pins of the counted block, the DIE clock side only. The block's reset
            # relays were built on the grid taps, so the reset tree must not follow view_taps (DIE-HEAD 12-22: with
            # view_taps the relay positions moved 65-1434 um off the counted block and every raw export mismatched).
            _ck = P.types[tn].get("clock", {})
            _vt = _ck.pop("view_taps", None)
            try:
                sites = _S_TAP_GRID(P, tn)
            finally:
                if _vt is not None:
                    _ck["view_taps"] = _vt
        e = _TAPS[(id(P), tn)] = (P, sites)
    return list(e[1])


_S_TAP_GRID = S.tap_grid


def pick_cluster_taps(taps, clusters, tn="?"):
    """LEAF-CLUSTERS (FAM-KV-HROOT-R1 11-23, opt-in type.reset.leaf_clusters = [{"leaf_um": [x, y], "buses": [bus, ...]}]):
    {bus: tap index} where the tap is the consumer tap nearest (L1, ties lowest index) the cluster's leaf_um.  Every consumer tap is a
    terminal relay of the SAME release depth, so a cluster net is an alias of another tap's rst_n_t<k> net: +0 cycles, and a type without
    leaf_clusters binds byte-identical."""
    out = {}
    for c in clusters:
        if not (isinstance(c, dict) and len(c.get("leaf_um") or ()) == 2 and (c.get("buses") or c.get("insts"))):
            raise ResetError(f"type {tn}: reset.leaf_clusters entry needs leaf_um [x, y] and a non-empty buses and/or insts list: {c!r}")
        x, y = map(float, c["leaf_um"])
        k = min(range(len(taps)), key=lambda i: (abs(taps[i][1] - x) + abs(taps[i][2] - y), i))
        for b in c.get("buses") or ():
            if b in out:
                raise ResetError(f"type {tn}: bus {b} is in two reset.leaf_clusters")
            out[b] = k
    return out


def pick_cluster_inst_taps(taps, clusters, tn="?"):
    """leaf_clusters[].insts: {leaf instance path (F.cells[].path, e.g. u_efault): tap index}, same nearest-tap rule as pick_cluster_taps;
    the instance's rst port (k == 'rst') takes rst_n_t<k> instead of rst_n."""
    out = {}
    for c in clusters:
        insts = c.get("insts") or ()
        if not insts:
            continue
        x, y = map(float, c["leaf_um"])
        k = min(range(len(taps)), key=lambda i: (abs(taps[i][1] - x) + abs(taps[i][2] - y), i))
        for n in insts:
            if n in out:
                raise ResetError(f"type {tn}: instance {n} is in two reset.leaf_clusters")
            out[n] = k
    return out


def leaf_cluster_inst_taps(P, tn):
    """{leaf instance path: tap index} of the plan's reset.leaf_clusters[].insts ({} when absent)."""
    cl = P.types[tn].get("reset", {}).get("leaf_clusters")
    return pick_cluster_inst_taps(consumer_taps(P, tn), cl, tn) if cl else {}


def leaf_cluster_taps(P, tn):
    """{bus: tap index} of the plan's reset.leaf_clusters ({} when absent)."""
    cl = P.types[tn].get("reset", {}).get("leaf_clusters")
    return pick_cluster_taps(consumer_taps(P, tn), cl, tn) if cl else {}


def consumer_taps(P, tn):
    """Reset consumers independent of clock entry pins (opt-in type.reset.local_taps_um).

    Clock tap indices stay first and unchanged. Extra local reset/START terminal
    relays share the type's equal release depth; they add no clock ports.
    """
    taps = _taps(P, tn)
    extra = P.types[tn].get("reset", {}).get("local_taps_um", [])
    if extra and not (wavefront(P) or pipelined(P)):
        raise ResetError(f"type {tn}: reset.local_taps_um needs synchronous wavefront/pipelined reset")
    w, h = P.types[tn]["outline_um"]
    boxes = blockages(P.types[tn])
    for j, xy in enumerate(extra):
        x, y = map(float, xy)
        if not (CLEAR_UM <= x <= w-CLEAR_UM and CLEAR_UM <= y <= h-CLEAR_UM):
            raise ResetError(f"type {tn}: local reset tap {xy} is outside the legal interior")
        if not _free((x, y), boxes, (CLEAR_UM, CLEAR_UM, w-CLEAR_UM, h-CLEAR_UM)):
            raise ResetError(f"type {tn}: local reset tap {xy} is blocked")
        if any(abs(x-a) < 1e-6 and abs(y-b) < 1e-6 for _, a, b in taps):
            raise ResetError(f"type {tn}: duplicate local reset tap {xy}")
        taps.append((f"reset_local_{j}", x, y))
    return taps


def consumer_count(T):
    if "n_reset_consumers" in T:
        return T["n_reset_consumers"]
    if "n_clock_taps" in T:
        return T["n_clock_taps"]
    return len(T["taps"])


def _plan_taps(P, tn):
    """the taps the wavefront SITING reads (face / corner / start sites, depth estimate): for a density type with
    clock.control_sinks these are the planning taps without the control-pin sinks (taps.density_taps control=False),
    because those sinks are the very pins sited here; otherwise = _taps."""
    t = P.types[tn]
    ck = t.get("clock", {})
    if ck.get("tap_mode") == "explicit" and ck.get("control_sinks") and not t.get("hard"):
        import taps as T
        # Endpoint geometry is frozen. The full explicit_taps budget also asks
        # for these control pins and must run only after their siting is known.
        return T.explicit_tap_sites(P, tn)
    if ck.get("tap_mode") == "grid+explicit" and ck.get("control_sinks") and not t.get("hard"):
        import taps as T
        return T.grid_explicit_sites(P, tn)
    if ck.get("tap_mode") == "density" and ck.get("control_sinks") and not t.get("hard"):
        import taps as T
        return [(n, x, y) for n, x, y, _, _ in T.density_taps(P, tn, control=False)]
    return _taps(P, tn)


def bound_native_contract(P, tn):
    """Validated, opt-in bound-kit contract installed by gen_phys, never inferred from a plan singleton."""
    return getattr(P, "_bound_native_reset_contracts", {}).get(tn)


VIEW_PIN_TOL_UM = 0.01      # a counted view pin within this of a plan site IS that site (LEF text keeps 4 decimals)


def counted_view_pins(P, tn):
    """The real reset / START pins of a type whose COUNTED view the die kit uses (install_counted_view_pins), else None."""
    return getattr(P, "_counted_view_reset_pins", {}).get(tn)


def _view_reset_pins(text, name):
    """{pin: (x, y) um} of arst_n, start_i, rst_o_<k>, start_o_<k> in one LEF text: the centre of the pin's shapes."""
    out, pin, box = {}, None, None
    for line in text.splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == "PIN":
            base = t[1][:-3] if t[1].endswith("[0]") else t[1]
            pin = base if base in ("arst_n", "start_i") or re.fullmatch(r"(rst|start)_o_\d+", base) else None
            box = None
            if pin in out:
                raise ResetError(f"counted view {name}: reset pin {pin} is declared twice")
        elif pin is None:
            continue
        elif t[0] == "RECT":
            v = [float(x) for x in t[1:] if x not in (";", "MASK")][-4:]
            x0, y0, x1, y1 = min(v[0], v[2]), min(v[1], v[3]), max(v[0], v[2]), max(v[1], v[3])
            box = (x0, y0, x1, y1) if box is None else (min(box[0], x0), min(box[1], y0), max(box[2], x1), max(box[3], y1))
        elif t[0] == "END" and len(t) > 1 and (t[1] == pin or t[1] == pin + "[0]"):
            if box is None:
                raise ResetError(f"counted view {name}: reset pin {pin} has no RECT shape")
            out[pin] = (round((box[0] + box[2]) / 2, 4), round((box[1] + box[3]) / 2, 4))
            pin = None
    return out


def install_counted_view_pins(P, views, bound_sources=None):
    """QC-RESET-PINS 12-22.  views {type: counted view LEF path}: the die kit takes these blocks as built, so the die
    reset wavefront must use the reset / START pins they REALLY have, never the pins a fresh plan solve would give them.
    For every soft type of a wavefront plan in `views` the solve then takes
      * the view's arst_n as the type's only reset entry,
      * the view's rst_o_<k> as the type's only reset outputs, under their real names (an unused one stays a pin),
      * the view's start_i / start_o_<k> as its START pins,
    and solves the die again with these drivers (wf_solve).
    bound_sources {consumer part: (source part, k)} = the bound die top's reset connections (die_trial.bound_reset_sources).
    The connections of a built block are fixed: wherever the bound top feeds a consumer from rst_o_<k> of a part whose
    type has a counted view with that output, the solve takes exactly that parent and that output number (it is
    pinned like reset.parent_pins, and no fallback may move it); every other consumer is solved freely.  A bound
    source out of the hop leaves the consumer without a legal source (named stop).  A view the solve cannot represent stops by name
    (ResetError): no arst_n, rst_o_<k> not numbered 0..n-1, a reset pin declared twice or without shape, a type that
    also has named boundary roles.  A consumer left without a legal real source stops by name in reset_route.network.
    No view installed (every other caller, every plan without closed views): nothing here is read and every result
    is as before.  Clears the per-plan reset caches: call it before the first solve.  -> {type: record} installed."""
    if not views or not wavefront(P):
        return {}
    rows = {}
    locked, strict = boundary_roles(P)
    for tn, src in sorted(views.items()):
        t = P.types.get(tn)
        if t is None or t.get("hard"):
            continue
        pins = _view_reset_pins(Path(src).read_text(), f"{tn} ({src})")
        if "arst_n" not in pins:
            raise ResetError(f"counted view of type {tn} ({src}) has no arst_n pin: the reset wavefront cannot enter it")
        outs = sorted(int(n.rsplit("_", 1)[1]) for n in pins if n.startswith("rst_o_"))
        if outs != list(range(len(outs))):
            raise ResetError(f"counted view of type {tn} ({src}): reset outputs {['rst_o_%d' % k for k in outs]} are "
                             "not numbered 0..n-1")
        if tn in locked or any(r["type"] == tn for r in strict.values()):
            raise ResetError(f"type {tn}: a counted view and reset.boundary_roles both fix its reset pins")
        rows[tn] = dict(source=str(src), arst_n=pins["arst_n"], start_i=pins.get("start_i"),
                        rst_o=[pins[f"rst_o_{k}"] for k in outs],
                        start_o={int(n.rsplit("_", 1)[1]): xy for n, xy in pins.items() if n.startswith("start_o_")})
    if rows:
        P._counted_view_reset_pins = rows
        P._counted_bound_sources = {
            p: (q, int(k)) for p, (q, k) in sorted((bound_sources or {}).items())
            if p in P.parts and q in P.parts and P.parts[q]["type"] in rows and 0 <= int(k) < len(rows[P.parts[q]["type"]]["rst_o"])}
        P.__dict__.pop("_reset_tree_cache", None)
        P.__dict__.pop("_own_view_trees", None)
        P.__dict__.pop("_own_view_caches", None)
    return rows


def _bound_parent_pins(P):
    """{consumer: [parent, face site]} the bound top's sources at counted blocks (install_counted_view_pins).  For a
    counted source the bound top wins over a plan reset.parent_pins row that names another parent or site (S81: 97 of
    375 plan rows differ from the solve on main too); every such override is recorded, never an error:
    P._counted_bound_overrides [{consumer, type, plan_parent, bound_parent, bound_output}] (kit receipt)."""
    out = {}
    plan = P.reset.get("parent_pins") or {}
    over = []
    for p, (q, k) in getattr(P, "_counted_bound_sources", {}).items():
        pin = [q, _counted_out_sites(P, P.parts[q]["type"])[k]]
        old = plan.get(p)
        if old is not None and (old != q if isinstance(old, str) else list(old) != pin):
            over.append(dict(consumer=p, type=P.parts[p]["type"], plan_parent=old, bound_parent=q,
                             bound_output=f"rst_o_{k}"))
        out[p] = pin
    P._counted_bound_overrides = over
    return out


def _counted_out_sites(P, tn):
    """None, or [face site index of the counted view's rst_o_<k>] in k order (face_sites appends the sites the plan
    lattice does not have)."""
    cv = counted_view_pins(P, tn)
    if cv is None:
        return None
    sites = face_sites(P, tn)
    out = []
    for k, xy in enumerate(cv["rst_o"]):
        j = next((j for j, s in enumerate(sites) if abs(s["xy"][0] - xy[0]) <= VIEW_PIN_TOL_UM
                  and abs(s["xy"][1] - xy[1]) <= VIEW_PIN_TOL_UM), None)
        if j is None or j in out:
            raise ResetError(f"type {tn}: counted view pin rst_o_{k} at {xy} has no reset output site of its own")
        out.append(j)
    return out


def reset_pin(P, tn):
    """gen_phys.tap_points(P, tn)[1] (the arst_n tap, type frame) with the memoised tap grid."""
    native = bound_native_contract(P, tn)
    if native:
        return tuple(native["tree"]["root"])
    import gen_phys
    S.tap_grid = _taps
    try:
        return tuple(gen_phys.tap_points(P, tn)[1])
    finally:
        S.tap_grid = _S_TAP_GRID


def _type_tree(P, tn, depth, reach):
    import copy
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    key = (tn, depth, reach)
    if key not in cache:
        cache[key] = _type_tree0(P, tn, depth, reach)
    return copy.deepcopy(cache[key])


def _type_tree0(P, tn, depth, reach):
    with site_rule(P):
        return _type_tree00(P, tn, depth, reach)


def pad_spread_scope(P):
    """reset.relay_pad_spread validated once per plan: None (off), True (every type) or the compiled types regex.
    Anything else (a bare string, a number, a list, a malformed dict) is refused: never coerced to on or off."""
    v = (getattr(P, "reset", None) or {}).get("relay_pad_spread")
    if v is None or v is False:
        return None
    if v is True:
        return True
    if isinstance(v, dict):
        rx = v.get("types")
        if set(v) != {"types"} or not isinstance(rx, str) or not rx:
            raise ResetError(f"reset.relay_pad_spread must be true/false or {{\"types\": <non-empty regex>}}, got {v!r}")
        try:
            return re.compile(rx)
        except re.error as e:
            raise ResetError(f"reset.relay_pad_spread.types is not a valid regex {rx!r}: {e}") from None
    raise ResetError(f"reset.relay_pad_spread must be true/false or {{\"types\": <non-empty regex>}}, got {v!r}")


def pad_spread(P, tn):
    """reset.relay_pad_spread for type tn (PAD-SPREAD-TYPES 11-29, HEAD-EAST-R5, class C-RSTFAN-COPY-UNSEATED item 2).

    true = latency-neutral pad sites on the root -> tap L path for every type (the die-wide form, unchanged); absent /
    false = pads at the tap (unchanged); {"types": "<regex>"} = only the types whose name matches (re.search, as
    gpl_td.types / tap_reach.types), every other type keeps pads at its taps (byte-identical).  Why: a type whose
    taps all need padding (wavefront_min_depth) gets one depth-1 pad per tap AT the tap, so its pin register
    u_rst_in / u_run_in drives every tap's pad on one wide net (HEAD hd_lep0N_w W13s: 34 pads, half-perimeter ~1040 um);
    spread pads sit along the path near the root instead, the same depth (no cycle change)."""
    scope = pad_spread_scope(P)
    if scope is None or scope is True:
        return scope is True
    return scope.search(tn or "") is not None


def pad_spread_check(P):
    """(errors, warnings) of reset.relay_pad_spread for the whole plan (check(): a malformed scope fails G0 even when
    every type's tree comes from a bound native tree or a hard partition; a scope that matches no type warns)."""
    try:
        scope = pad_spread_scope(P)
    except ResetError as e:
        return [str(e)], []
    if scope is None or scope is True:
        return [], []
    if not any(scope.search(tn) for tn in getattr(P, "types", {}) or {}):
        return [], [f"reset.relay_pad_spread.types {scope.pattern!r} matches no partition type (no effect)"]
    return [], []


def _type_tree00(P, tn, depth, reach):
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    mg = plan_margin_um(P, tn)
    if ("topo", tn, reach, mg) not in cache:
        t = P.types[tn]
        w, h = t["outline_um"]
        cache[("topo", tn, reach, mg)] = topology(consumer_taps(P, tn), reset_pin(P, tn), reach=reach, margin=mg,
                                                  boxes=blockages(t), box_out=(CLEAR_UM, CLEAR_UM, w - CLEAR_UM,
                                                                               h - CLEAR_UM), walls=walls(P, tn),
                                                  avoid_cores=bool(P.reset.get("relay_avoid_cores")))
    t = P.types[tn]; w, h = t["outline_um"]
    T = assign(cache[("topo", tn, reach, mg)], depth,
               pad_spread=pad_spread(P, tn), boxes=blockages(t),
               box_out=(CLEAR_UM, CLEAR_UM, w-CLEAR_UM, h-CLEAR_UM), walls=walls(P, tn),
               site_names=t.get("reset_relay_names") == "site")
    T = resite_type(P, tn, T)
    if t.get("reset", {}).get("local_taps_um"):
        T.update(n_clock_taps=len(_taps(P, tn)), n_reset_consumers=len(consumer_taps(P, tn)), local_reset_taps=True)
    return T


def part_depth(P):
    """the plan's partition reset contract K (reset.part_depth, else the deepest non-hard type's own tree depth)."""
    if P.reset.get("part_depth") is not None:
        return int(P.reset["part_depth"])
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    if "K" not in cache:
        reach = relay_um(P)
        cache["K"] = max([_type_tree(P, tn, None, relay_um(P, tn))["own_depth"] for tn, t in P.types.items()
                          if not t.get("hard")] or [1])
    return cache["K"]


# ---------------------------------------------------------------- RESET-TREE-CACHE-1124
# COORD 11-24 (PRE profile: LANDREMAP 960 s of one S81 PRE, the same per-type solve repeated by RSTREACH, the LANDREMAP re-pick, RESETPUB,
# ANCHORDRY and TAPNAME, each on its own schema.Plan so the per-Plan _reset_tree_cache never hit across them): for_type results are kept
# in one process-wide cache keyed by the tool sha (content of tools/die_plan/*.py), the type's plan-block digest, a context digest (the
# plan outside partition_types; the whole partition_types too when the type's tree depends on other types: wavefront release, or
# pipelined without reset.part_depth), the plan folder, cwd / OT_REPO_ROOT (repo-relative inputs) and the OT_* environment, plus reach.
# Every caller gets a deep copy; a solve error is cached and raised again.  A Plan carrying bound native contracts (gen_phys installs
# them on the Plan object) is never cached.  prewarm() solves many types in forked workers, as many as the cores and the measured memory allow.
# OT_RESET_TREE_CACHE=0 turns the cache off (every call solves, as before).
_XP_TREES = {}
XP_STATS = {"hit": 0, "miss": 0, "pool": 0}
XP_PREWARMED = set()       # keys prewarm() solved
XP_READ = set()            # keys some for_type caller read
_XP_TOOL = []


def _xp_tool_sha():
    if not _XP_TOOL:
        import hashlib
        h = hashlib.sha256()
        for f in sorted(Path(__file__).resolve().parent.glob("*.py")):
            try:
                h.update(f.name.encode() + b"\0" + f.read_bytes())
            except OSError:
                pass
        _XP_TOOL.append(h.hexdigest()[:16])
    return _XP_TOOL[0]


def _xp_dig(obj):
    import hashlib
    import json as _json
    return hashlib.sha256(_json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:20]


def _xp_key(P, tn, reach):
    """the cache key of for_type(P, tn, reach), or None (not cacheable)"""
    if os.environ.get("OT_RESET_TREE_CACHE", "1") == "0" or getattr(P, "_bound_native_reset_contracts", None):
        return None
    if getattr(P, "_counted_view_reset_pins", None):       # the tree of a type depends on the installed real pins
        return None
    raw = getattr(P, "raw", None)
    if not isinstance(raw, dict) or tn not in (raw.get("partition_types") or {}):
        return None
    d = P.__dict__.setdefault("_xp_digests", {})
    if "ctx" not in d:
        reset = raw.get("reset") or {}
        wide = reset.get("release") == "wavefront" or (reset.get("release") == "pipelined" and reset.get("part_depth") is None)
        d["ctx"] = _xp_dig([{k: v for k, v in raw.items() if k != "partition_types"},
                            raw["partition_types"] if wide else None])
    if tn not in d:
        d[tn] = _xp_dig(raw["partition_types"][tn])
    env = _xp_dig(sorted((k, v) for k, v in os.environ.items() if k.startswith("OT_") and k != "OT_RESET_TREE_CACHE"))
    folder = str(Path(P.path).resolve().parent) if getattr(P, "path", None) else None
    # the effective reset hop cap: env and plan are in the digests above, but cbc_rules.bound_reset_hop_cap() is an in-process
    # scope (gen_phys solves a bound tree under its receipt's reach_cap_um); without it a 300-um solve was served inside a 405 scope
    cap = _CBC.reset_hop_cap_um(plan=P)
    return (_xp_tool_sha(), d[tn], d["ctx"], folder, os.path.realpath(os.getcwd()), os.environ.get("OT_REPO_ROOT"), env,
            None if reach is None else float(reach), cap, tn)


def _with_export_seats(P, tn, T):
    """EXPORT-SEAT-1125 (HEAD-SERDES-REFLOOR, R6 START0): opt-in type.reset.export_seats_um = {raw export port: [x, y]}.  The private raw export
    flop (export_q of ot_dp_head_raw_export_pair) samples the SAME D as its relay (zero added cycles) but is otherwise placed at the relay
    site, so its pin leg is the whole distance from the tree site to the port.  A seat re-places only export_q near the port; the relay q
    flop, its net, xy and depth are untouched.  The D leg (relay D source -> seat) must stay within the type relay reach."""
    rst = P.types[tn].get("reset") or {}
    rs = {}
    if rst.get("relay_sites_win", True):
        # Preserve the plan's explicit reset/run seats when reset_tree.tcl places the same relays.
        # A type can retain its generated tree sites with reset.relay_sites_win=false.
        for k, v in (P.types[tn].get("relay_sites") or {}).items():
            m = re.fullmatch(r"(u_[rs]rl_\d+)/q", str(k))
            if m and len(v) >= 2:
                rs[m.group(1)] = [float(v[0]), float(v[1])]
        if rs:
            T["relay_seats"] = rs
    seats = rst.get("export_seats_um")
    if not seats:
        return T
    rows = {r.get("port"): r for r in P.types[tn].get("reset_start_raw_exports") or []}
    byname = {r["name"]: r for r in T.get("relays", [])}
    xy = {r["q"]: rs.get(r["name"], r["xy"]) for r in T.get("relays", [])}
    reach = float(relay_um(P, tn))
    out = {}
    for port, pt in sorted(seats.items()):
        row = rows.get(port)
        if row is None or row.get("existing_port"):
            raise ResetError(f"type {tn}: reset.export_seats_um names {port!r}, not a declared private raw start export")
        r = byname.get(row["instance"])
        if r is None:
            raise ResetError(f"type {tn}: export seat {port}: relay {row['instance']} is not in the reset tree")
        src = xy.get(r["d"], r["xy"])
        leg = abs(src[0] - pt[0]) + abs(src[1] - pt[1])
        if leg > reach + 1e-6:
            raise ResetError(f"type {tn}: export seat {port} is {leg:.1f} um from its D source, over the relay reach {reach:g}")
        out[r["name"]] = [float(pt[0]), float(pt[1]), port]
    T["export_seats"] = out
    return T


def _own_view_tree(P, tn, reach=None):
    """FROZEN-VIEW-TREE 12-22 (HEAD kit 2c: hd_spn_wshim_rx 209 -> 163 relays).  A type with a counted view is a BUILT block: its
    interior reset tree is what was built, so no neighbour may move it.  The die wavefront (wf_solve) lets a reset COLUMN type
    follow the exit sites of its parent, and with the parent's counted view only its real rst_o is an exit site: installing a
    neighbour's view rotated the column (axis, entry, line) and re-solved the whole interior (hd_spn_wshim_rx: axis x at 172.768
    -> y at 682.56, 209 -> 163 relays, plan row u_rrl_99 gone, the counted database holds 209).  The tree of a counted type is
    therefore solved with ONLY ITS OWN view installed (its real arst_n / rst_o / START pins stay, as before), wf_solve first
    (so the result does not depend on whether something solved the die wavefront before the first for_type call), memoised per
    type.  Types without a view, plans without views and types fed by a bound top's output (_counted_bound_sources names a
    consumer of the type: the bound top is then the authority) keep the ordinary path.  -> tree or None."""
    views = getattr(P, "_counted_view_reset_pins", None)
    if not views or tn not in views or getattr(P, "_own_view_state", False) or not wavefront(P):
        return None
    if any(P.parts[c]["type"] == tn for c in getattr(P, "_counted_bound_sources", {}) if c in P.parts):
        return None
    import copy
    memo = P.__dict__.setdefault("_own_view_trees", {})
    key = (tn, reach)
    if key not in memo:
        saved = (P._counted_view_reset_pins, getattr(P, "_counted_bound_sources", {}), P.__dict__.get("_reset_tree_cache"))
        try:
            P._counted_view_reset_pins = {tn: views[tn]}
            P._counted_bound_sources = {}
            P._reset_tree_cache = P.__dict__.setdefault("_own_view_caches", {}).setdefault(tn, {})
            P._own_view_state = True
            wf_solve(P)
            memo[key] = for_type(P, tn, reach)
        finally:
            P._own_view_state = False
            P._counted_view_reset_pins, P._counted_bound_sources = saved[0], saved[1]
            if saved[2] is None:
                P.__dict__.pop("_reset_tree_cache", None)
            else:
                P._reset_tree_cache = saved[2]
    return copy.deepcopy(memo[key])


def _relay_sites(P, tn, T):
    """RESET-RELAY-SITES 12-25: optional plan seats reset.relay_sites_um {relay q: [x, y]} of internal wire relays (no tap, no pin);
    absent = unchanged.  Same relays, nets and depth; ResetError on a hop over the type's reach (relay_um)."""
    sites = ((P.types.get(tn) or {}).get("reset") or {}).get("relay_sites_um")
    if not sites or T is None:
        return T
    import copy
    T = copy.deepcopy(T)                      # the tree may come from the process-wide cache
    by = {r["q"]: r for r in T["relays"]}
    for q, xy in sites.items():
        if q not in by or by[q].get("kind") not in ("wire", "pad"):
            raise ResetError(f"type {tn}: reset.relay_sites_um names {q}, not an internal relay")
        by[q]["xy"] = (float(xy[0]), float(xy[1]))
    lim = relay_um(P, tn)
    for r in T["relays"]:
        a = by[r["d"]]["xy"] if r["d"] in by else T["root"]
        if (r["q"] in sites or r["d"] in sites) and _man(a, r["xy"]) > lim + 1e-6:
            raise ResetError(f"type {tn}: reset.relay_sites_um: hop {_man(a, r['xy']):.1f} um {r['d']} -> {r['q']} exceeds the reach {lim:g}")
    return T


def for_type(P, tn, reach=None):
    return _relay_sites(P, tn, _for_type_base(P, tn, reach))


def _for_type_base(P, tn, reach=None):
    """the reset tree of a plan type (see for_type_uncached), from the process-wide RESET-TREE-CACHE-1124 when it holds it"""
    import copy
    own = _own_view_tree(P, tn, reach)
    if own is not None:
        return own
    key = _xp_key(P, tn, reach)
    if key is None:
        return _with_export_seats(P, tn, for_type_uncached(P, tn, reach))
    XP_READ.add(key)
    hit = _XP_TREES.get(key)
    if hit is None:
        XP_STATS["miss"] += 1
        try:
            hit = ("ok", for_type_uncached(P, tn, reach))
        except Exception as e:  # noqa: BLE001 - the same error is raised again on every later call
            hit = ("err", e)
        _XP_TREES[key] = hit
    else:
        XP_STATS["hit"] += 1
    if hit[0] == "err":
        raise copy.copy(hit[1])
    return _with_export_seats(P, tn, copy.deepcopy(hit[1]))


POOL_COW_FRAC = 0.25      # EPYC13-MEM 12-22: a fork worker's private memory grows with the PARENT heap (refcount writes copy the pages it
#                           reads): measured 3.9 GB (11:20Z kernel task dump, pools cut short) and about 7 GB (14:12Z, estimated) per worker
#                           of a 40.8 GB bind = 10-17 %; the flat 4 GB charge gave 65-96 workers and took the host twice


def worker_charge_bytes(env=None, rss=None):
    """-> the memory one fork worker is charged before any worker was measured: max($OT_RESET_POOL_GB or 4 GB,
    $OT_RESET_POOL_COW_FRAC (0.25) x the parent's resident memory)"""
    env = os.environ if env is None else env
    from bind_emit_par import _rss_bytes
    rss = _rss_bytes() if rss is None else rss
    flat = float(env.get("OT_RESET_POOL_GB") or 4) * 2 ** 30
    return int(max(flat, float(env.get("OT_RESET_POOL_COW_FRAC") or POOL_COW_FRAC) * rss))


def pool_size(n_todo, env=None):
    """RESET-TREE-CACHE-1124: workers = min(allocated CPUs, available/admitted memory per worker (worker_charge_bytes),
    optional $OT_RESET_POOL_MAX, the types to solve); $OT_RESET_POOL_J sets it outright.  A process with no memory reservation or
    limit of its own (bind_emit_par.has_own_memory_limit) gets bind_emit_par.UNRESERVED_JOBS workers unless $OT_RESET_POOL_MAX is set."""
    env = os.environ if env is None else env
    if env.get("OT_RESET_POOL_J"):
        return max(1, min(int(env["OT_RESET_POOL_J"]), n_todo))
    from bind_emit_par import _mem_limit_bytes, _rss_bytes, allocated_cpus, positive_int
    cores = allocated_cpus(env)
    reserve = positive_int(env.get("OT_HEAVY_MEM_GB"))
    limit = _mem_limit_bytes()
    if reserve:
        limit = min(limit or reserve << 30, reserve << 30)
    rss = _rss_bytes()
    mem = int(max(0, limit - rss) // worker_charge_bytes(env, rss)) if limit is not None else 2
    from bind_emit_par import unreserved_cap
    cap = positive_int(env.get("OT_RESET_POOL_MAX")) or unreserved_cap(env) or cores   # no memory of its own: 4 workers, not the host
    return max(1, min(cores, mem, cap, n_todo))


def _private_bytes(pid="self"):
    """-> the memory only this process holds (Private_Dirty + Private_Clean + Swap of /proc/PID/smaps_rollup; RSS counts the pages
    a fork still shares with its parent), None when it cannot be read"""
    try:
        n = 0
        for ln in open("/proc/%s/smaps_rollup" % pid):
            if ln.startswith(("Private_Dirty:", "Private_Clean:", "Swap:")):
                n += int(ln.split()[1]) * 1024
        return n
    except (OSError, ValueError):
        return None


def _pool_free_bytes():
    """-> the bytes this process tree may still take now (host MemAvailable and the cgroup limits, read live), None = unknown"""
    from bind_emit_par import _mem_limit_bytes, _rss_bytes
    limit = _mem_limit_bytes()
    return None if limit is None else max(0, limit - _rss_bytes())


_POOL_TICK_S = 1.0


def _pool_child(conn, tn):
    try:
        out = _pool_one(tn)
        conn.send((out[0], out[1], _private_bytes()))
    finally:
        conn.close()


def _pool_run(todo, n, stats, charge=None):
    """EPYC13-MEM 12-22: one fork per type, at most n at a time, and a new one only while the memory fits: every running worker is
    charged est = max(charge, 1.25 x the largest private memory measured in any worker so far), minus what it already holds, and
    the next start needs est more than that in _pool_free_bytes().  One worker always runs, so the pool never waits on memory it
    cannot get.  A worker that dies (killed at a memory limit) yields None: the parent then solves that type itself when asked.
    -> yields (tn, result or None); fills stats = {"peak_jobs", "peak_jobs_measured" (the most at a time once a worker was
    measured), "worker_gb" (largest private memory measured in a worker), "died" (workers that ended without a result)}"""
    import multiprocessing as _mp
    from multiprocessing.connection import wait as _wait
    ctx = _mp.get_context("fork")
    charge = worker_charge_bytes() if charge is None else charge
    stats.update(peak_jobs=0, peak_jobs_measured=0, worker_gb=0.0, died=0)
    pending, live, held, seen, turn = list(todo), {}, {}, 0, 0
    try:
        while pending or live:
            while pending and len(live) < n:
                if live:
                    est = max(charge, int(1.25 * seen))
                    free = _pool_free_bytes()
                    if free is not None and free - sum(max(0, est - held.get(c, 0)) for c in live) < est:
                        break
                rx, tx = ctx.Pipe(duplex=False)
                proc = ctx.Process(target=_pool_child, args=(tx, pending[0]), daemon=True)
                proc.start()
                tx.close()
                live[rx] = (proc, pending.pop(0))
                stats["peak_jobs"] = max(stats["peak_jobs"], len(live))
                if seen:
                    stats["peak_jobs_measured"] = max(stats["peak_jobs_measured"], len(live))
            for rx in _wait(list(live), timeout=_POOL_TICK_S):
                proc, tn = live.pop(rx)
                held.pop(rx, None)
                try:
                    _tn, res, priv = rx.recv()
                except (EOFError, OSError):
                    res, priv = None, None
                    stats["died"] += 1
                rx.close()
                proc.join()
                seen = max(seen, priv or 0)
                yield tn, res
            if live:                                    # one running worker measured per turn (smaps_rollup walks its page tables)
                order = list(live)
                rx = order[turn % len(order)]
                turn += 1
                priv = _private_bytes(live[rx][0].pid)
                if priv:
                    held[rx] = priv
                    seen = max(seen, priv)
            stats["worker_gb"] = round(seen / 2 ** 30, 2)
    finally:
        for proc, _tn in live.values():
            proc.terminate()


_POOL_PLAN = []


def _pool_one(tn):
    import pickle
    P = _POOL_PLAN[0]
    try:
        return tn, ("ok", for_type_uncached(P, tn))
    except Exception as e:  # noqa: BLE001
        try:
            pickle.dumps(e)
            return tn, ("err", e)
        except Exception:  # noqa: BLE001 - an unpicklable error: the parent solves this type itself when asked
            return tn, None


def prewarm(P, types, jobs=None):
    """solve for_type(P, tn) for every tn of types not cached yet, in a fork pool (the die-wide solve first, in this process, so every
    worker inherits it); -> {"todo", "jobs", "seconds"}.  Results land in the cache exactly as a serial for_type would store them."""
    import time as _time
    t0 = _time.time()
    keys = {tn: _xp_key(P, tn, None) for tn in types}
    todo = [tn for tn, k in keys.items() if k is not None and k not in _XP_TREES]
    XP_PREWARMED.update(keys[tn] for tn in todo)
    if not todo:
        return {"todo": 0, "jobs": 0, "seconds": 0.0}
    try:                                    # die-level state every type tree reads, solved once here and inherited by the workers
        if wavefront(P):
            wf_solve(P)
        elif pipelined(P):
            part_depth(P)
    except Exception:  # noqa: BLE001 - each type then reports the error itself
        pass
    n = jobs or pool_size(len(todo))
    if n <= 1:
        for tn in todo:
            try:
                for_type(P, tn)
            except Exception:  # noqa: BLE001 - cached, raised again to the caller that asks
                pass
        return {"todo": len(todo), "jobs": 1, "seconds": round(_time.time() - t0, 1)}
    _POOL_PLAN[:] = [P]
    stats = {}
    try:
        for tn, res in _pool_run(todo, n, stats):
            if res is not None:
                _XP_TREES[keys[tn]] = res
                XP_STATS["pool"] += 1
    finally:
        _POOL_PLAN[:] = []
    return dict({"todo": len(todo), "jobs": n, "seconds": round(_time.time() - t0, 1)}, **stats)


def cache_report():
    """-> (reads, hits, on-demand solves, prewarmed, prewarmed but never read)"""
    return (len(XP_READ), XP_STATS["hit"], XP_STATS["miss"], len(XP_PREWARMED), len(XP_PREWARMED - XP_READ))


def cache_clear():
    _XP_TREES.clear()
    XP_PREWARMED.clear()
    XP_READ.clear()
    for k in XP_STATS:
        XP_STATS[k] = 0


def shared_relay_parent(P, tn, T):
    """Reuse a private branch's same-age reset/START sibling at named terminal taps."""
    typ = P.types[tn]
    rule = typ.get("reset", {}).get("shared_relay_parent")
    if not rule:
        return T

    def fail(reason):
        raise ResetError(f"type {tn}: shared_relay_parent {reason}")

    if not T.get("start") or T.get("start_role") != "mission" or T.get("relay_lockup") or T.get("relay_driver"):
        fail("requires an ordinary paired mission reset/START relay tree")
    retired, targets, donor = rule["retire"], rule["targets"], rule["donor"]
    if not retired or not targets or len(set(retired + targets + [donor])) != len(retired) + len(targets) + 1:
        fail("requires distinct retired nets, terminal nets and a donor")
    by_q = {r["q"]: r for r in T["relays"]}
    if not set(retired + targets + [donor]) <= by_q.keys():
        fail("the declared exact nets do not exist in the solved tree")
    old = [by_q[n] for n in retired]
    ends = [by_q[n] for n in targets]
    new = by_q[donor]
    if any(r.get("tap") is not None or r["kind"] not in {"pad", "wire"} for r in old + [new]):
        fail("the old branch and donor must be internal pad/wire relays")
    if any(r["kind"] != "tap" or r["depth"] != T["depth"] or r["d"] != retired[-1] for r in ends):
        fail("each terminal must be the declared private branch's full-age tap")
    if new["depth"] != old[-1]["depth"] or [r["d"] for r in old[1:]] != retired[:-1]:
        fail("the donor and the private branch must have equal relay age")

    expected = {n: {q} for n, q in zip(retired, retired[1:])}
    expected[retired[-1]] = set(targets)
    consumers = {n: set() for n in retired}
    for r in T["relays"]:
        if r["d"] in consumers:
            consumers[r["d"]].add(r["q"])
    if expected != consumers:
        fail("the old relay branch has another consumer")
    # Walking the donor backwards for the exact retired length proves the
    # shared predecessor. The run chain is emitted by mirroring this graph.
    node = donor
    for _ in retired:
        r = by_q.get(node)
        if not r or node in consumers or r.get("tap") is not None or r["kind"] not in {"pad", "wire"}:
            fail("the donor must have an independent same-root internal relay chain")
        node = r["d"]
    if node != old[0]["d"]:
        fail("the donor and replaced branch do not start at the same reset/run predecessor")

    refs = dict(typ, reset={k: v for k, v in typ["reset"].items() if k != "shared_relay_parent"})
    instances = [by_q[q]["name"] for q in retired]
    forbidden = retired + ["rn_" + q for q in retired]
    forbidden += instances + [n.replace("u_rrl_", "u_srl_") for n in instances]
    pattern = r"(?<!\w)(?:" + "|".join(map(re.escape, forbidden)) + r")(?!\w)"
    if re.search(pattern, json.dumps(refs)):
        fail("type records still reference a retired reset or START relay")
    _, boxes = rounded_obstacle_faces(blockages(typ))
    for r in ends:
        hop = _man(new["xy"], r["xy"])
        if hop > min(T["reach_um"], _man(old[-1]["xy"], r["xy"])):
            fail(f"substituted arm to {r['q']} exceeds previous or native reach")
        if not _edge_ok(tuple(new["xy"]), tuple(r["xy"]), boxes):
            fail(f"substituted arm to {r['q']} crosses a native reset blockage")
    rows = [dict(r, d=donor) if r["q"] in targets else r for r in T["relays"] if r["q"] not in consumers]
    return dict(T, relays=rows, n_tree=sum(r["kind"] != "pad" for r in rows),
                n_pad=sum(r["kind"] == "pad" for r in rows), shared_relay_parent=rule)


def for_type_uncached(P, tn, reach=None):
    """the reset tree of a plan type in its own frame (taps = schema.tap_grid, entry = gen_phys reset tap).
    Pipelined plans: entry 'relayed', depth = the plan contract K.  Other plans (kit_rsync interim): entry 'sync', the
    type's own depth."""
    native = bound_native_contract(P, tn)
    if native:
        import copy
        tree = copy.deepcopy(native["tree"])
        configured = _type_root_entry_negedge(P, tn, _type_pin_entry_phase(P, tn, _type_pin_entry_delay(P, tn, _type_pin_entry_fall(P, tn, _type_pin_root_copies(P, tn, tree)))))
        if configured != tree:
            raise ResetError(f"type {tn}: pin root copies require regenerated bound RTL and a fresh native source contract")
        if tree.get("shared_relay_parent") != P.types[tn].get("reset", {}).get("shared_relay_parent"):
            raise ResetError(f"type {tn}: shared_relay_parent requires regenerated bound RTL and a fresh native source contract")
        return tree
    reach = float(reach or relay_um(P, tn))
    boot_buses, boot_contents = bootstrap_consumers(P, tn)
    if wavefront(P):
        if P.types[tn].get("hard"):
            raise ResetError(f"type {tn}: hard partitions carry no generated reset tree")
        T = _wf_type_tree(P, tn)
        T.update(entry="sync" if tn == wf_solve(P)["root_type"] else "relayed", sync_stages=sync_stages(P, tn),
                 type=tn, start=start_broadcast(P), relay_driver=relay_driver(P, tn))
        raw_used = start_raw_requests(P.types[tn])
        if raw_used:
            T["start_raw_used"] = raw_used
        if relay_lockup(P, tn):
            T["relay_lockup"] = relay_lockup_form(P)
        if relay_copies(P, tn):
            T["relay_copies"] = relay_copies(P, tn)
        if T["entry"] == "sync" and lock_stages(P):
            q = root_qualifier(P)
            T["lock"] = dict(inst=q["inst"], pin=q["pin"], stable=q["stable"], stages=lock_stages(P))
            if q.get("tied"):
                T["lock"]["tied"] = True
        if T["relay_driver"]:
            T["relay_pair_boxes"] = blockages(P.types[tn])
        role, core_roles = start_roles(P, tn)
        if T["start"]:
            T["start_in"] = list(start_in_pin(P, tn))
            known = {c["inst"] for c in T.get("core_resets", [])}
            bad = sorted(set(core_roles) - known)
            if bad:
                raise ResetError(f"type {tn}: reset.core_start_roles names {bad}, not hard-core reset targets {sorted(known)}")
            nck = consumer_count(T)
            T["start_role"] = role
            T["tap_roles"] = {i: role for i in range(nck)}
            for c in T.get("core_resets", []):
                T["tap_roles"][c["tap"]] = core_roles.get(c["inst"], role)
            # BOOTSTRAP types publish ONE registered local START tap (start_t<leaf tap>, = what a MISSION tap would be:
            # registered reset AND run at the same site/depth) for the contents' explicit mission-admission input
            T["start_tap"] = leaf_tap(P, tn) if role == "bootstrap" else None
            if boot_buses or boot_contents:
                T.update(bootstrap_buses=boot_buses, bootstrap_contents=boot_contents,
                         bootstrap_taps=list(range(nck)))
        T = _type_root_entry_negedge(P, tn, _type_pin_entry_phase(P, tn, _type_pin_entry_delay(P, tn, _type_pin_entry_fall(P, tn, _type_pin_root_copies(P, tn, T)))))
        return shared_relay_parent(P, tn, T)
    if P.types[tn].get("reset", {}).get("shared_relay_parent"):
        raise ResetError(f"type {tn}: shared_relay_parent requires a wavefront reset tree")
    if pipelined(P):
        K = part_depth(P)
        T = _type_tree(P, tn, K, reach)
        if T["own_depth"] > K:
            raise ResetError(f"type {tn}: own reset tree depth {T['own_depth']} > the plan contract "
                             f"reset.part_depth {K}")
        ent = "relayed"
    else:
        ent = "sync"
        T = _type_tree(P, tn, None, reach)
    T.update(entry=ent, sync_stages=sync_stages(P, tn), type=tn,
             relay_driver=relay_driver(P, tn))
    if relay_lockup(P, tn):
        T["relay_lockup"] = relay_lockup_form(P)
    if relay_copies(P, tn):
        T["relay_copies"] = relay_copies(P, tn)
    if T["relay_driver"]:
        T["relay_pair_boxes"] = blockages(P.types[tn])
    return _type_root_entry_negedge(P, tn, _type_pin_entry_phase(P, tn, _type_pin_entry_delay(P, tn, _type_pin_entry_fall(P, tn, _type_pin_root_copies(P, tn, T)))))


def entry_stages(T):
    """pin -> release of the entry: the root synchroniser (+ the PLL lock qualifier ot_dp_lockq when declared) or one
    pin register."""
    if T["entry"] == "sync":
        return T["sync_stages"] + int((T.get("lock") or {}).get("stages", 0))
    return 2 if T.get("pin_entry_phase") else 1      # pin_entry_phase nominal (h = 0): rising capture + local handoff


def release_clocks(T):
    """clocks from the entry pin (arst_n deassert for 'sync', the synchronous reset edge for 'relayed') to the release
    of every tap."""
    return entry_stages(T) + T["depth"]


# ----------------------------------------------------------------------------------------------- die level


def part_reset_pin(P, n):
    """a partition's arst_n pin in the die frame (hard partitions: their reset tap, else their centre)."""
    try:
        return P.to_die(n, reset_pin(P, P.parts[n]["type"]))
    except Exception:
        x0, y0, x1, y1 = P.rect(n)
        return ((x0 + x1) / 2, (y0 + y1) / 2)


def die_plan(P):
    """per region: ONE root synchroniser at root_um, then the die relay tree to every member partition's arst_n pin
    (die frame; equal depth E; hosting = the partition whose outline holds each die relay / the root)."""
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    if "die" in cache:
        return cache["die"]
    reach = relay_um(P)
    rects = {n: P.rect(n) for n in P.parts}

    def host(x, y):
        return next((n for n, (x0, y0, x1, y1) in rects.items() if x0 <= x <= x1 and y0 <= y <= y1), "(none)")
    regs = []
    for i, r in enumerate(regions(P)):
        pins = [(n,) + tuple(part_reset_pin(P, n)) for n in r["parts"]]
        T = build(pins, r["root_um"], reach=reach, box_out=(0, 0, P.W, P.H), prefix=f"die{i}_")
        hosts = {}
        for rl in T["relays"]:
            hosts.setdefault(host(*rl["xy"]), []).append(rl["name"])
        regs.append(dict(name=r["name"], index=i, root_um=[round(v, 3) for v in r["root_um"]],
                         root_host=host(*r["root_um"]), members=len(pins), die_depth=T["depth"],
                         relays=len(T["relays"]), tree_relays=T["n_tree"], pad_relays=T["n_pad"],
                         max_hop_um=T["max_hop_um"], hosts={k: len(v) for k, v in hosts.items()},
                         part_of_tap={j: n for j, (n, _, _) in enumerate(pins)}, tree=T))
    out = dict(regions=regs)
    cache["die"] = out
    return out


def die_summary(P):
    if wavefront(P):
        W = wf_plan(P)
        return {k: v for k, v in W.items() if k != "parts"}
    K = part_depth(P)
    N = sync_stages(P)
    rows = []
    for r in die_plan(P)["regions"]:
        hosts = r["hosts"]
        per_type = {}
        for n in P.parts:
            per_type.setdefault(P.parts[n]["type"], []).append(hosts.get(n, 0))
        nonuni = sorted(tn for tn, cs in per_type.items() if len(set(cs)) > 1)
        hp = sorted(((c, n) for n, c in hosts.items() if n in P.parts), reverse=True)
        rows.append(dict(region=r["name"], root_um=r["root_um"], root_host=r["root_host"], members=r["members"],
                         die_depth_E=r["die_depth"], die_relays=r["relays"], die_tree_relays=r["tree_relays"],
                         die_pad_relays=r["pad_relays"], max_hop_um=r["max_hop_um"],
                         release_clocks=N + r["die_depth"] + 1 + K,
                         boot_cycles_added_vs_one_sync=r["die_depth"] + 1 + K,
                         host_partitions=len(hp), unhosted=hosts.get("(none)", 0),
                         max_relays_in_one_partition=hp[0][0] if hp else 0, busiest_hosts=hp[:5],
                         types_with_nonuniform_hosting=len(nonuni), nonuniform_types=nonuni[:20]))
    return dict(release="pipelined" if pipelined(P) else P.reset.get("release", "counted"), sync_stages=N,
                part_depth_K=K, relay_um=relay_um(P), regions=rows)


def die_rtl(P, ind="    "):
    """die top lines: per region the root synchroniser + die relay tree; returns (lines, {part: net})."""
    N = sync_stages(P)
    lines, net = [], {}
    for r in die_plan(P)["regions"]:
        T, i = r["tree"], r["index"]
        lines.append(f"{ind}// OWNER RESET RULE 10-24 region {r['name']}: ONE root synchroniser + die relay tree, depth "
                     f"{T['depth']} to {r['members']} partition reset pins (hops <= {T['reach_um']:g} um); HOSTING OPEN: "
                     "these cells sit inside partitions (reset_tree.py die)")
        lines.append(f"{ind}wire die{i}_rst_root_n;")
        lines.append(f"{ind}ot_dp_rsync_s{N} die{i}_u_rst_root (.clk(clk), .async_rst_n(rst_n), "
                     f".sync_rst_n(die{i}_rst_root_n));  // @ {r['root_um']} in {r['root_host']}")
        for rl in T["relays"]:
            lines.append(f"{ind}wire {rl['q']};")
            lines.append(f"{ind}ot_dp_rrelay {rl['name']} (.clk(clk), .d({rl['d']}), .q({rl['q']}));  "
                         f"// {rl['kind']} depth {rl['depth']} @ ({rl['xy'][0]:.0f}, {rl['xy'][1]:.0f})")
        for j, n in r["part_of_tap"].items():
            net[n] = f"die{i}_rst_n_t{j}"
    return lines, net


# ----------------------------------------------------------------------------------------------- WAVEFRONT (decision 13)
INSET_UM = 8.64         # reset in / out interior pins sit this far inside the partition face
HARD_DEPTH = 1          # a hard partition (prebuilt) without reset.depth: its pin register only


def wavefront(P):
    return P.reset.get("release") == "wavefront"


def delivered(P):
    """the partition takes arst_n as a SYNCHRONOUS input (pipelined or wavefront plan)."""
    return pipelined(P) or wavefront(P)


def hop_um(P):
    """die-level reset hop reach: parent rst_o relay -> child u_rst_in (default reset.relay_um)."""
    return float(P.reset.get("hop_um", relay_um(P)))


def _snap(P, x, y):
    import gen_phys
    return tuple(gen_phys._snap_tap(P, x, y))


def column_spec(P, tn):
    """reset 'column' mode of a wavefront soft type (partition_types[t].reset.column, REACH-FIX-2 11-12, HEAD-95 rp18
    chain types).  The reset enters on the face toward its parent at the cross coordinate of the parent's exit pin and
    leaves on the opposite face at the cross coordinate of its column child's entry (else the same line), both clamped
    into the cross band of the type's DATA sinks (consumer_taps: clock taps + local reset taps; relay flops, rst_o and
    core reset pins are never sinks); the relay tree is a straight chain on the entry line with a relay at each end of
    the sinks' along-axis band, the taps branching off it.  The parent of every column instance is chosen by geometry
    (wf_solve): the nearest exit site of a partition that releases earlier.
    -> None or {axis ('y': line along y, S/N faces; 'x': along x, W/E faces), at, exit_at, entry ('lo' S/W | 'hi'
    N/E | None), span (cross band), band (along band)}"""
    if not wavefront(P):
        return None
    t = P.types.get(tn) or {}
    col = (t.get("reset") or {}).get("column")
    if col is None or t.get("hard"):
        return None
    w, h = t["outline_um"]
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    axis = col.get("axis") or cache.get("column_axis", {}).get(tn) or ("y" if h >= w else "x")
    k = 0 if axis == "y" else 1
    key = ("column_sinks", tn)
    if key not in cache:
        cache[key] = [(float(x), float(y)) for _, x, y in consumer_taps(P, tn)]
    pts = cache[key]
    W = w if axis == "y" else h
    L = h if axis == "y" else w
    span = (min(p[k] for p in pts), max(p[k] for p in pts)) if pts else (INSET_UM, W - INSET_UM)
    band = (min(p[1 - k] for p in pts), max(p[1 - k] for p in pts)) if pts else (INSET_UM, L - INSET_UM)
    clamp = lambda v: None if v is None else min(max(float(v), span[0]), span[1])
    at = col.get("at_um")
    if at is None:
        at = cache.get("column_at", {}).get(tn)
    ex = cache.get("column_exit_at", {}).get(tn)
    return dict(axis=axis, at=clamp(at), exit_at=clamp(ex if ex is not None else at), span=span, band=band,
                entry=col.get("entry") or cache.get("column_entry", {}).get(tn))


def _column_sites(P, tn, cs):
    """the two line ends (index 0 = S/W face, 1 = N/E face); the entry end at cs['at'], the other at cs['exit_at']."""
    t = P.types[tn]
    w, h = t["outline_um"]
    lo, hi = (cs["at"], cs["exit_at"]) if cs["entry"] != "hi" else (cs["exit_at"], cs["at"])
    if cs["axis"] == "y":
        raw = (("S", lo, INSET_UM), ("N", hi, h - INSET_UM))
    else:
        raw = (("W", INSET_UM, lo), ("E", w - INSET_UM, hi))
    return [dict(face=f, j=j, mid=True, xy=_snap(P, x, y)) for j, (f, x, y) in enumerate(raw)]


def boundary_roles(P):
    """Opt-in named output sites and exact instance roles, checked by the fresh wavefront."""
    spec = (getattr(P, "reset", None) or {}).get("boundary_roles") or {}
    return spec.get("outputs", {}), spec.get("parents", {})


def face_sites(P, tn):
    """candidate reset pin sites of a soft type (type frame): along every face, INSET_UM inside, spaced so that every
    point of the face is within (hop - margin) / 2 of one; pushed off hard cores / macro leaves and off the clock tap
    pins; snapped like the tap pins.  [{face, j, mid, xy}]"""
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    key = ("sites", tn)
    if key in cache:
        return cache[key]
    cs = column_spec(P, tn)
    line = _column_sites(P, tn, cs) if cs and cs["at"] is not None else []
    t = P.types[tn]
    w, h = t["outline_um"]
    sp = max(50.0, hop_um(P) - MARGIN_UM)
    boxes = blockages(t)
    box_out = (CLEAR_UM, CLEAR_UM, w - CLEAR_UM, h - CLEAR_UM)
    taken = [(x, y) for _, x, y in _plan_taps(P, tn)] + [tuple(c["xy"]) for c in line]
    out = list(line)
    keep = dict((t.get("reset") or {}).get("face_sites_um") or {})
    for face, L in (("S", w), ("E", h), ("N", w), ("W", h)):
        m = max(1, math.ceil(L / sp))
        for j in range(m):
            if f"{face}{j}" in keep:
                x, y = _kept_site(P, tn, f"{face}{j}", keep.pop(f"{face}{j}"), taken)
                taken.append((x, y))
                out.append(dict(face=face, j=j, mid=(j == m // 2) and not line, xy=(x, y)))
                continue
            s = (j + 0.5) * L / m
            x, y = {"S": (s, INSET_UM), "N": (s, h - INSET_UM), "W": (INSET_UM, s), "E": (w - INSET_UM, s)}[face]
            if boxes:
                with site_rule(P):
                    x, y = push_off((x, y), boxes, box_out)
            x, y = _snap(P, x, y)
            for _ in range(8):           # never two pins on one spot (GRT-0080)
                if not any(abs(x - a) < 1.0 and abs(y - b) < 1.0 for a, b in taken):
                    break
                x, y = _snap(P, x + (8.64 if face in "SN" else 0.0), y + (8.64 if face in "EW" else 0.0))
            taken.append((x, y))
            out.append(dict(face=face, j=j, mid=(j == m // 2) and not line, xy=(x, y)))
    if keep:
        raise ResetError(f"{tn}: reset.face_sites_um names no face site: {sorted(keep)}")
    locked, _ = boundary_roles(P)
    if tn in locked:
        for k, record in enumerate(locked[tn]):
            j, xy = record["site"], tuple(record["xy_um"])
            if record["port"] != f"rst_o_{k}" or not 0 <= j < len(out):
                raise ResetError(f"type {tn}: invalid named reset output {record}")
            if j in {v["site"] for v in locked[tn][:k]}:
                raise ResetError(f"type {tn}: reused named reset output site {j}")
            if any(abs(x-y) > 1e-6 for x, y in zip(_snap(P, *xy), xy)):
                raise ResetError(f"type {tn}: reset output site {xy} is off the pin lattice")
            axis = 1 if out[j]["face"] in ("N", "S") else 0
            if abs(xy[axis]-out[j]["xy"][axis]) > 1e-6 or not _free(xy, boxes, box_out):
                raise ResetError(f"type {tn}: reset output site {xy} leaves its legal face")
            # A custom site cannot displace a clock tap or another named output.
            peers = [tuple(v["xy_um"]) for v in locked[tn] if v["site"] != j]
            peers += [(x, y) for _, x, y in _plan_taps(P, tn)]
            if any(abs(xy[0]-x) < 1.0 and abs(xy[1]-y) < 1.0 for x, y in peers):
                raise ResetError(f"type {tn}: reset output site {xy} collides with another named site")
            out[j] = dict(out[j], xy=xy)
    cv = counted_view_pins(P, tn)
    if cv is not None:           # a real rst_o the plan lattice does not have is an output site of its own (never an entry)
        for xy in cv["rst_o"]:
            if not any(abs(s_["xy"][0] - xy[0]) <= VIEW_PIN_TOL_UM and abs(s_["xy"][1] - xy[1]) <= VIEW_PIN_TOL_UM
                       for s_ in out):
                out.append(dict(face="view", j=len(out), mid=False, xy=tuple(xy)))
    cache[key] = out
    return out


def _kept_site(P, tn, key, xy, taken):
    """FACE-SITE-KEEP-1127 (HEAD-TILE-R3): partition_types[T].reset.face_sites_um {"<face><j>": [x, y]} pins face site j of
    that face at a published xy (type frame) instead of the INSET / push_off / snap search, so a local re-form of T (hd_tile
    60.48 um channel: eA1 / eA3 to 8.64 um off the E face) keeps the die wavefront and every other type's reset tree as
    signed.  Opt-in; absent = unchanged.  The kept site must be on the snap grid, within 2 * INSET_UM of its own face, outside
    every hard core's REAL outline (blockages at zero halo; the CLEAR_UM halo binds relay cells, not the top-layer pin) and
    off every other pin site; else ResetError."""
    t = P.types[tn]
    w, h = t["outline_um"]
    x0, y0 = float(xy[0]), float(xy[1])
    x, y = _snap(P, x0, y0)
    if abs(x - x0) > 1e-6 or abs(y - y0) > 1e-6:
        raise ResetError(f"{tn}: reset.face_sites_um {key} {xy} is off the tap grid (snaps to {(x, y)})")
    d = {"S": y, "N": h - y, "W": x, "E": w - x}[key[0]]
    if not (0.0 < x < w and 0.0 < y < h and d <= 2 * INSET_UM + 1e-6):
        raise ResetError(f"{tn}: reset.face_sites_um {key} {xy} is not within {2 * INSET_UM} um of the {key[0]} face")
    for a, b, c, e in blockages(t, clear=0.0):
        if a < x < c and b < y < e:
            raise ResetError(f"{tn}: reset.face_sites_um {key} {xy} lies inside hard core / keepout {(a, b, c, e)}")
    if any(abs(x - a) < 1.0 and abs(y - b) < 1.0 for a, b in taken):
        raise ResetError(f"{tn}: reset.face_sites_um {key} {xy} collides with another pin site (GRT-0080)")
    return x, y


def corner_sites(P, tn):
    """the four corner IN-pin candidates of a soft type (INSET_UM inside both faces; reachable from two sides)."""
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    key = ("corners", tn)
    cs = column_spec(P, tn)
    if cs and cs["at"] is not None:
        return []
    if key not in cache:
        t = P.types[tn]
        w, h = t["outline_um"]
        boxes = blockages(t)
        box_out = (CLEAR_UM, CLEAR_UM, w - CLEAR_UM, h - CLEAR_UM)
        taken = [(x, y) for _, x, y in _plan_taps(P, tn)] + [s["xy"] for s in face_sites(P, tn)]
        out = []
        for x, y in ((INSET_UM, INSET_UM), (w - INSET_UM, INSET_UM), (w - INSET_UM, h - INSET_UM),
                     (INSET_UM, h - INSET_UM)):
            if boxes:
                with site_rule(P):
                    x, y = push_off((x, y), boxes, box_out)
            x, y = _snap(P, x, y)
            if not any(abs(x - a) < 1.0 and abs(y - b) < 1.0 for a, b in taken):
                out.append((x, y))
                taken.append((x, y))
        cache[key] = out
    return cache[key]


def _est_depth(P, tn, xy):
    """planning estimate of a type's relay depth from an entry at xy (reach-limited hops to the farthest tap / site)."""
    pr = relay_um(P) - MARGIN_UM
    pts = [(x, y) for _, x, y in _plan_taps(P, tn)] + [s["xy"] for s in face_sites(P, tn)]
    pts += [tuple(p) for p in P.types[tn].get("reset", {}).get("local_taps_um", [])]
    return max(1, max(math.ceil(_man(xy, p) / pr) for p in pts))


def _root_part(P, soft):
    rx, ry = die_root_um(P)

    def dist(n):
        x0, y0, x1, y1 = P.rect(n)
        return max(x0 - rx, 0, rx - x1) + max(y0 - ry, 0, ry - y1)
    return min(soft, key=lambda n: (dist(n), n))


def _is_in_site(P, q, j, choice):
    """True when face site j of soft partition q is its own type's reset IN site (choice[type]): an rst_o there would sit on
    arst_n (one M7 site, GRT-0080 'Invalid pin placement'; HEAD rp18 hd_spn_end / hd_spn_eshim_rx), so a child never takes
    it as its parent site (HEAD-96 11-13).  A non-column type whose children can reach it only through that site
    takes an explicit reset.in_sites entry beside it instead (reset_pin_sites.py; hd_spn_end in HEAD rp19); a column
    type's entry is its column end, so there the child moves to another site.  G0 pin_sites checks the result."""
    c = choice.get(P.parts[q]["type"]) if choice else None
    if c is None:
        return False
    xy = face_sites(P, P.parts[q]["type"])[j]["xy"]
    return abs(xy[0] - c[0]) <= 1e-3 and abs(xy[1] - c[1]) <= 1e-3


def wf_solve(P):
    """die wavefront routing (see _wf_solve_once) with reset column types (column_spec): solve, then per column instance
    pin its parent by GEOMETRY - the nearest exit site (any face site of a soft partition released earlier in that
    solve, within hop) - take the entry line from that site (median over instances; axis and entry face from the side
    the parent sits on) and the exit line from the column child's entry, re-solve with the pinned parents and the line
    sites, until nothing moves (<= 5 passes)."""
    # Physical pin emission can query the cached wavefront before any type
    # tree is built. Resolve it under the plan rule regardless of the caller.
    with site_rule(P):
        return _solve_wavefront(P)


def _solve_wavefront(P):
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    if "wf_solve" in cache:
        return cache["wf_solve"]
    cols = [tn for tn in sorted(P.types) if column_spec(P, tn)]
    if not cols:
        return _wf_solve_once(P)
    hp = hop_um(P) - MARGIN_UM
    soft = [n for n in P.parts if not P.types[P.parts[n]["type"]].get("hard")]
    for _pass in range(5):
        res = _wf_solve_once(P)
        rel = res["est_rel"]
        st = dict(axis=dict(cache.get("column_axis", {})), at=dict(cache.get("column_at", {})),
                  entry=dict(cache.get("column_entry", {})), exit_at=dict(cache.get("column_exit_at", {})),
                  parent=dict(cache.get("column_parent", {})))
        new = dict(axis={}, at={}, entry={}, exit_at={}, parent={})
        sites = {q: [P.to_die(q, s_["xy"]) for s_ in face_sites(P, P.parts[q]["type"])] for q in soft}
        real = {q: _counted_out_sites(P, P.parts[q]["type"]) for q in soft}
        ent = {}                                            # column instance -> parent site in its own type frame
        for tn in cols:
            w, h = P.types[tn]["outline_um"]
            col = P.types[tn]["reset"]["column"]
            votes = []
            for n in sorted(x for x in P.parts if P.parts[x]["type"] == tn):
                if n not in rel:
                    continue
                x0, y0, x1, y1 = P.rect(n)
                best = None
                for q in soft:
                    if q == n or q not in rel or rel[q] >= rel[n]:
                        continue
                    for j, (X, Y) in enumerate(sites[q]):
                        if _is_in_site(P, q, j, res["choice"]) or (real[q] is not None and j not in real[q]):
                            continue
                        d = max(x0 - X, 0, X - x1) + max(y0 - Y, 0, Y - y1)
                        if d <= hp and (best is None or (d, q, j) < best):
                            best = (d, q, j)
                if best is None:
                    continue
                _d, q, j = best
                new["parent"][n] = [q, j]
                px, py = P.to_type(n, sites[q][j])
                ent[n] = (px, py)
                votes.append((px, py))
            if not votes:
                continue
            px = sorted(v[0] for v in votes)[len(votes) // 2]
            py = sorted(v[1] for v in votes)[len(votes) // 2]
            a = col.get("axis") or ("y" if 0.0 <= px <= w else "x" if 0.0 <= py <= h else ("y" if h >= w else "x"))
            new["axis"][tn] = a
            new["at"][tn] = px if a == "y" else py
            along = py if a == "y" else px
            new["entry"][tn] = "lo" if along < (h if a == "y" else w) / 2.0 else "hi"
        # exit line = the column child's entry line, seen from this type
        for tn in cols:
            vals = []
            for c, (q, _j) in new["parent"].items():
                if P.parts[q]["type"] != tn or c not in ent:
                    continue
                ct = P.parts[c]["type"]
                if ct not in new["at"]:
                    continue
                a = new["axis"][ct]
                cw, ch = P.types[ct]["outline_um"]
                cx = (new["at"][ct], 0.0 if new["entry"][ct] == "lo" else ch) if a == "y" else \
                     (0.0 if new["entry"][ct] == "lo" else cw, new["at"][ct])
                X, Y = P.to_type(q, P.to_die(c, cx))
                vals.append(X if new["axis"].get(tn, "y") == "y" else Y)
            if vals:
                new["exit_at"][tn] = sorted(vals)[len(vals) // 2]
        same = all(all(abs(new[k_].get(t_, 0) - st[k_].get(t_, 0)) < 0.5 if k_ in ("at", "exit_at") else
                       new[k_].get(t_) == st[k_].get(t_) for t_ in set(new[k_]) | set(st[k_])) for k_ in new)
        if same and _pass:
            return res
        for key in [k_ for k_ in cache if k_ == "wf_solve" or (isinstance(k_, tuple) and k_[0] in ("sites", "corners"))]:
            del cache[key]
        cache.update(column_axis=new["axis"], column_at=new["at"], column_entry=new["entry"],
                     column_exit_at=new["exit_at"], column_parent=new["parent"])
    return _wf_solve_once(P)


def _wf_solve_once(P):
    """die wavefront routing: per soft type the reset IN site (one of its four face-midpoint sites, or
    reset.in_sites[type]) and per partition its parent (the partition whose rst_o site is within hop of its IN pin and
    releases first).  Dijkstra on release cycles with estimated type depths; local search over the IN faces
    (objective: unreachable partitions, latest release, sum of releases)."""
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    if "wf_solve" in cache:
        return cache["wf_solve"]
    N = sync_stages(P)
    hp = hop_um(P) - MARGIN_UM
    hard = {n for n in P.parts if P.types[P.parts[n]["type"]].get("hard")}
    soft = sorted(n for n in P.parts if n not in hard)
    if not soft:
        raise ResetError("reset wavefront: no soft partition to carry the reset")
    root = P.reset.get("root_part") or _root_part(P, soft)
    stypes = sorted({P.parts[n]["type"] for n in soft})
    over = P.reset.get("in_sites") or {}
    cands = {}
    for tn in stypes:
        if counted_view_pins(P, tn):          # the block is built: its real arst_n is the only entry
            real_in = tuple(counted_view_pins(P, tn)["arst_n"])
            plan_in = [s["xy"] for s in face_sites(P, tn)] + corner_sites(P, tn) + \
                ([_snap(P, *over[tn])] if tn in over else [])
            cands[tn] = [next((tuple(c) for c in plan_in if abs(c[0] - real_in[0]) <= VIEW_PIN_TOL_UM
                               and abs(c[1] - real_in[1]) <= VIEW_PIN_TOL_UM), real_in)]
        elif column_spec(P, tn) and column_spec(P, tn)["at"] is not None:
            cs_ = column_spec(P, tn)
            fs_ = face_sites(P, tn)[:2]
            cands[tn] = [fs_[1]["xy"]] if cs_["entry"] == "hi" else [fs_[0]["xy"]] if cs_["entry"] == "lo" else \
                [s["xy"] for s in fs_]                       # the entry end of the column (wins over in_sites)
        elif tn in over:
            cands[tn] = [_snap(P, *over[tn])]
        else:          # face midpoints first (the initial choice prefers them), then corners, then every face site
            fs = face_sites(P, tn)
            cands[tn] = [s["xy"] for s in fs if s["mid"]] + corner_sites(P, tn) + \
                [s["xy"] for s in fs if not s["mid"]]
    est = {(tn, c): _est_depth(P, tn, c) for tn in stypes for c in cands[tn]}
    hdep = {n: int((P.types[P.parts[n]["type"]].get("reset") or {}).get("depth", HARD_DEPTH)) for n in hard}
    # every soft partition's out sites in the die frame, bucketed
    cell = max(hp, 1.0)
    grid = {}
    locked, strict = boundary_roles(P)
    for child, role in strict.items():
        pin = (P.reset.get("parent_pins") or {}).get(child)
        if child not in soft or P.parts[child]["type"] != role["type"] or (
                not isinstance(pin, list) or len(pin) != 2 or pin[0] not in soft):
            raise ResetError(f"reset boundary role {child}: needs exact soft child and typed parent pin")
        expected_parent, _ = role["source"].rsplit(".", 1)
        if pin[0] != expected_parent or tuple(over.get(role["type"], ())) != tuple(role["input_um"]):
            raise ResetError(f"reset boundary role {child}: parent or input identity drift")

    output_order = {tn: [r["site"] for r in rs] for tn, rs in locked.items()}
    for tn in stypes:                         # counted views: only the outputs the block has, under their real names
        if counted_view_pins(P, tn):
            output_order[tn] = _counted_out_sites(P, tn)
    allowed = {tn: set(jj) for tn, jj in output_order.items()}

    def output_sites(q):
        tn = P.parts[q]["type"]
        return [(j, site) for j, site in enumerate(face_sites(P, tn))
                if tn not in allowed or j in allowed[tn]]

    for q in soft:
        for j, s in output_sites(q):
            X, Y = P.to_die(q, s["xy"])
            grid.setdefault((int(X // cell), int(Y // cell)), []).append((q, j, X, Y))

    def near(p, xy):
        X, Y = xy
        cx, cy = int(X // cell), int(Y // cell)
        out = []
        for i in (-1, 0, 1):
            for k in (-1, 0, 1):
                for q, j, x, y in grid.get((cx + i, cy + k), ()):
                    d = abs(x - X) + abs(y - Y)
                    if q != p and d <= hp + 1e-6:
                        out.append((q, j, round(d, 1)))
        return out
    ein = {}                                   # (p, cand) -> [(q, j, d)]
    # reset.parent_pins {part: parent} (opt-in, plan events): a part keeps its already solved parent, so a local geometry
    # change cannot flip release races elsewhere and rewrite the reset trees of untouched types; a pin out of hop leaves
    # the part unreachable (flagged like any other, G0 error).
    # A pin [parent, site] also names the parent's rst_o face site; reset.keep_outs {type: [site]} keeps a published out of
    # an untouched type that no instance uses any more, so the type's tree stays as signed.
    pins = dict(P.reset.get("parent_pins") or {})
    pins.update(cache.get("column_parent", {}))            # column instances: parent chosen by geometry (wf_solve)
    bound_pins = _bound_parent_pins(P)                     # counted blocks: the bound top's parent and output, as given
    pins.update(bound_pins)
    pinned = lambda p, rows: (rows if p not in pins else [r for r in rows if r[0] == pins[p]] if isinstance(pins[p], str)
                              else [r for r in rows if r[0] == pins[p][0] and r[1] == pins[p][1]])
    for p in soft:
        for c in cands[P.parts[p]["type"]]:
            ein[(p, c)] = pinned(p, near(p, P.to_die(p, c)))
    for p in hard:
        ein[(p, None)] = pinned(p, near(p, part_reset_pin(P, p)))
    rtype = P.parts[root]["type"]

    def entry(p):
        return N + lock_stages(P) if P.parts[p]["type"] == rtype else 1

    def solve(choice):
        adj = {}
        for p in soft:
            for q, j, d in ein[(p, choice[P.parts[p]["type"]])]:
                if _is_in_site(P, q, j, choice):
                    continue
                adj.setdefault(q, []).append((p, j, d))
        for p in hard:
            for q, j, d in ein[(p, None)]:
                if _is_in_site(P, q, j, choice):
                    continue
                adj.setdefault(q, []).append((p, j, d))
        rel = {root: N + est[(rtype, choice[rtype])]}
        par = {root: None}
        hq = [(rel[root], root)]
        done = set()
        while hq:
            r, q = heapq.heappop(hq)
            if q in done:
                continue
            done.add(q)
            for p, j, d in sorted(adj.get(q, ())):
                if p in hard:
                    rp = r + 1 + hdep[p] - 1
                else:
                    rp = r + entry(p) + est[(P.parts[p]["type"], choice[P.parts[p]["type"]])]
                if p not in rel or rp < rel[p]:
                    rel[p], par[p] = rp, (q, j, d)
                    heapq.heappush(hq, (rp, p))
        unr = sorted(n for n in P.parts if n not in rel)
        return (len(unr), max(rel.values()), sum(rel.values())), rel, par, unr

    def toward_root(tn):
        rx = P.to_die(root, (0, 0))
        inst = [n for n in soft if P.parts[n]["type"] == tn]
        return min(cands[tn], key=lambda c: (sum(_man(P.to_die(n, c), rx) for n in inst), c))
    choice = {tn: toward_root(tn) for tn in stypes}
    best = solve(choice)

    def descend(types, rounds):
        nonlocal choice, best
        for _round in range(rounds):
            improved = False
            for tn in types:
                for c in cands[tn]:
                    if c == choice[tn]:
                        continue
                    trial = dict(choice)
                    trial[tn] = c
                    r = solve(trial)
                    if r[0] < best[0]:
                        choice, best, improved = trial, r, True
            if not improved:
                break
    # (1) reach everything: the types of unreachable soft partitions and of their neighbours, until no gain
    for _ in range(6):
        if not best[3]:
            break
        before = best[0]
        bad = {P.parts[n]["type"] for n in best[3] if n not in hard}
        for n in best[3]:
            x0, y0, x1, y1 = P.rect(n)
            for q in soft:
                a0, b0, a1, b1 = P.rect(q)
                if a0 <= x1 + 1 and x0 <= a1 + 1 and b0 <= y1 + 1 and y0 <= b1 + 1:
                    bad.add(P.parts[q]["type"])
        descend(sorted(bad), 1)
        if best[0] == before:
            break
    # (2) shorten the wavefront: one pass over every type
    descend(stypes, 1)
    obj, rel, par, unr = best
    # partitions still unreachable within hop: attach to the nearest reached rst_o site (flagged: G0 error, the
    # owner of the plan moves the reset pin -- hard types: partition_types[T].reset.tap_um on a face)
    # RST-NEAREST-1124 (S81-RSTSOLVE, COORD/FABLE-RC-ALL): attach NEAREST-FIRST, not alphabetically, ONLY when reset.attach_order == "nearest"
    # (opt-in knob; default "alphabetical" = the pre-1124 order, so every bound plan, relay name and raw branch stays as signed).  The old alphabetical order
    # let a part whose name sorts early (c8: fW0_p1_b0 before svc_*) attach to whatever was already reached, 7.7 mm away, when a
    # nearer unreachable part (svc_1_rs, 1.7 mm) would have been reached a step later.  Each round attaches the unreachable
    # part with the smallest distance to ANY reached non-hard site (tie: part name, then site), then offers its own sites to
    # the rest.  Candidate sites, the in-site skip, rel and the tie order inside one part are unchanged.
    def fallback_eligible(p, q, j, span):
        # Strict roles may be descendants of declared die-relay bridges.
        # Preserve only the exact eligible direct edge here; wf_plan still
        # qualifies the physical bridge, root reachability and release ages.
        if p in bound_pins:                  # never another source than the bound one; too far = named stop later
            return bound_pins[p] == [q, j]
        return p not in strict or (pins[p] == [q, j] and span <= hp + 1e-6)

    # GROWTH-FARPIN-1222 (S81-GROWTH-PLAN): reset.far_parent_pins (opt-in, growth plans).  A growth strip moves a pinned
    # parent out of hop; the nearest-site fallback below then re-parents the child and every type along the strip gets
    # another set of reset outputs (S81 B5p: 104 parents, the outputs of 139 types, kv_leaf__t2 depth 19 -> 24).  With
    # the key set, an unreachable part whose pin names [parent, site] is attached to exactly that edge once its parent
    # is released; the long hop is a declared die-relay bridge (reset.die_relays, wf_plan prices it) like every other
    # far part.  Such a part never takes the fallback: the far pass runs before it and again after it (a parent that
    # the fallback released), and a [parent, site] pin the result does not keep is a ResetError naming the part (a
    # dropped pin would give a finished block another reset output unseen).  Parts whose pin names no site, strict
    # boundary roles and plans without the key take the fallback unchanged.
    far = set()
    far_on = bool(P.reset.get("far_parent_pins"))
    site_pinned = {p for p in P.parts if p not in strict and isinstance(pins.get(p), list) and len(pins[p]) == 2} \
        if far_on else set()

    def far_pass():
        todo = sorted(p for p in unr if p in site_pinned and p not in far)
        moved = True
        while moved and todo:
            moved = False
            for p in list(todo):
                q, j = pins[p]
                if q not in rel or q in hard:
                    continue
                s_ = dict(output_sites(q)).get(j)
                if s_ is None or _is_in_site(P, q, j, choice):
                    continue
                xy = part_reset_pin(P, p) if p in hard else P.to_die(p, choice[P.parts[p]["type"]])
                par[p] = (q, j, round(_man(P.to_die(q, s_["xy"]), xy), 1))
                rel[p] = rel[q] + (hdep[p] if p in hard else entry(p) + est[(P.parts[p]["type"],
                                                                              choice[P.parts[p]["type"]])])
                far.add(p)
                todo.remove(p)
                moved = True

    far_pass()
    unr_fb = [p for p in unr if p not in site_pinned]
    if P.reset.get("attach_order", "alphabetical") == "nearest":
        _sd = {}

        def _sites_die(q):
            if q not in _sd:
                _sd[q] = [(j, P.to_die(q, s_["xy"])) for j, s_ in output_sites(q)
                          if not _is_in_site(P, q, j, choice)]
            return _sd[q]
        _pxy = {p: (part_reset_pin(P, p) if p in hard else P.to_die(p, choice[P.parts[p]["type"]])) for p in unr_fb}
        _best = {}

        def _offer(p, q):
            if q in hard:
                return
            for j, c in _sites_die(q):
                d = _man(c, _pxy[p])
                if fallback_eligible(p, q, j, d) and (p not in _best or (d, q, j) < _best[p]):
                    _best[p] = (d, q, j)
        _todo = sorted(unr_fb)
        for q in sorted(rel):
            for p in _todo:
                _offer(p, q)
        while _todo:
            cand = [p for p in _todo if p in _best]
            if not cand:
                break
            p = min(cand, key=lambda x: (_best[x][0], x))
            b = _best[p]
            q = b[1]
            par[p] = (q, b[2], round(b[0], 1))
            rel[p] = rel[q] + (hdep[p] if p in hard else entry(p) + est[(P.parts[p]["type"], choice[P.parts[p]["type"]])])
            _todo.remove(p)
            for r in _todo:
                _offer(r, p)
    else:
        for p in sorted(unr_fb):
            xy = part_reset_pin(P, p) if p in hard else P.to_die(p, choice[P.parts[p]["type"]])
            b = None
            for q in sorted(rel):
                if q in hard:
                    continue
                for j, s_ in output_sites(q):
                    if _is_in_site(P, q, j, choice):
                        continue
                    d = _man(P.to_die(q, s_["xy"]), xy)
                    if fallback_eligible(p, q, j, d) and (b is None or d < b[0]):
                        b = (d, q, j)
            if b is not None:
                q = b[1]
                par[p] = (q, b[2], round(b[0], 1))
                rel[p] = rel[q] + (hdep[p] if p in hard else entry(p) + est[(P.parts[p]["type"],
                                                                              choice[P.parts[p]["type"]])])
    if far_on:
        far_pass()                              # parents the fallback has released since
        lost = sorted(p for p in site_pinned if p != root and (par.get(p) is None or list(par[p][:2]) != list(pins[p])))
        if lost:
            p = lost[0]
            raise ResetError(f"reset.far_parent_pins: {len(lost)} pinned [parent, site] edge(s) cannot be kept: {p} is "
                             f"pinned to {pins[p]} (parent not released, a hard parent, no such rst_o site, or the "
                             f"parent's own reset IN site); all: {lost[:12]}")
    outs = {tn: set() for tn in stypes}
    for p, pr in par.items():
        if pr is not None:
            outs[P.parts[pr[0]]["type"]].add(pr[1])
    for tn, kept in (P.reset.get("keep_outs") or {}).items():
        outs[tn].update(kept)
    for tn, indexes in output_order.items():
        if tn not in outs or outs[tn] - allowed[tn] or any(
                _is_in_site(P, p, j, choice) for p in soft if P.parts[p]["type"] == tn for j in indexes):
            raise ResetError(f"type {tn}: conflicting use of named reset outputs")
        outs[tn] = indexes
    for p, role in strict.items():
        pr = par.get(p)
        if pr is None or list(pr[:2]) != pins[p]:
            raise ResetError(f"reset boundary role {p}: exact parent edge is not feasible")
        q, j, _ = pr
        tn = P.parts[q]["type"]
        name = f"{q}.rst_o_{list(outs[tn] if tn in output_order else sorted(outs[tn])).index(j)}"
        if name != role["source"] or tuple(face_sites(P, tn)[j]["xy"]) != tuple(role["output_um"]):
            raise ResetError(f"reset boundary role {p}: source BTerm differs ({name})")
    res = dict(root=root, root_type=rtype, choice=choice, parent=par, unreachable=unr, est_rel=rel,
               outs={tn: list(v) if tn in output_order else sorted(v) for tn, v in outs.items()},
               hard=sorted(hard), hard_depth=hdep)
    cache["wf_solve"] = res
    return res


def pinned_out_of_reach(P):
    """[(part, pinned parent, nearest distance um)] of every reset.parent_pins entry whose pinned parent has no rst_o site within
    the hop of the part's reset input (PIN-REACH-1124, report only).  Such a part is unreachable (wf_solve contract) and is
    then attached to whatever is nearest -- c8: s_2S_x00 pinned to s_3S_L2 at 283 um > 275 um took 11 parts and fW0_p1_b0 with it."""
    sol = wf_solve(P)
    hp = hop_um(P) - MARGIN_UM
    out = []
    for p, pin in sorted((P.reset.get("parent_pins") or {}).items()):
        if p not in P.parts or p not in sol["unreachable"]:
            continue
        q, site = (pin, None) if isinstance(pin, str) else (pin[0], pin[1])
        if q not in P.parts or q in sol["hard"]:
            continue
        xy = part_reset_pin(P, p) if p in sol["hard"] else P.to_die(p, sol["choice"][P.parts[p]["type"]])
        ds = [_man(P.to_die(q, s_["xy"]), xy) for j, s_ in enumerate(face_sites(P, P.parts[q]["type"]))
              if site is None or j == site]
        if not ds or min(ds) > hp + 1e-6:
            out.append((p, q, round(min(ds), 1) if ds else None))
    return out


def _native_boundary(P, tn, native):
    outputs, parents = boundary_roles(P)
    rows = outputs.get(tn)
    rec = [r for r in parents.values() if r["type"] == tn]
    if not rows and not rec:
        return None
    tree = native["tree"]
    sites = native.get("placement_sites") or {}
    if tree.get("start"):
        raise ResetError(f"type {tn}: START-broadcast boundary relocation needs paired START pin authority")
    root = "u_rst_in" if tree["entry"] == "relayed" else "u_rst_root"
    xy = tuple(tree["root"])
    if rec:
        fixed = {tuple(r["input_um"]) for r in rec}
        if len(fixed) != 1 or tree["entry"] != "relayed":
            raise ResetError(f"type {tn}: captured reset entry differs from the named boundary role")
        xy, = fixed
        if tuple(sites.get(root, tree["root"])) != xy:
            raise ResetError(f"type {tn}: named input lacks a matching verified entry FF seat")
    outs = [(f"rst_o_{k}", *point) for k, point in enumerate(tree.get("outs", []))]
    if rows:
        nodes = {r["q"]: r["name"] for r in native["physical_nodes"]
                 if not r.get("optional") and r["q"].startswith("rst_o_")}
        actual = {r[0] for r in outs}
        if actual != set(nodes) or actual != {r["port"] for r in rows}:
            raise ResetError(f"type {tn}: named outputs differ from immutable native reset topology")
        for r in rows:
            k = int(r["port"].removeprefix("rst_o_"))
            xy_out = tuple(r["xy_um"])
            if tuple(face_sites(P, tn)[r["site"]]["xy"]) != xy_out or (
                    tuple(sites.get(nodes[r["port"]], tree["outs"][k])) != xy_out):
                raise ResetError(f"type {tn}: named output lacks a matching verified export FF seat")
            outs[k] = (r["port"], *xy_out)
    return xy, outs


def in_pin(P, tn):
    """the wavefront reset IN pin (arst_n) of a soft type (type frame)."""
    native = bound_native_contract(P, tn)
    if native:
        boundary = _native_boundary(P, tn, native)
        return boundary[0] if boundary else tuple(native["tree"]["root"])
    return tuple(wf_solve(P)["choice"][tn])


def out_pins(P, tn):
    """[(port, x, y)] the registered reset outputs of a soft type (uniform per type: every site any instance uses)."""
    native = bound_native_contract(P, tn)
    if native:
        # These are the actual emitted native wrapper's registered outputs.
        # Their captured tree sites must survive in io.tcl and the exact pin ABI.
        boundary = _native_boundary(P, tn, native)
        return boundary[1] if boundary else [
            (f"rst_o_{k}",) + tuple(xy) for k, xy in enumerate(native["tree"].get("outs", []))]
    if not wavefront(P) or P.types[tn].get("hard"):
        return []
    sites = face_sites(P, tn)
    return [(f"rst_o_{k}",) + tuple(sites[j]["xy"]) for k, j in enumerate(wf_solve(P)["outs"].get(tn, []))]


START_DX_UM = 2.16      # start_i / start_o_<k> sit this far (then snapped) beside arst_n / rst_o_<k>


def start_broadcast(P):
    """OWNER DECISION 13c: the static schedule starts on an explicit START broadcast after reset (reset.start
    "broadcast", wavefront plans only).  START rides the reset wavefront: every soft partition registers start_i
    beside arst_n and re-drives start_o_<k> beside every rst_o_<k>; the same relay tree carries it (run relays
    u_srl_<k> on the reset relay sites).  Leaf / boundary / hard-core control state is released by the GATED tap reset
    rst_n_t<i> = registered (reset AND run): taps release at start_cycle + the published release offset of the
    partition (identical table, measured from the die `start` pin edge instead of rst_n); rst_o / start_o forward the
    raw reset / run.  start tied high == the plain wavefront."""
    return wavefront(P) and P.reset.get("start", "none") == "broadcast"


def _beside(P, tn, xy, taken):
    """a snapped pin site beside xy (start pin next to its reset pin), not on any taken site."""
    w, h = P.types[tn]["outline_um"]
    x, y = xy
    for k in (1, -1, 2, -2, 3, -3, 4, -4):
        for dx, dy in ((k * START_DX_UM, 0.0), (0.0, k * START_DX_UM)):
            q = _snap(P, min(max(x + dx, INSET_UM), w - INSET_UM), min(max(y + dy, INSET_UM), h - INSET_UM))
            if not any(abs(q[0] - a) < 1.0 and abs(q[1] - b) < 1.0 for a, b in taken):
                return q
    raise ResetError(f"type {tn}: no free start pin site beside {xy}")


def _start_sites(P, tn):
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    key = ("start_sites", tn)
    if key not in cache:
        import schema as S
        taken = [(x, y) for _, x, y in _plan_taps(P, tn)] + [tuple(in_pin(P, tn))] + \
            [(x, y) for _, x, y in out_pins(P, tn)] + [tuple(v[1:3]) for v in S.core_taps(P, tn)]
        sin = _beside(P, tn, in_pin(P, tn), taken)
        taken.append(sin)
        souts = []
        for n, x, y in out_pins(P, tn):
            q = _beside(P, tn, (x, y), taken)
            taken.append(q)
            souts.append(("start_o_" + n.rsplit("_", 1)[1],) + tuple(q))
        cache[key] = (sin, souts)
    return cache[key]


START_ROLES = ("bootstrap", "mission")


def bootstrap_consumers(P, tn):
    """Explicit raw-reset transports inside an otherwise mission-gated type.

    These are equal-depth copies of delivered reset, never raw die reset. The
    selected content must have a declared reset binding; other content and all
    unselected boundary/station consumers retain their existing mission role.
    """
    t = P.types[tn]; r = t.get('reset', {})
    buses = list(r.get('bootstrap_buses', []))
    contents = list(r.get('bootstrap_contents', []))
    if not buses and not contents:
        return [], []
    if not start_broadcast(P) or t.get('hard'):
        raise ResetError(f'type {tn}: bootstrap consumers need a soft START-broadcast wrapper')
    names = {b['name'] for b in t.get('buses', [])}
    names |= {s['name'] + suffix for s in t.get('ft_slots', []) for suffix in ('_i', '_o')}
    bad = sorted(set(buses)-names)
    cs = {c['inst']: c for c in t.get('contents', [])}
    if bad or set(contents)-set(cs):
        raise ResetError(f'type {tn}: unknown bootstrap consumers buses={bad}, contents={sorted(set(contents)-set(cs))}')
    for inst in contents:
        if not any(v in ('rst_n', 'rst') for v in cs[inst].get('bind', {}).values()):
            raise ResetError(f'type {tn}: bootstrap content {inst} has no declared reset binding')
    return sorted(set(buses)), sorted(set(contents))


def start_roles(P, tn):
    """(type role, {hard-core inst: role}) of a START-broadcast plan (reset fix 10-25, KV/QC bootstrap deadlock).
    Declared explicitly in the plan type's reset block, never inferred from names:
      reset.start_role "mission" (default): every consumer tap = registered (reset AND run) -- control state waits for
        START (decision 13c as before);
      reset.start_role "bootstrap": consumer taps = the registered RAW delivered wavefront reset (same depth, same
        published release offset, measured from rst_n), so boot / program-load / PHY calibration runs BEFORE the one
        global START; the type also publishes ONE registered local START tap start_t<leaf> (reset AND run, i.e. the
        exact release a MISSION tap would have) which the contents' declared mission-admission input must use.
      reset.core_start_roles {inst: role}: per hard-core reset target override.
    No second START, no timer, no raw die-reset bypass (the bootstrap reset is still the delivered wavefront relay),
    and private core reset stages are untouched (core targets keep their equal-depth relay)."""
    r = P.types[tn].get("reset", {})
    role = r.get("start_role", "mission")
    cores = dict(r.get("core_start_roles", {}))
    for v in [role] + list(cores.values()):
        if v not in START_ROLES:
            raise ResetError(f"type {tn}: start role {v!r} not in {START_ROLES}")
    if ("start_role" in r or cores) and not start_broadcast(P):
        raise ResetError(f"type {tn}: reset.start_role / core_start_roles need a wavefront plan with "
                         "reset.start = broadcast")
    if ("start_role" in r or cores) and P.types[tn].get("hard"):
        raise ResetError(f"type {tn}: hard partitions carry no generated reset tree (no start role)")
    return role, cores


def start_in_pin(P, tn):
    """the START IN pin (start_i) of a soft type of a start-broadcast plan (type frame), beside arst_n."""
    native = bound_native_contract(P, tn)
    if native:
        return tuple(native["tree"]["start_in"])
    cv = counted_view_pins(P, tn)
    if cv is not None:
        if cv["start_i"] is None:
            raise ResetError(f"counted view of type {tn} ({cv['source']}) has no start_i pin: START cannot enter it")
        return tuple(cv["start_i"])
    return tuple(_start_sites(P, tn)[0])


def start_out_pins(P, tn):
    """[(port, x, y)] registered START outs start_o_<k> (beside rst_o_<k>, same neighbour)."""
    native = bound_native_contract(P, tn)
    if native:
        # Use the same deterministic local pin siting as the emitted ABI, with
        # captured reset output sites; never invoke the global wavefront solver.
        if not native["tree"].get("start"):
            return []
        entry, outs = _start_sites(P, tn)
        if tuple(entry) != tuple(native["tree"].get("start_in", ())):
            raise ResetError(f"type {tn}: native START output siting disagrees with captured entry site")
        return outs
    if not start_broadcast(P) or P.types[tn].get("hard"):
        return []
    cv = counted_view_pins(P, tn)
    if cv is not None:           # the real START outputs; reset_route.network stops when a used rst_o_<k> has no twin
        return [(f"start_o_{k}",) + tuple(xy) for k, xy in sorted(cv["start_o"].items())]
    return list(_start_sites(P, tn)[1])


def pin_table_dir(P, tn, c):
    """The folder a hard core's relative pins_file resolves against (None = inline pins / absolute path).  Raises
    ResetError when the table cannot be resolved uniquely (plan_inputs.check lists every such miss before a die run)."""
    import cores
    pd = None
    if c.get("pins_file") and not Path(c["pins_file"]).is_absolute():
        # The declaration's plan directory is authoritative. Pin tables may
        # use "core" rather than "module" metadata, and the LEF may be absent
        # during a logical bind, so do not infer context from either one.
        # HEAD-CROSSING-1119: the plan folder, then every explicit plan root (die_trial --plan-root / OT_PLAN_ROOT /
        # plan "plan_root") and the tree root -- plan_inputs.dirs, the same order check() reports up front.
        import plan_inputs
        pd = plan_inputs.base_dir(P, c["pins_file"])
        lef = cores.resolve(c.get("lef", "."))
        if pd is None:
            pd = next((a for a in lef.parents if (a / c["pins_file"]).is_file()), None)
        if pd is None:
            # Views may live outside their plan (physical/ref_tile); resolve the plan-relative pin table by
            # its declared module, and refuse differing candidates instead of silently choosing another die.
            _rr = os.environ.get("OT_REPO_ROOT") or ""      # REPO-ROOT-1123: the plan's tree, not this tool checkout
            base = (Path(_rr) if os.path.isdir(_rr) else HERE.parents[1]) / "physical" / "die_plan"
            paths = list(base.glob("*/" + c["pins_file"])) + list(base.glob("*/*/" + c["pins_file"]))
            tabs = [(p, json.loads(p.read_text())) for p in paths]
            keyed = [p for p, j in tabs if isinstance(j, dict) and (j.get("module") or j.get("core")) == c.get("module")]
            # QC-CLK-R2 11-17: a bare pin list (no module / core key, e.g. qwen_compute cores/su/signed/*_pins.json)
            # cannot name its module; it is a candidate only when no table at that path names another module, and
            # the byte-equality rule below still refuses differing copies.
            other = [p for p, j in tabs if isinstance(j, dict) and (j.get("module") or j.get("core")) not in (None, c.get("module"))]
            paths = keyed or ([p for p, j in tabs if isinstance(j, list)] if not other else [])
            if paths and len({p.read_bytes() for p in paths}) == 1:
                pd = paths[0]
                for _ in Path(c["pins_file"]).parts:
                    pd = pd.parent
            else:
                raise ResetError(f"type {tn}: cannot uniquely resolve hard-core pin table {c['pins_file']} from {lef} "
                                 f"(tried {', '.join(str(d) for d in plan_inputs.dirs(P))}; pass die_trial --plan-root)")
    return pd


CORE_RESET_NAMES = ("rst_n", "arst_n", "reset_n")
# RESET-FIVE-CORES 12-25 (DIE-S81): cores whose active-low asynchronous reset has another name; release synchronised inside, polarity read in each core's RTL.
# By core AND pin only: another core's `rst` may be active high or synchronous.
CORE_RESET_PINS = {"dsdv_svc_sx_hrow": "rst", "ot_s81_su_smc": "rst_in", "ot_s81_su_smr": "rst_in", "ot_s81_su_smd_fold2": "rst_in", "ot_s81_su_sml_fold2": "rst_in"}


def is_core_reset(module, pin):
    # RESET-PIN0 12-26 (KV-HG): a one-bit reset port declared as a vector reaches the pin table and the LEF as `rst_n[0]`
    # (KV qkd_ectlk_q0..q3); it is the same pin.  Only bit 0 of a common name; the declared-by-core names stay exact.
    base = pin[:-3] if pin.endswith("[0]") else pin
    return base in CORE_RESET_NAMES or CORE_RESET_PINS.get(module) == pin


# RESET-PIN0-TIED 12-27 (DIE-KV): a core row may tie its reset port in the wrapper (native_port_adapter.tie, KV kv3_astk
# rst_n -> 1'b1).  The pin `rst_n[0]` then has no leaf in the netlist, so it gets no relay target.
def is_tied_reset(core, pin):
    return pin.endswith("[0]") and pin[:-3] in ((core.get("native_port_adapter") or {}).get("tie") or {})


def core_reset_targets(P, tn):
    """Active-low hard-core reset pins, transformed into the type frame, with legal local relay sites.

    Pin-table paths are plan-relative. The core LEF's ancestor containing that table identifies the plan directory;
    inline tables remain useful for self-contained plans/tests. Every target is padded to the same K as the taps.
    """
    import check
    import cores
    t = P.types[tn]
    domain_contract=None
    if t.get("clock",{}).get("native_domains") is not None:
        import native_clock_domains as NCD
        domain_contract=NCD.contract(P,tn)
    w, h = t["outline_um"]
    boxes = blockages(t)
    out = []
    for c in t.get("hard_cores", []):
        if c.get("reset_net"):
            continue   # QC-SLECTL-B: the core reset pin keeps its bound net (declared), not a wavefront target
        rfm = c.get("reset_from_master")
        if rfm is not None:
            # DIE-HBM-25 (HBM-047/048): a split piece of a reuse content bound WHOLE (one as-built leaf).  The plan
            # declares where the piece's reset pin comes from in the source master: kind "port" = the master's own
            # reset port (the die wavefront drives the master leaf pin, relay sited at this piece pin as usual);
            # kind "internal" = a master-internal reset net (e.g. the master's ot_rst_relay output) - not a die
            # wavefront consumer, the master's reset port is then an ordinary partition reset consumer.
            if rfm.get("kind") not in ("port", "internal") or not rfm.get("content") or not rfm.get("source"):
                raise ResetError(f"type {tn}: {c['inst']}: reset_from_master needs kind port|internal, content, source")
            if not any(d.get("inst") == rfm["content"] for d in t.get("contents", [])):
                raise ResetError(f"type {tn}: {c['inst']}: reset_from_master content {rfm['content']} not in contents")
            if rfm["kind"] == "internal":
                continue
        pd = pin_table_dir(P, tn, c)
        for name, _layer, x, y in check.core_pins(c, pd):
            if not is_core_reset(c.get("module"), name) or is_tied_reset(c, name):
                continue
            cw, ch = c["outline_um"]
            o = c.get("orient", "R0")
            x, y = {"R0": (x, y), "MX": (x, ch-y), "MY": (cw-x, y), "R180": (cw-x, ch-y),
                    "R90": (ch-y, x), "R270": (y, cw-x), "MXR90": (y, x), "MYR90": (ch-y, cw-x)}[o]
            ox, oy = c["origin_um"]
            dx, dy = c.get("track_offset_um", [0, 0])
            pin = (ox + dx + x, oy + dy + y)
            bounds = (CLEAR_UM, CLEAR_UM, w - CLEAR_UM, h - CLEAR_UM)
            site = push_off(pin, boxes, bounds)
            legal = _free(site, boxes, bounds)
            reach = relay_um(P, tn)
            # Preserve an in-reach stock projection. A nearby diagonal opening
            # can be missed by axis projections when all four faces are blocked.
            if not legal or _man(pin, site) > reach + 1e-6:
                closer = _nearby_reset_pin_site(pin, boxes, bounds, reach)
                if closer is not None:
                    site = closer
                elif not legal:
                    raise ResetError(f"type {tn}: no legal reset relay site for {c['inst']}.{name}")
                else:
                    raise ResetError(f"type {tn}: reset relay -> {c['inst']}.{name} exceeds reach ({_man(pin, site):g} um)")
            if domain_contract is not None:
                roots={root for (inst,module,_),root in domain_contract['macro_pins'].items()
                       if inst==c['inst'] and module==c['module']}
                if len(roots)!=1:raise ResetError(f"type {tn}: reset target {c['inst']} lacks one actual native clock root")
                domain_root=next(iter(roots))
            else:domain_root=None
            out.append(dict(inst=c["inst"], pin=name, pin_um=list(pin), xy=list(site),
                            internal_depth=int(c.get("reset", {}).get("depth", 1))))
            if c.get("physical_inst") and c["physical_inst"] != c["inst"]:
                # KW-FIX-1/S81PF 11-02: the kit netlist names the core by its declared physical identity (bound kit:
                # u_bound.u_u_r0_u_e0 for plan u_r0.u_e0); reset_tree.tcl resolves either name
                out[-1]["physical_inst"] = c["physical_inst"]
            if domain_root is not None:
                out[-1]['native_clock_root']=domain_root
                out[-1]['native_clock_status']='GEOMETRY PREP; period/reset phase qualification separate'
    return out


def wavefront_min_depth(t):
    """Optional per-type physical reset padding; never shortens the built tree.

    Preserve a published release cohort when moving macros makes the legal
    reset topology shallower. Data and K pipelines are unaffected.
    """
    depth = t.get("reset", {}).get("wavefront_min_depth")
    if depth is not None and (type(depth) is not int or depth < 0):
        raise ResetError("reset.wavefront_min_depth must be a nonnegative integer")
    return depth


def relay_collisions(T):
    """RELAY-UNIQUE 12-24 (KVROW, kv_leaf t2: two relays named u_rrl_1872, the bind finished rc 0 and kit_rtl died 100 min later): -> [message] for a tree whose relays do not have
    unique `name`s and unique `q`s, and for a stand-in whose rst_rl_<n> is not above the highest generated rst_rl_<k>"""
    out = []
    relays = (T or {}).get("relays") or []
    for key in ("name", "q"):
        seen = {}
        for r in relays:
            seen.setdefault(r.get(key), []).append(r)
        for v, rs in sorted(seen.items(), key=lambda kv: str(kv[0])):
            if len(rs) > 1:
                out.append(f"relay {key} {v!r} is used by {len(rs)} relays ({', '.join(str(x.get('q') if key == 'name' else x.get('name')) + '/' + str(x.get('kind')) for x in rs)})")
    gen = [int(r["q"].rsplit("_", 1)[1]) for r in relays if r.get("kind") != "stand_in" and re.fullmatch(r"rst_rl_\d+", str(r.get("q")))]
    top = max(gen) if gen else -1
    for r in relays:
        if r.get("kind") == "stand_in" and re.fullmatch(r"rst_rl_\d+", str(r.get("q"))) and int(r["q"].rsplit("_", 1)[1]) <= top:
            out.append(f"stand-in {r['q']} is not above the highest generated relay rst_rl_{top}")
    return out


def apply_extra_relays(T, rows, reach, outline, clear=0.0):
    """EXTRA-RELAYS (COORD 12-23): append the plan's declared stand-in relays to tree T, taken as given (never rebuilt, never renumbered).
    Each row {name rst_rl_<n>, xy, depth, parent, reason}: the parent is a relay net of the tree at depth - 1 (rst_root_n = depth 0), the hop
    is within `reach`, the site inside the outline, the name beyond every generated rst_rl_<k> (so no generated name moves) and unused.
    ResetError on any violation (a stale declaration is an error, never re-used silently).  Returns T (copy) with the rows added as kind 'stand_in'."""
    if not rows:
        return T
    import copy
    T = copy.deepcopy(T)
    relays = T["relays"]
    by_q = {r["q"]: r for r in relays}
    root = relays[0]["d"] if relays else None
    gen = [int(r["q"].rsplit("_", 1)[1]) for r in relays if re.fullmatch(r"rst_rl_\d+", r["q"])]
    top = max(gen) if gen else -1
    w, h = outline
    names = {r["name"] for r in relays}
    for row in rows:
        n = row["name"]
        k = int(n.rsplit("_", 1)[1])
        if n in by_q or k <= top:
            raise ResetError(f"reset.extra_relays {n}: name must be beyond every generated relay (highest rst_rl_{top}) and unused: re-plan")
        par = row["parent"]
        pd = 0 if par == root else (by_q[par]["depth"] if par in by_q else None)
        if pd is None:
            raise ResetError(f"reset.extra_relays {n}: parent {par} is not a relay of the tree: re-plan")
        if int(row["depth"]) != pd + 1:
            raise ResetError(f"reset.extra_relays {n}: depth {row['depth']} but parent {par} is at depth {pd}")
        pxy = T["root"] if par == root else by_q[par]["xy"]
        x, y = map(float, row["xy"])
        if _man(pxy, (x, y)) > reach + 1e-6:
            raise ResetError(f"reset.extra_relays {n}: hop {_man(pxy, (x, y)):.1f} um from {par} exceeds the reach {reach:g}")
        if not (clear <= x <= w - clear and clear <= y <= h - clear):
            raise ResetError(f"reset.extra_relays {n}: site ({x:g}, {y:g}) is outside the outline")
        nm = f"u_rrl_{k}"
        if nm in names:                       # a tap relay is named u_rrl_<its index>, unrelated to its rst_n_t net: never two instances of a name (native reset export)
            hit = [re.fullmatch(r"u_rrl_(\d+)", x) for x in names]
            nm = "u_rrl_%d" % (max(int(m.group(1)) for m in hit if m) + 1)
        names.add(nm)
        relays.append(dict(name=nm, xy=[x, y], d=par, q=n, depth=int(row["depth"]), tap=None, kind="stand_in"))
        by_q[n] = relays[-1]
    bad = relay_collisions(T)
    if bad:
        raise ResetError("reset.extra_relays: " + "; ".join(bad) + ": re-plan the stand-ins on the tree the bind solves (reanchor_grown --standins)")
    xy = {r["q"]: r["xy"] for r in relays}
    xy[root] = T["root"]
    T["max_hop_um"] = round(max(_man(xy[r["d"]], r["xy"]) for r in relays), 1)
    T["n_tree"] = sum(r["kind"] != "pad" for r in relays)
    return T


def _wf_type_tree(P, tn):
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    key = ("wf_tree", tn)
    if key not in cache:
        with site_rule(P):
            cache[key] = _wf_type_tree0(P, tn)
    import copy
    return copy.deepcopy(cache[key])


def _wf_type_tree0(P, tn):
    t = P.types[tn]
    w, h = t["outline_um"]
    taps = consumer_taps(P, tn)
    outs = out_pins(P, tn)
    core_rst = core_reset_targets(P, tn)
    pts = list(taps) + [(f"o{k}", x, y) for k, (_, x, y) in enumerate(outs)]
    for k, c in enumerate(core_rst):
        c["tap"] = len(pts)
        pts.append((f"core_rst{k}", *c["xy"]))
    cs = column_spec(P, tn)
    column = None
    if cs and cs["at"] is not None:
        ent = tuple(in_pin(P, tn))
        far = [s["xy"] for s in face_sites(P, tn)[:2] if _man(s["xy"], ent) > 1.0]
        used = {(round(x, 3), round(y, 3)) for _, x, y in outs}
        column = dict(axis=cs["axis"], band=cs["band"],
                      end=far[0] if far and (round(far[0][0], 3), round(far[0][1], 3)) in used else None)
    topo = topology(pts, in_pin(P, tn), reach=relay_um(P, tn), margin=plan_margin_um(P, tn), boxes=blockages(t),
                    box_out=(CLEAR_UM, CLEAR_UM, w - CLEAR_UM, h - CLEAR_UM), walls=walls(P, tn),
                    avoid_cores=bool(P.reset.get("relay_avoid_cores")), column=column)
    T = assign(topo, wavefront_min_depth(t), pad_spread=pad_spread(P, tn), boxes=blockages(t),
               box_out=(CLEAR_UM, CLEAR_UM, w-CLEAR_UM, h-CLEAR_UM), walls=walls(P, tn),
               site_names=t.get("reset_relay_names") == "site")
    T = resite_type(P, tn, T)
    T = apply_extra_relays(T, t.get("reset", {}).get("extra_relays"), relay_um(P, tn), (w, h), CLEAR_UM)
    T.update(n_clock_taps=len(_taps(P, tn)), n_reset_consumers=len(taps),
             local_reset_taps=bool(t.get("reset", {}).get("local_taps_um")), outs=[[x, y] for _, x, y in outs], core_resets=core_rst)
    return T


# ---------------------------------------------------------------- R-REACH-1 die reset relays (S81-DIE-R4 11-20)
# A wavefront hop longer than hop_um (CBC rule 4: 300 um) -- a partition with no neighbour rst_o in reach, attached to the
# nearest (wf_solve) -- takes registered die-level relay flops (ot_dp_rrelay at die top, clocked by the child's die clock)
# on the L path parent rst_o -> child arst_n, every segment <= hop_um.  Each relay is one more reset (and START) release
# cycle for the child and its whole subtree: wf_plan prices it (release += relays).  Declared in the plan as
#   reset.die_relays {child part: {parent, site, sites_um: [[x, y], ...]}}   (die frame; parent / site = the solved
# wavefront parent and its rst_o face site; a declaration that no longer matches the solve is an error, never re-used).
# The solve itself never reads the declaration, so adding relays cannot move any parent.  Planned by
# plan_die_relays (tools/die_plan/reach_relay_plan.py writes it).  Hosting is OPEN like every die-level relay (the die has
# no rows of its own): sites keep off hard cores / hard partitions where the reach allows (report over_hard otherwise).

def wf_hop_ends(P, p, sol=None):
    """(parent rst_o site, child arst_n pin) of p's wavefront hop, die frame (the points wf_solve measured)."""
    sol = sol or wf_solve(P)
    q, j, _d = sol["parent"][p]
    a = P.to_die(q, face_sites(P, P.parts[q]["type"])[j]["xy"])
    b = part_reset_pin(P, p) if p in sol["hard"] else P.to_die(p, sol["choice"][P.parts[p]["type"]])
    return tuple(a), tuple(b)


def _die_relay_rows(P, sol):
    """{child: (sites [(x, y)], max segment um)} for the declared die relays; ResetError on a stale declaration."""
    out = {}
    for p, d in sorted((P.reset.get("die_relays") or {}).items()):
        pr = sol["parent"].get(p)
        if pr is None or [pr[0], pr[1]] != [d.get("parent"), d.get("site")]:
            raise ResetError(f"reset.die_relays {p}: declared parent {d.get('parent')}/{d.get('site')} is not the solved "
                             f"wavefront parent {None if pr is None else pr[:2]} (re-plan: reach_relay_plan.py)")
        sites = [tuple(float(v) for v in s) for s in d.get("sites_um") or []]
        if not sites:
            raise ResetError(f"reset.die_relays {p}: no sites")
        if not isinstance(d.get("output_fall", False), bool):
            raise ResetError(f"reset.die_relays {p}: output_fall must be boolean")
        a, b = wf_hop_ends(P, p, sol)
        ch = [a] + sites + [b]
        out[p] = (sites, max(_man(u, v) for u, v in zip(ch, ch[1:])))
    return out


def _die_hard_boxes(P, clear=0.0):
    """die-frame boxes no die relay flop may sit in: hard partitions whole, soft partitions' hard cores / macro leaves."""
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    ck = "die_hard_boxes" if not clear else f"die_hard_boxes_{clear:g}"
    if ck in cache:
        return cache[ck]
    out, tb = [], {}
    for n, p in P.parts.items():
        t = P.types[p["type"]]
        if t.get("hard"):
            out.append(tuple(P.rect(n)))
            continue
        if p["type"] not in tb:
            tb[p["type"]] = blockages(t, clear)
        for x0, y0, x1, y1 in tb[p["type"]]:
            (a, b), (c, d) = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
            out.append((min(a, c), min(b, d), max(a, c), max(b, d)))
    cache[ck] = out
    return out


# DIE-S81-KV 12-09 (PLACE-S81-SVC: DPL-0033 on svc_lo rs t7, svc_hi rs t6_rs / t3): a die relay spot (4.32 x 0.27 um, blocked M1-M9)
# 2 um from a macro edge or on a tap / endcap column cuts the row under it, and the cell is off-row.  Spots now keep CLEAR_UM off
# macro edges (the documented CLEAR_UM, which _die_hard_boxes(P, 0.0) did not apply) and off the physical tapcell columns
# (type frame: first column at the core x0 = 4.32 um; TAPCELL_ASAP7 columns every 24.948 um with alternate rows offset by half of the
# 49.896 pitch, so a spot may meet a tap column of either parity; measured on the routed odbs of leaf t17, svc_hi rs t1_rs, dsdv lepe_mu_LP t2
# (all: core x0 4.32, first columns 4.32 / 29.268 / 54.216 / 79.164) and on svc_hi rs t6_rs).  Macro-halo tapcells are covered by CLEAR_UM.
RELAY_TAP_PITCH_UM = 24.948
RELAY_TAP_PHASE_UM = 4.32
RELAY_TAP_CLEAR_UM = 4.32


def relay_on_tap_column(P, xy, parts_grid=None):
    """True when the die point sits within RELAY_TAP_CLEAR_UM of a tapcell column of the (soft) partition it lies in"""
    if os.environ.get("OT_RELAY_TAPCOL", "1") == "0":
        return False
    for n, p in P.parts.items():
        t = P.types[p["type"]]
        if t.get("hard"):
            continue
        r = P.rect(n)
        if r[0] <= xy[0] <= r[2] and r[1] <= xy[1] <= r[3]:
            x = P.to_type(n, xy)[0]
            g = (x - RELAY_TAP_PHASE_UM) % RELAY_TAP_PITCH_UM
            return min(g, RELAY_TAP_PITCH_UM - g) < RELAY_TAP_CLEAR_UM
    return False


class _BoxGrid:
    B = 100.0

    def __init__(self, boxes):
        self.b = {}
        for r in boxes:
            for i in range(int(r[0] // self.B), int(r[2] // self.B) + 1):
                for j in range(int(r[1] // self.B), int(r[3] // self.B) + 1):
                    self.b.setdefault((i, j), []).append(r)

    def inside(self, xy):
        x, y = xy
        return any(r[0] < x < r[2] and r[1] < y < r[3] for r in self.b.get((int(x // self.B), int(y // self.B)), ()))


def _along_l(a, b, t):
    """point at Manhattan distance t from a on the L path a -> b (x leg first)"""
    dx = abs(b[0] - a[0])
    if t <= dx:
        return (a[0] + math.copysign(t, b[0] - a[0]), a[1])
    return (b[0], a[1] + math.copysign(min(t - dx, abs(b[1] - a[1])), b[1] - a[1]))


def _site_chain(a, b, n, step, free, used):
    """n relay sites a -> b, every segment <= step, each site free(); None when no such chain"""
    L = _man(a, b)
    out, prev = [], a
    offs = [0.0] + [s * k * 4.32 for k in range(1, 24) for s in (1, -1)]
    for i in range(1, n + 1):
        t0 = L * i / (n + 1)
        left = n + 1 - i                                   # segments after this site
        best = None
        for dt in offs:
            for perp in offs[:9]:
                t = max(0.0, min(L, t0 + dt))
                c = _along_l(a, b, t)
                horiz = t < abs(b[0] - a[0])                # on the x leg: offsets go across it (y), else across x
                c = (round(c[0], 4), round(c[1] + perp, 4)) if horiz else (round(c[0] + perp, 4), round(c[1], 4))
                if _man(prev, c) <= step + 1e-6 and _man(c, b) <= left * step + 1e-6 and free(c) and c not in used:
                    best = c
                    break
            if best:
                break
        if best is None:
            return None
        out.append(best)
        prev = best
    return out


def plan_die_relays(P, free=None):
    """reset.die_relays for every wavefront hop longer than hop_um: relays on the L path parent rst_o -> child arst_n,
    each segment <= hop_um - MARGIN_UM, off hard boxes when the reach allows (up to 3 extra relays), else evenly
    spaced on the path (listed in over_hard).  Returns (decl, report rows)."""
    sol = wf_solve(P)
    hp = hop_um(P)
    step = hp - MARGIN_UM
    if free is None:
        g = _BoxGrid(_die_hard_boxes(P, CLEAR_UM))
        free = lambda c: not g.inside(c) and not relay_on_tap_column(P, c)  # noqa: E731
    decl, rows, used = {}, [], set()
    for p, pr in sorted(sol["parent"].items(), key=lambda kv: kv[0]):
        if pr is None:
            continue
        a, b = wf_hop_ends(P, p, sol)
        d = _man(a, b)
        if d <= hp + 1e-6:
            continue
        n0 = max(1, math.ceil(d / step - 1e-9) - 1)
        sites, over = None, False
        for n in range(n0, n0 + 4):
            sites = _site_chain(a, b, n, step, free, used)
            if sites:
                break
        if not sites:
            sites, over = [tuple(round(v, 4) for v in _along_l(a, b, d * i / (n0 + 1))) for i in range(1, n0 + 1)], True
        used.update(sites)
        ch = [a] + sites + [b]
        decl[p] = dict(parent=pr[0], site=pr[1], sites_um=[list(s) for s in sites])
        rows.append(dict(part=p, parent=pr[0], direct_hop_um=round(d, 1), relays=len(sites), over_hard=over,
                         max_segment_um=round(max(_man(u, v) for u, v in zip(ch, ch[1:])), 1)))
    return decl, rows


def wf_plan(P):
    """the published wavefront: per type (IN pin, outs, depth K, entry), per partition (parent, parent rst_o port,
    die hop, entry stages, release cycle = clocks after die rst_n deasserts at which its taps and rst_o release)."""
    cache = P.__dict__.setdefault("_reset_tree_cache", {})
    if "wf_plan" in cache:
        return cache["wf_plan"]
    import pin_entry_phase as PH
    sol = wf_solve(P)
    N = sync_stages(P)
    types = {}
    for tn in sorted({P.parts[n]["type"] for n in P.parts if n not in sol["hard"]}):
        T = for_type(P, tn)
        types[tn] = dict(in_um=[round(v, 4) for v in in_pin(P, tn)], outs=[[o[0], round(o[1], 4), round(o[2], 4)]
                         for o in out_pins(P, tn)], depth_K=T["depth"], entry=T["entry"],
                         entry_stages=entry_stages(T), release_after_pin=release_clocks(T), relays=len(T["relays"]),
                         max_hop_um=T["max_hop_um"], core_resets=T.get("core_resets", []))
        if T.get("local_reset_taps"):
            types[tn].update(local_taps_um=P.types[tn]["reset"]["local_taps_um"],
                             clock_ports=len(_taps(P, tn)), reset_consumers=consumer_count(T))
        if T.get("start_role"):
            types[tn].update(start_role=T["start_role"], start_tap=T["start_tap"],
                             core_start_roles={c["inst"]: T["tap_roles"][c["tap"]] for c in T.get("core_resets", [])})
        if T.get('bootstrap_taps'):
            types[tn].update(bootstrap_buses=T['bootstrap_buses'], bootstrap_contents=T['bootstrap_contents'],
                             bootstrap_reset_relays=len(T['bootstrap_taps']),
                             bootstrap_release_after_pin=release_clocks(T))
    kids = {}
    for p, pr in sol["parent"].items():
        if pr is not None:
            kids.setdefault(pr[0], []).append(p)
    drl = _die_relay_rows(P, sol)                # R-REACH-1 die reset relays: +1 release cycle each, hop = longest segment
    max_hop = hop_um(P)
    reachable = {sol["root"]}
    parts, st = {}, [sol["root"]]
    while st:
        p = st.pop()
        pr = sol["parent"][p]
        tn = P.parts[p]["type"]
        base = 0 if pr is None else parts[pr[0]]["release"] + len(drl.get(p, ((),))[0])
        if p in sol["hard"]:
            rel = base + sol["hard_depth"][p]
            ent, K = 1, sol["hard_depth"][p] - 1
        else:
            shift = PH.part_delta(P, p)          # declared capture-edge label of this instance (0 unless opted in)
            rel = base + types[tn]["release_after_pin"] + shift
            ent, K = types[tn]["entry_stages"] + shift, types[tn]["depth_K"]
        row = dict(type=tn, parent=None if pr is None else pr[0], entry_stages=ent, depth_K=K, release=rel)
        if p not in sol["hard"] and PH.enabled(P.types[tn]):
            row["entry_phase_half_cycles"] = PH.half_cycles(P.parts[p])
        if tn in types:
            row["core_release"] = {}
            for c in types[tn].get("core_resets", []):
                target = c['inst'] + '.' + c['pin']
                root = c.get('native_clock_root', 'clk')
                if root == 'clk':
                    row['core_release'][target] = rel + c['internal_depth']
                else:
                    # Keep the real pin/relay target in types[].core_resets and
                    # its primary raw-pin arrival, but a native-domain internal
                    # synchroniser has no core-cycle release without a proven
                    # frequency/phase/reset relation. Never silently drop it.
                    row['core_release'][target] = None
                    row.setdefault('native_release', {})[target] = dict(
                        status='PENDING', native_clock_root=root, core_cycle_release=None,
                        raw_pin_arrival_core_cycles=rel, internal_depth_native_cycles=c['internal_depth'],
                        qualification='PREP raw-pin geometry only; native period/phase/reset relation unqualified')
        if pr is None:
            row.update(source=f"die {die_reset_port(P)} (asynchronous: the ONE root synchroniser" +
                       ((f" + root stable counter, +{lock_stages(P)} stages)" if hold_spec(P) else
                         f" + PLL lock qualifier, +{lock_stages(P)} stages)") if lock_stages(P) else ")"))
        else:
            q = pr[0]
            k = sol["outs"][P.parts[q]["type"]].index(pr[1])
            row.update(source=f"{q}.rst_o_{k}", hop_um=pr[2])
            if p in drl:
                row.update(hop_um=round(drl[p][1], 1), direct_hop_um=pr[2], die_relays=len(drl[p][0]))
            # Solver misses precede die relays. A repaired parent can
            # reach its descendants through already-legal direct hops.
            span = drl[p][1] if p in drl else _man(*wf_hop_ends(P, p, sol))
            if q in reachable and span <= max_hop + 1e-6:
                reachable.add(p)
        parts[p] = row
        st += sorted(kids.get(p, []))
    _, strict = boundary_roles(P)
    for p, role in strict.items():
        row = parts.get(p)
        if p not in reachable or not row or any(row[k] != role[k] for k in
                                               ("source", "type", "entry_stages", "depth_K", "release")):
            raise ResetError(f"reset boundary role {p}: fresh wavefront reach, phase or release differs")
    out = dict(release="wavefront", sync_stages=N, root=sol["root"], root_type=sol["root_type"],
               hop_um=max_hop, relay_um=relay_um(P), unreachable=sorted(set(P.parts) - reachable),
               **({"die_relays": dict(parts=len(drl), relays=sum(len(v[0]) for v in drl.values()),
                                      max_segment_um=round(max(v[1] for v in drl.values()), 1))} if drl else {}),
               max_release=max([r["release"] for r in parts.values()] or [0]),
               max_die_hop_um=max([r.get("hop_um", 0.0) for r in parts.values()] or [0.0]),
               long_hops=sorted([[p, r["source"], r["hop_um"]] for p, r in parts.items()
                                 if r.get("hop_um", 0.0) > hop_um(P) + 1e-6], key=lambda x: -x[2]),
               types=types, parts=dict(sorted(parts.items())),
               note="OWNER DECISION 13 (2026-10-24): one root 2-flop synchroniser; neighbour wavefront; release = "
                    "clocks after die rst_n deasserts at which the partition's taps (and its rst_o) release; the "
                    "static schedule starts with an explicit start broadcast after reset")
    pending = [dict(part=part, target=target, native_clock_root=item['native_clock_root'])
               for part, row in sorted(parts.items()) for target, item in row.get('native_release', {}).items()]
    if pending:
        out['release_qualification'] = dict(verdict='PENDING', native_targets=pending,
            reason='FULL release qualification requires the actual native clock/reset relation; primary raw-pin geometry remains PREP')
    if start_broadcast(P):
        hard_parts = sorted(p for p in parts if p in sol["hard"])
        out["start"] = dict(
            mode="broadcast", die_pin="start", sync_stages=N,
            types={tn: dict(in_um=[round(v, 4) for v in start_in_pin(P, tn)],
                            outs=[[o[0], round(o[1], 4), round(o[2], 4)] for o in start_out_pins(P, tn)])
                   for tn in types},
            hard_parts_raw_reset=hard_parts,
            bootstrap_types=sorted(tn for tn, ty in types.items() if ty.get("start_role") == "bootstrap"),
            roles_note="start_role mission: taps release at max(release[p], S + release[p]); start_role bootstrap: "
                       "taps (and core resets with role bootstrap) release at release[p] (raw delivered wavefront, "
                       "boot runs before START), the local START tap start_t<start_tap> at S + release[p] gates the "
                       "contents' declared mission admission.  One START, no timer, no die-reset bypass.",
            note="OWNER DECISION 13c: START rides the reset wavefront (start_i / start_o_<k> beside arst_n / "
                 "rst_o_<k>, run relays on the reset relay sites).  Soft partition p's control state (leaves, "
                 "boundary epochs, hard-core resets) releases at  max(release[p], S + release[p])  clocks, S = the "
                 "die start pin's rising edge relative to rst_n deassert; i.e. the START offsets ARE the published "
                 "release offsets.  Hard partitions (prebuilt, no start pin) see the raw reset only.")
    receipt = getattr(P, "_native_reset_release_receipt", None)
    if receipt is not None:
        try:
            import head_native_release
            head_native_release.qualify(P, out, receipt)
        except (ValueError, KeyError, OSError, TypeError) as ex:
            raise ResetError("native reset release receipt refused: " + str(ex)) from ex
    if pending and out["release_qualification"]["verdict"] == "PENDING":
        caution = ' Native-domain internal reset/START release remains PENDING; primary raw-pin arrival is PREP only.'
        out['note'] += caution
        if 'start' in out:
            out['start']['note'] += caution
            out['start']['roles_note'] += caution
    cache["wf_plan"] = out
    return out


def _die_relay_chain(lines, net, p, n, clk, ind, kind, fall=False):
    """R-REACH-1 die reset relays: n registered ot_dp_rrelay stages net -> ... at die top (clocked by the child's die
    clock); returns the last stage's net (the child's arst_n / start_i).  fall (reset.die_relays <p>.output_fall): the
    LAST stage is ot_dp_rrelay_nl (same posedge state, output on the falling edge): a hold lockup, no added cycle."""
    c = clk(p) if callable(clk) else clk
    tag = re.sub(r"\W", "_", p)
    for i in range(1, n + 1):
        q = f"{kind}_rl_{tag}_{i}"
        lines.append(f"{ind}wire {q};")
        cell = "ot_dp_rrelay_nl" if fall and i == n else "ot_dp_rrelay"
        lines.append(f"{ind}{cell} u_{q} (.clk({c}), .d({net}), .q({q}));  // die reset relay {i}/{n} "
                     f"(reset.die_relays, +1 release cycle)")
        net = q
    return net


def wf_die_rtl(P, ind="    ", clk="clk"):
    """die top: the root partition's arst_n = rst_n (die pin); every other arst_n = its parent's rst_o_<k> (through
    its declared die reset relays, reset.die_relays; clk = the die clock net, or part -> net).
    Returns (wire lines, {part: arst_n net}, {part: {port: net}})."""
    W = wf_plan(P)
    lines = [f"{ind}// OWNER DECISION 13 reset wavefront: root {W['root']} (ONE root synchroniser on rst_n); every "
             f"partition re-drives a registered reset to its neighbours; latest release {W['max_release']} clocks"]
    arst, outs = {}, {}
    for p, r in W["parts"].items():
        if r["parent"] is None:
            arst[p] = die_reset_port(P)
        else:
            net = "rstw_" + re.sub(r"\W", "_", r["source"])
            if net not in {n for d in outs.values() for n in d.values()}:
                lines.append(f"{ind}wire {net};")
            outs.setdefault(r["parent"], {})[r["source"].split(".")[-1]] = net
            arst[p] = _die_relay_chain(lines, net, p, r.get("die_relays", 0), clk, ind, "rstw",
                                        fall=((P.reset.get("die_relays") or {}).get(p) or {}).get("output_fall", False))
    return lines, arst, outs


def wf_die_start(P, ind="    ", clk="clk"):
    """die top START wiring (decision 13c; start_broadcast plans): the root partition's start_i = the die `start` pin,
    every other soft partition's start_i = its parent's start_o_<k> (the k of its rst_o parent).  Returns (wire lines,
    {part: start_i net}, {part: {start_o port: net}}).  Hard partitions have no start pin."""
    W = wf_plan(P)
    lines = [f"{ind}// OWNER DECISION 13c START broadcast: rides the reset wavefront (start_o_<k> beside rst_o_<k>)"]
    sin, souts = {}, {}
    for p, r in W["parts"].items():
        if r["type"] not in W["types"]:
            continue                                  # hard leaf: raw reset only
        if r["parent"] is None:
            sin[p] = "start"
        else:
            src = r["source"].replace(".rst_o_", ".start_o_")
            net = "stw_" + re.sub(r"\W", "_", src)
            if net not in {n for d in souts.values() for n in d.values()}:
                lines.append(f"{ind}wire {net};")
            souts.setdefault(r["parent"], {})[src.split(".")[-1]] = net
            sin[p] = _die_relay_chain(lines, net, p, r.get("die_relays", 0), clk, ind, "stw")   # START rides the relays
    return lines, sin, souts


def wf_open_outs(P):
    """KV-KITS-2 (COORD 10-27 03:41): the registered wavefront outs a soft INSTANCE leaves unconnected, with the plan
    proof.  rst_o_<k> / start_o_<k> are uniform per TYPE (out_pins: every out site ANY instance of the type uses), so an
    instance whose wavefront children (wf_solve parent table) do not use site k leaves rst_o_<k> open, and start_o_<k>
    is open when no SOFT child uses it (hard partitions take the raw reset only, no start pin).  Each such output is
    driven only by its own pin relay flop (ot_dp_rrelay q -> port; face_guard 'shared' check on the kit), so an
    unloaded port is functionally dead on that instance.  -> {part: {port: reason}} (soft parts only)."""
    if not wavefront(P):
        return {}
    W = wf_plan(P)
    used, soft_used = {}, {}
    for p, r in W["parts"].items():
        if r["parent"] is None:
            continue
        q, port = r["source"].split(".")
        used.setdefault(q, set()).add(port)
        if r["type"] in W["types"]:
            soft_used.setdefault(q, set()).add(port.replace("rst_o_", "start_o_"))
    res = {}
    for p, r in W["parts"].items():
        tn = r["type"]
        if tn not in W["types"]:
            continue
        o = {}
        for n, _x, _y in out_pins(P, tn):
            if n not in used.get(p, set()):
                o[n] = (f"reset wavefront: {tn} out site {n} is used by another instance of the type; {p} has no "
                        "wavefront child on it (wf_solve parent table); driver = its own pin relay flop only")
        for n, _x, _y in start_out_pins(P, tn):
            if n not in soft_used.get(p, set()):
                why = ("no wavefront child" if n.replace("start_o_", "rst_o_") not in used.get(p, set())
                       else "only HARD children (raw reset, no start_i)")
                o[n] = (f"START broadcast: {p} has {why} on {n} (wf_solve parent table); driver = its own run relay "
                        "flop only")
        if o:
            res[p] = o
    return res


_WF_INST = re.compile(r"^    (\w+)(?: #\(.*?\))? (\w+) \(\n(.*?)\n    \);", re.S | re.M)


def write_wf_open_pads(P, f, top_text, sv_id, fresh=False, only=None):
    """KV-KITS-2 (COORD 10-27 03:41): declare, with the plan proof, the type-uniform wavefront outs
    (rst_o_<k> / start_o_<k>) an instance leaves open (wf_open_outs), as instance entries of the strict port-bind's
    default pad file <top>.pads.json (spare OUTPUT ports: open, never tied).  Only ports the die top really leaves
    unconnected (absent, or an empty `.port()`) are declared; anything else stays OUTPUT_OPEN.  Shared by the as-built
    binder (bind.py) and the generated die top (gen_rtl, DIE-HEAD-4b).  fresh: drop a stale pad file first (gen_rtl
    owns the whole file).  -> number of declared ports; ValueError on a port the top connects."""
    oo = wf_open_outs(P)
    pf = Path(str(f) + ".pads.json")
    if fresh and pf.exists():
        pf.unlink()
    doc = json.loads(pf.read_text()) if pf.exists() else {}
    inst_m, body = {}, {}
    for m in _WF_INST.finditer(top_text):
        inst_m[m.group(2)], body[m.group(2)] = m.group(1), m.group(3)
    ent = doc.setdefault("instances", {})
    n = 0
    for p, ports in sorted(oo.items()):
        name = sv_id(p)
        if only is not None and p not in only:
            continue                          # SCOPED-TOP (bind.py --types): instances outside the scoped top
        if name not in inst_m:
            raise ValueError(f"wavefront open outs: instance {name} not in the bound top")
        for port, why in sorted(ports.items()):
            if re.search(rf"\.{port}\(\s*[^\s)]", body[name]):
                raise ValueError(f"wavefront open outs: {name}.{port} is connected in the top but wf_open_outs "
                                 "says it has no child")
            e = ent.setdefault(name, dict(master=inst_m[name], reason="", ports={}))
            e["ports"][port] = [[0, 0]]
            e.setdefault("wavefront_open", {})[port] = why
            n += 1
    for name, e in ent.items():
        if e.get("wavefront_open"):
            e["reason"] = ("KV-KITS-2 wavefront open outs: type-uniform registered reset/START out pins with no "
                           "wavefront child on this instance (reset_tree.wf_open_outs proof per port); open, "
                           "never tied")
    if n:
        pf.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    return n


# ----------------------------------------------------------------------------------------------- RTL / TCL
def relay_sv():
    """the ot_dp_rrelay module text (held in gen_rtl.CELLS, the one copy of the kit cells)."""
    import gen_rtl
    return re.search(r"(//[^\n]*ot_dp_rrelay.*?\nendmodule\n)", gen_rtl.CELLS, re.S).group(1)


_TAPQ = re.compile(r"^rst_n_t(\d+)$")


def start_raw_requests(t):
    """rr_t<i> nets named as raw_reset by the plan START transport of type dict t (landing_writer_start /
    landing_reader_start).  In a MISSION-role type rst_n_t<i> is gated (reset AND run), so a START relay that must
    run before the gate opens takes the same-depth raw copy u_rrl_<k>_r; start_relays emits it only when asked."""
    out = set()
    clock = t.get("clock") or {}
    for key in ("landing_writer_start", "landing_reader_start"):
        for branch in ((clock.get(key) or {}).get("branches") or {}).values():
            for stage in (branch.get("stages") or []) if isinstance(branch, dict) else []:
                if re.fullmatch(r"rr_t\d+", str(stage.get("raw_reset") or "")):
                    out.add(stage["raw_reset"])
    return sorted(out)


def start_relays(T):
    """START broadcast (decision 13c, T['start']): the relay list with the run relays and the gated tap stages.
    Nets: rr_t<i> raw reset, rn_* run (rn_ + raw net; run_root at the entry).  A CONSUMER tap (clock tap / hard-core
    reset target, not an rst_o) keeps its relay instance u_rrl_<k>, now loading (raw AND run) of its parent: rst_n_t<i>
    releases on the same cycle depth as before, measured from the later of reset and START.  Raw / run copies
    (u_rrl_<k>_r, u_srl_<k>) exist only where something downstream (a deeper relay or an rst_o / start_o) needs them.
    [{name, d (SV expression), q, dlab (parent net label for the hop check), xy, kind, depth, role}]"""
    nck = consumer_count(T)
    outs = set(range(nck, nck + len(T.get("outs", []))))

    def raw(n):
        m = _TAPQ.match(n)
        return f"rr_t{m.group(1)}" if m else n

    def run(n):
        return "run_root" if n == "rst_root_n" else "rn_" + raw(n)
    used = {raw(r["d"]) for r in T["relays"]} | {f"rr_t{i}" for i in outs}
    used |= set(T.get("start_raw_used", ()))     # plan START stages that name a raw wavefront tap (mission types)
    roles = T.get("tap_roles", {})
    def role(i):
        # Actual emission trees use integer indices; JSON receipts carry string keys.
        if i in roles and str(i) in roles and roles[i] != roles[str(i)]:
            raise ResetError(f"conflicting integer/string reset tap role at {i}")
        return roles.get(i, roles.get(str(i), "mission"))
    out = []
    for r in T["relays"]:
        m = _TAPQ.match(r["q"])
        base = dict(xy=r["xy"], kind=r["kind"], depth=r["depth"], dlab=r["d"], tap=r.get("tap"))
        srl = r["name"].replace("u_rrl", "u_srl", 1)
        if m and int(m.group(1)) not in outs:
            i = int(m.group(1))
            if role(i) == "bootstrap":
                # BOOTSTRAP consumer: the registered raw delivered reset (same flop count => same release offset)
                out.append(dict(base, name=r["name"], d=raw(r["d"]), q=r["q"], role="boot"))
            else:
                out.append(dict(base, name=r["name"], d=raw(r["d"]), run=run(r["d"]), q=r["q"], role="gated"))
            if T.get("start_tap") == i:
                # the type's ONE local START tap: registered (reset AND run) beside the leaf tap relay
                out.append(dict(base, name=r["name"] + "_g", d=raw(r["d"]), run=run(r["d"]), q=f"start_t{i}",
                                role="gated"))
            if i in T.get('bootstrap_taps', []):
                out.append(dict(base, name=r['name'] + '_b', d=raw(r['d']), q=f'rst_boot_t{i}',
                                role='bootstrap_transport'))
            if raw(r["q"]) in used:
                out.append(dict(base, name=r["name"] + "_r", d=raw(r["d"]), q=raw(r["q"]), role="raw"))
                out.append(dict(base, name=srl, d=run(r["d"]), q=run(r["q"]), role="run"))
        else:
            out.append(dict(base, name=r["name"], d=raw(r["d"]), q=raw(r["q"]), role="raw"))
            out.append(dict(base, name=srl, d=run(r["d"]), q=run(r["q"]), role="run"))
    return out


def _pin_root_loads(T, signal='reset'):
    """Actual physical consumer pins of one synchronous control entry."""
    rel = start_relays(T) if T.get('start') else T['relays']
    root = 'run_root' if signal == 'start' else 'rst_root_n'
    outs = out_relays(T)
    loads = []
    for r in rel:
        count = int(r['d'] == root) + int(r.get('run') == root)
        if not count:
            continue
        if count != 1:
            raise ResetError('one relay cannot consume the same control root twice')
        names = [r['name']]
        if not T.get('start') and r['q'] in outs:
            names.append(r['name'] + '_t')
        loads.append((r['xy'], names))
    return loads


def _with_pin_control_copies(T, spec, outline=None, signal='reset'):
    import copy
    if (not isinstance(spec, dict) or set(spec) != {'max_loads', 'sites_um'}
            or type(spec['max_loads']) is not int or not 1 <= spec['max_loads'] <= 48):
        raise ResetError('reset.pin_root_copies requires max_loads in 1..48 and explicit sites_um')
    if T.get('entry') != 'relayed':
        raise ResetError('reset.pin_root_copies supports synchronous relayed pin entries only (never async synchronizers)')
    if signal == 'start' and not T.get('start'):
        raise ResetError('START pin copies require an actual START broadcast tree')
    root = T['start_in'] if signal == 'start' else T['root']
    loads = _pin_root_loads(T, signal)
    total = sum(len(names) for _, names in loads)
    if not total:
        raise ResetError(f'reset.pin_root_copies has no actual {signal} relay loads')
    limit = spec['max_loads']; count = math.ceil(total / limit)
    if count > 48:
        raise ResetError('pin root copy input fanout would exceed 48; a new latency/topology contract is required')
    sites = spec['sites_um']
    if not isinstance(sites, list) or len(sites) != count:
        raise ResetError(f'reset.pin_root_copies requires {count} explicit {signal} sites for {total} loads')
    for xy in sites:
        if (not isinstance(xy, (list, tuple)) or len(xy) != 2
                or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in xy)):
            raise ResetError('reset.pin_root_copies requires finite x/y sites')
        if outline and not (0 <= xy[0] <= outline[0] and 0 <= xy[1] <= outline[1]):
            raise ResetError('reset.pin_root_copies site outside type outline')
    if list(sites[0]) != list(root):
        raise ResetError(f'reset.pin_root_copies first {signal} site must preserve the original pin register')
    groups = [[] for _ in range(count)]
    for xy, names in sorted(loads, key=lambda item: (item[0][0], item[0][1], item[1])):
        group = next((g for g in groups if len(g) + len(names) <= limit), None)
        if group is None:
            raise ResetError('reset.pin_root_copies cannot pack the actual relay load groups')
        group.extend(names)
    base = 'u_run_in' if signal == 'start' else 'u_rst_in'
    copies = [dict(name=base if i == 0 else f'{base}_c{i}',
                   q=('run_root' if signal == 'start' else 'rst_root_n') if i == 0 else
                     (f'run_root_copy_{i}' if signal == 'start' else f'rst_root_copy_{i}_n'),
                   xy=list(xy), loads=names)
              for i, (xy, names) in enumerate(zip(sites, groups))]
    physical = {name: c['xy'] for c in copies for name in c['loads']}
    maximum = max([_man(root, c['xy']) for c in copies] +
                  [_man(physical[name], xy) for xy, names in loads for name in names])
    if maximum > T['reach_um'] + 1e-6:
        raise ResetError(f'pin root copy physical hop {maximum:.3f} exceeds reach {T["reach_um"]}')
    result = copy.deepcopy(T)
    key = 'pin_start_copies' if signal == 'start' else 'pin_root_copies'
    result[key] = dict(max_loads=limit, physical_direct_loads=total,
                       physical_max_hop_um=round(maximum, 6), copies=copies)
    return result


def pin_copy_specs(spec):
    """Pure opt-in syntax/sites for the geometry-only clock sink planner."""
    if spec is None:
        return []
    if not isinstance(spec, dict) or set(spec) - {'max_loads', 'sites_um', 'signals', 'start_sites_um'}:
        raise ResetError('invalid reset.pin_root_copies fields')
    signals = spec.get('signals', ['reset'])
    if (not isinstance(signals, list) or not signals or any(not isinstance(v, str) for v in signals)
            or len(signals) != len(set(signals)) or set(signals) - {'reset', 'start'}):
        raise ResetError('pin root copy signals must select reset and/or start explicitly')
    if 'start_sites_um' in spec and set(signals) != {'reset', 'start'}:
        raise ResetError('start_sites_um is only for explicitly paired reset and START copies')
    limit = spec.get('max_loads')
    if type(limit) is not int or not 1 <= limit <= 48:
        raise ResetError('pin root copy max_loads must be in 1..48')
    out = []
    for signal in ('reset', 'start'):
        if signal not in signals:
            continue
        sites = spec.get('start_sites_um') if signal == 'start' and len(signals) == 2 else spec.get('sites_um')
        if (not isinstance(sites, list) or not 1 <= len(sites) <= 48
                or any(not isinstance(xy, (list, tuple)) or len(xy) != 2
                       or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in xy)
                       for xy in sites)):
            raise ResetError(f'pin root copy {signal} sites must be finite x/y points')
        out.append((signal, dict(max_loads=limit, sites_um=sites)))
    return out


def with_pin_root_copies(T, spec, outline=None):
    """Explicit same-edge copies, RESET-only unless signals selects START.

    sites_um describes the sole selected signal, or RESET when both are selected.
    Both requires start_sites_um. Logical ancestry is unchanged; this belongs to
    a newly emitted source contract, never a placement waiver on old RTL.
    """
    result = T
    for signal, row in pin_copy_specs(spec):
        result = _with_pin_control_copies(result, row, outline, signal)
    return result


def _pin_control_copies(T, signal):
    key = 'pin_start_copies' if signal == 'start' else 'pin_root_copies'
    meta = T.get(key)
    if meta is None:
        return []
    if not isinstance(meta, dict) or set(meta) != {'max_loads', 'physical_direct_loads', 'physical_max_hop_um', 'copies'}:
        raise ResetError('malformed captured pin-root-copy metadata')
    copies = meta.get('copies')
    if not isinstance(copies, list) or not copies:
        raise ResetError('captured pin-root copies are empty')
    try:
        spec = dict(max_loads=meta['max_loads'], sites_um=[c['xy'] for c in copies])
        rebuilt = _with_pin_control_copies(T, spec, signal=signal)[key]
    except (KeyError, TypeError) as exc:
        raise ResetError('malformed captured pin-root-copy records') from exc
    if rebuilt != meta:
        raise ResetError('captured pin-root copies differ from actual relay D consumer inventory')
    return copies


def pin_root_copies(T):
    return _pin_control_copies(T, 'reset')


def pin_start_copies(T):
    return _pin_control_copies(T, 'start')


def pin_root_data(T, name, logical_d):
    if logical_d == 'rst_root_n':
        copies = pin_root_copies(T)
    elif logical_d == 'run_root':
        copies = pin_start_copies(T)
    else:
        return logical_d
    if not copies:
        return logical_d
    matches = [c['q'] for c in copies if name in c['loads']]
    if len(matches) != 1:
        raise ResetError('pin-root-copy consumer is missing or multiply assigned: ' + name)
    return matches[0]


def physical_reset_relays(T):
    """Actual control-entry nets while canonical T['relays'] retains ancestry."""
    rel = start_relays(T) if T.get('start') else T['relays']
    out = []
    for r in rel:
        row = dict(r, d=pin_root_data(T, r['name'], r['d']))
        if 'run' in r:
            row['run'] = pin_root_data(T, r['name'], r['run'])
        if 'dlab' in r:
            if r['d'] == 'rst_root_n':
                row['dlab'] = pin_root_data(T, r['name'], r['dlab'])
            elif r['d'] == 'run_root' and T.get('pin_start_copies'):
                row['dlab'] = pin_root_data(T, r['name'], 'run_root')
        out.append(row)
    return out


def _pin_copy_entry_lines(T, ind, src, signal='reset'):
    out = []
    copies = pin_start_copies(T) if signal == 'start' else pin_root_copies(T)
    for i, c in enumerate(copies):
        if i:
            out.append(f"{ind}wire {c['q']};")
        out.append(f"{ind}(* keep_hierarchy = 1, keep = 1 *) ot_dp_rrelay {c['name']} "
                   f"(.clk(clk), .d({src}), .q({c['q']}));  // same-edge synchronous pin copy, "
                   f"{len(c['loads'])} direct relay D loads")
    return out


def _type_pin_entry_phase(P, tn, T):
    import pin_entry_phase as PH
    return PH.configure(P, tn, T, ResetError)


def _type_pin_entry_delay(P, tn, T):
    import pin_entry_delay as D
    result = D.configure(P, tn, T, ResetError)
    if result is not T:
        result['pin_entry_delay_blockages'] = blockages(P.types[tn])
    return result


def pin_entry_cell(T, signal):
    import pin_entry_delay as D
    if T.get('root_entry_negedge'):
        return 'ot_dp_rrelay_nl'
    if T.get('pin_entry_phase'):
        import pin_entry_phase as PH
        n = PH.hb_count(T, signal)
        return f'{PH.CELL_HB} #(.N({n}))' if n else 'ot_dp_rrelay_ph'
    return D.entry_cell(T, signal)


def pin_entry_ports(T):
    """extra entry-cell port text (the strap-selected capture phase), empty for every other entry form."""
    import pin_entry_phase as PH
    return PH.port_text(T)


def _type_pin_entry_fall(P, tn, T):
    """Measured optional negedge pre-capture, followed by the original rising entry.

    It preserves the plan's whole-cycle entry count only in the separately priced
    J=1 input window.  It cannot qualify an arbitrary wavefront phase or bootstrap
    an independent count origin.  The default emits the old entry byte for byte.
    """
    flag = P.types[tn].get("reset", {}).get("pin_entry_fall", False)
    if type(flag) is not bool:
        raise ResetError(f"type {tn}: reset.pin_entry_fall must be boolean")
    if not flag:
        return T
    if T.get("entry") != "relayed":
        raise ResetError(f"type {tn}: pin_entry_fall requires a synchronous relayed entry")
    if T.get("pin_root_copies") or T.get("pin_start_copies"):
        raise ResetError(f"type {tn}: pin_entry_fall copies need their own measured entry window")
    T = dict(T, pin_entry_fall=True, pin_entry_added_flops=1 + int(bool(T.get("start"))))
    return T


def _type_root_entry_negedge(P, tn, T):
    """reset.root_entry_negedge (RESET-RELAY-GEN-R3 11-21, COORD/owner hold-fix list: launch-side lockup): the root entry register
    u_rst_in is the falling-edge-output relay ot_dp_rrelay_nl (posedge state, negedge q), so the first hop to the tree relays has
    half a cycle of hold margin against clock-insertion skew (S81 leaf t60: u_rst_in on clk_t57 67 ps -> u_rrl_167 on clk_t60 307 ps,
    hold -158.8).  0 cycles: the first relay still captures on the next rising edge.  Default (absent) = byte-identical."""
    flag = P.types[tn].get("reset", {}).get("root_entry_negedge", False)
    if type(flag) is not bool:
        raise ResetError(f"type {tn}: reset.root_entry_negedge must be boolean")
    if not flag:
        return T
    if T.get("entry") != "relayed" or T.get("start"):
        raise ResetError(f"type {tn}: root_entry_negedge needs the plain relayed pin-register entry (no sync root, no START)")
    for k in ("pin_entry_fall", "pin_entry_phase", "pin_entry_delay", "pin_root_copies", "pin_start_copies"):
        if T.get(k):
            raise ResetError(f"type {tn}: root_entry_negedge cannot combine with {k}")
    return dict(T, root_entry_negedge=True)


def _type_pin_root_copies(P, tn, T):
    spec = P.types[tn].get('reset', {}).get('pin_root_copies')
    return with_pin_root_copies(T, spec, P.types[tn]['outline_um'])


LOCK_SRC = "pll_locked_i"     # the root type's PLL lock net (bind.py aliases the declared lock leaf output to it)


def _root_entry_lines(T, ind, src, lock_src, note):
    """root entry: u_rst_root (async input = the raw pad ONLY) [-> u_rst_lockq PLL lock qualifier] -> rst_root_n."""
    ns = T["sync_stages"]
    lk = T.get("lock")
    if not lk:
        return [f"{ind}ot_dp_rsync_s{ns} u_rst_root (.clk(clk), .async_rst_n({src}), .sync_rst_n(rst_root_n));  // {note}"]
    return [f"{ind}wire rst_por_n;",
            f"{ind}ot_dp_rsync_s{ns} u_rst_root (.clk(clk), .async_rst_n({src}), .sync_rst_n(rst_por_n));  // {note} "
            "(async input = the die reset pad ONLY)",
            f"{ind}ot_dp_lockq #(.STABLE({lk['stable']})) u_rst_lockq (.clk(clk), .d(rst_por_n), .locked({lock_src}), "
            f".q(rst_root_n));  // PLL lock qualifier ({lk['inst']}.{lk['pin']}): 2-flop sync + {lk['stable']}-cycle "
            "stable count, sticky synchronous release (loss of lock after boot = HOST status, not a die reset)"] \
        if not lk.get("tied") else [
            f"{ind}wire rst_por_n;",
            f"{ind}ot_dp_rsync_s{ns} u_rst_root (.clk(clk), .async_rst_n({src}), .sync_rst_n(rst_por_n));  // {note} "
            "(async input = the die reset pin ONLY)",
            f"{ind}ot_dp_lockq #(.STABLE({lk['stable']})) u_rst_lockq (.clk(clk), .d(rst_por_n), .locked({HOLD_TIED}), "
            f".q(rst_root_n));  // root stable counter (reset.source.hold, no PLL): {lk['stable']} running clocks "
            f"after the synchronised rst_n release, then a sticky synchronous release (+{lk['stages']} clocks, "
            "host-independent)"]


def relay_cell(T, r, gated=False):
    nck = consumer_count(T)
    external = set(range(nck, nck + len(T.get("outs", []))))
    # A tap may also have raw/run copies; all copies at external output sites stay plain.
    driven = T.get("relay_driver") and r.get("tap") not in external
    if gated:
        return "ot_dp_rgate_drive" if driven else "ot_dp_rgate"
    if T.get("relay_lockup") == "negedge" and not driven and not str(r.get("q", "")).startswith("rst_n_t"):
        return "ot_dp_rrelay_nl"     # CLK form #7: internal relay->relay hop only (gen_rtl.LOCKUP_CELLS)
    return "ot_dp_rrelay_drive" if driven else "ot_dp_rrelay"


RELAY_LOCKUP_FORMS = ("negedge", "latch")


def relay_lockup_form(P):
    """the plan's reset.relay_lockup form ("negedge" | "latch"), None when absent."""
    cfg = P.reset.get("relay_lockup")
    return cfg.get("form") if isinstance(cfg, dict) and cfg else None


# RLK-1108 (DIE-HBM-92-RLK 11-08, opt-in reset.relay_lockup {"form": "latch"}): the hop LOCKUP LATCH form.  CLK form
# #7's negedge re-launch left only T/2 - W of setup for a FULL relay hop (HBM q_spb1 pilot, GRT gate TT: u_rrl_28 clk_t5
# negedge -> u_rrl_30, 377 um, -84.84 ps).  Here every relay stays a plain posedge ot_dp_rrelay (one cycle, so K and the
# release cycle are unchanged) and each INTERNAL relay -> relay hop (launch relay q = rst_rl_*: the same hops the
# negedge form covers; leaf taps rst_n_t<k>, out relays, the entry pin register and START plans stay plain) gets one
# transparent-low ot_dp_lk (gen_rtl.CELLS, the TYPE-SAFE-1 ft hop latch) before the capture relay's d: instance
# u_fl_rst<suffix> so clock_taps.tcl's hop-latch follow-D pass clocks it from the LAUNCH relay's tap (CRPR on the
# relay -> latch check), and tcl_text places it FIRM at the planned hop midpoint.  The latch -> capture check gets ~T/2
# of extra hold whatever taps the relays land on; setup is the half hop after the falling edge (T/2 - W for <= ~200
# um) or, with borrowing, the whole hop within T - W.  0 cycles: lec.py latch_to_wire, bind_verify ot_dp_lk stages 0.
def lockup_latch_names(relay_name):
    """(latch instance, latch q net) of the hop lockup latch in front of relay relay_name (latch form)."""
    suf = relay_name[len("u_rrl"):] if relay_name.startswith("u_rrl_") else "_" + re.sub(r"\W", "_", relay_name)
    return "u_fl_rst" + suf, "rst_lk" + suf


def lockup_hops(T):
    """latch form: [relay] whose d is an INTERNAL relay's q (launch relay q not rst_n_t*), i.e. the hops that get an
    ot_dp_lk; [] for every other tree (absent / negedge)."""
    if T.get("relay_lockup") != "latch" or T.get("start"):
        return []
    internal = {r["q"] for r in T["relays"] if not str(r["q"]).startswith("rst_n_t")}
    return [r for r in T["relays"] if r["d"] in internal]


def relay_driver(P, tn):
    """Opt-in electrical reset relay drivers (ot_dp_rrelay_drive / ot_dp_rgate_drive, FIRM FF+driver pairs) for type
    tn: die-wide reset.relay_driver, or per type reset.relay_driver_types (OPUS-FIX-HEAD-LEP0N-R8 11-22: hd_lep0N
    u_rrl_380 gated tap -> u_rg0.u_pair rst_n, an M5 pin at the pair centre 246 um inside the macro: the plain
    ot_dp_rgate output INVx1 was placed on the far macro edge and drove the 250 um over-macro net with 662 ps slew,
    post-place TT setup -441 ps).  Absent = unchanged (plain relays)."""
    return bool(P.reset.get("relay_driver")) or tn in (P.reset.get("relay_driver_types") or [])


def relay_copies(P, tn):
    """Opt-in K copies of named relays (SVC-LO-RTL 12-23, QC coll_core u_rrl_20: 42 sinks behind one gated tap flop, -475 ps TT):
    reset.relay_copies = {type: {relay name: K}}, 2 <= K <= 8.  Each named relay is emitted K times: the relay itself and
    K-1 copies <name>_k1.. with the same cell, d, run, depth and site, q net <q>_k<i>; the copies are
    (* keep_hierarchy, keep *) so synthesis cannot merge them back, and they release on the SAME cycle (same d / run / depth).
    The copy nets are declared, not wired: the consumers are moved onto them by the post-place sink split (the RTL does not know
    the clock-tap regions of the sinks).  Absent = {} (every tree and kit byte-identical)."""
    cfg = P.reset.get("relay_copies")
    if not cfg:
        return {}
    if not isinstance(cfg, dict) or not all(isinstance(v, dict) for v in cfg.values()):
        raise ResetError('reset.relay_copies must be {type: {relay name: K}}')
    bad = sorted(set(cfg) - set(P.types))
    if bad:
        raise ResetError(f"reset.relay_copies names unknown types {bad}")
    rows = dict(cfg.get(tn) or {})
    for nm, k in rows.items():
        if not isinstance(k, int) or isinstance(k, bool) or not 2 <= k <= 8:
            raise ResetError(f"reset.relay_copies {tn}/{nm}: K must be an integer 2..8, got {k!r}")
    return rows


def relay_copy_notice(T):
    """LOUD notice for reset.relay_copies: the copy nets <q>_k<i> are declared and kept but NOTHING in this tree wires a sink to them (the
    post-place sink split is a separate step).  One RTL comment per named relay plus the same text on stderr, so a forgotten split is not silent.
    -> [] without the key."""
    msgs = [f"NOTICE reset.relay_copies {T.get('type')}/{nm}: {k - 1} copy net(s) {nm}_k1..{nm}_k{k - 1} declared and kept, NOT wired to any sink: "
            f"the post-place sink split must follow (a copy with no sink is a dead flop)"
            for nm, k in sorted((T.get("relay_copies") or {}).items())]
    for m in msgs:
        print(m, file=sys.stderr)
    return msgs


def relay_copy_rows(T, r):
    """the K-1 copy rows of relay row r (same cell inputs, name <name>_k<i>, q <q>_k<i>); [] when r is not named."""
    k = (T.get("relay_copies") or {}).get(r["name"])
    return [dict(r, name=f"{r['name']}_k{i}", q=f"{r['q']}_k{i}") for i in range(1, k)] if k else []


def check_relay_copies(T, names):
    """every name of T['relay_copies'] must be an emitted relay instance, else ResetError (a typo must not pass silently)."""
    miss = sorted(set(T.get("relay_copies") or {}) - set(names))
    if miss:
        raise ResetError(f"type {T.get('type')}: reset.relay_copies names {miss}, not relay instances of the tree")


# "raw": the START raw taps rr_t<i> (QC: rr_t -> landing rst_raw_n).  "all": also the consumer taps rst_n_t<i> (S81 c8t
# and KV A5t6 bind the landing relay rst_raw_n to rst_n_t: 5,553 / 8,563 pins), which also pads their core resets.
RAW_TAP_HOLD_TAPS = ("raw", "all")
RAW_TAP_HOLD_RE = {"raw": "^rr_t[0-9]+$", "all": "^(rr_t|rst_n_t)[0-9]+$"}


def raw_tap_hold_taps(P):
    """the reset.raw_tap_hold tap class ("raw" default | "all")."""
    return (P.reset.get("raw_tap_hold") or {}).get("taps", "raw")


def raw_tap_hold(P, tn):
    """RAW-TAP-HOLD (QC-GEOM-UNITS C1o 11-25, class RRL-SDFF-HOLD, opt-in reset.raw_tap_hold {"n": N, "types": [...]}):
    the number of kept HB4xp67 hold pads the kit puts between each raw START tap relay (u_rrl_<k>_r, q net rr_t<i>) and
    its loads, for type tn (all types when "types" is absent); 0 = absent (kits byte-identical).  The raw tap drives
    the synchronous reset of ot_dp_landing_relay flops (rst_raw_n, an SDFF D pin after synthesis) on the same leaf clock:
    a zero-logic flop -> flop hold path whose only margin is the leaf skew (C1j: 127 of 140 QC types; signed-off misses
    slw_fe_v2 -11.68, sle_st_b_v1 -5.39, slw_su_l0 -3.78, sle_stm_v2 -0.01 ps).  One pad is ~37-45 ps FF, so the class is
    hold-safe by construction; 0 register stages, LEC sees a Liberty buffer.  Inserted by raw_tap_hold_tcl."""
    cfg = P.reset.get("raw_tap_hold")
    if not cfg:
        return 0
    if not isinstance(cfg, dict) or int(cfg.get("n") or 0) < 1:
        raise ResetError('reset.raw_tap_hold must be {"n": N >= 1, "types": [type, ...] (optional)}')
    if cfg.get("taps", "raw") not in RAW_TAP_HOLD_TAPS:
        raise ResetError(f"reset.raw_tap_hold.taps must be one of {RAW_TAP_HOLD_TAPS}")
    types = cfg.get("types")
    if types is not None:
        bad = sorted(set(types) - set(P.types))
        if bad:
            raise ResetError(f"reset.raw_tap_hold names unknown types {bad[:5]}")
        if tn not in types:
            return 0
    return int(cfg["n"])


RAW_TAP_HOLD_TCL = """# RAW-TAP-HOLD (tools/die_plan/reset_tree.py raw_tap_hold, plan reset.raw_tap_hold): N kept HB4xp67 between each
# placed raw START tap relay (rtr_place key rr_t<i>) and its loads (ot_dp_landing_relay rst_raw_n, deeper raw relays).
# Taps whose net reaches a port (rst_o pin registers, face rule) stay direct.  Appended to reset_tree.tcl (gen_phys).
proc rtr_raw_hold {n {keyre {^rr_t[0-9]+$}}} {
  global ff_blk rtr_qnets rtr_at
  set m [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
  if {$m eq "NULL" || $m eq ""} { error "OT_RAW_TAP_HOLD: no HB4xp67_ASAP7_75t_R master" }
  set done 0; set skip {}
  foreach key [lsort -dictionary [dict keys $rtr_qnets]] {
    if {![regexp $keyre $key]} continue
    set net [dict get $rtr_qnets $key]
    if {[llength [$net getBTerms]]} { lappend skip $key; continue }
    set drv {}
    foreach it [$net getITerms] { if {[[$it getMTerm] getIoType] eq "OUTPUT"} { lappend drv $it } }
    if {[llength $drv] != 1} { error "OT_RAW_TAP_HOLD $key: [llength $drv] drivers on [$net getName]" }
    set drv [lindex $drv 0]
    lassign [dict get $rtr_at $key] x y
    if {[$ff_blk findNet ot_rth_${key}_n0] ne "NULL"} { error "OT_RAW_TAP_HOLD $key: pads already present (no replay)" }
    set up [odb::dbNet_create $ff_blk ot_rth_${key}_n0]
    $up setDoNotTouch 1
    $drv disconnect; $drv connect $up
    for {set k 0} {$k < $n} {incr k} {
      set i [odb::dbInst_create $ff_blk $m ot_rth_${key}_$k]
      $i setLocation $x $y; $i setPlacementStatus PLACED; $i setDoNotTouch 1
      [$i findITerm A] connect $up
      if {$k == $n - 1} { set out $net } else { set out [odb::dbNet_create $ff_blk ot_rth_${key}_n[expr {$k + 1}]]; $out setDoNotTouch 1 }
      [$i findITerm Y] connect $out
      set up $out
    }
    incr done
  }
  puts "OT_RAW_TAP_HOLD $done raw taps x $n HB4xp67 (port taps kept direct: [llength $skip] $skip)"
  if {!$done} { error "OT_RAW_TAP_HOLD: plan sets reset.raw_tap_hold for this type but no internal rr_t raw tap was placed" }
}
"""


def raw_tap_hold_tcl(n, taps="raw"):
    """reset_tree.tcl tail for raw_tap_hold n (needs the rtr_qnets / rtr_at of the rtr_place calls above it)."""
    if int(n) < 1:
        return ""
    return RAW_TAP_HOLD_TCL + f"rtr_raw_hold {int(n)} {{{RAW_TAP_HOLD_RE[taps]}}}\n"


def relay_driver_any(P):
    """any type of the plan carries relay drivers (the bound cell library then needs the *_drive cells)."""
    return bool(P.reset.get("relay_driver")) or bool(P.reset.get("relay_driver_types"))


def relay_lockup(P, tn):
    """CLK FORM #7 / RLK-1108 (opt-in): reset.relay_lockup = {"form": "negedge" | "latch", "types": [type, ...]}.  True
    when type tn's internal relay hops get the lockup form (negedge: ot_dp_rrelay_nl relays; latch: an ot_dp_lk per hop,
    lockup_latch_names).  Absent = False (every tree and kit byte-identical)."""
    cfg = P.reset.get("relay_lockup")
    if not cfg:
        return False
    if not isinstance(cfg, dict) or cfg.get("form") not in RELAY_LOCKUP_FORMS or not isinstance(cfg.get("types"), list):
        raise ResetError('reset.relay_lockup must be {"form": "negedge" | "latch", "types": [type, ...]}')
    bad = sorted(set(cfg["types"]) - set(P.types))
    if bad:
        raise ResetError(f"reset.relay_lockup names unknown types {bad[:5]}")
    if tn not in cfg["types"]:
        return False
    if relay_driver(P, tn):
        raise ResetError(f"type {tn}: reset.relay_lockup and reset.relay_driver are exclusive")
    if start_broadcast(P):
        raise ResetError(f"type {tn}: reset.relay_lockup does not support START broadcast plans")
    return True


def rtl_lines(T, ind="    ", src="arst_n", start_src="start_i", lock_src=LOCK_SRC):
    """SystemVerilog body lines: entry stage + relays.  Declares rst_n_t<i> for every tap.  With T['start'] (decision
    13c START broadcast) the run entry / relays and the gated taps (start_relays) are emitted as well."""
    if T.get("start"):
        return _rtl_lines_start(T, ind, src, start_src, lock_src)
    ns = T["sync_stages"]
    if T["entry"] == "sync" and ns not in (2, 3):
        raise ResetError(f"reset_tree: sync_stages {ns} (root synchronisers exist for 2 or 3)")
    taps = list(range(len(T["taps"])))
    out = [f"{ind}// OWNER RESET RULE 10-24 (tools/die_plan/reset_tree.py): entry {T['entry']} + synchronous relay tree, "
           f"depth {T['depth']} to all {len(taps)} taps, hops <= {T['reach_um']:g} um; release {release_clocks(T)} "
           f"clocks after the entry pin",
           f"{ind}wire rst_root_n;"]
    if T["entry"] == "sync":
        out += _root_entry_lines(T, ind, src, lock_src, "the region's ONE root synchroniser: its async input is the "
                                 "only reset false path")
    elif T.get('pin_root_copies'):
        out += _pin_copy_entry_lines(T, ind, src)
    else:
        out.append(f"{ind}{pin_entry_cell(T, 'reset')} u_rst_in (.clk(clk), .d({src}), .q(rst_root_n){pin_entry_ports(T)});  "
                   "// pin register of the SYNCHRONOUS reset input (die reset tree)")
    out += [f"{ind}" + ("(* keep = 1 *) " if T.get("local_reset_taps") else "") + f"wire rst_n_t{i};" for i in taps]
    nck = consumer_count(T)
    oq = out_relays(T)
    lkd = {r["name"]: lockup_latch_names(r["name"]) for r in lockup_hops(T)}
    check_relay_copies(T, {r['name'] for r in physical_reset_relays(T)})
    out.extend(f"{ind}// {m}" for m in relay_copy_notice(T))
    for r in physical_reset_relays(T):
        if not r["q"].startswith("rst_n_t"):
            out.append(f"{ind}wire {r['q']};")
        where = f"depth {r['depth']} @ ({r['xy'][0]:.1f}, {r['xy'][1]:.1f})"
        if r["name"] in lkd:
            # RLK-1108 hop lockup latch (latch form): launch relay q -> transparent-low latch -> this relay's d
            li, lq = lkd[r["name"]]
            out.append(f"{ind}wire {lq};")
            out.append(f"{ind}ot_dp_lk #(.W(1)) {li} (.clk(clk), .d({r['d']}), .q({lq}));  "
                       f"// hop lockup latch {r['d']} -> {r['name']} (0 cycles, at the hop midpoint)")
            r = dict(r, d=lq)
        if r["q"] in oq:
            k = oq[r["q"]]
            # DIE-S81-27 (COORD 10-29 11:28): the registered reset OUT has its OWN relay (drives only the port); the
            # tap net rst_n_t<j> gets a same-d copy for in-type loads (landing rings / collectors at the out site),
            # kept like any relay whose tap has no sinks.  Same d, same depth => same release cycle.
            out.append(f"{ind}{relay_cell(T, r)} {r['name']} (.clk(clk), .d({r['d']}), .q(rst_o_{k}));  "
                       f"// registered reset out rst_o_{k} (wavefront, dedicated relay): {r['kind']} tap {r['tap']} {where}")
            out.append(f"{ind}{relay_cell(T, r)} {r['name']}_t (.clk(clk), .d({r['d']}), .q({r['q']}));  "
                       f"// tap-net copy of {r['name']} for in-type loads: {where}")
        else:
            out.append(f"{ind}{relay_cell(T, r)} {r['name']} (.clk(clk), .d({r['d']}), .q({r['q']}));  "
                       f"// {r['kind']} tap {r['tap']} {where}")
        for c in relay_copy_rows(T, r):
            out.append(f"{ind}(* keep = 1 *) wire {c['q']};")
            out.append(f"{ind}(* keep_hierarchy = 1, keep = 1 *) {relay_cell(T, c)} {c['name']} (.clk(clk), .d({c['d']}), .q({c['q']}));  "
                       f"// copy of {r['name']} (reset.relay_copies, same d / depth = same release cycle): {where}")
    for k in range(len(T.get("outs", []))):
        if f"rst_n_t{nck + k}" not in oq:
            out.append(f"{ind}assign rst_o_{k} = rst_n_t{nck + k};  // registered reset out (wavefront): the relay at "
                       f"({T['outs'][k][0]:.1f}, {T['outs'][k][1]:.1f}), released with the taps")
    return out


def out_relays(T):
    """{tap net rst_n_t<j>: k} for the non-START wavefront outs rst_o_<k> whose tap j has a relay in T['relays']."""
    if T.get("start"):
        return {}
    nck = consumer_count(T)
    qs = {r["q"] for r in T["relays"]}
    return {f"rst_n_t{nck + k}": k for k in range(len(T.get("outs", []))) if f"rst_n_t{nck + k}" in qs}


def _rtl_lines_start(T, ind, src, start_src, lock_src=LOCK_SRC):
    ns = T["sync_stages"]
    if T["entry"] == "sync" and ns not in (2, 3):
        raise ResetError(f"reset_tree: sync_stages {ns} (root synchronisers exist for 2 or 3)")
    taps = list(range(len(T["taps"])))
    out = [f"{ind}// OWNER RESET RULE 10-24 + DECISION 13c (tools/die_plan/reset_tree.py): entry {T['entry']} + "
           f"synchronous relay tree carrying reset AND run (START broadcast), depth {T['depth']} to all {len(taps)} "
           f"taps, hops <= {T['reach_um']:g} um; every tap releases {release_clocks(T)} clocks after the LATER of the "
           "entry reset release and the entry START",
           f"{ind}wire rst_root_n, run_root;"]
    if T["entry"] == "sync":
        out += _root_entry_lines(T, ind, src, lock_src, "the die's ONE root reset synchroniser: its async input is "
                                 "the only reset false path")
        out.append(f"{ind}ot_dp_rsync_s{ns} u_run_root (.clk(clk), .async_rst_n({start_src}), .sync_rst_n(run_root));  "
                   "// the die's ONE START synchroniser (die start pin, asynchronous level): the only START false path")
    elif T.get('pin_root_copies'):
        out += _pin_copy_entry_lines(T, ind, src)
    else:
        out.append(f"{ind}{pin_entry_cell(T, 'reset')} u_rst_in (.clk(clk), .d({src}), .q(rst_root_n){pin_entry_ports(T)});  "
                   "// pin register of the SYNCHRONOUS reset input (neighbour's rst_o)")
    if T["entry"] != "sync":
        if T.get('pin_start_copies'):
            out += _pin_copy_entry_lines(T, ind, start_src, 'start')
        else:
            out.append(f"{ind}{pin_entry_cell(T, 'start')} u_run_in (.clk(clk), .d({start_src}), .q(run_root){pin_entry_ports(T)});  "
                       "// pin register of the SYNCHRONOUS START input (neighbour's start_o)")
    nck = consumer_count(T)
    outs = set(range(nck, nck + len(T.get("outs", []))))
    out += [f"{ind}" + ("(* keep = 1 *) " if T.get("local_reset_taps") else "") + f"wire rst_n_t{i};" for i in taps if i not in outs]     # consumer taps (gated / boot)
    if T.get("start_role"):
        out.append(f"{ind}// START role {T['start_role']}" + (
            f": consumer taps = registered RAW wavefront reset (boot before START); start_t{T['start_tap']} = the "
            "local registered START tap (reset AND run) for the declared mission-admission input"
            if T["start_role"] == "bootstrap" else ": consumer taps = registered (reset AND run)") +
            ("; core overrides " + ", ".join(f"t{k}:{v}" for k, v in sorted(T["tap_roles"].items(), key=lambda item: int(item[0]))
                                             if v != T["start_role"]) if any(v != T["start_role"] for v in
                                                                              T["tap_roles"].values()) else ""))
    check_relay_copies(T, {r['name'] for r in physical_reset_relays(T)})
    out.extend(f"{ind}// {m}" for m in relay_copy_notice(T))
    declared = {f"rst_n_t{i}" for i in taps} | {"rst_root_n", "run_root"}
    for r in physical_reset_relays(T):
        if r["q"] not in declared:
            out.append(f"{ind}wire {r['q']};")
            declared.add(r["q"])
        cell = relay_cell(T, r, gated=r["role"] == "gated")
        run = f", .run({r['run']})" if r["role"] == "gated" else ""
        out.append(f"{ind}{cell} {r['name']} (.clk(clk), .d({r['d']}){run}, .q({r['q']}));  "
                   f"// {r['role']} {r['kind']} tap {r['tap']} depth {r['depth']} @ ({r['xy'][0]:.1f}, {r['xy'][1]:.1f})")
        for c in relay_copy_rows(T, r):
            out.append(f"{ind}(* keep = 1 *) wire {c['q']};")
            out.append(f"{ind}(* keep_hierarchy = 1, keep = 1 *) {cell} {c['name']} (.clk(clk), .d({c['d']}){run}, .q({c['q']}));  "
                       f"// copy of {r['name']} (reset.relay_copies, same d / run / depth = same release cycle)")
    for k in range(len(T.get("outs", []))):
        out.append(f"{ind}assign rst_o_{k} = rr_t{nck + k};  // registered reset out (wavefront) at "
                   f"({T['outs'][k][0]:.1f}, {T['outs'][k][1]:.1f})")
        out.append(f"{ind}assign start_o_{k} = rn_rr_t{nck + k};  // registered START out beside rst_o_{k}")
    return out


def leaf_tap(P, tn):
    """the tap whose relay drives the leaf contents' rst_n: nearest the outline centre (halves the leaf reset reach
    vs tap 0 in the SW corner)."""
    w, h = P.types[tn]["outline_um"]
    # optional plan point reset.leaf_um = the planned leaf-logic region (HEAD-SPINE2 10-25: the spine node spo / spr
    # sit under the N face, so the centre tap left their control flops ~1.5 mm from their relay)
    cx, cy = P.types[tn].get("reset", {}).get("leaf_um", (w / 2, h / 2))
    taps = consumer_taps(P, tn)
    return min(range(len(taps)), key=lambda i: (abs(taps[i][1] - cx) + abs(taps[i][2] - cy), i))


TCL_HEAD = """# GENERATED by tools/die_plan/reset_tree.py (OWNER RESET RULE 10-24): FIRM sites of the reset entry stage (root
# synchroniser u_rst_root or synchronous pin register u_rst_in, at the arst_n pin) and of the synchronous reset relays
# u_rrl_<k> (hops <= REACH).  Sourced inside face_flops.tcl (PRE_GLOBAL_PLACE) before reset_taps.tcl; uses its
# ff_put_near / ff_blk / ff_dbu.  Listed in ot_face_flops.txt so face_flops_release.tcl hands them to DPL.
set rtr_n 0; set rtr_miss {}; set rtr_at {}; set rtr_qnets {}; set rtr_qpol {}
set rtr_fh [open $::env(RESULTS_DIR)/ot_face_flops.txt a]
# RTR-SCAN 11-20 (FABLE-FIX-KV-PV-2140): the flops are listed once, not once per relay (kv3_pv_v8: 1,710 rtr_place calls x 579k
# instances kept the 3_3 pre-place hook busy for over 20 min); same candidates, same order
proc rtr_scan {} { global ff_blk rtr_dff; set rtr_dff {}; foreach i [$ff_blk getInsts] { if {[string match "*DFF*" [[$i getMaster] getName]]} { lappend rtr_dff [$i getName] $i } } }
proc rtr_place {key pat x y tag} {
  global ff_blk ff_dbu rtr_n rtr_miss rtr_fh rtr_at rtr_qnets rtr_qpol rtr_dff
  if {![info exists rtr_dff] || ![llength $rtr_dff]} { rtr_scan }
  set hit 0
  foreach {nm i} $rtr_dff {
    if {![string match $pat $nm]} continue
    # RTR-RSCLONE 11-25 (S81-REACH t26): a relay_split clone <flop>__rs<N> keeps its source relay's hierarchy prefix, so
    # *u_rrl_N[./]* also matched it: the reset placer moved the clone back onto the source seat and took its Q net as the
    # relay's. Clones are seated by kit_istations rs_place_all (relay_sites); skip them unless the pattern names one.
    if {[string match {*__rs[0-9]*} $nm] && ![string match {*__rs[0-9]*} $pat]} continue
    # EXPORT-Q-GLOB-1125: the raw-pair export_q flop belongs to its face/pin seat; a relay glob *u_rrl_N[./]* must not drag it to the relay site
    if {[string match "*export_q*" $nm] && ![string match "exp:*" $key]} continue
    if {[info exists ::ot_reset_pair_locs] && [dict exists $::ot_reset_pair_locs $nm]} {
      set got [dict get $::ot_reset_pair_locs $nm]
    } else {
      set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
    }
    if {$got eq ""} { lappend rtr_miss $nm; continue }
    puts $rtr_fh "$nm\\t$tag\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
    dict set rtr_at $key $got
    set qnets {}; set qpols {}
    foreach it [$i getITerms] {
      if {[[$it getMTerm] getIoType] eq "OUTPUT" && [$it getNet] ne "NULL"} {
        lappend qnets [$it getNet]
        # ASAP7 DFFHQN*: the only output is QN = NOT q; a same-polarity copy of q is an odd-inverter copy of QN
        lappend qpols [expr {[string match "QN*" [[$it getMTerm] getName]] ? "qn" : "q"}]
      }
    }
    if {[llength $qnets] == 1} { dict set rtr_qnets $key [lindex $qnets 0]; dict set rtr_qpol $key [lindex $qpols 0] }
    incr rtr_n; incr hit
  }
  if {!$hit} { lappend rtr_miss $pat }
}
# optional relay copy (out relay tap-net copy): absent when synthesis swept it (no loads) -> not a miss
proc rtr_place_opt {key pat x y tag} {
  global rtr_miss
  set m0 [llength $rtr_miss]
  rtr_place $key $pat $x $y $tag
  if {[llength $rtr_miss] == $m0 + 1 && [lindex $rtr_miss end] eq $pat} { set rtr_miss [lrange $rtr_miss 0 end-1] }
}
"""


# RLK-1108 (reset.relay_lockup latch form): rtr_place for the ASAP7 latch cell (DLL / DHL) of a hop lockup latch
LOCKUP_PLACE_TCL = """proc rtr_place_lk {key pat x y tag} {
  global ff_blk ff_dbu rtr_n rtr_miss rtr_fh rtr_at
  set hit 0
  foreach i [$ff_blk getInsts] {
    set nm [$i getName]
    if {![string match $pat $nm]} continue
    # RTR-RSCLONE 11-25 (S81-REACH t26): a relay_split clone <flop>__rs<N> keeps its source relay's hierarchy prefix, so
    # *u_rrl_N[./]* also matched it: the reset placer moved the clone back onto the source seat and took its Q net as the
    # relay's. Clones are seated by kit_istations rs_place_all (relay_sites); skip them unless the pattern names one.
    if {[string match {*__rs[0-9]*} $nm] && ![string match {*__rs[0-9]*} $pat]} continue
    set m [[$i getMaster] getName]
    if {![string match "DLLx*" $m] && ![string match "DHLx*" $m]} continue
    set got [ff_put_near $i [expr {round($x * $ff_dbu)}] [expr {round($y * $ff_dbu)}]]
    if {$got eq ""} { lappend rtr_miss $nm; continue }
    puts $rtr_fh "$nm\\t$tag\\t[expr {[lindex $got 0] / double($ff_dbu)}]\\t[expr {[lindex $got 1] / double($ff_dbu)}]\\t-"
    dict set rtr_at $key $got
    incr rtr_n; incr hit
  }
  if {!$hit} { lappend rtr_miss $pat }
}"""


CORE_RESET_EQ_TCL = """
# Never bypass a core's private reset pipeline: only same-polarity buffer/inverter copies of this partition's
# equal-depth terminal reset relays can be replaced. Other reset sources need an explicit RTL/offset change.
proc rtr_reset_equiv {net parity seen} {
  global rtr_terminal_qnets
  if {$net eq "NULL" || [dict exists $seen [$net getName]]} { return 0 }
  if {[dict exists $rtr_terminal_qnets [$net getName]]} {
    # terminal relay output pin polarity: q (parity 0 = same polarity) or QN (parity 1 = same polarity as q)
    return [expr {$parity == ([dict get $rtr_terminal_qnets [$net getName]] eq "qn" ? 1 : 0)}]
  }
  dict set seen [$net getName] 1
  set drivers {}
  foreach it [$net getITerms] {
    if {[[$it getMTerm] getIoType] eq "OUTPUT"} { lappend drivers [$it getInst] }
  }
  if {[llength $drivers] != 1} { return 0 }
  set i [lindex $drivers 0]; set m [[$i getMaster] getName]
  set inv [string match "INV*" $m]
  if {!$inv && ![string match "BUF*" $m] && ![string match "HB*" $m]} { return 0 }
  set inputs {}
  foreach it [$i getITerms] {
    if {[[$it getMTerm] getIoType] eq "INPUT"} { lappend inputs [$it getNet] }
  }
  if {[llength $inputs] != 1} { return 0 }
  return [rtr_reset_equiv [lindex $inputs 0] [expr {$parity ^ $inv}] $seen]
}
"""


def _core_instance_match(names):
    return " || ".join(f"$n eq {{{x}}} || [string range $n end-[string length {{{x}}}] end] eq {{/{x}}}"
                       f" || [string range $n end-[string length {{{x}}}] end] eq {{.{x}}}" for x in names)


def project_core_paths(text, contents):
    """Project only generated core-target predicates onto authoritative physical identities.

    The full reset-context sidecar retains its root, relays, coordinates, depth
    and connections. A logical target can also match its selected bound path.
    """
    paths = {c['inst']: c['physical_inst'] for c in contents
             if c.get('physical_inst') and c['physical_inst'] != c['inst']}
    if not paths:
        return text
    lines = text.splitlines(keepends=True)
    target = None
    for index, line in enumerate(lines):
        if line.startswith('# Equal-depth reset target for hard core '):
            name = line.strip().split('hard core ', 1)[1]
            target = name.rsplit('.', 1)[0]
        if target not in paths or not line.startswith('foreach i [$ff_blk getInsts]'):
            continue
        old = _core_instance_match([target])
        new = _core_instance_match([target, paths[target]])
        if 'if {' + new + '}' in line:
            continue
        if 'if {' + old + '}' not in line or 'lappend rtr_ci $i' not in line:
            raise ResetError(f'unknown/conflicting reset sidecar target predicate: {target}')
        lines[index] = line.replace('if {' + old + '}', 'if {' + new + '}', 1)
    return ''.join(lines)


def unused_bootstrap_placements(relays, text, module):
    """Physical inventory of final-wrapper BOOT leaves with no RTL consumer.

    Only declaration plus this exact relay's own Q connection is admitted.
    Aliases, output exports, another consumer or an ambiguous cell retain it.
    The RTL/tree/release table is unchanged; synthesis has no physical cell for
    a source-dead leaf, so it must not be a required placement point.
    """
    import hashlib
    clean = re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)
    bodies = re.findall(r"\bmodule\s+" + re.escape(module) + r"\b.*?\bendmodule\b", clean, re.S)
    if len(bodies) != 1:
        raise ResetError('unused BOOT inventory requires one exact final wrapper module')
    body = bodies[0]
    rows = []
    for relay in relays:
        if relay.get('role') != 'bootstrap_transport' or not relay['name'].endswith('_b'):
            continue
        name, q = relay['name'], relay['q']
        if not re.fullmatch(r'rst_boot_t[0-9]+', q):
            continue
        cells = re.findall(r'\bot_dp_rrelay\s+' + re.escape(name) + r'\s*\(([^;]+)\);', body)
        pins = dict(re.findall(r'\.(\w+)\(\s*([^()]+?)\s*\)', cells[0])) if len(cells) == 1 else {}
        count = len(re.findall(r'\b' + re.escape(q) + r'\b', body))
        declaration = len(re.findall(r'\bwire\s+' + re.escape(q) + r'\s*;', body)) == 1
        dead = (len(cells) == 1 and pins == dict(clk='clk', d=relay['d'], q=q)
                and declaration and count == 2)
        rows.append(dict(instance=name, q=q, d=relay['d'], occurrences=count,
                         exact_declaration=declaration, source_dead=dead))
    return dict(schema='opentallas.reset_source_live_inventory.v1', module=module,
                wrapper_sha256=hashlib.sha256(text.encode()).hexdigest(), leaves=rows,
                omitted=[x['instance'] for x in rows if x['source_dead']],
                method='exact source declaration + own Q only; every consumer/alias/export retains placement')


def tcl_text(T, native_paths=None, native_nodes=None, native_sites=None, unused_bootstrap=()):
    if unused_bootstrap and (native_paths is not None or native_nodes is not None or native_sites is not None):
        raise ResetError("source-live omission cannot change a captured native reset contract")
    if native_paths is not None and (T.get("outs") or T.get("core_resets")) and native_nodes is None:
        raise ResetError("native reset exports require verified physical nodes; no implicit output/core rewiring")
    if native_nodes is not None and native_paths is None:
        raise ResetError("native reset placement nodes require exact verified hierarchy paths")
    ent = "u_rst_root" if T["entry"] == "sync" else "u_rst_in"
    root_xy = (native_sites or {}).get(ent, T['root'])
    t = [TCL_HEAD.replace("REACH", f"{T['reach_um']:g} um"),
         f"rtr_place rst_root_n {{*{ent}[./]*}} {root_xy[0]:.3f} {root_xy[1]:.3f} rentry"]
    rel = [dict(r, dlab=r.get("dlab", r["d"])) for r in physical_reset_relays(T)]
    for c in pin_root_copies(T)[1:]:
        x, y = (native_sites or {}).get(c['name'], c['xy'])
        t.append(f"rtr_place {c['q']} {{*{c['name']}[./]*}} {x:.3f} {y:.3f} rentry_copy")
    for c in pin_start_copies(T)[1:]:
        x, y = (native_sites or {}).get(c['name'], c['xy'])
        t.append(f"rtr_place {c['q']} {{*{c['name']}[./]*}} {x:.3f} {y:.3f} sentry_copy")
    omitted = set(unused_bootstrap)
    eligible = {r['name'] for r in rel if r.get('role') == 'bootstrap_transport' and r['name'].endswith('_b')}
    if omitted - eligible:
        raise ResetError('unused physical inventory can omit only audited BOOT leaves')
    if omitted:
        rel = [r for r in rel if r['name'] not in omitted]
        t.append('puts {OT_RESET_SOURCE_DEAD_BOOTSTRAP ' + str(len(omitted)) + ' leaves: ' + ' '.join(sorted(omitted)) + '}')
    if T.get("relay_driver"):
        specs = []
        if T["entry"] != "sync":
            specs.append(("*u_rst_in[./]*", "", *T["root"]))
            if T.get("start"):
                specs.append(("*u_run_in[./]*", "", *T["start_in"]))
        for r in rel:
            driver = (f"*{r['name']}[./]u_drive" if relay_cell(T, r, gated=r.get("role") == "gated").endswith("_drive") else "")
            specs.append((f"*{r['name']}[./]*", driver, *r["xy"]))
        # The physical pair allocator reserves a legal joint footprint and keeps
        # both cells FIRM. Ordinary pin/station cells retain their usual release.
        spec_text = " ".join("{" + f"{{{f}}} {{{d}}} {x:.6f} {y:.6f}" + "}" for f,d,x,y in specs)
        boxes = " ".join("{" + " ".join(str(x) for x in b) + "}" for b in T.get("relay_pair_boxes", []))
        pair_call = ["source /work/reset_pair_place.tcl",
                     f"ot_reset_pair_place [ord::get_db_block] {{{spec_text}}} {{{boxes}}} 8.0",
                     "set rtr_pf [open $::env(RESULTS_DIR)/ot_reset_pair_fixed.txt w]",
                     "foreach n [dict keys $::ot_reset_pair_locs] { puts $rtr_pf $n }", "close $rtr_pf"]
        t[1:1] = pair_call
        t += ["dict for {n xy} $::ot_reset_pair_locs {",
              "  set i [$ff_blk findInst $n]",
              "  if {![string match {BUF*} [[$i getMaster] getName]]} continue",
              '  puts $rtr_fh "$n\\treset_driver\\t[expr {[lindex $xy 0]/double($ff_dbu)}]\\t[expr {[lindex $xy 1]/double($ff_dbu)}]\\t-"',
              "}"]
    if T.get("start"):
        rent = "u_run_root" if T["entry"] == "sync" else "u_run_in"
        run_xy = (native_sites or {}).get(rent, T['start_in'])
        t.append(f"rtr_place run_root {{*{rent}[./]*}} {run_xy[0]:.3f} {run_xy[1]:.3f} sentry")
    oq = out_relays(T)
    for r in (native_nodes if native_nodes is not None else rel):
        place = "rtr_place_opt" if r.get("optional") else "rtr_place"
        rxy = (T.get("relay_seats") or {}).get(r["name"], r["xy"])
        t.append(f"{place} {r['q']} {{*{r['name']}[./]*}} {rxy[0]:.3f} {rxy[1]:.3f} rrl:{r['kind']}{r['depth']}")
        seat = (T.get("export_seats") or {}).get(r["name"])
        if seat and native_nodes is None:
            # EXPORT-SEAT-1125: only the export_q flop of the raw pair moves to its seat near the port (same D, same cycle)
            t.append(f"rtr_place exp:{seat[2]} {{*{r['name']}[./]export_q*}} {seat[0]:.3f} {seat[1]:.3f} rexp:{seat[2]}")
        if native_nodes is None and r["q"] in oq:
            # the out relay's tap-net copy (rtl_lines): placed beside it when synthesis kept it (it has loads)
            t.append(f"rtr_place_opt {r['q']}:copy {{*{r['name']}_t[./]*}} {r['xy'][0]:.3f} {r['xy'][1]:.3f} "
                     f"rrl:{r['kind']}{r['depth']}c")
    lkh = lockup_hops(T)
    if lkh:
        # RLK-1108 latch form: each hop lockup latch FIRM at the midpoint of its two relay sites (planned, or the
        # verified native sites of a bound tree; gen_phys.install_bound_native_reset records the latch hierarchy)
        if (native_paths is None) != (native_nodes is None):
            raise ResetError("reset.relay_lockup latch form on a native contract needs both exact paths and nodes")
        xy = {r["q"]: r["xy"] for r in T["relays"]}
        cap = {r["name"]: r["xy"] for r in T["relays"]}
        if native_nodes is not None:
            byname = {r["name"]: r for r in native_nodes}
            for r in T["relays"]:
                if r["name"] in byname:
                    xy[r["q"]] = cap[r["name"]] = byname[r["name"]]["xy"]
            missing = [lockup_latch_names(r["name"])[0] for r in lkh if lockup_latch_names(r["name"])[0] not in native_paths]
            if missing:
                raise ResetError(f"native reset latch form: hop latches without a verified hierarchy {missing[:5]}")
        t.append(LOCKUP_PLACE_TCL)
        for r in lkh:
            li, lq = lockup_latch_names(r["name"])
            (x0, y0), (x1, y1) = xy[r["d"]], cap[r["name"]]
            t.append(f"rtr_place_lk {lq} {{*{li}[./]*}} {(x0 + x1) / 2:.3f} {(y0 + y1) / 2:.3f} rlk:{r['kind']}{r['depth']}")
    if T.get("core_resets") and native_nodes is None:
        terminals = " ".join(r["q"] for r in T["relays"] if r["depth"] == T["depth"])
        t += ["set rtr_terminal_qnets {}", f"foreach key {{{terminals}}} {{",
              "  if {[dict exists $rtr_qnets $key]} { dict set rtr_terminal_qnets [[dict get $rtr_qnets $key] getName] [dict get $rtr_qpol $key] }",
              "}", CORE_RESET_EQ_TCL]
    for c in (T.get("core_resets", []) if native_nodes is None else []):
        q = f"rst_n_t{c['tap']}"
        inst, pin = c["inst"], c["pin"]
        # ODB getName escapes brackets (u_core.u.g_pp\\[0\\].u_pair); match on the plain Verilog form (hd_lep0N).
        # A flat plan core with no physical_inst stays u_bound.<inst> in ODB (QC u_t32, MY tile with no lef in the plan):
        # "." is a hierarchy separator too, and the exactly-one check below still rejects an ambiguous name.
        names = [inst] + ([c["physical_inst"]] if c.get("physical_inst") else [])
        match = _core_instance_match(names)
        t += [f"# Equal-depth reset target for hard core {inst}.{pin}",
              "set rtr_cn {}; set rtr_ci {}",
              f"foreach n [$ff_blk getNets] {{ if {{[regexp {{(^|[/.]){q}$}} [$n getName]]}} {{ lappend rtr_cn $n }} }}",
              f"foreach i [$ff_blk getInsts] {{ set n [string map {{\\\\[ [ \\\\] ]}} [$i getName]]; if {{{match}}} {{ lappend rtr_ci $i }} }}",
              f"if {{[llength $rtr_cn] != 1 || [llength $rtr_ci] != 1}} {{ error {{OT_RESET_CORE unresolved {inst}.{pin} or {q}}} }}",
              f"set rtr_it [[lindex $rtr_ci 0] findITerm {{{pin}}}]",
              f"if {{$rtr_it eq \"NULL\"}} {{ error {{OT_RESET_CORE missing {inst}.{pin}}} }}",
              # CLASS RESET-CORE 11-03 (DIE-S81-51): a core reset that is not an equal-depth relay copy (an RTL
              # private pipeline, a frame reset-forest leaf or a lane-carried reset bit) keeps its RTL driver and
              # latency: no rewire, recorded in ot_reset_core_kept.txt.  Only equal-depth copies are re-targeted.
              f"if {{![rtr_reset_equiv [$rtr_it getNet] 0 {{}}]}} {{",
              f"  puts {{OT_RESET_CORE_KEPT {inst}.{pin}: RTL reset kept (not an equal-depth relay copy; RTL latency preserved)}}",
              f"  set rtr_kf [open $::env(RESULTS_DIR)/ot_reset_core_kept.txt a]; puts $rtr_kf {{{inst}.{pin}}}; close $rtr_kf",
              "} else {",
              "  $rtr_it disconnect; $rtr_it connect [lindex $rtr_cn 0]",
              f"  dict set rtr_at core:{c['tap']} [list [expr {{round({c['pin_um'][0]:.5f} * $ff_dbu)}}] [expr {{round({c['pin_um'][1]:.5f} * $ff_dbu)}}]]",
              f"  puts {{OT_RESET_CORE {inst}.{pin} <- {q} depth {T['depth']}}}",
              "}"]
    edges = " ".join(f"{r['q']} {r['d']}" for r in (native_nodes if native_nodes is not None else rel))
    if native_nodes is None:
        edges += " " + " ".join(f"core:{c['tap']} rst_n_t{c['tap']}" for c in T.get("core_resets", []))
    else:
        edges += " " + " ".join(f"{r['q']} {r['run']}" for r in native_nodes if r.get('run'))
        t.append("# NATIVE RESET: core connections remain exactly as bound; no core rewiring or claimed core-hop check.")
    if T.get('pin_entry_delay'):
        import pin_entry_delay as D
        t.append(D.placement_tcl(T))
    t += ["close $rtr_fh",
          "# placed hop check (driver relay -> relay, Manhattan between placed sites)",
          f"set rtr_hmax 0; set rtr_hbad 0; set rtr_lim [expr {{{T['reach_um']:g} * $ff_dbu}}]",
          f"foreach {{q d}} {{{edges}}} {{",
          "  if {![dict exists $rtr_at $q] || ![dict exists $rtr_at $d]} continue",
          "  lassign [dict get $rtr_at $q] x1 y1; lassign [dict get $rtr_at $d] x0 y0",
          "  set h [expr {abs($x1 - $x0) + abs($y1 - $y0)}]",
          "  if {$h > $rtr_hmax} { set rtr_hmax $h }",
          "  if {$h > $rtr_lim} { incr rtr_hbad }",
          "}",
          "set rtr_v [expr {($rtr_hbad || [llength $rtr_miss]) ? \"FAIL\" : \"PASS\"}]",
          f"puts \"OT_RESET_TREE entry {T['entry']} depth {T['depth']} ({T['n_tree']} tree + {T['n_pad']} pad relays, "
          f"planned max hop {T['max_hop_um']} um): placed $rtr_n flops FIRM, placed max hop "
          "[format %.1f [expr {$rtr_hmax / double($ff_dbu)}]] um, $rtr_hbad hops > "
          f"{T['reach_um']:g} um: $rtr_v (missing: [llength $rtr_miss] $rtr_miss)\""]
    text = "\n".join(t) + "\n"
    if native_paths is not None:
        for name, path in native_paths.items():
            exact = "[./]".join(path.split(".")) + "[./]*"
            text = text.replace("*" + name + "[./]*", exact)
        if re.search(r"^rtr_place(?:_opt|_lk)?\s+\S+\s+\{\*", text, re.M):
            raise ResetError("native reset placement contains an unverified wildcard instance")
    return text


def summary(T):
    return dict(entry=T["entry"], depth=T["depth"], own_depth=T["own_depth"], relays=len(T["relays"]),
                tree_relays=T["n_tree"], pad_relays=T["n_pad"], max_hop_um=T["max_hop_um"], reach_um=T["reach_um"],
                root_um=[round(v, 3) for v in T["root"]], sync_stages=T["sync_stages"],
                entry_stages=entry_stages(T), release_clocks=release_clocks(T), outs=len(T.get("outs", [])),
                note="OWNER DECISION 13: one root synchroniser per die + neighbour wavefront (registered reset in / out "
                     "per partition, relays <= reach, equal depth inside the partition)" if T.get("outs") is not None
                else "OWNER RESET RULE 10-24: one root synchroniser per die region + equal-depth synchronous relays") | (
                    dict(pin_entry_fall=True, pin_entry_added_flops=T['pin_entry_added_flops'],
                         pin_entry_added_whole_cycles=0, pin_entry_count_window='measured J=1 required')
                    if T.get('pin_entry_fall') else {}) | __import__('pin_entry_delay').summary(T) | __import__('pin_entry_phase').summary(T)


# ----------------------------------------------------------------------------------------------- G0
def check(P):
    """(errors, warnings, info) of the reset rule for a plan (check.py G0)."""
    errs, warns = [], []
    _pe, _pw = pad_spread_check(P)
    errs += _pe
    warns += _pw
    if wavefront(P):
        try:
            errs += check_pad(P)
            errs += check_hold(P)
            for tn, t in sorted(P.types.items()):
                if t.get("hard") or not any(p["type"] == tn for p in P.parts.values()):
                    continue
                T = for_type(P, tn)
                errs += [f"type {tn}: reset tree: {e}" for e in verify(T)]
            W = wf_plan(P)
            import head_native_release as _HNR
            _nr = _HNR.status(W.get('release_qualification'))
            if W.get('release_qualification', {}).get('verdict') == 'PENDING':
                errs.append('reset wavefront: FULL native release qualification PENDING: ' +
                            str(W['release_qualification']['native_targets']))
            elif not _nr['counts_as_pass']:       # P-FALSE-GREEN-1126: an unknown verdict is never a pass
                errs.append(f"reset wavefront: native release verdict {W['release_qualification'].get('verdict')!r} is not one of "
                            f"{_HNR.NATIVE_RELEASE_PASSING} or PENDING")
            elif _nr['verdict'] == _HNR.VERDICT_QUALIFIED:
                warns.append("NATIVE-RELEASE QUALIFIED_CONDITIONAL (counts as G0 PASS, only under: " + ", ".join(_nr['conditions'])
                             + "): native PHY reset conditionally qualified in recovered-clock edges; no finite core-cycle deadline while PMA clock is stopped; no CDC or clock-period exception")
            if W["long_hops"] or W["unreachable"]:
                errs.append(f"reset wavefront: {len(W['long_hops'])} partitions have no neighbour rst_o within "
                            f"{hop_um(P):g} um of their reset IN pin (attached to the nearest, hop um): "
                            f"{[(a, c) for a, _b, c in W['long_hops'][:12]]}; move the IN pin (hard types: "
                            "partition_types[T].reset.tap_um on the face toward a neighbour) or the floorplan")
            info = {k: v for k, v in W.items() if k not in ("parts",)}
        except ResetError as e:
            errs.append(str(e))
            info = None
        return errs, warns, info
    if pipelined(P):
        warns.append("reset.release 'pipelined' (equal depth through a die relay tree) is superseded by OWNER DECISION "
                     "13 (2026-10-24): use 'wavefront'")
    if not pipelined(P):
        warns.append("reset.release is not 'wavefront': per-partition asynchronous synchronisers do not meet the OWNER "
                     "RESET RULE 2026-10-24 / DECISION 13 (tools/die_plan/reset_tree.py)")
        return errs, warns, None
    try:
        K = part_depth(P)
        for tn, t in sorted(P.types.items()):
            if t.get("hard"):
                continue
            T = for_type(P, tn)
            errs += [f"type {tn}: reset tree: {e}" for e in verify(T)]
        info = die_summary(P)
        for r in info["regions"]:
            if r["max_hop_um"] > relay_um(P) + 1e-6:
                errs.append(f"region {r['region']}: die reset hop {r['max_hop_um']} um > {relay_um(P):g}")
        info["part_depth_K"] = K
    except ResetError as e:
        errs.append(str(e))
        info = None
    return errs, warns, info


def render(P, tn, png):
    """review picture of a type's reset tree (review-before-route): outline, hard cores / macro leaves, clock taps, the
    arst_n entry, relays coloured by depth, driver -> relay edges (straight lines; the wire takes an L)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    T = for_type(P, tn)
    t = P.types[tn]
    w, h = t["outline_um"]
    fig, ax = plt.subplots(figsize=(8, 8 * h / max(w, 1e-9) if w else 8))
    ax.add_patch(Rectangle((0, 0), w, h, fill=False, lw=1.5, ec="k"))
    for a, b, c, d in blockages(t):
        ax.add_patch(Rectangle((a, b), c - a, d - b, fc="#ddd", ec="#999", lw=0.5))
    xy = {r["q"]: r["xy"] for r in T["relays"]}
    xy["rst_root_n"] = T["root"]
    cm = plt.get_cmap("viridis")
    for r in T["relays"]:
        (x0, y0), (x1, y1) = xy[r["d"]], r["xy"]
        ax.plot([x0, x1], [y0, y1], "-", color="#c33" if RT_hop(x0, y0, x1, y1) > T["reach_um"] else "#888", lw=0.6)
    for r in T["relays"]:
        ax.plot(*r["xy"], "o", ms=3 if r["kind"] == "pad" else 5, color=cm(r["depth"] / max(1, T["depth"])))
    for i, (_, x, y) in enumerate(consumer_taps(P, tn)):
        ax.plot(x, y, "+", color="b", ms=7)
    ax.plot(*T["root"], "s", color="r", ms=9)
    ax.set_title(f"{tn}: reset entry {T['entry']} (red square) -> depth {T['depth']} to {len(T['taps'])} taps (+), "
                 f"{T['n_tree']} tree + {T['n_pad']} pad relays, max hop {T['max_hop_um']} um", fontsize=8)
    ax.set_xlim(-0.02 * w, 1.02 * w)
    ax.set_ylim(-0.02 * h, 1.02 * h)
    ax.set_aspect("equal")
    fig.savefig(png, dpi=130, bbox_inches="tight")
    plt.close(fig)
    return png


def RT_hop(x0, y0, x1, y1):
    return abs(x1 - x0) + abs(y1 - y0)


def main(argv):
    if len(argv) >= 3 and argv[0] == "render":
        P = S.Plan(json.load(open(argv[1])), argv[1])
        if "--release" in argv:
            P.reset["release"] = argv[argv.index("--release") + 1]
        out = argv[argv.index("--png") + 1] if "--png" in argv else f"reset_tree_{argv[2]}.png"
        print(render(P, argv[2], out))
        return 0
    if len(argv) < 2 or argv[0] not in ("type", "die", "all", "offsets"):
        raise SystemExit(__doc__)
    P = S.Plan(json.load(open(argv[1])), argv[1])
    if "--release" in argv:             # what-if: price a plan that has not switched yet
        P.reset["release"] = argv[argv.index("--release") + 1]
    if argv[0] == "type":
        print(json.dumps(dict(type=argv[2], **summary(for_type(P, argv[2])))))
    elif argv[0] == "offsets":
        if not wavefront(P):
            raise SystemExit("offsets: the plan is not reset.release 'wavefront' (add --release wavefront to price it)")
        js = json.dumps(wf_plan(P), indent=1)
        if "--out" in argv:
            Path(argv[argv.index("--out") + 1]).write_text(js + "\n")
        print(js)
    elif argv[0] == "die":
        s = die_summary(P)
        js = json.dumps(s, indent=1)
        if "--out" in argv:
            Path(argv[argv.index("--out") + 1]).write_text(js + "\n")
        print(js)
    else:
        e, w, info = check(P)
        print(json.dumps(dict(errors=e, warnings=w, die=info), indent=1))
        return 1 if e else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))


def prewarm_note(st):
    """-> the tail of a prewarm log line: the most workers at a time, the largest private memory measured in one, and died=N
    (workers that ended without a result, for example killed at a memory limit: the parent solves those types on demand)"""
    if "died" not in st:
        return ""
    return f" (at most {st['peak_jobs']} at a time, {st['worker_gb']} GB per worker, died={st['died']})"
