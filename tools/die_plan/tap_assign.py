#!/usr/bin/env python3
"""tap_assign.py -- T3 placement-driven clock tap assignment (TOOL-TAPASSIGN 11-28, FABLE-TOOLING item 3).  Default OFF: no flow calls it.

Why: clock_taps.tcl hangs every sink on its NEAREST plan tap and then moves sinks only to a tap with room within OT_TAP_REASSIGN_UM, so a
type whose plan taps were sited for another placement keeps a huge tree on one port (S81 leaf t27: 8,988 sinks on one tap; kv_leaf t3 4,485)
and the plan-row cure (tap_derive / added_taps from placed sink bins) is re-derived at every cut from bins that go stale.  T3 instead offers
a DENSE CANDIDATE GRID of tap sites, each clear of the macros by construction, and decides after placement which candidates are used and
which sinks hang on each:

  1. atoms: register pairs (launch -> capture within the dump's walk depth) closer than --pair-um are united (union-find, at most --atom-max
     sinks per atom), so a short pair is never cut across two trees (cross-tap hold / setup, C-XTAP-HOLD / C-XTAP-SETUP);
  2. (--method agglo, default) pair-graph agglomeration: clusters joined by the most launch->capture pairs merge first (heavy-edge
     coarsening) while the union stays <= --hi sinks (default 0.93 * --cap) and its sink box W+H <= --span, then geometric merges of
     neighbours with room, then clusters under --min-keep-frac * --target dissolve atom by atom into neighbours (pair partners first);
     each cluster takes the nearest free candidate within --reach of its median (else a used one it fits, else, with --fill-holes and
     --pitch > 0, a legal new site 'hole_<k>' at its median).  Regions are contiguous and long pairs stay inside one tree, which cuts
     cross-tap ENDPOINTS (each cross-tap path pays the tap window).  Measured on c085: S81 leaf t27 endpoints 11,318 (as built) ->
     10,488, kv_leaf t3 23,353 -> 20,765, with 0 taps over cap / span;
     (--method nearest) capacitated nearest assignment: every (atom, candidate within --reach) pair, nearest first, globally; an atom joins a tap while the tap
     stays <= --target sinks and its sink box W+H <= --span (the OT_TAP_SPAN metric, as clock_taps.tcl / tap_cohort_assign --as-built
     measure it), then a second pass up to --cap; an atom with no such tap is UNASSIGNED (a grid hole: hole_sites names a legal site for it,
     --fill-holes adds them and re-assigns);
  3. a tap left with < --min-sinks sinks moves whole onto used neighbours within reach when they can take it (fewer, fuller trees); new
     (non-port) candidates cost --new-penalty um extra, so existing ports fill first; then --pair-rounds of pair-majority moves (an atom
     joins the tap holding most of its pair partners when cap / span / reach allow); an atom still unplaced goes to the nearest tap
     with room ignoring span (FALLBACK, counted: the verdict fails on it, the kit still gets a complete assignment);
  4. unused candidates stay unloaded;
  5. (TOOL-TAPASSIGN 11-29, COORD: latency-aware assignment) predicted tap INSERTION is balanced, not only load.  Measured on S81 leaf
     t27 (c085, private A/B kits 1129080231 / 1129133738, post-CTS placement RC, TT): the tap's sink count alone explains a third of
     its insertion (R2 0.33), its sink box W+H most of the rest.  Model (LAT_MODEL, 128 taps of both arms, least squares):
         insertion_ps = 1.0 + 21.02 * ln(sinks) + 0.4542 * (W+H um)        rms 60.5 ps, leave-one-out rms 63.0 ps, R2 0.67
     (insertion = mean sink arrival of the tap after the in-tap subtree balance and before the tap pad; W+H = the sink region CTS
     built the tree on).  lat_balance() then lowers the cost  sum over taps of sinks * max(0, |insertion - centre| - window/2)
     + --lat-xpair-ps per added cross-tap pair + a fixed cost per loaded tap under --min-sinks:  a LATE tap sheds a strip of its sink
     box to neighbours (box and load shrink), an EARLY or under-minimum tap pulls the nearest atoms of its neighbours or dissolves into
     them; cap / span / reach hold for every move and a receiver never ends later than its donor was.  centre = the sink-weighted
     median prediction.  --lat-rounds 0 turns the pass off (the 11-28 assignment, byte for byte).
     --lat-targets OUT.tsv writes, per loaded tap, the predicted insertion and the delay to ADD to reach the common target
     (--lat-target-ps, default the latest predicted tap): the pad that tap_balance.tcl / subtree_balance.tcl (OT_STB_PORT_OFFSETS)
     would insert.  OpenROAD CTS takes no per-tree insertion target; our flow equalises taps by measured pads after CTS, pad-only, so a
     tap predicted LATER than the target cannot be met in the kit (row note LATE) and has to shrink here.  --lat-sdc OUT.sdc (with
     --lat-sdc-base KIT/constraint.sdc) writes the same deltas as die-side per-port source latency lines
     (`set_clock_latency -source -early/-late -clock clk <base + delta> [get_ports {p}]`, plus OUT.sdc.lint.json tap_offset_ps for the
     kit sdc_lint.json): a DIE contract (the die clock has to deliver it), never to be combined with the in-kit pad of the same delta.
ACCEPTANCE GATE (COORD 11-29, hard pre-launch check): fallback sinks > 0, taps under --min-sinks > 0, taps over --cap > 0, taps over
--span > 0 or unassigned sinks > 0 print `TAP_ASSIGN ACCEPT FAIL: ...` and exit 3.  --waive CHECK=REASON (CHECK one of fallback
under_min over_cap over_span unassigned; REASON >= 4 characters, recorded in the JSON) waives one check: `TAP_ASSIGN ACCEPT WAIVED`, exit 0.
tap_assign_apply.tcl refuses to apply an ACCEPT FAIL assignment (the stage errors) unless OT_TAP_ASSIGN=force.
The gate judges the configuration it was run with, and the kit applies with the plan's own ports only (--pitch 0, no hole fill): an
offline run on a candidate grid can pass where the kit fails (HEAD hd_lep0N_w: fallback 20 offline with --fill-holes, 579 in the
kit).  --kit sets the in-kit configuration (pitch 0, hole fill off; the kit's apply passes it), and the ACCEPT line names the
configuration judged: only a `config in-kit` line is the pre-launch check.
ONE SINK SET (COORD 11-29): --kit takes only a dump written at the clock_taps hook (`X stage hook`: the kit's own
RESULTS_DIR/tap_assign_dump.tsv, or tap_assign_dump.sh, which replays clock_taps.tcl on the placed ODB up to the hook), so the
offline verdict and the kit's come from the same sinks.  Any other dump is refused (exit 4); --assume-hook REASON accepts a kit
dump written before the stage line existed.  Without --kit the ACCEPT line names the dump stage.
LOAD-SCALED SPAN (COORD 11-29, default): the span bound of a tap shrinks with its load, so every tap's PREDICTED insertion is
the same: span(n) = (L* - c0 - ln_n * ln n) / wh  with  L* = lat_ps(--target, --span-heavy), clamped to [0.75 * --span-heavy,
--span].  A tap at --target sinks gets --span-heavy um W+H (default 120), lighter taps more, up to the flat --span.  QC tt_ctlm B5
showed why: with a flat 300 um span the assignment merged heavy taps to about 190 um W+H (A: about 105) and they launched 35-60 ps
late (0.45 ps/um).  Every cap/span check, the over_span count and the span guard (--span-limits OUT.tsv: tap, limit um at its
assigned load) use span(n).  --span-heavy 0 = the flat span (the 11-29 assignment), the DEFAULT: measured on the QC tt_ctlm hook
dump (39,051 sinks, 70 plan ports, cap 1000, target 850) the plan ports cannot hold load-scaled boxes once pair chains are kept:
fallback 56 flat / 12,694 at 120 um / 7,576 at 160 um (nearest method 6,621 / 2,006), and the fallback ignores the span, so the
heavy boxes end no tighter than flat.  Opt in per kit with OT_TAP_ASSIGN_SPAN_HEAVY_UM; the default needs denser plan ports.
MERGE COST (opt-in: --lat-ref-box 110 / OT_TAP_ASSIGN_LAT_REF_BOX_UM; default off, OWNER 11-29): load-scaled span is a hard bound the plan ports cannot hold; the cost is the same curve made soft.
Reference Lref = lat_ps(--target, --lat-ref-box): a tap at the target load on an Arm-A-like box (110 um W+H when opted in; QC tt_ctlm as
built about 105).  The excess of a tap is  sinks * max(0, lat_ps(sinks, W+H) - Lref)  (sink ps): zero under the equal-insertion
curve, growing 0.45 ps per um and sink beyond it.  A merge or move may add excess only when the cross-tap pairs it joins pay for
it at --lat-xpair-ps per pair (the exchange rate of the latency balance):
  agglomerate   phase E and G: union excess - the two parts' excess <= xpair * pairs between them (a geometric merge joins no pair:
                it happens only where it adds no excess);
  absorb_small  a cluster under --min-sinks is dissolved as before (cheapest receiver first); a larger one under the keep size only
                when its pair partners pay;
  siting        a cluster with no free port joins the used port where (added excess - xpair * its pairs there) is least;
  refine_pairs  an atom follows its partners only when the pairs gained pay the excess the move adds;
  rescue        cheapest receiver within reach (same score) instead of most partners;
  lat_balance   the excess is part of each tap's cost, so a tap over Lref sheds box strips while that pays.
--lat-ref-box 0 = no merge cost (the assignment before it).  Hard bounds (cap, span flat or load-scaled, reach) are unchanged.
The cost and --span-heavy are two forms of one curve: with --span-heavy > 0 the cost is off unless --lat-ref-box is given too (both
at once left clusters no port could take on the 16-port test field: fallback 53 of 1,600 against 0 with either alone).
Measured, --kit dry run on the two calibration hook dumps, cost off -> on (110 um, 60 ps), as-built A in brackets:
  QC tt_ctlm (39,051 sinks, cap 1000)   sink-weighted predicted insertion p50 268 -> 225, p90 277 -> 254, max 281 -> 261 ps [191 / 224 / 246];
                                        heavy-tap (>= 0.7 target) box median 284 -> 207 um [119]; cross-tap endpoints 9,615 -> 11,295 [20,835];
                                        fallback 56 -> 61, over_span 0, over_cap 0
  S81 t27 (26,029 sinks, cap 1500)      p50 270 -> 237, p90 290 -> 274, max 291 -> 278 ps [258 / 329 / 355]; heavy taps 9 -> 3;
                                        endpoints 10,388 -> 12,259 [18,989]; fallback 25 -> 18, over_span 0, over_cap 0
The span-keeping fallback alone takes over_span 3 (QC) and 6 (t27) to 0.
FALLBACK keeps the span: a left-over atom goes to the nearest tap with room whose sink box, with it, stays within the span (flat
or load-scaled; reach is what it gives up).  Only when no tap anywhere can take it that way does it go to the nearest tap with
room, and those sinks are counted apart (fallback_overspan).
RESCUE: an atom whose cluster got no tap goes, before the fallback, to a tap within --reach that keeps --cap and --span (pair
partners first, then nearest); only what is left falls back.  QC tt_ctlm in-kit: every one of its 402 fallback sinks had a plan
port within reach (median 25 um): whole clusters had been left over because the ports were taken, never tried atom by atom.

  tap_assign.py report DUMP.tsv [--pitch 150] [--target 1000] [--cap 1500] [--span 300] [--span-heavy 120] [--span-limits OUT.tsv] [--reach 200] [--pair-um 60] [--atom-max 64]
                [--clear 8.64] [--min-sinks 100] [--fill-holes] [--fill-rounds 4] [--atom-span-frac 0.67] [--json OUT] [--assign OUT.tsv] [--grid OUT.json]
                [--lat-ref-box 0] [--lat-rounds 400] [--lat-window-ps 40] [--lat-xpair-ps 60] [--lat-model M.json] [--lat-targets OUT.tsv] [--lat-target-ps T]
                [--lat-sdc OUT.sdc --lat-sdc-base constraint.sdc] [--waive CHECK=REASON ...]
DUMP is tap_assign_dump.tcl / tap_assign_apply.tcl output (D/M/T/S/P/G/F lines).  --pitch 0 = no new candidates (the kit's own ports only:
the in-kit apply path, where the dense grid is already in the plan as clock.added_taps).  G cohorts stay whole; F cohorts keep their tap.  When the S lines were dumped after the kit's own clock_taps.tcl split, Arm A
(the current construct) is read from them as built; otherwise Arm A is the nearest-plan-tap model.  Report only: exit 0 when Arm B passes
the acceptance gate (or every failed check is waived), 3 on ACCEPT FAIL, 4 on an unusable dump.  --assign writes `inst<TAB>tap` (tap = an existing port name, or
cand_<i> for a new candidate); --grid writes the candidate grid {name, xy, existing} for the die clock owners.
"""
import argparse
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

SPAN_HEAVY_UM = 0.0    # load-scaled span: OFF by default (QC tt_ctlm plan ports only: 120 um -> fallback 12,694 sinks, module text)
LAT_REF_BOX_UM = 110.0  # merge cost reference box when opted in: sink box W+H of a tap at --target sinks (default is 0 = no merge cost; MERGE COST)
STEP_UM = 2.16          # tap lattice (schema.TAP_STEP_UM)
CLEAR_UM = 8.64         # schema.TAP_CLEAR_UM
# per-tap insertion model (see the module text, item 5): ps = c0 + ln_n * ln(sinks) + wh * (sink box W+H um)
LAT_MODEL = dict(c0=1.0, ln_n=21.02, wh=0.4542, rms_ps=60.5, loo_rms_ps=63.0, r2=0.67, taps=128,
                 basis="S81 ot_s81sl_leaf__t27 c085ccb76d private kits 1129080231 (40 taps) + 1129133738 (88 taps), post-CTS placement RC TT: "
                       "tap mean sink arrival after the in-tap balance, before the tap pad (OT_TAP_BALANCE it0); sinks and W+H as CTS saw them")
GATE_CHECKS = ("fallback", "under_min", "over_cap", "over_span", "unassigned")
EXIT_ACCEPT_FAIL = 3


def read_dump(path):
    d = dict(die=None, macros=[], taps={}, sinks=[], pairs=[], groups={}, fixed={})
    for ln in Path(path).read_text().splitlines():
        p = ln.split("\t")
        k = p[0]
        if k == "D" and len(p) >= 5:
            d["die"] = tuple(float(v) for v in p[1:5])
        elif k == "M" and len(p) >= 7:
            d["macros"].append((p[1], tuple(float(v) for v in p[3:7])))
        elif k == "T" and len(p) >= 4:
            d["taps"][p[1]] = (float(p[2]), float(p[3]))
        elif k == "S" and len(p) >= 6:
            d["sinks"].append((p[1], float(p[3]), float(p[4]), p[5]))
        elif k == "P" and len(p) >= 3:
            d["pairs"].append((p[1], p[2]))
        elif k == "A" and len(p) >= 2:
            d["split"] = p[1]
        elif k == "X" and len(p) >= 3:
            d.setdefault("meta", {})[p[1]] = p[2]
        elif k == "G" and len(p) >= 3:
            d["groups"][p[1]] = p[2]
        elif k == "F" and len(p) >= 3:
            d["fixed"][p[1]] = p[2]
    return d


def box_wh(pts):
    if not pts:
        return 0.0
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (max(xs) - min(xs)) + (max(ys) - min(ys))


class Span(float):
    """the tap span bound.  float value = the flat --span (the largest box any tap may have; atom bounds, geometric merge radius);
    .at(n) = the bound of a tap holding n sinks.  heavy > 0: LOAD-SCALED, equal predicted insertion across loads (module text)"""
    def __new__(cls, span, heavy=0.0, ref_n=1000, model=None, floor_frac=0.75):
        o = super().__new__(cls, float(span))
        o.heavy = float(heavy or 0.0)
        o.ref_n = max(1, int(ref_n))
        o.model = model or LAT_MODEL
        o.floor = min(float(span), floor_frac * o.heavy) if o.heavy > 0 else float(span)
        o.lstar = lat_ps(o.ref_n, min(o.heavy, float(span)), o.model) if o.heavy > 0 else None
        return o

    def at(self, n):
        if not self.heavy or n <= 0:
            return float(self)
        m = self.model
        w = (self.lstar - m["c0"] - m["ln_n"] * math.log(max(1, n))) / m["wh"]
        return max(self.floor, min(float(self), w))

    def ok(self, n, wh):
        return wh <= self.at(n) + 1e-9


def as_span(span):
    return span if isinstance(span, Span) else Span(span)


class LatCost:
    """merge cost (module text MERGE COST).  excess(n, wh) = n * max(0, lat_ps(n, wh) - Lref) in sink ps, Lref = lat_ps(ref_n, ref_box);
    pays(added, pairs): the pairs joined (at xpair ps each) cover the excess a merge adds.  ref_box 0 = off: nothing costs, all pays."""
    def __init__(self, ref_box=0.0, ref_n=1000, xpair_ps=60.0, model=None):
        self.model = model or LAT_MODEL
        self.ref_box = float(ref_box or 0.0)
        self.on = self.ref_box > 0
        self.xpair = float(xpair_ps)
        self.lref = lat_ps(max(1, int(ref_n)), self.ref_box, self.model) if self.on else float("inf")

    def excess(self, n, wh):
        if not self.on or n <= 0:
            return 0.0
        return n * max(0.0, lat_ps(n, wh, self.model) - self.lref)

    def pays(self, added, pairs):
        return (not self.on) or self.xpair * pairs >= added - 1e-9

    def score(self, added, pairs):
        """what a forced placement minimises: excess added minus what the joined pairs are worth"""
        return added - self.xpair * pairs


def as_cost(cost):
    return cost if isinstance(cost, LatCost) else LatCost()


def atom_pairs(atoms, pairs, sidx):
    """{atom: {partner atom: launch->capture pairs between them}}"""
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    nb = defaultdict(lambda: defaultdict(int))
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            nb[ka][kb] += 1; nb[kb][ka] += 1
    return nb


def blocked(x, y, die, boxes, clear):
    x0, y0, x1, y1 = die
    if not (x0 + clear <= x <= x1 - clear and y0 + clear <= y <= y1 - clear):
        return True
    return any(a - clear < x < c + clear and b - clear < y < e + clear for a, b, c, e in boxes)


def legalize(x, y, die, boxes, clear, taken, limit, inside=None):
    """nearest point on the STEP_UM lattice around (x, y), Manhattan rings, that is clear of every macro box by `clear`, inside the die by
    `clear`, >= `clear` from every taken site and (optional) inside(px, py); None when nothing within `limit` um."""
    def ok(px, py):
        return (inside is None or inside(px, py)) and not blocked(px, py, die, boxes, clear) and \
            not any(abs(px - a) < clear and abs(py - b) < clear for a, b in taken)
    if ok(x, y):
        return (x, y)
    for r in range(1, int(limit / STEP_UM) + 1):
        best = None
        for i in range(-r, r + 1):
            j = r - abs(i)
            for jj in {j, -j}:
                px, py = round(x + i * STEP_UM, 3), round(y + jj * STEP_UM, 3)
                if ok(px, py):
                    c = (abs(i) + abs(jj), px, py)
                    best = c if best is None or c < best else best
        if best:
            return best[1:]
    return None


def candidate_grid(die, macros, existing, pitch, clear=CLEAR_UM):
    """existing taps first (always candidates: the die clock already delivers them), then per pitch cell without an existing tap the legal
    site nearest the cell centre INSIDE the cell (so a cell that is mostly macro still offers its channel).  -> [(name, x, y, existing)]"""
    boxes = [b for _, b in macros]
    out = [(n, x, y, True) for n, (x, y) in sorted(existing.items(), key=lambda kv: tap_order(kv[0]))]
    if pitch <= 0:                  # in-kit: the plan's own ports are the candidates (the dense grid lives in clock.added_taps)
        return out
    taken = [(x, y) for _, x, y, _ in out]
    x0, y0, x1, y1 = die
    nx, ny = max(1, int(math.ceil((x1 - x0) / pitch))), max(1, int(math.ceil((y1 - y0) / pitch)))
    wx, wy = (x1 - x0) / nx, (y1 - y0) / ny
    k = 0
    for j in range(ny):
        for i in range(nx):
            a0, b0 = x0 + i * wx, y0 + j * wy
            def inside(px, py, a0=a0, b0=b0):
                return a0 <= px < a0 + wx and b0 <= py < b0 + wy
            if any(inside(a, b) for a, b in taken):
                continue
            s = legalize(a0 + wx / 2, b0 + wy / 2, die, boxes, clear, taken, wx / 2 + wy / 2, inside)
            if s is None:
                continue
            out.append((f"cand_{k}", s[0], s[1], False))
            taken.append(s)
            k += 1
    return out


def tap_order(name):
    if name.startswith("cand_"):
        return (2, int(name[5:]))
    if name.startswith("hole_"):
        return (3, int(name[5:]))
    t = name.rsplit("_t", 1)
    return (1, int(t[1])) if len(t) == 2 and t[1].isdigit() else (0, 0)


class UF:
    """union-find with a size cap and a box cap (W+H of the united sinks), so an atom always fits a tap"""
    def __init__(self, pts):
        n = len(pts)
        self.p = list(range(n)); self.s = [1] * n
        self.b = [(x, x, y, y) for x, y in pts]

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]; a = self.p[a]
        return a

    def union(self, a, b, cap, box_cap=float("inf")):
        ra, rb = self.find(a), self.find(b)
        if ra == rb or self.s[ra] + self.s[rb] > cap:
            return False
        A, B = self.b[ra], self.b[rb]
        m = (min(A[0], B[0]), max(A[1], B[1]), min(A[2], B[2]), max(A[3], B[3]))
        if (m[1] - m[0]) + (m[3] - m[2]) > box_cap:
            return False
        if self.s[ra] < self.s[rb]:
            ra, rb = rb, ra
        self.p[rb] = ra; self.s[ra] += self.s[rb]; self.b[ra] = m
        return True


def atoms_of(sinks, pairs, pair_um, atom_max, atom_span=float("inf"), groups=None):
    """-> list of atoms, each a list of sink indices; short pairs (Manhattan <= pair_um) united, shortest first, atom <= atom_max sinks and
    its box W+H <= atom_span (a chain of short pairs, e.g. a station row, would otherwise grow an atom no tap box can hold).
    groups {inst: key} (clock_taps.tcl cohorts, G lines) are united first and unconditionally: a cohort is never split."""
    idx = {s[0]: i for i, s in enumerate(sinks)}
    uf = UF([(s[1], s[2]) for s in sinks])
    first = {}
    for inst, key in sorted((groups or {}).items()):
        i = idx.get(inst)
        if i is None:
            continue
        if key in first:
            uf.union(first[key], i, float("inf"))
        else:
            first[key] = i
    cand = []
    for a, b in pairs:
        ia, ib = idx.get(a), idx.get(b)
        if ia is None or ib is None:
            continue
        d = abs(sinks[ia][1] - sinks[ib][1]) + abs(sinks[ia][2] - sinks[ib][2])
        if d <= pair_um:
            cand.append((d, ia, ib))
    for _, ia, ib in sorted(cand):
        uf.union(ia, ib, atom_max, atom_span)
    g = defaultdict(list)
    for i in range(len(sinks)):
        g[uf.find(i)].append(i)
    return list(g.values())


def median_pt(p):
    xs = sorted(q[0] for q in p); ys = sorted(q[1] for q in p)
    return xs[len(xs) // 2], ys[len(ys) // 2]


def agglomerate(atoms, pts, pairs, sidx, hi, span, fixed=None, geo_um=None, rounds=40, min_keep=0, cap_abs=None, cost=None, force_below=None):
    """pair-graph agglomeration (METIS-style heavy-edge coarsening under a size and box bound) -> clusters [[atom, ...]].
    Phase E: clusters joined by the most launch->capture pairs merge first (heaviest edge, then nearest centroid), while the union stays
    <= hi sinks and its sink box W+H <= span; repeated until nothing merges.  Phase G: clusters that still have room merge with their
    geometrically nearest neighbour (centroid within geo_um, default span) under the same bounds, so trees fill up and small taps vanish.
    Regions are contiguous by construction (a merge never takes a sink across a box bound) and long pairs stay inside one tree wherever
    the bounds allow, which is what cuts cross-tap ENDPOINTS (every cross-tap path pays the tap window).  fixed {atom: tap}: a cluster
    holding a fixed atom keeps that tap; two clusters with different fixed taps never merge.
    cost (LatCost): a merge that adds predicted-insertion excess happens only when the pairs between the two clusters pay for it."""
    span = as_span(span)
    cost = as_cost(cost)
    geo_um = float(span) if geo_um is None else geo_um
    n = len(atoms)
    par = list(range(n))
    size = [len(a) for a in atoms]
    bx = []
    sx, sy = [], []
    for a in atoms:
        xs = [pts[i][0] for i in a]; ys = [pts[i][1] for i in a]
        bx.append((min(xs), max(xs), min(ys), max(ys)))
        sx.append(sum(xs)); sy.append(sum(ys))
    pin = dict(fixed or {})

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a

    def ubox(a, b):
        A, B = bx[a], bx[b]
        return (min(A[0], B[0]), max(A[1], B[1]), min(A[2], B[2]), max(A[3], B[3]))

    def bwh(a):
        return (bx[a][1] - bx[a][0]) + (bx[a][3] - bx[a][2])

    def ok(a, b, w=0):
        if size[a] + size[b] > hi:
            return False
        if a in pin and b in pin and pin[a] != pin[b]:
            return False
        m = ubox(a, b)
        wh = (m[1] - m[0]) + (m[3] - m[2])
        if not span.ok(size[a] + size[b], wh):
            return False
        return cost.pays(cost.excess(size[a] + size[b], wh) - cost.excess(size[a], bwh(a)) - cost.excess(size[b], bwh(b)), w)

    def merge(a, b):
        if size[a] < size[b]:
            a, b = b, a
        bx[a] = ubox(a, b); size[a] += size[b]; sx[a] += sx[b]; sy[a] += sy[b]; par[b] = a
        if b in pin:
            pin.setdefault(a, pin.pop(b))
        return a
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    w0 = defaultdict(int)
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            w0[(min(ka, kb), max(ka, kb))] += 1

    def cen(a):
        return sx[a] / size[a], sy[a] / size[a]
    for _ in range(rounds):                                   # phase E
        w = defaultdict(int)
        for (a, b), v in w0.items():
            ra, rb = find(a), find(b)
            if ra != rb:
                w[(min(ra, rb), max(ra, rb))] += v
        order = sorted(w.items(), key=lambda kv: (-kv[1], abs(cen(kv[0][0])[0] - cen(kv[0][1])[0]) + abs(cen(kv[0][0])[1] - cen(kv[0][1])[1]), kv[0]))
        done, merged = set(), 0
        for (a, b), v in order:
            if a in done or b in done or find(a) != a or find(b) != b or not ok(a, b, v):
                continue
            r = merge(a, b); done.add(a); done.add(b); done.add(r); merged += 1
        if not merged:
            break
    for _ in range(rounds):                                   # phase G
        roots = [a for a in range(n) if find(a) == a and size[a] < hi]
        cell = max(geo_um, 1.0)
        grid = defaultdict(list)
        for a in roots:
            x, y = cen(a)
            grid[(int(x // cell), int(y // cell))].append(a)
        cand = []
        for a in roots:
            x, y = cen(a)
            gx, gy = int(x // cell), int(y // cell)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for b in grid.get((gx + dx, gy + dy), ()):
                        if b > a:
                            bxy = cen(b)
                            dd = abs(bxy[0] - x) + abs(bxy[1] - y)
                            if dd <= geo_um:
                                cand.append((dd, a, b))
        cand.sort()
        wg = defaultdict(int)
        if cost.on:
            for (a, b), v in w0.items():
                ra, rb = find(a), find(b)
                if ra != rb:
                    wg[(min(ra, rb), max(ra, rb))] += v
        done, merged = set(), 0
        for _, a, b in cand:
            if a in done or b in done or not ok(a, b, wg.get((a, b), 0)):
                continue
            r = merge(a, b); done.add(a); done.add(b); done.add(r); merged += 1
        if not merged:
            break
    cl = defaultdict(list)
    for k in range(n):
        cl[find(k)].append(k)
    clusters = [v for _, v in sorted(cl.items())]
    pins = {r: t for r, t in pin.items() if find(r) == r}
    if min_keep:
        clusters = absorb_small(clusters, atoms, pts, w0, cap_abs if cap_abs else hi, span, min_keep, geo_um,
                                {k for c in clusters for k in c if find(c[0]) in pins}, cost, force_below)
    return clusters, pins


def absorb_small(clusters, atoms, pts, w0, cap, span, min_keep, reach_um, pinned_atoms, cost=None, force_below=None):
    """phase D: a cluster under min_keep sinks is dissolved atom by atom into neighbouring clusters (box distance <= reach_um) that
    stay <= cap and <= span, preferring the one holding most of the atom's pair partners, then the nearest; a cluster none of whose
    atoms can all be placed stays as it is.  Small clusters go first, so fragments end inside the full trees around them.
    cost (LatCost) on: each atom takes the receiver of least (added excess - xpair * its pairs there); a cluster of force_below sinks or
    more is dissolved only when the whole plan pays (its own excess, which ends, counts for it); a smaller one always (under-minimum)."""
    cost = as_cost(cost)
    force_below = min_keep if force_below is None else force_below
    nb = defaultdict(lambda: defaultdict(int))
    for (a, b), v in w0.items():
        nb[a][b] += v; nb[b][a] += v
    owner = {k: ci for ci, c in enumerate(clusters) for k in c}
    size = [sum(len(atoms[k]) for k in c) for c in clusters]
    box = []
    for c in clusters:
        p = [pts[i] for k in c for i in atoms[k]]
        box.append([min(q[0] for q in p), max(q[0] for q in p), min(q[1] for q in p), max(q[1] for q in p)])
    alive = [True] * len(clusters)
    for ci in sorted(range(len(clusters)), key=lambda c: size[c]):
        if size[ci] >= min_keep or not alive[ci] or any(k in pinned_atoms for k in clusters[ci]):
            continue
        plan, tmp_size, tmp_box, net = [], {}, {}, 0.0
        for k in clusters[ci]:
            xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
            ax0, ax1, ay0, ay1 = min(xs), max(xs), min(ys), max(ys)
            best = None
            for cj in range(len(clusters)):
                if cj == ci or not alive[cj]:
                    continue
                b = tmp_box.get(cj, box[cj])
                dist = max(0.0, b[0] - ax1, ax0 - b[1]) + max(0.0, b[2] - ay1, ay0 - b[3])
                if dist > reach_um:
                    continue
                m = (min(b[0], ax0), max(b[1], ax1), min(b[2], ay0), max(b[3], ay1))
                nn = tmp_size.get(cj, size[cj]) + len(atoms[k])
                if nn > cap or not as_span(span).ok(nn, (m[1] - m[0]) + (m[3] - m[2])):
                    continue
                votes = sum(v for j, v in nb[k].items() if owner.get(j) == cj)
                sc = 0.0
                if cost.on:
                    sc = cost.score(cost.excess(nn, (m[1] - m[0]) + (m[3] - m[2])) - cost.excess(nn - len(atoms[k]), (b[1] - b[0]) + (b[3] - b[2])), votes)
                key = (sc, -votes, dist, cj)
                if best is None or key < best[0]:
                    best = (key, cj, m)
            if best is None:
                plan = None
                break
            key, cj, m = best
            net += key[0]
            plan.append((k, cj)); tmp_size[cj] = tmp_size.get(cj, size[cj]) + len(atoms[k]); tmp_box[cj] = list(m)
        if not plan:
            continue
        if cost.on and size[ci] >= force_below and net - cost.excess(size[ci], (box[ci][1] - box[ci][0]) + (box[ci][3] - box[ci][2])) > 1e-9:
            continue                                  # the pairs do not pay for the excess its atoms would add: it stays a cluster
        for k, cj in plan:
            clusters[cj].append(k); owner[k] = cj
        for cj, v in tmp_size.items():
            size[cj] = v
        for cj, b in tmp_box.items():
            box[cj] = b
        alive[ci] = False; clusters[ci] = []; size[ci] = 0
    return [c for c, a in zip(clusters, alive) if a and c]


def site_clusters(clusters, atoms, pts, cands, cap, span, reach, die, macros, clear, allow_new, new_penalty, pins, cost=None, nb=None):
    """map each cluster to a tap: its pinned tap; else the nearest free candidate within reach of its median (+new_penalty for a
    non-port candidate); else a used one the union still fits (cap, span); else (allow_new) a legal new site at its median ('hole_<k>');
    else unassigned.  -> (tap_of_atom, new_sites [(name, x, y, False)], unassigned atoms)
    cost (LatCost) on, nb = atom_pairs: among the used ports the cluster fits it takes the one of least (added excess - xpair * its
    pairs to that tap), not the nearest."""
    cost = as_cost(cost)
    cxy = {n: (x, y) for n, x, y, _ in cands}
    isnew = {n: not e for n, _, _, e in cands}
    boxes = [b for _, b in macros]
    taken = [(x, y) for _, x, y, _ in cands]
    used, ubx, tap_of, new, un = {}, {}, {}, [], []
    roots = {}
    for ci, c in enumerate(clusters):
        for k in c:
            roots[k] = ci
    pinned_ci = {}
    for r, t in pins.items():
        if r in roots:
            pinned_ci[roots[r]] = t
    order = sorted(range(len(clusters)), key=lambda ci: (ci not in pinned_ci, -sum(len(atoms[k]) for k in clusters[ci])))
    for ci in order:
        mem = [i for k in clusters[ci] for i in atoms[k]]
        p = [pts[i] for i in mem]
        b = (min(q[0] for q in p), max(q[0] for q in p), min(q[1] for q in p), max(q[1] for q in p))
        pick = pinned_ci.get(ci)
        if pick is None:
            mx, my = median_pt(p)
            near = sorted((abs(cxy[n][0] - mx) + abs(cxy[n][1] - my) + (new_penalty if isnew[n] else 0.0), tap_order(n), n)
                          for n in cxy if abs(cxy[n][0] - mx) + abs(cxy[n][1] - my) <= reach)
            pick = next((n for _, _, n in near if n not in used), None)
            if pick is None:
                best = None
                for dd, _, n in near:
                    u = ubx[n]; m = (min(u[0], b[0]), max(u[1], b[1]), min(u[2], b[2]), max(u[3], b[3]))
                    if used[n] + len(mem) <= cap and as_span(span).ok(used[n] + len(mem), (m[1] - m[0]) + (m[3] - m[2])):
                        if not cost.on:
                            pick = n
                            break
                        votes = sum(w for k in clusters[ci] for j, w in (nb or {}).get(k, {}).items() if tap_of.get(j) == n)
                        added = (cost.excess(used[n] + len(mem), (m[1] - m[0]) + (m[3] - m[2])) - cost.excess(used[n], (u[1] - u[0]) + (u[3] - u[2]))
                                 - cost.excess(len(mem), (b[1] - b[0]) + (b[3] - b[2])))
                        key = (cost.score(added, votes), dd, tap_order(n))
                        if best is None or key < best[0]:
                            best = (key, n)
                if best is not None:
                    pick = best[1]
            if pick is None and allow_new:
                site = legalize(mx, my, die, boxes, clear, taken, reach)
                if site is not None:
                    pick = f"hole_{len(new)}"
                    new.append((pick, site[0], site[1], False)); taken.append(site); cxy[pick] = site; isnew[pick] = True
        if pick is None:
            un.extend(clusters[ci])
            continue
        u = ubx.get(pick, b)
        ubx[pick] = (min(u[0], b[0]), max(u[1], b[1]), min(u[2], b[2]), max(u[3], b[3]))
        used[pick] = used.get(pick, 0) + len(mem)
        for k in clusters[ci]:
            tap_of[k] = pick
    return tap_of, new, un


def capacitated(atoms, pts, cands, target, cap, span, reach, min_sinks=0, fixed=None, new_penalty=0.0):
    """capacitated nearest assignment of atoms to candidate taps -> (tap_of_atom {k: cand}, unassigned [k]).
    Every (atom, candidate) pair with the candidate within `reach` of the atom centroid, nearest first, globally: pass 1 admits an atom when the
    tap stays <= target sinks and its sink box W+H <= span; pass 2 the same up to `cap`.  Then a tap with < min_sinks sinks moves whole to
    used taps within reach (<= target, <= span) when all its atoms fit, so the tree count stays near the load need.
    fixed {atom: cand} (plan-pinned cohorts) are placed first, never moved, and count toward their tap's load and box.
    new_penalty (um) is added to the distance of a candidate that is not an existing port, so existing taps fill first."""
    cen = [(sum(pts[i][0] for i in a) / len(a), sum(pts[i][1] for i in a) / len(a)) for a in atoms]
    cell = max(reach, 1.0)
    grid = defaultdict(list)
    isnew = {n: not e for n, _, _, e in cands}
    for n, x, y, _ in cands:
        grid[(int(x // cell), int(y // cell))].append((n, x, y))
    near = []
    for k, (x, y) in enumerate(cen):
        gx, gy = int(x // cell), int(y // cell)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for n, cx, cy in grid.get((gx + dx, gy + dy), ()):
                    dd = abs(cx - x) + abs(cy - y)
                    if dd <= reach:
                        near.append((dd + (new_penalty if isnew[n] else 0.0), tap_order(n), k, n))
    near.sort()
    load, box, tap_of = defaultdict(int), {}, {}

    def fits(n, k, limit):
        if load[n] + len(atoms[k]) > limit:
            return False
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        b = box.get(n)
        if b is not None:
            xs += [b[0], b[1]]; ys += [b[2], b[3]]
        return as_span(span).ok(load[n] + len(atoms[k]), (max(xs) - min(xs)) + (max(ys) - min(ys)))

    def put(n, k):
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        b = box.get(n)
        if b is not None:
            xs += [b[0], b[1]]; ys += [b[2], b[3]]
        box[n] = (min(xs), max(xs), min(ys), max(ys))
        load[n] += len(atoms[k]); tap_of[k] = n
    names = {n for n, _, _, _ in cands}
    for k, n in sorted((fixed or {}).items()):
        if n in names:
            put(n, k)
    pinned = set(tap_of)
    for limit in (target, cap):
        for _, _, k, n in near:
            if k not in tap_of and fits(n, k, limit):
                put(n, k)
    if min_sinks:
        cxy = {n: (x, y) for n, x, y, _ in cands}
        members = defaultdict(list)
        for k, n in tap_of.items():
            members[n].append(k)
        for n in sorted((n for n in members if load[n] < min_sinks), key=lambda n: (load[n], tap_order(n))):
            if load[n] >= min_sinks or not members[n] or any(k in pinned for k in members[n]):
                continue
            others = sorted((m for m in members if m != n and load[m] >= load[n] and members[m] and
                             abs(cxy[m][0] - cxy[n][0]) + abs(cxy[m][1] - cxy[n][1]) <= reach),
                            key=lambda m: (abs(cxy[m][0] - cxy[n][0]) + abs(cxy[m][1] - cxy[n][1]), tap_order(m)))
            save = (dict(load), dict(box), dict(tap_of))
            moved = []
            for k in members[n]:
                m = next((m for m in others if abs(cxy[m][0] - cen[k][0]) + abs(cxy[m][1] - cen[k][1]) <= reach and fits(m, k, target)), None)
                if m is None:
                    break
                put(m, k); moved.append((k, m))
            if len(moved) == len(members[n]):
                for k, m in moved:
                    members[m].append(k)
                members[n] = []; load[n] = 0; box.pop(n, None)
            else:
                load, box, tap_of = defaultdict(int, save[0]), save[1], save[2]
    unassigned = [k for k in range(len(atoms)) if k not in tap_of]
    return tap_of, unassigned


def refine_pairs(atoms, pts, pairs, sidx, tap_of, cxy, cap, span, reach, rounds=2, fixed=(), cost=None):
    """pair-majority post-pass: an atom whose pair partners sit mostly on ANOTHER tap moves there when that tap stays <= cap, its box
    (upper bound: donors keep theirs) <= span and it is within reach of the atom centroid.  -> moves made"""
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    nb = defaultdict(list)
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            nb[ka].append(kb); nb[kb].append(ka)
    load, box = defaultdict(int), {}
    for k, n in tap_of.items():
        load[n] += len(atoms[k])
        for i in atoms[k]:
            x, y = pts[i]
            b = box.get(n, (x, x, y, y))
            box[n] = (min(b[0], x), max(b[1], x), min(b[2], y), max(b[3], y))
    moves = 0
    for _ in range(rounds):
        moved = 0
        for k in sorted(nb):
            cur = tap_of.get(k)
            if cur is None or k in fixed:
                continue
            votes = defaultdict(int)
            for j in nb[k]:
                t = tap_of.get(j)
                if t is not None:
                    votes[t] += 1
            if not votes:
                continue
            best = max(sorted(votes, key=tap_order), key=lambda t: votes[t])
            if best == cur or votes[best] <= votes.get(cur, 0):
                continue
            xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
            cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
            if abs(cxy[best][0] - cx) + abs(cxy[best][1] - cy) > reach or load[best] + len(atoms[k]) > cap:
                continue
            b = box[best]
            nbx = (min(b[0], *xs), max(b[1], *xs), min(b[2], *ys), max(b[3], *ys))
            if not as_span(span).ok(load[best] + len(atoms[k]), (nbx[1] - nbx[0]) + (nbx[3] - nbx[2])):
                continue
            if cost is not None and cost.on:          # the pairs gained must pay the excess the move adds (the donor keeps its box)
                s_, c = len(atoms[k]), box[cur]
                added = (cost.excess(load[best] + s_, (nbx[1] - nbx[0]) + (nbx[3] - nbx[2])) - cost.excess(load[best], (b[1] - b[0]) + (b[3] - b[2]))
                         + cost.excess(load[cur] - s_, (c[1] - c[0]) + (c[3] - c[2])) - cost.excess(load[cur], (c[1] - c[0]) + (c[3] - c[2])))
                if not cost.pays(added, votes[best] - votes.get(cur, 0)):
                    continue
            box[best] = nbx; load[best] += len(atoms[k]); load[cur] -= len(atoms[k]); tap_of[k] = best
            moved += 1
        moves += moved
        if not moved:
            break
    return moves


def rescue(atoms, pts, pairs, sidx, unassigned, tap_of, cxy, cap, span, reach, cost=None):
    """atoms no tap took as part of their cluster, one by one: the loaded tap within reach of the atom centroid that stays <= cap
    and whose sink box with it stays <= span, most pair partners first, then nearest.  -> the atoms still unassigned"""
    if not unassigned:
        return []
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    nb = defaultdict(lambda: defaultdict(int))
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            nb[ka][kb] += 1; nb[kb][ka] += 1
    load, box = defaultdict(int), {}
    for k, n in tap_of.items():
        load[n] += len(atoms[k])
        for i in atoms[k]:
            x, y = pts[i]
            b = box.get(n, (x, x, y, y))
            box[n] = (min(b[0], x), max(b[1], x), min(b[2], y), max(b[3], y))
    left = []
    for k in sorted(unassigned, key=lambda k: (-len(atoms[k]), k)):
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        best = None
        for n, b in box.items():
            dd = abs(cxy[n][0] - cx) + abs(cxy[n][1] - cy)
            if dd > reach or load[n] + len(atoms[k]) > cap:
                continue
            m = (min(b[0], *xs), max(b[1], *xs), min(b[2], *ys), max(b[3], *ys))
            if not as_span(span).ok(load[n] + len(atoms[k]), (m[1] - m[0]) + (m[3] - m[2])):
                continue
            votes = sum(w for j, w in nb[k].items() if tap_of.get(j) == n)
            sc = 0.0
            if cost is not None and cost.on:
                sc = cost.score(cost.excess(load[n] + len(atoms[k]), (m[1] - m[0]) + (m[3] - m[2])) - cost.excess(load[n], (b[1] - b[0]) + (b[3] - b[2])), votes)
            key = (sc, -votes, dd, tap_order(n))
            if best is None or key < best[0]:
                best = (key, n, m)
        if best is None:
            left.append(k)
            continue
        _, n, m = best
        tap_of[k] = n; load[n] += len(atoms[k]); box[n] = m
    return left


def fallback(atoms, pts, unassigned, tap_of, cxy, cap, span=None):
    """last resort for atoms no tap could take within reach: the nearest tap that stays <= cap and whose sink box, with the atom,
    stays within the span (flat or load-scaled; a tap with no sink yet has no box to break).  Only when no tap anywhere can take the
    atom that way: the nearest tap that stays <= cap, span ignored.  span None = the old cap-only rule for every atom.
    -> (sinks placed this way, of which over the span)"""
    load, box = defaultdict(int), {}
    for k, n in tap_of.items():
        load[n] += len(atoms[k])
        for i in atoms[k]:
            x, y = pts[i]
            b = box.get(n, (x, x, y, y))
            box[n] = (min(b[0], x), max(b[1], x), min(b[2], y), max(b[3], y))
    placed = over = 0
    for k in sorted(unassigned, key=lambda k: (-len(atoms[k]), k)):
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        order = sorted(cxy, key=lambda n: (abs(cxy[n][0] - cx) + abs(cxy[n][1] - cy), tap_order(n)))
        pick = None
        if span is not None:
            for n in order:
                if load[n] + len(atoms[k]) > cap:
                    continue
                b = box.get(n)
                m = (min(xs), max(xs), min(ys), max(ys)) if b is None else (min(b[0], *xs), max(b[1], *xs), min(b[2], *ys), max(b[3], *ys))
                if as_span(span).ok(load[n] + len(atoms[k]), (m[1] - m[0]) + (m[3] - m[2])):
                    pick = n
                    break
        if pick is None:
            pick = next((n for n in order if load[n] + len(atoms[k]) <= cap), None)
            if pick is not None:
                over += len(atoms[k])
        if pick is not None:
            b = box.get(pick)
            box[pick] = (min(xs), max(xs), min(ys), max(ys)) if b is None else (min(b[0], *xs), max(b[1], *xs), min(b[2], *ys), max(b[3], *ys))
            tap_of[k] = pick; load[pick] += len(atoms[k]); placed += len(atoms[k])
    return placed, over


def hole_sites(atoms, unassigned, pts, die, macros, cands, clear, reach):
    """one legal site per cluster of unassigned atoms (nearest the atom's median point, within reach; atoms within reach/2 of a site already
    proposed share it): the grid additions the placement needs -> [(name, x, y, False)]"""
    boxes = [b for _, b in macros]
    taken = [(x, y) for _, x, y, _ in cands]
    out = []
    for k in sorted(unassigned, key=lambda k: -len(atoms[k])):
        mx, my = median_pt([pts[i] for i in atoms[k]])
        if any(abs(mx - x) + abs(my - y) <= reach / 2 for _, x, y, _ in out):
            continue
        s = legalize(mx, my, die, boxes, clear, taken, reach)
        if s is not None:
            out.append((f"hole_{len(out)}", s[0], s[1], False))
            taken.append(s)
    return out


def lat_ps(n, wh, model=None):
    """predicted insertion (ps) of a tap with n sinks whose sink box has W+H = wh um"""
    m = model or LAT_MODEL
    return m["c0"] + m["ln_n"] * math.log(max(n, 1)) + m["wh"] * wh


def load_lat_model(path):
    """LAT_MODEL with the numeric c0 / ln_n / wh of a JSON file (a re-calibration); anything else in the file is kept as text"""
    raw = json.loads(Path(path).read_text())
    m = dict(LAT_MODEL, basis=f"file {path}")
    for k in ("c0", "ln_n", "wh"):
        if not isinstance(raw.get(k), (int, float)) or isinstance(raw.get(k), bool):
            raise ValueError(f"{path}: latency model needs a number for {k!r}")
        m[k] = float(raw[k])
    if m["ln_n"] < 0 or m["wh"] < 0:
        raise ValueError(f"{path}: latency model ln_n and wh must be >= 0")
    for k in ("rms_ps", "loo_rms_ps", "r2", "taps", "basis"):
        if k in raw:
            m[k] = raw[k]
        elif k != "basis":
            m.pop(k, None)
    return m


def lat_spread(loads_wh, model=None, centre=None, window=40.0, min_sinks=0):
    """loads_wh {tap: (sinks, box W+H)} -> prediction summary: min / max / spread over the loaded taps (and over the taps with
    >= min_sinks sinks), the sink-weighted median (centre when none is given), taps outside centre +- window/2, and the excess
    cost sum(sinks * max(0, |pred - centre| - window/2)) in sink ps."""
    pred = {t: lat_ps(n, wh, model) for t, (n, wh) in loads_wh.items() if n > 0}
    if not pred:
        return dict(taps=0, min_ps=0.0, max_ps=0.0, spread_ps=0.0, centre_ps=0.0, spread_min_sinks_ps=0.0, outside_window=0, excess_sink_ps=0.0), {}
    if centre is None:
        centre = weighted_median([(v, loads_wh[t][0]) for t, v in pred.items()])
    big = [v for t, v in pred.items() if loads_wh[t][0] >= min_sinks] or list(pred.values())
    exc = {t: max(0.0, abs(v - centre) - window / 2.0) for t, v in pred.items()}
    return dict(taps=len(pred), min_ps=round(min(pred.values()), 1), max_ps=round(max(pred.values()), 1),
                spread_ps=round(max(pred.values()) - min(pred.values()), 1), centre_ps=centre,
                spread_min_sinks_ps=round(max(big) - min(big), 1), outside_window=sum(1 for v in exc.values() if v > 0),
                excess_sink_ps=round(sum(loads_wh[t][0] * v for t, v in exc.items()), 1)), pred


def weighted_median(vw):
    vw = sorted(vw)
    half = sum(w for _, w in vw) / 2.0
    acc = 0.0
    for v, w in vw:
        acc += w
        if acc >= half:
            return v
    return vw[-1][0]


def lat_balance(atoms, pts, pairs, sidx, tap_of, cxy, cap, span, reach, model=None, window=40.0, xpair_ps=60.0, min_sinks=0,
                rounds=400, fixed=(), under_pairs=50.0, fracs=(0.05, 0.1, 0.2, 0.33), cost=None):
    """latency cost term (module text, item 5).  cost = sum over loaded taps of  sinks * max(0, |lat_ps - centre| - window/2)
    + under_pairs * xpair_ps for a tap under min_sinks,  + xpair_ps per cross-tap pair.  One round = the open tap of highest cost tries
      late tap:   a strip of its sink box (each side, fracs of that side's extent) moves to neighbours within reach;
      early tap:  the atoms of its neighbours nearest its box are pulled in (batches that double its load);
      under min:  also the whole tap dissolves into its neighbours;
    and the candidate that lowers the cost most is committed; a tap with no lowering candidate is closed until a neighbour changes.
    Every move keeps cap, span and reach, never moves a fixed atom, never takes a tap that had >= min_sinks below it, and a receiver
    never ends later than max(the new centre + window/2, its donor before the move).  tap_of is edited in place.
    -> dict(rounds, moves, sinks_moved, centre_ps, cost_before, cost_after, xpairs_added)"""
    model = model or LAT_MODEL
    fixed = set(fixed)
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    nb = defaultdict(lambda: defaultdict(int))
    for a, b in pairs:
        ia, ib = sidx.get(a), sidx.get(b)
        if ia is None or ib is None:
            continue
        ka, kb = atom_of[ia], atom_of[ib]
        if ka != kb:
            nb[ka][kb] += 1; nb[kb][ka] += 1
    abox, acen, asz = {}, {}, {}
    for k in tap_of:
        xs = [pts[i][0] for i in atoms[k]]; ys = [pts[i][1] for i in atoms[k]]
        abox[k] = (min(xs), max(xs), min(ys), max(ys)); acen[k] = (sum(xs) / len(xs), sum(ys) / len(ys)); asz[k] = len(atoms[k])
    mem = defaultdict(set)
    for k, t in tap_of.items():
        mem[t].add(k)

    def box_of(ks):
        b = None
        for k in ks:
            a = abox[k]
            b = a if b is None else (min(b[0], a[0]), max(b[1], a[1]), min(b[2], a[2]), max(b[3], a[3]))
        return b

    def join(b, a):
        return a if b is None else (min(b[0], a[0]), max(b[1], a[1]), min(b[2], a[2]), max(b[3], a[3]))

    def wh(b):
        return 0.0 if b is None else (b[1] - b[0]) + (b[3] - b[2])
    size = {t: sum(asz[k] for k in ks) for t, ks in mem.items()}
    box = {t: box_of(ks) for t, ks in mem.items()}
    lat = {t: lat_ps(size[t], wh(box[t]), model) for t in mem}
    half = window / 2.0
    under_cost = under_pairs * xpair_ps

    def centre_of(new=None):
        # the sink-weighted median insertion of the loaded taps (with the taps of `new` {tap: (size, box, lat)} replaced): the centre
        # moves with the assignment, so two taps that meet in the middle cost nothing
        vw = [((new[t][2], new[t][0]) if new and t in new else (lat[t], size[t])) for t in mem]
        vw = [x for x in vw if x[1] > 0]
        return weighted_median(vw) if vw else 0.0

    lref = cost.lref if cost is not None and cost.on else float("inf")       # merge cost: insertion over the reference tap costs too

    def tcost(n, l, c):
        if n <= 0:
            return 0.0
        return n * (max(0.0, abs(l - c) - half) + max(0.0, l - lref)) + (under_cost if n < min_sinks else 0.0)

    def total(new=None):
        c = centre_of(new)
        return sum(tcost(*((new[t][0], new[t][2]) if new and t in new else (size[t], lat[t])), c) for t in mem)
    centre = centre_of()
    cost = total()

    def evaluate(plan):
        """plan {atom: new tap} -> (cost change, added cross-tap pairs, {tap: (size, box, lat)}) or None when a bound breaks"""
        out, into = defaultdict(set), defaultdict(list)
        for k, u in plan.items():
            out[tap_of[k]].add(k); into[u].append(k)
        new, latest_donor = {}, max(lat[t] for t in out)
        for t in set(out) | set(into):
            ks = (mem[t] - out[t]) if t in out else mem[t]
            n = size.get(t, 0) - sum(asz[k] for k in out.get(t, ())) + sum(asz[k] for k in into.get(t, ()))
            b = box_of(ks) if t in out else box.get(t)
            for k in into.get(t, ()):
                b = join(b, abox[k])
            if n > cap and t in into:
                return None
            if t in into and not as_span(span).ok(n, wh(b)) and wh(b) > wh(box.get(t)) + 1e-9:
                return None
            if t in out and 0 < n < min_sinks <= size[t]:
                return None
            l = lat_ps(n, wh(b), model) if n else 0.0
            new[t] = (n, b, l)
        late_bound = max(centre_of(new) + half, latest_donor) + 1e-9
        if any(new[t][0] and new[t][2] > late_bound for t in into):
            return None
        dc = total(new) - cost
        dx = 0.0
        for k, u in plan.items():
            t0 = tap_of[k]
            for j, w in nb[k].items():
                tj = tap_of.get(j)
                tj1 = plan.get(j, tj)
                d = w * (int(tj1 != u) - int(tj != t0))
                dx += d / 2.0 if j in plan else d
        return dc + xpair_ps * dx, dx, new

    def commit(plan, new):
        for k, u in plan.items():
            mem[tap_of[k]].discard(k); mem[u].add(k); tap_of[k] = u
        for t, (n, b, l) in new.items():
            size[t] = n; box[t] = b; lat[t] = l

    def receivers(k, tsize, tbox, skip):
        """loaded taps within reach of atom k that still take it (cap, span), best first: most pair partners, then nearest"""
        x, y = acen[k]
        res = []
        for u in mem:
            if u in skip or not size.get(u) or u not in cxy:
                continue
            dd = abs(cxy[u][0] - x) + abs(cxy[u][1] - y)
            if dd > reach or tsize.get(u, size[u]) + asz[k] > cap:
                continue
            if not as_span(span).ok(tsize.get(u, size[u]) + asz[k], wh(join(tbox.get(u, box[u]), abox[k]))):
                continue
            res.append((-sum(w for j, w in nb[k].items() if tap_of.get(j) == u), dd, tap_order(u), u))
        return [r[3] for r in sorted(res)]

    def push_plan(t, ks):
        """the atoms ks of tap t, each to its best receiver (tentative loads and boxes); atoms with no receiver stay"""
        plan, tsize, tbox = {}, {}, {}
        for k in sorted(ks, key=lambda k: (-asz[k], k)):
            if k in fixed:
                continue
            r = receivers(k, tsize, tbox, (t,))
            if r:
                u = r[0]
                plan[k] = u; tsize[u] = tsize.get(u, size[u]) + asz[k]; tbox[u] = join(tbox.get(u, box[u]), abox[k])
        return plan

    def candidates(t):
        b = box[t]
        late = lat[t] - centre > half or lat[t] > lref
        small = 0 < size[t] < min_sinks
        if t not in mem or not size[t]:
            return
        if late:
            for side in range(4):
                ext = (b[1] - b[0]) if side < 2 else (b[3] - b[2])
                if ext <= 0:
                    continue
                for f in fracs:
                    cut = (b[0] + f * ext, b[1] - f * ext, b[2] + f * ext, b[3] - f * ext)[side]
                    ks = [k for k in mem[t] if (acen[k][0] < cut, acen[k][0] > cut, acen[k][1] < cut, acen[k][1] > cut)[side]]
                    if ks and len(ks) < len(mem[t]):
                        yield push_plan(t, ks)
        if small and not any(k in fixed for k in mem[t]):
            yield push_plan(t, list(mem[t]))
        if (small or centre - lat[t] > half) and t in cxy:
            tx, ty = cxy[t]
            near = []
            for v in mem:
                if v == t or not size[v]:
                    continue
                for k in mem[v]:
                    if k in fixed or abs(acen[k][0] - tx) + abs(acen[k][1] - ty) > reach:
                        continue
                    near.append((wh(join(b, abox[k])) - wh(b), -sum(w for j, w in nb[k].items() if tap_of.get(j) == t), k))
            near.sort()
            goal = max(min_sinks, 2 * size[t], 8)
            while goal <= cap:
                plan, n, tb = {}, size[t], b
                for _, _, k in near:
                    if n >= goal:
                        break
                    if n + asz[k] > cap or not as_span(span).ok(n + asz[k], wh(join(tb, abox[k]))):
                        continue
                    plan[k] = t; n += asz[k]; tb = join(tb, abox[k])
                if plan:
                    yield plan
                if n < goal:
                    break
                goal *= 2

    cost0, centre0 = cost, centre
    closed, moves, sinks_moved, xadd, done = set(), 0, 0, 0.0, 0
    while done < rounds:
        open_ = sorted((t for t in mem if t not in closed and size[t] and tcost(size[t], lat[t], centre) > 0),
                       key=lambda t: (-tcost(size[t], lat[t], centre), tap_order(t)))
        if not open_:
            break
        t = open_[0]
        best = None
        for plan in candidates(t):
            if not plan:
                continue
            ev = evaluate(plan)
            if ev is not None and ev[0] < -1e-6 and (best is None or ev[0] < best[0][0]):
                best = (ev, plan)
        if best is None:
            closed.add(t)
            continue
        (_, dx, new), plan = best
        commit(plan, new)
        c1 = centre_of()
        if abs(c1 - centre) > 1e-9:
            closed.clear()                      # the centre moved: every tap is judged again
        centre, cost = c1, total()
        closed -= set(new)
        done += 1; moves += len(plan); sinks_moved += sum(asz[k] for k in plan); xadd += dx
    return dict(rounds=done, moves=moves, sinks_moved=sinks_moved, centre_before_ps=round(centre0, 1), centre_ps=round(centre, 1),
                cost_before=round(cost0, 1), cost_after=round(cost, 1), xpairs_added=round(xadd, 1))


def arm_stats(tap_of_sink, sinks, cxy, pairs, cap, span, short_um, min_sinks=100, lat_model=None, lat_window=40.0, lat_centre=None):
    per = defaultdict(list)
    for i, t in enumerate(tap_of_sink):
        if t is not None:
            per[t].append(i)
    rows = {}
    for t, mem in per.items():
        p = [(sinks[i][1], sinks[i][2]) for i in mem]
        tx, ty = cxy.get(t, (None, None))
        reach = max(abs(x - tx) + abs(y - ty) for x, y in p) if tx is not None else None
        rows[t] = dict(load=len(mem), box_wh=round(box_wh(p), 1), reach=None if reach is None else round(reach, 1),
                       lat_ps=round(lat_ps(len(mem), box_wh(p), lat_model), 1), span_um=round(as_span(span).at(len(mem)), 1))
    lat, _ = lat_spread({t: (len(mem), box_wh([(sinks[i][1], sinks[i][2]) for i in mem])) for t, mem in per.items()}, lat_model, lat_centre,
                        lat_window, min_sinks)
    idx = {s[0]: i for i, s in enumerate(sinks)}
    xt = xt_short = tot = 0
    xt_cap = set()
    for a, b in pairs:
        ia, ib = idx.get(a), idx.get(b)
        if ia is None or ib is None:
            continue
        tot += 1
        if tap_of_sink[ia] != tap_of_sink[ib]:
            xt += 1
            xt_cap.add(ib)
            if abs(sinks[ia][1] - sinks[ib][1]) + abs(sinks[ia][2] - sinks[ib][2]) <= short_um:
                xt_short += 1
    loads = [r["load"] for r in rows.values()]
    return dict(taps_loaded=len(rows), max_load=max(loads, default=0), over_cap=sorted(t for t, r in rows.items() if r["load"] > cap),
                max_box_wh=max((r["box_wh"] for r in rows.values()), default=0.0),
                over_span=sorted(t for t, r in rows.items() if r["box_wh"] > r["span_um"] + 0.05),
                max_reach=max((r["reach"] for r in rows.values() if r["reach"] is not None), default=0.0),
                pairs=tot, cross_tap_pairs=xt, cross_tap_short_pairs=xt_short, cross_tap_endpoints=len(xt_cap),
                min_load=min(loads, default=0), under_min=sum(1 for v in loads if v < min_sinks),
                # under-minimum taps whose sink box already fills 2/3 of the span: a sparse region, no neighbour can be merged in
                under_min_sparse=sum(1 for r in rows.values() if r["load"] < min_sinks and r["box_wh"] >= 0.67 * r["span_um"]),
                unassigned_sinks=sum(1 for t in tap_of_sink if t is None), lat=lat,
                top=sorted(([t, r["load"], r["box_wh"]] for t, r in rows.items()), key=lambda r: -r[1])[:8], per_tap=rows)


def arm_a(d):
    """the current construct: the dump's own tap per sink when it was taken after the kit split (more than one tap net loaded), else nearest."""
    nets = {s[3] for s in d["sinks"]}
    if d.get("split") == "split" or (d.get("split") is None and (len(nets) > 1 or not d["taps"])):
        return [s[3] for s in d["sinks"]], "as-built (kit clock_taps.tcl split in the dump)"
    taps = d["taps"]
    return [min(taps, key=lambda t: (abs(taps[t][0] - s[1]) + abs(taps[t][1] - s[2]), tap_order(t))) for s in d["sinks"]], \
        "nearest-plan-tap model (dump before the split; cap pass not modelled)"


def run(d, pitch=150.0, target=1000, cap=1500, span=300.0, reach=200.0, pair_um=60.0, atom_max=64, clear=CLEAR_UM, short_um=60.0, fill_holes=False, min_sinks=100, fill_rounds=4, atom_span_frac=0.67, new_penalty=30.0, pair_rounds=2, method="agglo", hi=None, min_keep_frac=0.3,
        lat_rounds=400, lat_window=40.0, lat_xpair_ps=60.0, lat_model=None, waive=None, lat_under_pairs=50.0, span_heavy=0.0,
        lat_ref_box=None):
    """short_um: the report threshold of a SHORT cross-tap pair (hold-risk proxy), independent of the atom radius pair_um.
    lat_rounds > 0 runs lat_balance (latency cost term) after the fallback; waive {check: reason} waives acceptance checks."""
    sinks = d["sinks"]
    pts = [(s[1], s[2]) for s in sinks]
    span = Span(span, span_heavy, target, lat_model or LAT_MODEL)       # load-scaled when span_heavy > 0 (module text)
    if lat_ref_box is None:             # merge cost OPT-IN (OWNER 11-29: QC / S81 post-CTS TNS worse with it); --lat-ref-box LAT_REF_BOX_UM turns it on
        lat_ref_box = 0.0
    cost = LatCost(lat_ref_box, target, lat_xpair_ps, lat_model or LAT_MODEL)       # merge cost, off when lat_ref_box 0 (module text)
    cands = candidate_grid(d["die"], d["macros"], d["taps"], pitch, clear)
    cxy = {n: (x, y) for n, x, y, _ in cands}
    a_tap, a_basis = arm_a(d)
    # load-scaled: an atom must fit the tightest tap it may join (a 200 um pair chain cannot sit in a 120 um heavy tap)
    atoms = atoms_of(sinks, d["pairs"], pair_um, atom_max, (span.at(target) if span.heavy else float(span)) * atom_span_frac, d.get("groups"))
    sidx = {s[0]: i for i, s in enumerate(sinks)}
    atom_of = {i: k for k, a in enumerate(atoms) for i in a}
    fixed = {atom_of[sidx[inst]]: d["fixed"][key] for inst, key in d.get("groups", {}).items()
             if key in d.get("fixed", {}) and inst in sidx}
    if method == "agglo":
        hi = int(hi if hi is not None else max(target, int(0.93 * cap)))
        clusters, pins = agglomerate(atoms, pts, d["pairs"], sidx, hi, span, fixed, min_keep=min_keep_frac * target, cap_abs=cap,
                                     cost=cost, force_below=min_sinks)
        tap_of_atom, added, unassigned = site_clusters(clusters, atoms, pts, cands, cap, span, reach, d["die"], d["macros"], clear,
                                                       bool(fill_holes and pitch > 0), new_penalty, pins, cost,
                                                       atom_pairs(atoms, d["pairs"], sidx) if cost.on else None)
        holes_before = sum(len(atoms[k]) for k in unassigned)
        if added:
            cands = cands + added
        rounds = 1 if added else 0
        added = []
    else:
        tap_of_atom, unassigned = capacitated(atoms, pts, cands, target, cap, span, reach, min_sinks, fixed, new_penalty)
    if method != "agglo":
        added = hole_sites(atoms, unassigned, pts, d["die"], d["macros"], cands, clear, reach) if unassigned else []
        holes_before = sum(len(atoms[k]) for k in unassigned)
        rounds = 0
        while fill_holes and added and rounds < fill_rounds:       # each round adds a legal site per remaining hole cluster
            rounds += 1
            nh = sum(1 for c in cands if c[0].startswith("hole_"))
            cands = cands + [(f"hole_{nh + j}", x, y, False) for j, (_, x, y, _) in enumerate(added)]
            tap_of_atom, unassigned = capacitated(atoms, pts, cands, target, cap, span, reach, min_sinks, fixed, new_penalty)
            added = hole_sites(atoms, unassigned, pts, d["die"], d["macros"], cands, clear, reach) if unassigned else []
    cxy = {n: (x, y) for n, x, y, _ in cands}
    remaining_sites = [[n, x, y] for n, x, y, _ in added] if rounds else []
    if method == "agglo":
        remaining_sites = []
    refined = refine_pairs(atoms, pts, d["pairs"], sidx, tap_of_atom, cxy, cap, span, reach, pair_rounds, set(fixed), cost) if pair_rounds else 0
    n_cluster_miss = sum(len(atoms[k]) for k in unassigned)
    unassigned = rescue(atoms, pts, d["pairs"], sidx, unassigned, tap_of_atom, cxy, cap, span, reach, cost)
    rescued = n_cluster_miss - sum(len(atoms[k]) for k in unassigned)
    fb, fb_over = fallback(atoms, pts, unassigned, tap_of_atom, cxy, cap, span) if unassigned else (0, 0)
    unassigned = [k for k in unassigned if k not in tap_of_atom]
    lat_model = lat_model or LAT_MODEL

    def sink_taps():
        out = [None] * len(sinks)
        for k, a in enumerate(atoms):
            for i in a:
                out[i] = tap_of_atom.get(k)
        return out
    pre = arm_stats(sink_taps(), sinks, cxy, d["pairs"], cap, span, short_um, min_sinks, lat_model, lat_window)      # before the latency pass
    lb = lat_balance(atoms, pts, d["pairs"], sidx, tap_of_atom, cxy, cap, span, reach, lat_model, lat_window, lat_xpair_ps, min_sinks,
                     lat_rounds, set(fixed), lat_under_pairs, cost=cost) if lat_rounds > 0 else None
    b_tap = sink_taps()
    A = arm_stats(a_tap, sinks, dict(cxy, **d["taps"]), d["pairs"], cap, span, short_um, min_sinks, lat_model, lat_window)
    B = arm_stats(b_tap, sinks, cxy, d["pairs"], cap, span, short_um, min_sinks, lat_model, lat_window)
    centre = round(B["lat"]["centre_ps"], 1)
    used = set(t for t in b_tap if t)
    grid = dict(pitch_um=pitch, candidates=len(cands), existing=sum(1 for c in cands if c[3]),
                new=sum(1 for c in cands if not c[3]), used=len(used), used_new=sum(1 for c in cands if not c[3] and c[0] in used),
                existing_unused=sorted((c[0] for c in cands if c[3] and c[0] not in used), key=tap_order),
                existing_on_macro=sorted((n for n, (x, y) in d["taps"].items() if blocked(x, y, d["die"], [b for _, b in d["macros"]], 0.0)), key=tap_order))
    holes = [dict(sinks=len(atoms[k]), median=[round(v, 1) for v in median_pt([pts[i] for i in atoms[k]])]) for k in unassigned][:200]
    grid["hole_sites"] = [[n, x, y] for n, x, y, _ in (added if not rounds else [c for c in cands if c[0].startswith("hole_")])]
    grid["remaining_hole_sites"] = remaining_sites
    grid["fill_rounds"] = rounds
    grid["holes_before_fill"] = holes_before
    grid["filled"] = rounds > 0
    B["fallback_sinks"] = fb
    B["fallback_overspan"] = fb_over
    B["rescued_sinks"] = rescued
    B["pair_moves"] = refined
    fails = {k: v for k, v in (("fallback", fb), ("under_min", B["under_min"]), ("over_cap", len(B["over_cap"])),
                               ("over_span", len(B["over_span"])), ("unassigned", B["unassigned_sinks"])) if v}
    waive = {k: str(v).strip() for k, v in (waive or {}).items()}
    bad = sorted(k for k, v in waive.items() if k not in GATE_CHECKS or len(v) < 4)
    if bad:
        raise ValueError(f"waive: {bad} (a check of {GATE_CHECKS} with a reason of >= 4 characters)")
    waived = {k: waive[k] for k in fails if k in waive}
    accept = dict(status="PASS" if not fails else ("WAIVED" if len(waived) == len(fails) else "FAIL"), fails=fails, waived=waived,
                  open={k: v for k, v in fails.items() if k not in waived})
    ok = not B["over_cap"] and not B["over_span"] and not unassigned and not fb      # the 11-28 verdict (no under_min); the gate is `accept`
    lat = dict(model={k: lat_model[k] for k in sorted(lat_model)}, window_ps=lat_window, xpair_ps=lat_xpair_ps, rounds_max=lat_rounds,
               centre_ps=centre, before={k: v for k, v in pre["lat"].items()}, after=B["lat"], arm_a=A["lat"], balance=lb,
               before_cross_tap_endpoints=pre["cross_tap_endpoints"], before_cross_tap_pairs=pre["cross_tap_pairs"],
               before_under_min=pre["under_min"], before_max_load=pre["max_load"], before_over_span=len(pre["over_span"]))
    rep = dict(sinks=len(sinks), pairs=len(d["pairs"]), atoms=len(atoms), macros=len(d["macros"]), groups=len(set(d.get("groups", {}).values())), fixed_groups=len(d.get("fixed", {})),
               params=dict(pitch=pitch, target=target, cap=cap, span=float(span), reach=reach, pair_um=pair_um, atom_max=atom_max, clear=clear, short_um=short_um, min_sinks=min_sinks, fill_rounds=fill_rounds, atom_span_frac=atom_span_frac, new_penalty=new_penalty, pair_rounds=pair_rounds, method=method, hi=hi, min_keep_frac=min_keep_frac,
                           lat_rounds=lat_rounds, lat_window=lat_window, lat_xpair_ps=lat_xpair_ps, lat_under_pairs=lat_under_pairs,
                           lat_ref_box=cost.ref_box, lat_ref_ps=round(cost.lref, 1) if cost.on else None,
                           span_heavy=span.heavy, span_floor=round(span.floor, 1), span_at_target=round(span.at(target), 1),
                           span_at_min_sinks=round(span.at(min_sinks), 1)),
               arm_a_basis=a_basis, A={k: v for k, v in A.items() if k != "per_tap"}, B={k: v for k, v in B.items() if k != "per_tap"},
               grid=grid, holes=holes, verdict="PASS" if ok else "FAIL", accept=accept, lat=lat,
               config="in-kit" if pitch <= 0 else "offline", dump_stage=(d.get("meta") or {}).get("stage", "unknown"))
    return rep, cands, b_tap, dict(A=A["per_tap"], B=B["per_tap"])


def summary(rep):
    A, B, g, L = rep["A"], rep["B"], rep["grid"], rep["lat"]
    return (f"TAP_ASSIGN {rep['verdict']} sinks {rep['sinks']} pairs {rep['pairs']} | A max {A['max_load']} over_cap {len(A['over_cap'])} "
            f"box {A['max_box_wh']} over_span {len(A['over_span'])} xtap {A['cross_tap_pairs']} (short {A['cross_tap_short_pairs']}, "
            f"endpoints {A['cross_tap_endpoints']}) taps {A['taps_loaded']} min {A['min_load']} "
            f"| B max {B['max_load']} over_cap {len(B['over_cap'])} box {B['max_box_wh']} over_span {len(B['over_span'])} reach {B['max_reach']} "
            f"xtap {B['cross_tap_pairs']} (short {B['cross_tap_short_pairs']}, endpoints {B['cross_tap_endpoints']}) taps {B['taps_loaded']} "
            f"min {B['min_load']} under_min {B['under_min']} pair_moves {B['pair_moves']} unassigned {B['unassigned_sinks']} "
            f"fallback {B['fallback_sinks']} (over span {B.get('fallback_overspan', 0)}) | grid pitch {g['pitch_um']} cand {g['candidates']} (existing {g['existing']}, new {g['new']}) "
            f"used {g['used']} (new {g['used_new']}) hole_sinks {g['holes_before_fill']} hole_sites {len(g['hole_sites'])}"
            f"{' FILLED' if g['filled'] else ''}"
            f" | lat A {A['lat']['min_ps']:.0f}..{A['lat']['max_ps']:.0f} (spread {A['lat']['spread_ps']:.0f}) B before "
            f"{L['before']['min_ps']:.0f}..{L['before']['max_ps']:.0f} (spread {L['before']['spread_ps']:.0f}, outside {L['before']['outside_window']}) "
            f"after {L['after']['min_ps']:.0f}..{L['after']['max_ps']:.0f} (spread {L['after']['spread_ps']:.0f}, outside {L['after']['outside_window']}) "
            f"centre {L['centre_ps']:.0f} window {L['window_ps']:.0f} moves {(L['balance'] or {}).get('moves', 0)}")


def accept_line(rep):
    """the acceptance verdict of Arm B: `TAP_ASSIGN ACCEPT PASS|WAIVED|FAIL: ...` (FAIL = not for launch, exit EXIT_ACCEPT_FAIL)"""
    a, B = rep["accept"], rep["B"]
    cnt = (f"fallback {B['fallback_sinks']} (fallback_overspan {B.get('fallback_overspan', 0)}) under_min {B['under_min']} (sparse, box >= 0.67 span: {B['under_min_sparse']}) over_cap {len(B['over_cap'])} over_span {len(B['over_span'])} "
           f"unassigned {B['unassigned_sinks']}")
    g = rep["grid"]
    cnt += f" rescued {B.get('rescued_sinks', 0)} [dump stage {rep.get('dump_stage', 'unknown')}]"
    cnt += (" [config in-kit: plan ports only, pitch 0]" if rep.get("config") == "in-kit" else
            f" [config OFFLINE: candidate grid pitch {g['pitch_um']:g}{', holes filled' if g['filled'] else ''}; NOT the in-kit check, "
            f"run with --kit before launch]")
    if a["status"] == "PASS":
        return f"TAP_ASSIGN ACCEPT PASS: {cnt}"
    w = "; ".join(f"{k} waived ({v})" for k, v in sorted(a["waived"].items()))
    if a["status"] == "WAIVED":
        return f"TAP_ASSIGN ACCEPT WAIVED: {cnt}; {w}"
    return (f"TAP_ASSIGN ACCEPT FAIL: {cnt}; failed {' '.join(sorted(a['open']))}{'; ' + w if w else ''}; not for launch "
            f"(fix the plan taps, or --waive CHECK=REASON)")


def lat_targets(per_b, model=None, target=None):
    """per_b {tap: {load, box_wh, ...}} -> (common target ps, rows [(tap, sinks, box_wh, pred_ps, delta_ps, note)]).  delta = target -
    prediction = the delay to ADD at that tap; note PAD (delta > 0), OK, or LATE (prediction above the target: no pad can meet it)."""
    pred = {t: lat_ps(r["load"], r["box_wh"], model) for t, r in per_b.items() if r["load"] > 0}
    if not pred:
        return 0.0, []
    target = max(pred.values()) if target is None else float(target)
    rows = []
    for t in sorted(pred, key=tap_order):
        dlt = target - pred[t]
        rows.append((t, per_b[t]["load"], per_b[t]["box_wh"], round(pred[t], 1), round(dlt, 1), "LATE" if dlt < -0.05 else ("PAD" if dlt > 0.05 else "OK")))
    return target, rows


SDC_LAT_RE = re.compile(r"set_clock_latency -source -(early|late) -clock (\S+) (-?[0-9.]+) \[get_ports \{?([A-Za-z0-9_\[\] ]+?)\}?\]")


def sdc_bases(text, clock="clk"):
    """{port: {early: ps, late: ps}} of the kit constraint.sdc per-port source latency lines of `clock` (multi-port lines too)"""
    out = {}
    for ln in text.splitlines():
        m = SDC_LAT_RE.match(ln.strip())
        if m and m.group(2) == clock:
            for p in m.group(4).split():
                out.setdefault(p, {})[m.group(1)] = float(m.group(3))
    return out


def lat_sdc(rows, bases, clock="clk"):
    """die-side form of the targets: per port, absolute early / late source latency = the kit's base + delta (the TOOL-CLKSKEW line
    format) -> (sdc text, {port: [early, late]} for sdc_lint.json tap_offset_ps)"""
    lines = [f"# TOOL-TAPASSIGN per-tap source latency: base + predicted delta for {len(rows)} ports (a die contract; not with the in-kit pad)"]
    lint = {}
    for t, _, _, _, dlt, _ in rows:
        e = bases.get(t, {}).get("early", 0.0) + dlt
        l = bases.get(t, {}).get("late", 0.0) + dlt
        lines.append(f"set_clock_latency -source -early -clock {clock} {e:.4f} [get_ports {{{t}}}]")
        lines.append(f"set_clock_latency -source -late -clock {clock} {l:.4f} [get_ports {{{t}}}]")
        lint[t] = [round(e, 4), round(l, 4)]
    return "\n".join(lines) + "\n", lint


def parse_waive(items):
    out = {}
    for it in items or ():
        k, sep, v = it.partition("=")
        k, v = k.strip(), v.strip()
        if not sep or k not in GATE_CHECKS or len(v) < 4:
            raise ValueError(f"--waive {it!r}: CHECK=REASON with CHECK one of {' '.join(GATE_CHECKS)} and a reason of >= 4 characters")
        out[k] = v
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("report")
    r.add_argument("dump")
    r.add_argument("--pitch", type=float, default=150.0)
    r.add_argument("--target", type=int, default=1000)
    r.add_argument("--cap", type=int, default=1500)
    r.add_argument("--span", type=float, default=300.0)
    r.add_argument("--span-heavy", type=float, default=SPAN_HEAVY_UM,
                   help="load-scaled span: box W+H um of a tap at --target sinks; lighter taps get more, up to --span (0 = flat --span)")
    r.add_argument("--span-limits", help="write tap / load / span limit um (the span guard of tap_assign_apply.tcl reads it)")
    r.add_argument("--reach", type=float, default=200.0)
    r.add_argument("--pair-um", type=float, default=60.0)
    r.add_argument("--atom-max", type=int, default=64)
    r.add_argument("--clear", type=float, default=CLEAR_UM)
    r.add_argument("--min-sinks", type=int, default=100)
    r.add_argument("--fill-holes", action="store_true", help="add one legal site per grid hole (reported as hole_sites) and re-place")
    r.add_argument("--fill-rounds", type=int, default=4)
    r.add_argument("--new-penalty", type=float, default=30.0, help="um added to the distance of a new (non-port) candidate")
    r.add_argument("--pair-rounds", type=int, default=2, help="pair-majority refinement rounds (0 = off)")
    r.add_argument("--method", choices=("agglo", "nearest"), default="agglo",
                   help="agglo: pair-graph agglomeration, then sites (default); nearest: capacitated nearest-first")
    r.add_argument("--min-keep-frac", type=float, default=0.3, help="agglo: clusters under this fraction of --target are dissolved into neighbours")
    r.add_argument("--hi", type=int, help="agglo cluster size bound (default max(target, 0.93*cap))")
    r.add_argument("--atom-span-frac", type=float, default=0.67, help="atom box W+H cap as a fraction of --span")
    r.add_argument("--lat-ref-box", type=float, default=None,
                   help=f"merge cost: box W+H um of the reference tap at --target sinks; insertion over it must be paid by joined pairs "
                        f"(0 = off, the default; opt in with {LAT_REF_BOX_UM:g})")
    r.add_argument("--lat-rounds", type=int, default=400, help="latency balance rounds (0 = pass off)")
    r.add_argument("--lat-window-ps", type=float, default=40.0, help="predicted insertion window around the sink-weighted median")
    r.add_argument("--lat-xpair-ps", type=float, default=60.0, help="cost of one added cross-tap pair, in sink ps of excess insertion")
    r.add_argument("--lat-under-pairs", type=float, default=50.0, help="cost of a loaded tap under --min-sinks, in added cross-tap pairs")
    r.add_argument("--lat-model", help="JSON {c0, ln_n, wh}: ps = c0 + ln_n*ln(sinks) + wh*(box W+H um); default the t27 calibration")
    r.add_argument("--lat-targets", help="write tap / sinks / box / predicted ps / target ps / delta ps / note")
    r.add_argument("--lat-target-ps", type=float, help="common insertion target of --lat-targets (default the latest predicted tap)")
    r.add_argument("--lat-sdc", help="write the deltas as per-port source latency lines (needs --lat-sdc-base)")
    r.add_argument("--lat-sdc-base", help="the kit constraint.sdc the base early / late per port is read from")
    r.add_argument("--lat-sdc-clock", default="clk")
    r.add_argument("--waive", action="append", default=[], metavar="CHECK=REASON",
                   help=f"waive one acceptance check ({' '.join(GATE_CHECKS)}) with a reason; repeatable")
    r.add_argument("--kit", action="store_true", help="the in-kit configuration: the dump's own ports only (--pitch 0), no hole fill; "
                   "takes a dump written at the clock_taps hook only (X stage hook)")
    r.add_argument("--assume-hook", metavar="REASON", help="with --kit: accept a dump without `X stage hook` (a kit dump older than the stage line)")
    r.add_argument("--json")
    r.add_argument("--assign")
    r.add_argument("--grid")
    a = ap.parse_args(argv)
    d = read_dump(a.dump)
    if d["die"] is None or not d["sinks"]:
        print("TAP_ASSIGN REFUSED: dump has no D line or no S lines", file=sys.stderr)
        return 4
    if a.kit:
        a.pitch, a.fill_holes = 0.0, False
        stage = (d.get("meta") or {}).get("stage")
        if stage != "hook":
            if not (a.assume_hook and len(a.assume_hook.strip()) >= 4 and stage is None):
                print(f"TAP_ASSIGN REFUSED: --kit judges the kit's own sink set, a dump written at the clock_taps hook (X stage hook); this "
                      f"dump is stage {stage or 'unknown'}.  Use the kit's RESULTS_DIR/tap_assign_dump.tsv or tap_assign_dump.sh (replay), "
                      f"or --assume-hook REASON for a kit dump older than the stage line", file=sys.stderr)
                return 4
            d.setdefault("meta", {})["stage"] = f"hook (assumed: {a.assume_hook.strip()})"
    try:
        waive = parse_waive(a.waive)
        model = load_lat_model(a.lat_model) if a.lat_model else None
        if a.lat_sdc and not a.lat_sdc_base:
            raise ValueError("--lat-sdc needs --lat-sdc-base KIT/constraint.sdc")
    except (ValueError, OSError) as e:
        print(f"TAP_ASSIGN REFUSED: {e}", file=sys.stderr)
        return 4
    rep, cands, b_tap, per = run(d, a.pitch, a.target, a.cap, a.span, a.reach, a.pair_um, a.atom_max, a.clear, fill_holes=a.fill_holes, min_sinks=a.min_sinks, fill_rounds=a.fill_rounds, atom_span_frac=a.atom_span_frac, new_penalty=a.new_penalty, pair_rounds=a.pair_rounds, method=a.method, hi=a.hi, min_keep_frac=a.min_keep_frac,
                                 lat_rounds=a.lat_rounds, lat_window=a.lat_window_ps, lat_xpair_ps=a.lat_xpair_ps, lat_model=model, waive=waive, lat_under_pairs=a.lat_under_pairs, span_heavy=a.span_heavy,
                                 lat_ref_box=a.lat_ref_box)
    target, rows = lat_targets(per["B"], model, a.lat_target_ps)
    rep["lat"]["target_ps"] = round(target, 1)
    rep["lat"]["late_taps"] = [r[0] for r in rows if r[5] == "LATE"]
    if a.lat_targets:
        m = rep["lat"]["model"]
        head = (f"# TAP_ASSIGN per-tap insertion targets: pred_ps = {m['c0']} + {m['ln_n']} * ln(sinks) + {m['wh']} * box_wh_um "
                f"(rms {m.get('rms_ps', '?')} ps); delta_ps = target_ps - pred_ps = the delay to ADD at the tap (LATE: no pad can meet the target)\n"
                "tap\tsinks\tbox_wh_um\tpred_ps\ttarget_ps\tdelta_ps\tnote\n")
        Path(a.lat_targets).write_text(head + "".join(f"{t}\t{n}\t{wh}\t{p}\t{target:.1f}\t{dl}\t{note}\n" for t, n, wh, p, dl, note in rows))
    if a.lat_sdc:
        text, lint = lat_sdc(rows, sdc_bases(Path(a.lat_sdc_base).read_text(), a.lat_sdc_clock), a.lat_sdc_clock)
        Path(a.lat_sdc).write_text(text)
        Path(a.lat_sdc + ".lint.json").write_text(json.dumps(dict(tap_offset_ps=lint), indent=1, sort_keys=True))
    if a.json:
        Path(a.json).write_text(json.dumps(dict(rep, per_tap=per), indent=1, sort_keys=True))
    if a.span_limits:
        Path(a.span_limits).write_text("".join(f"{t}\t{r['load']}\t{r['span_um']}\n" for t, r in sorted(per["B"].items())))
    if a.assign:
        Path(a.assign).write_text("".join(f"{s[0]}\t{t}\n" for s, t in zip(d["sinks"], b_tap) if t))
    if a.grid:
        Path(a.grid).write_text(json.dumps([dict(name=n, xy=[x, y], existing=e) for n, x, y, e in cands], indent=1))
    print(summary(rep))
    print(accept_line(rep))
    return EXIT_ACCEPT_FAIL if rep["accept"]["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
