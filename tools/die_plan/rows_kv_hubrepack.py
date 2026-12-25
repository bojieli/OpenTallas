#!/usr/bin/env python3
"""rows_kv_hubrepack.py PLAN_IN PLAN_OUT REPORT   (KV-AREA-HUB 12-08; script row for row_gate, run from the launch tree root)

OWNER 12-08 01:55 (verbatim): "the narrow channels and placement problems and register movements and KV die area increase should be
done immediately".  Re-pack of the hard macros INSIDE the five KV hub types; type outlines, buses, face windows, pins are unchanged.

Rule (measured on the real pin positions inside the facing span, not side totals): a channel needs >= 150 um where more than 1000
pins face into it, >= 60 um where >= 64 face, >= 30 um otherwise (macro-macro and macro-outline).  Every macro that breaks it moves to
the nearest legal origin (steps of 8.64 um: PG strap, track and site phase are kept), biggest first, keeping 50 um (then 30 / 10 / 0)
off station / relay registers and soft landing bands.  hub_Wi's PHY row does not fit under the rule where it stands: it starts from
explicit hints (HINTS).  Hard cores move through the street_rule legalize pipeline (stations, ft sites, taps, reset re-select follow;
stages are added where a hop passes reach); LEF content macros (SRAM, PLL) are moved in the plan first.  Kit-sited pad RAMs
(partition_types[t].pad_ram) get clear_um / edge_um 20.

  env KV_HUBREPACK_TYPES       comma list (default the five hubs)
      KV_HUBREPACK_RESET_RESEL street_rule reset_resel (default 1)
      --plan-dir DIR (argument)  sidecar directory; needed when PLAN_IN is not beside them (a gate's work/ directory)
      KV_HUBREPACK_TARGETS     JSON {type: {inst: [dx, dy]}}: designed moves instead of the solver (used by rows_kv_hgiland.py).
                               A key "band:NAME" (COORD 12-16, KV-HUBC hub_Wi / R59 wide) shifts landing band
                               clock.landing_contract.bands[NAME] (rect_um / rects_um) by [dx, dy] BEFORE the legaliser, so the
                               legaliser, the tap freeze, collector_reach and the receipt all see the moved band.  A band move is
                               refused unless every moved rect stays inside the outline, off every hard core's FINAL footprint and
                               off every other band rect (overlaps already in the input plan excepted); the receipt records it.
      KV_HUBREPACK_JOBS        legalizer processes (default 5)
      KV_HUBREPACK_SOLVE_ONLY  1 = solve and report the gaps only, write the content moves + positions without street_rule (offline)
      OT_KVS_TOOLS             die_plan tools directory (default ./tools/die_plan)
      --stable-tap-names (argument; KV-PV2NE 12-16, COORD for KV-HUBC hub_Wi): the legaliser re-derives density taps, so the names of
               a moved hub (clock ports the die tree binds to) shift.  With this flag every applied type's PRE-move tap_grid is frozen
               on the output as clock.tap_mode explicit (tap_recipe density and tap_max_sinks kept), and only a tap that a MOVED core's
               new footprint covers moves, name kept, to the nearest legal site within STABLE_TAP_RADIUS_UM
               (apply_hard_core_move_override.freeze_taps, the same function and rules as that tool).  collector_reach.type_findings
               runs on every applied type before / after: a new or worse finding refuses.  PLAN_OUT.receipt.json (out_sha256 = the
               written plan) carries "tap_freeze": {type: {mode, taps, site_moves}}; tap_rebind.py check reads it and lists exactly
               those moves as TAPREBIND-SITEMOVE.  Without the flag nothing changes.
  rows_kv_hubrepack.py finalize PLAN_IN PLAN_OUT [--types T,..]   (COORD 12-16: the receipt binds the FINAL file bytes)
               The LAST write of a row: a caller that edits PLAN_OUT after the legaliser (R59 / KV-HUBC rows_kv_hubcdc.py band
               shifts, a re-indent) runs this after its edits.  On the final plan it re-derives, per frozen type, the name-kept site
               moves against PLAN_IN (tap names must be identical; every moved tap's old site must lie under a moved core's final
               footprint + tap clearance), re-validates the explicit table, re-runs collector_reach (new or worse refuses), and
               rewrites PLAN_OUT.receipt.json with out_sha256 = sha256(PLAN_OUT).  tap_rebind.py check FAILs (TAPREBIND-RECEIPT) a
               plan whose receipt does not bind its bytes.  The --stable-tap-names row itself ends with this step.
"""
import copy
import json
import os
import re
import sys
from bisect import bisect_left, bisect_right
from pathlib import Path

G = 8.64
HUBS = ("kv3_hub_Wi", "kv3_hub_Ei", "kv3_hub_Wo", "kv3_hub_Eo", "kv3_hub_C")
# kit-sited pad RAMs: 20 um meets the demand rule (789 pins need 19 um RAM to RAM); 60 um pushed them 1.7 mm off their target (measured)
PAD_RAM_CLEAR = 20.0
# (register clearance um, search radius um): nearness first, register clearance second.  None = soft bands only (no overlap)
TIERS = ((50.0, 60.0), (30.0, 60.0), (10.0, 60.0), (50.0, 130.0), (30.0, 130.0), (10.0, 130.0), (0.0, 130.0), (None, 130.0),
         (30.0, 260.0), (0.0, 260.0), (None, 260.0), (30.0, 1e9), (0.0, 1e9), (None, 1e9))
# hints: inst suffix -> (dx, dy) from the base origin, placed FIRST in this order (a relative start, so a base widened by empty
# streets keeps it).  Everything not hinted stays put when it is already legal.
HINTS = {
    # all 22 macros placed: annealed for the fewest missing 405-um stages over the core_conns links (sa seed 1: stage-bits 57,383 -> 37,914,
    # core-to-core bits over 405 um 25,274 -> 20,380), channel rule held (u_row stays: see FIXED)
    "kv3_hub_Wi": [
        ("ingest_eng", (-103.68, -0.0)), ("core_order", (-60.48, 0.0)), ("cdc_ch", (-25.92, 8.64)),
        ("cdc_pc", (803.52, -164.16)), ("core_peer", (34.56, -190.08)), ("core_tx", (-432.0, -561.6)),
        ("core_rx", (-69.12, -241.92)), ("core_guard", (544.32, 69.12)), ("core_queue", (-95.04, 535.68)),
        ("core_prompt", (-224.64, 138.24)), ("cdc_hi", (-933.12, 794.88)), ("cdc_ci", (-578.88, 803.52)),
        ("phy_pad", (1002.24, 371.52)), ("phy_adp_0", (587.52, 319.68)), ("phy_adp_1", (682.56, 794.88)),
        ("phy_adp_2", (777.6, 397.44)), ("phy_adp_3", (233.28, 293.76)), ("phy_adp_4", (734.4, 293.76)),
        ("phy_adp_5", (665.28, 103.68)), ("phy_adp_6", (717.12, 129.6)), ("phy_adp_7", (570.24, 639.36)),
        ],
    # ft63 east of ft64 by > 150 um (1,455 pins face), ft64 150 um off the W face (1,120 pins)
    "kv3_hub_Ei": [("cl_ft64_i", (25.92, 0.0)), ("cl_ft63_i", (155.52, 0.0)), ("cl_ft57_i", (0.0, 0.0)), ("cl_ft49_i", (51.84, 0.0))],
    # stacks 60 um off the N / S edges, their xo landing cores 60 um off the stacks, ft3 / ft2 150 um apart
    "kv3_hub_Wo": [("astk_WS", (8.64, 34.56)), ("astk_WN", (8.64, -34.56)), ("WS__u_strip_u_strip_g_ep_N__u_ep_xo", (0.0, 60.48)),
                   ("WN__u_strip_u_strip_g_ep_N__u_ep_xo", (0.0, -60.48)), ("cl_ft3_i", (-51.84, 0.0)), ("cl_ft2_i", (-103.68, 0.0))],
    "kv3_hub_Eo": [("astk_ES", (-8.64, 34.56)), ("astk_EN", (-8.64, -34.56)), ("ES__u_strip_u_strip_g_ep_N__u_ep_xo", (0.0, 60.48)),
                   ("EN__u_strip_u_strip_g_ep_N__u_ep_xo", (0.0, -60.48)), ("cl_ft30_i", (95.04, 0.0)), ("cl_ft29_i", (0.0, 51.84))],
}


# macros that stay at their base site.  kv3_hub_Wi u_row (SRAM leaf inside contents.physical_parts): reset_tree's lef_origin obstacle
# model does not see physical_parts, so moved anywhere near its N-face pins it gets republished collector relays on top of it (9
# measured at +52 / -320 um); its open PD-LINT row (landing-band flops within 5 um of its pin-less N edge, MED) is NOT fixed here
FIXED = {"kv3_hub_Wi": ("u_rowtx.u_row",)}


# ------------------------------------------------------------------------------------------------ geometry / pins
def lef(path):
    txt = Path(path).read_text()
    m = re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", txt)
    w, h = float(m.group(1)), float(m.group(2))
    pins = []
    for pm in re.finditer(r"\n\s*PIN\s+(\S+)(.*?)\n\s*END\s+(\S+)", txt, re.S):
        name, body = pm.group(1), pm.group(2)
        if re.search(r"USE\s+(CLOCK|POWER|GROUND)", body):
            continue
        r = re.search(r"RECT\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", body)
        if r:
            x0, y0, x1, y1 = map(float, r.groups())
            pins.append((name, (x0 + x1) / 2, (y0 + y1) / 2))
    return w, h, pins


EXTRA_ROOTS = []          # the input plan's directory: pin sidecars live beside the plan
PLAN_DIR = []             # --plan-dir DIR: the explicit sidecar directory (searched first, working copy written there)
# plan keys whose string value is a file the row (or the legalizer behind it) must be able to read
REF_KEYS = ("pins_file", "lef", "lib", "sink_bins_file")


def find(root, rel):
    cands = [Path(root) / rel, Path(root) / "physical/die_plan/qwen_kvsys" / rel, Path(root) / "physical/die_plan/qwen_kvsys/plan_of_record" / rel]
    for p in [Path(x) / rel for x in PLAN_DIR] + cands + [Path(x) / rel for x in EXTRA_ROOTS]:
        if p.is_file():
            return p
    return None


_PINCACHE = {}


def core_pins(hc, root):
    key = (str(root), hc.get("pins_file"), hc.get("lef"))
    if key not in _PINCACHE:
        f = hc.get("pins_file") and find(root, hc["pins_file"])
        if f:
            js = json.loads(f.read_text())
            js = js.get("pins", js) if isinstance(js, dict) else js
            _PINCACHE[key] = [(q.get("name") or f"{q['bus']}[{q.get('bit', 0)}]", q["x"], q["y"]) for q in js]
        else:
            f = hc.get("lef") and find(root, hc["lef"])
            if not f:
                raise SystemExit(f"KV_HUBREPACK: {hc.get('inst')}: no pin source ({hc.get('pins_file')}, {hc.get('lef')})")
            _PINCACHE[key] = lef(f)[2]
    return _PINCACHE[key]


class Macro:
    """origin + track offset is the box; faces hold sorted pin positions along the face, relative to the box corner"""

    def __init__(self, name, w, h, x, y, orient="R0", pins=(), kind="core", ref=None):
        self.name, self.w, self.h, self.x, self.y, self.kind, self.ref = name, float(w), float(h), float(x), float(y), kind, ref
        self.x0, self.y0 = self.x, self.y              # base box corner
        f = {"W": [], "E": [], "S": [], "N": []}
        for nm, px, py in pins:
            if "clk" in nm or nm.startswith("strap") or nm in ("VDD", "VSS"):
                continue
            if orient in ("MY", "R180"):
                px = w - px
            if orient in ("MX", "R180"):
                py = h - py
            side = min((px, "W"), (w - px, "E"), (py, "S"), (h - py, "N"))[1]
            f[side].append(py if side in "WE" else px)
        self.faces = {k: sorted(v) for k, v in f.items()}

    def box(self):
        return (self.x, self.y, self.x + self.w, self.y + self.h)

    def count(self, side, lo, hi):
        base = self.y if side in "WE" else self.x
        v = self.faces[side]
        return bisect_right(v, hi - base + 2) - bisect_left(v, lo - base - 2)


def macros_of(t, root, extra=()):
    out = []
    for hc in t.get("hard_cores", []):
        dx, dy = hc.get("track_offset_um", [0, 0])
        out.append(Macro(hc["inst"], *hc["outline_um"], hc["origin_um"][0] + dx, hc["origin_um"][1] + dy, hc.get("orient", "R0"),
                         core_pins(hc, root), "core", hc))
    for c in t.get("contents", []):
        for cc in [c] + list(c.get("physical_parts", [])):
            if cc.get("lef") and "origin_um" in cc:
                nm = cc.get("physical_inst", cc.get("inst", "?")).replace("u_bound.", "")
                out.append(Macro(nm, *cc["outline_um"], *cc["origin_um"], cc.get("orient", "R0"), core_pins(cc, root), "content", cc))
    return out + list(extra)


def req_um(n):
    return 150.0 if n > 1000 else 60.0 if n >= 64 else 30.0


def pair_ok(a, b, eps=0.05):
    """(legal, gap, pins, need) of two placed macros; gap None = diagonal neighbours"""
    xg = max(b.x - (a.x + a.w), a.x - (b.x + b.w))
    yg = max(b.y - (a.y + a.h), a.y - (b.y + b.h))
    if xg < -eps and yg < -eps:
        return False, -1.0, 0, 0.0
    if yg < -0.5:
        lo, hi = max(a.y, b.y), min(a.y + a.h, b.y + b.h)
        l, r = (a, b) if a.x <= b.x else (b, a)
        n = l.count("E", lo, hi) + r.count("W", lo, hi)
        return xg >= req_um(n) - eps, xg, n, req_um(n)
    if xg < -0.5:
        lo, hi = max(a.x, b.x), min(a.x + a.w, b.x + b.w)
        l, r = (a, b) if a.y <= b.y else (b, a)
        n = l.count("N", lo, hi) + r.count("S", lo, hi)
        return yg >= req_um(n) - eps, yg, n, req_um(n)
    return max(xg, yg) >= 30.0 - eps, None, 0, 30.0


def edge_rows(m, W, H):
    return [(side, g, len(m.faces[side]), req_um(len(m.faces[side]))) for side, g in
            (("W", m.x), ("E", W - m.x - m.w), ("S", m.y), ("N", H - m.y - m.h))]


def edge_ok(m, W, H):
    return all(g >= need - 0.05 for _s, g, _n, need in edge_rows(m, W, H))


def short_table(macros, W, H):
    """every pair / outline channel narrower than the rule, with a facing overlap; nothing in between"""
    rows = []
    for i, a in enumerate(macros):
        for b in macros[i + 1:]:
            ok, g, n, need = pair_ok(a, b)
            if not ok and g is not None:
                rows.append(dict(a=a.name, b=b.name, gap=round(g, 2), pins=n, need=need))
        for side, g, n, need in edge_rows(a, W, H):
            if g >= need - 0.05:
                continue
            blocked = any(o is not a and (
                (side == "W" and o.x + o.w <= a.x + .05 and o.y < a.y + a.h and a.y < o.y + o.h) or
                (side == "E" and o.x >= a.x + a.w - .05 and o.y < a.y + a.h and a.y < o.y + o.h) or
                (side == "S" and o.y + o.h <= a.y + .05 and o.x < a.x + a.w and a.x < o.x + o.w) or
                (side == "N" and o.y >= a.y + a.h - .05 and o.x < a.x + a.w and a.x < o.x + o.w)) for o in macros)
            if not blocked:
                rows.append(dict(a=a.name, b="edge_" + side, gap=round(g, 2), pins=n, need=need))
    return rows


# ------------------------------------------------------------------------------------------------ self-check (FAILING)
def demand_um(pins, vertical):
    """PD-AUDIT2 channel target: 1.25 x pins in the facing span / tracks per um (52 vertical channel, 33 horizontal), floor 15"""
    return max(15.0, 1.25 * pins / (52.0 if vertical else 33.0))


def demand_shorts(macros):
    """macro-to-macro channels with facing pins and nothing in between that are narrower than demand_um"""
    out = []
    for i, a in enumerate(macros):
        for b in macros[i + 1:]:
            _ok, g, n, _need = pair_ok(a, b)
            if g is None or g < -0.05 or not n:
                continue
            vert = max(b.y - a.y - a.h, a.y - b.y - b.h) < -0.5          # the macros overlap in y: the channel runs in y
            if vert:
                lo, hi, (l, r) = max(a.y, b.y), min(a.y + a.h, b.y + b.h), (a, b) if a.x <= b.x else (b, a)
                between = any(o is not a and o is not b and o.x >= l.x + l.w - .05 and o.x + o.w <= r.x + .05
                              and o.y < hi and lo < o.y + o.h for o in macros)
            else:
                lo, hi, (l, r) = max(a.x, b.x), min(a.x + a.w, b.x + b.w), (a, b) if a.y <= b.y else (b, a)
                between = any(o is not a and o is not b and o.y >= l.y + l.h - .05 and o.y + o.h <= r.y + .05
                              and o.x < hi and lo < o.x + o.w for o in macros)
            need = demand_um(n, vert)
            if not between and g < need - 0.05:
                out.append("channel %s | %s: %.2f um, %d pins, demand %.1f um" % (a.name, b.name, g, n, need))
    return out


# SHARED reservation check (hub, hgi and pc rows use these two functions).
# access_um: how far in FRONT of a pin-bearing face (over the face's pin span) a die reservation must stay.  Measured (PLACE-KV-PC, pc
# SRAM west faces, 410 pins on M4): a site ON the face blocks 161-273 markers per route; sites 5-40 um in front blocked none; 0-5 um in
# front was not measured; PLACE-KV measured bays 2.6-4.0 um in front of pin faces.  COORD 12-09: 4.0 um is the pc row's default
# (was 2.0 um, PLACE-KV-PC's first number); the hub / hgi self-checks keep footprint overlap only (0).
PIN_ACCESS_UM = 4.0


def rect_vs_macro(rc, m, access_um=0.0):
    """None, or why the reservation rect rc = [x0, y0, x1, y1] conflicts with macro m: 'footprint' (overlaps it) or
    'pin face <W|E|S|N>' (within access_um in front of a pin-bearing face, over that face's pin span)"""
    if m.x < rc[2] and rc[0] < m.x + m.w and m.y < rc[3] and rc[1] < m.y + m.h:
        return "footprint"
    if access_um <= 0:
        return None
    for side, pins in m.faces.items():
        if not pins:
            continue
        if side in "WE":
            lo, hi = m.y + pins[0], m.y + pins[-1]
            gap = (m.x - rc[2]) if side == "W" else (rc[0] - (m.x + m.w))
            span = rc[1] < hi and lo < rc[3]
        else:
            lo, hi = m.x + pins[0], m.x + pins[-1]
            gap = (m.y - rc[3]) if side == "S" else (rc[1] - (m.y + m.h))
            span = rc[0] < hi and lo < rc[2]
        if span and -1e-9 <= gap < access_um:
            return "pin face " + side
    return None


def reservation_conflicts(t, macros, access_um=0.0, kinds=None):
    """every reservation of type t that conflicts with a macro: [{where: reserved_sites_um | die_islands_um | die_bays_um, index, kind,
    rect, macro, why}].  kinds: restrict reserved_sites_um rows to these kinds (islands / bays are always judged)."""
    ck = t.get("clock") or {}
    out = []
    for where, rows in (("reserved_sites_um", ck.get("reserved_sites_um")), ("die_islands_um", ck.get("die_islands_um")),
                        ("die_bays_um", ck.get("die_bays_um"))):
        for i, row in enumerate(rows or []):
            rc = row.get("rect_um") if isinstance(row, dict) else row
            kind = row.get("kind") if isinstance(row, dict) else where
            if not rc or len(rc) < 4 or (where == "reserved_sites_um" and kinds and kind not in kinds):
                continue
            for m in macros:
                why = rect_vs_macro(rc, m, access_um)
                if why:
                    out.append(dict(where=where, index=i, kind=kind, rect=[round(v, 3) for v in rc[:4]], macro=m.name, why=why))
                    break
    return out


def reserved_on_macro(t, macros):
    """reserved clock sites (clock.reserved_sites_um, any kind) that overlap any macro, hard core or content"""
    return ["reserved site (%.2f, %.2f)-(%.2f, %.2f) kind %s on macro %s" % tuple(c["rect"] + [c["kind"], c["macro"]])
            for c in reservation_conflicts(t, macros) if c["where"] == "reserved_sites_um"]


def self_check(plan, types, root):
    """{hub type: [findings]} on the OUTPUT plan; types outside HUBS (designed-move users) are not judged"""
    found = {}
    for tn in types:
        if tn not in HUBS or tn not in plan["partition_types"]:
            continue
        t = plan["partition_types"][tn]
        macros = macros_of(t, root)
        bad = demand_shorts(macros) + reserved_on_macro(t, macros)
        if bad:
            found[tn] = bad
    return found


# ------------------------------------------------------------------------------------------------ obstacles
def reg_points(t):
    pts = []
    for key in ("ft_slots", "internal_stations"):
        for f in t.get(key) or []:
            for row in f.get("bit_sites_um") or []:
                pts += [p[:2] for p in row if isinstance(p, list)]
            pts += [p[:2] for p in f.get("regs_um") or [] if isinstance(p, list)]
    for v in (t.get("relay_sites") or {}).values():
        if isinstance(v, list) and len(v) == 2 and not isinstance(v[0], list):
            pts.append(v)
    return pts


def tap_points(t):
    ck = t.get("clock") or {}
    return [tp["xy"] for tp in (ck.get("taps") or []) + (ck.get("added_taps") or [])
            if isinstance(tp, dict) and isinstance(tp.get("xy"), list)]


def soft_bands(t):
    """landing bands the kit places flops in (a band realised as a hard child core is that macro, not a bank)"""
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    hard = {c.get("inst") for c in t.get("hard_cores", [])}
    return [tuple(r) for name, b in (lc.get("bands") or {}).items() if not b.get("hard_core") and "cl_" + name not in hard
            for r in (b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else []))]


# keys that are sizes, soft regions or re-derived by the legalizer: never a seat a macro must stay off
NOT_SEATS = {"hard_cores", "outline_um", "contents", "buses", "track_offset_um", "bit_site_cell_um", "cell_wh_um", "legs_um",
             "window_um", "in_window_um", "out_window_um", "resized_from_um", "resited_from_um", "kit_core_margins_um",
             "taps", "added_taps", "consumer_sites_um", "pad_ram", "place_regions", "keepouts_um", "reach_homes", "tap_um"}
SEAT_RECT_PARENTS = ("reserved_sites_um", "die_islands_um")


def seats(t):
    """every planned coordinate of the type that does not follow a macro: ([points], [rects]).  A macro that moves onto one buries a
    register / relay / reserved clock site (the street_rule legalizer re-sites only ft sites and taps under hard cores, and knows no
    LEF content macro), so the solver may never cover them."""
    pts, rects = [], []

    def walk(x, path, key):
        if isinstance(x, dict):
            for k, v in x.items():
                if k not in NOT_SEATS:
                    walk(v, path + (k,), k)
            return
        if isinstance(x, list):
            if x and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in x):
                k = str(key)
                if not (k.endswith("_um") or k.endswith("_xy") or k in ("xy", "root", "outs", "start_in") or "relay_sites" in path):
                    return
                if len(x) == 4:
                    if any(p in path for p in SEAT_RECT_PARENTS):
                        rects.append(tuple(x))
                elif len(x) >= 2:
                    pts.append((x[0], x[1]))
                return
            for v in x:
                walk(v, path, key)
    walk(t, (), None)
    return pts, rects


class Obstacles:
    def __init__(self, t, macros):
        import numpy as np
        self.np = np
        boxes = [m.box() for m in macros]

        def off(p):
            return not any(x0 - .6 <= p[0] <= x1 + .6 and y0 - .6 <= p[1] <= y1 + .6 for x0, y0, x1, y1 in boxes)
        self.pts = np.array([p for p in reg_points(t) if off(p)], float).reshape(-1, 2)
        self.taps = np.array([p for p in tap_points(t) if off(p)], float).reshape(-1, 2)
        self.bands = np.array(soft_bands(t), float).reshape(-1, 4)
        sp, sr = seats(t)
        self.seat_pts = np.array([p for p in sp if off(p)], float).reshape(-1, 2)
        self.seat_rects = np.array([r for r in sr if off(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2))], float).reshape(-1, 4)
        # Frozen local reset consumers need the 4.32-um reset obstacle halo
        # plus one 1.08-um flop site. This applies even when a placement
        # tier permits other registers and clock taps to be reseated.
        self.local_reset = np.array((t.get("reset") or {}).get("local_taps_um") or (),
                                    float).reshape(-1, 2)

    def seat_hits(self, m):
        """planned seats under the macro (SEAT_HALO round it)"""
        np = self.np
        x0, y0, x1, y1 = m.box()
        p, r = self.seat_pts, self.seat_rects
        n = int(np.count_nonzero((p[:, 0] > x0 - 1.5) & (p[:, 0] < x1 + 0.6) & (p[:, 1] > y0 - 0.6) & (p[:, 1] < y1 + 0.6)))
        n += int(np.count_nonzero((r[:, 0] < x1) & (r[:, 2] > x0) & (r[:, 1] < y1) & (r[:, 3] > y0)))
        return n

    strict_seats = True

    def free(self, m, c):
        """no register point / soft band within c um, no tap within min(c, 8.65); c None = bands only (touching allowed)"""
        np = self.np
        x0, y0, x1, y1 = m.box()
        for x, y in self.local_reset:
            if x0 - 5.4 < x < x1 + 5.4 and y0 - 5.4 < y < y1 + 5.4:
                return False
        if self.strict_seats and self.seat_hits(m):
            return False
        cc = 0.0 if c is None else c
        b = self.bands
        if len(b) and np.any((x0 < b[:, 2] + cc - .01) & (x1 > b[:, 0] - cc + .01) & (y0 < b[:, 3] + cc - .01) & (y1 > b[:, 1] - cc + .01)):
            return False
        if c is None:
            return True
        for pts, k in ((self.pts, c), (self.taps, min(c, 8.65))):
            if len(pts) and np.any((pts[:, 0] > x0 - k) & (pts[:, 0] < x1 + k) & (pts[:, 1] > y0 - k) & (pts[:, 1] < y1 + k)):
                return False
        return True


# ------------------------------------------------------------------------------------------------ solver
def _offsets(radius, x0, y0, w, h, W, H):
    """lattice offsets (dx, dy) keeping the box inside the outline, nearest first"""
    import math
    i0, i1 = math.ceil((-x0) / G), math.floor((W - w - x0) / G)
    j0, j1 = math.ceil((-y0) / G), math.floor((H - h - y0) / G)
    k = int(min(radius, W + H) / G)
    cand = [(abs(i) + abs(j), abs(i), i, j) for i in range(max(i0, -k), min(i1, k) + 1) for j in range(max(j0, -k), min(j1, k) + 1)
            if abs(i) + abs(j) <= k]
    cand.sort()
    return [(i * G, j * G) for _d, _a, i, j in cand]


def solve(macros, t, W, H, hints=(), fixed=()):
    """moves macros in place; returns [dict(inst, dx, dy, tier)] and the names nothing could be found for"""
    obs = Obstacles(t, macros)
    hinted = []
    for key, d in hints:
        m = [x for x in macros if x.name == key or x.name.endswith("_" + key) or x.name.endswith("__" + key)]
        if not m:
            m = [x for x in macros if x.name.endswith(key)]
        if len(m) != 1:
            raise SystemExit(f"KV_HUBREPACK: hint {key} matches {[x.name for x in m]}")
        hinted.append((m[0], d))
    placed = [m for m in macros if m.name in fixed]
    moves, stuck = [], []

    def place(m, hx, hy, exact=False):
        bx, by = m.x0 + hx, m.y0 + hy
        found = None
        cache = {}
        m.x, m.y = round(bx, 4), round(by, 4)
        tiers = TIERS
        if exact:
            obs.strict_seats = False                  # a designed position is kept: seats under it are re-sited by the legalize pass
            if edge_ok(m, W, H) and all(pair_ok(m, o)[0] for o in placed) and obs.free(m, None):
                tiers = ((None, 0.0),)
            obs.strict_seats = tiers is TIERS
        def search():
            for clear, radius in tiers:
                if radius not in cache:
                    cache[radius] = _offsets(radius, bx, by, m.w, m.h, W, H)
                for dx, dy in cache[radius]:
                    m.x, m.y = round(bx + dx, 4), round(by + dy, 4)
                    if edge_ok(m, W, H) and all(pair_ok(m, o)[0] for o in placed) and obs.free(m, clear):
                        return clear, True
            return None, False
        found, ok = search()
        obs.strict_seats = True
        if not ok:
            # no gap-legal position keeps every seat: take one that covers seats; the legalize pass re-sites them (reported)
            obs.strict_seats = False
            tiers = TIERS
            if exact:
                m.x, m.y = round(bx, 4), round(by, 4)
                if edge_ok(m, W, H) and all(pair_ok(m, o)[0] for o in placed) and obs.free(m, None):
                    tiers = ((None, 0.0),)
            found, ok = search()
            obs.strict_seats = True
        if not ok:
            m.x, m.y = bx, by
            stuck.append(m.name)
        placed.append(m)
        if abs(m.x - m.x0) > 1e-6 or abs(m.y - m.y0) > 1e-6:
            moves.append(dict(inst=m.name, kind=m.kind, dx=round(m.x - m.x0, 4), dy=round(m.y - m.y0, 4), register_clear_um=found))

    for m, (hx, hy) in hinted:
        place(m, hx, hy, exact=True)
    rest = sorted((m for m in macros if m not in placed), key=lambda m: -(m.w * m.h))
    # macros already legal against the outline, the placed ones and each other stay where they are
    keep = [m for m in rest if edge_ok(m, W, H) and all(o is m or pair_ok(m, o)[0] for o in macros)]
    placed += keep
    for m in rest:
        if m not in keep:
            place(m, 0.0, 0.0)
    return moves, stuck


def reg_near(t, macros, d=50.0):
    """station / relay registers within d um of a macro (not on it)"""
    n = 0
    for p in reg_points(t):
        for m in macros:
            x0, y0, x1, y1 = m.box()
            if x0 - d < p[0] < x1 + d and y0 - d < p[1] < y1 + d and not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1):
                n += 1
                break
    return n


def solve_type(t, tn, root, extra=()):
    W, H = t["outline_um"]
    macros = macros_of(t, root, extra)
    before = short_table(macros, W, H)
    near0 = reg_near(t, macros)
    moves, stuck = solve(macros, t, W, H, HINTS.get(tn, ()),
                         fixed={m.name for m in extra} | {m.name for m in macros if m.name.endswith(FIXED.get(tn, ('\0',)))})
    after = short_table(macros, W, H)
    return macros, dict(type=tn, outline=[W, H], moves=moves, stuck=stuck, short_before=before, short_after=after,
                        loaded_before=sum(1 for r in before if r["pins"] >= 64), loaded_after=sum(1 for r in after if r["pins"] >= 64),
                        regs_within_50um_before=near0, regs_within_50um_after_static=reg_near(t, macros))


def apply_content_moves(t, macros):
    """LEF content macros (SRAM, PLL) are not street_rule cores: move their plan origin here"""
    n = 0
    for m in macros:
        if m.kind == "content" and (abs(m.x - m.x0) > 1e-6 or abs(m.y - m.y0) > 1e-6):
            o = m.ref["origin_um"]
            m.ref["origin_um"] = [round(o[0] + m.x - m.x0, 4), round(o[1] + m.y - m.y0, 4)]
            n += 1
    return n


def targets_of(macros):
    """{core inst: new origin_um}"""
    return {m.name: [round(m.ref["origin_um"][0] + m.x - m.x0, 4), round(m.ref["origin_um"][1] + m.y - m.y0, 4)]
            for m in macros if m.kind == "core" and (abs(m.x - m.x0) > 1e-6 or abs(m.y - m.y0) > 1e-6)}


# ------------------------------------------------------------------------------------------------ street_rule
CELL_UM = (1.404, 0.27)          # a station bit cell


def resite_buried(SR, t, macro_boxes, margin=0.5):
    """after the move: planned points that stand under any macro (hard core or LEF content macro) go to the nearest free spot:
    ft / station registers and bit sites, relay sites, raw-branch and collector relay seats, reserved clock sites (rect + stack as one).
    -> {kind: count}"""
    import numpy as np
    W, H = t["outline_um"]
    R = [(x0 - margin, y0 - margin, x1 + margin, y1 + margin) for x0, y0, x1, y1 in macro_boxes]
    bounds = (4.32, 4.32, W - 4.32, H - 4.32)
    refs = []

    def add(kind, p):
        if isinstance(p, list) and len(p) >= 2 and all(isinstance(v, (int, float)) for v in p[:2]):
            refs.append((kind, p))
    for key in ("ft_slots", "internal_stations"):
        for f in t.get(key) or []:
            for r in f.get("regs_um") or []:
                add(key + ".regs", r)
            for row in f.get("bit_sites_um") or []:
                for p in row:
                    add(key + ".bit_sites", p)
    for v in (t.get("relay_sites") or {}).values():
        add("relay_sites", v)
    ck = t.get("clock") or {}
    for br in ("landing_raw_branches", "landing_reader_start"):
        node = ck.get(br)
        stack = [node]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                add(br, x.get("xy_um"))
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(v for v in x if isinstance(v, (dict, list)))
    for r in (((ck.get("landing_contract") or {}).get("collector_tree") or {}).get("relays") or []):
        add("collector_tree", r.get("xy"))

    def buried(p):
        return any(x0 < p[0] < x1 and y0 < p[1] < y1 for x0, y0, x1, y1 in macro_boxes)
    cw, ch = (t.get("bit_site_cell_um") or CELL_UM)
    C = [(x0 - cw - margin, y0 - ch - margin, x1 + margin, y1 + margin) for x0, y0, x1, y1 in macro_boxes]

    def touched(k, p):
        if k.endswith("bit_sites"):
            return any(x0 - cw < p[0] < x1 and y0 - ch < p[1] < y1 for x0, y0, x1, y1 in macro_boxes)
        return buried(p)
    hit = [(k, p) for k, p in refs if touched(k, p)]
    out = {}
    if hit:
        proj = [None] * len(hit)
        for cells, boxes in ((True, C), (False, R)):
            idx = [i for i, (k, _p) in enumerate(hit) if k.endswith("bit_sites") == cells]
            if idx:
                for i, q in zip(idx, SR._project_out(np.array([hit[i][1][:2] for i in idx], float), boxes, bounds)):
                    proj[i] = q
        for (k, p), q in zip(hit, proj):
            if np.all(np.isfinite(q)):
                p[0], p[1] = round(float(q[0]), 4), round(float(q[1]), 4)
                out[k] = out.get(k, 0) + 1
    for row in ck.get("reserved_sites_um") or []:
        if not isinstance(row, dict) or not row.get("rect_um"):
            continue
        r = row["rect_um"]
        if not any(x0 < r[2] and r[0] < x1 and y0 < r[3] and r[1] < y1 for x0, y0, x1, y1 in macro_boxes):
            continue
        hw, hh = (r[2] - r[0]) / 2, (r[3] - r[1]) / 2
        c = np.array([[r[0] + hw, r[1] + hh]], float)
        q = SR._project_out(c, [(x0 - hw - margin, y0 - hh - margin, x1 + hw + margin, y1 + hh + margin) for x0, y0, x1, y1 in macro_boxes],
                            (hw, hh, W - hw, H - hh))[0]
        if not np.all(np.isfinite(q)):
            continue
        dx, dy = round(float(q[0] - c[0, 0]), 4), round(float(q[1] - c[0, 1]), 4)
        row["rect_um"] = [round(r[0] + dx, 4), round(r[1] + dy, 4), round(r[2] + dx, 4), round(r[3] + dy, 4)]
        if row.get("stack_um"):
            row["stack_um"] = [[round(s[0] + dx, 4), round(s[1] + dy, 4), round(s[2] + dx, 4), round(s[3] + dy, 4)] for s in row["stack_um"]]
        out["reserved_sites"] = out.get("reserved_sites", 0) + 1
    return out


def reseat_spine_pins(t0, t, macro_boxes, step=8.64, clear=2.16):
    """bound-only reset-spine pins (reset_spine_pins[].sites_um, one M7 pin each, 8.64-um lattice): the free-point push-out can drop
    several on one site (GRT-0080).  Every pin returns to its base site; one a macro now covers takes the nearest free lattice point
    that no other spine pin uses.  -> number moved from base"""
    rows0 = {r["name"]: r for r in t0.get("reset_spine_pins") or []}
    rows = t.get("reset_spine_pins") or []
    W, H = t["outline_um"]

    def covered(p):
        return any(x0 - clear < p[0] < x1 + clear and y0 - clear < p[1] < y1 + clear for x0, y0, x1, y1 in macro_boxes)
    used, todo = set(), []
    for r in rows:
        base = (rows0.get(r["name"]) or r).get("sites_um") or []
        r["sites_um"] = [list(p) for p in base]
        for i, p in enumerate(r["sites_um"]):
            if covered(p):
                todo.append((r, i))
            else:
                used.add((r.get("layer"), round(p[0], 3), round(p[1], 3)))
    ring = sorted(((abs(i) + abs(j), i, j) for i in range(-60, 61) for j in range(-60, 61)))
    for r, k in todo:
        x, y = r["sites_um"][k][:2]
        for _d, i, j in ring:
            p = (round(x + i * step, 4), round(y + j * step, 4))
            key = (r.get("layer"), round(p[0], 3), round(p[1], 3))
            if 4.32 < p[0] < W - 4.32 and 4.32 < p[1] < H - 4.32 and key not in used and not covered(p):
                r["sites_um"][k] = list(p)
                used.add(key)
                break
        else:
            raise SystemExit("KV_HUBREPACK: no free site for spine pin %s" % r["name"])
    return len(todo)


def ft_pin_ends(plan, tn, t):
    """{ft slot index: (in point, out point)} of a type from the die port windows (what G0's hop check measures), not face midpoints.
    A slot whose two windows are not both found keeps the legalizer's midpoint form."""
    # every instance of a type has the same pin table in the type frame: an R0 instance gives it
    parts = [p for p in plan.get("partitions") or [] if p.get("type") == tn and p.get("orient", "R0") == "R0"]
    if not parts:
        return {}
    name, (ox, oy) = parts[0]["name"], parts[0]["origin_um"]
    W, H = t["outline_um"]
    win = {}
    for p in plan.get("ports") or []:
        w = p.get("window_um")
        if not w:
            continue
        for end in ("src", "dst"):
            if (p.get(end) or {}).get("part") == name:
                win[p[end]["bus"]] = (w[0] + w[1]) / 2.0
    out = {}
    for k, f in enumerate(t.get("ft_slots") or []):
        pts = []
        for face, bus in ((f.get("in_face"), f.get("name", "") + "_i"), (f.get("out_face"), f.get("name", "") + "_o")):
            if bus not in win or face not in "NSEW":
                break
            v = win[bus] - (oy if face in "EW" else ox)
            pts.append({"W": (0.0, v), "E": (W, v), "S": (v, 0.0), "N": (v, H)}[face])
        if len(pts) == 2:
            out[k] = (pts[0], pts[1])
    return out


def inject_ft_windows(plan, tn, t):
    """the legalizer's hop checks and stage splitter take an ft slot's end at the MIDDLE of its face unless the slot carries a window;
    a chain whose pin is elsewhere (hgi: straight lanes at x = 415) then gets a stage heading to the face centre (G0: 643-um hops).
    Give every slot its end: the die port window where known, else the base chain's own end.  -> [(slot index, key)] to strip again"""
    ends = ft_pin_ends(plan, tn, t)
    added = []
    for k, f in enumerate(t.get("ft_slots") or []):
        regs = [r for r in f.get("regs_um") or [] if isinstance(r, list)]
        if not regs:
            continue
        for i, (fk, wk, reg) in enumerate((("in_face", "in_window_um", regs[0]), ("out_face", "out_window_um", regs[-1]))):
            face = f.get(fk)
            if f.get(wk) or face not in ("N", "S", "E", "W"):
                continue
            ax = 0 if face in ("N", "S") else 1
            v = ends[k][i][ax] if k in ends else reg[ax]
            f[wk] = [round(v, 4), round(v, 4)]
            added.append((k, wk))
    return added


def all_boxes(t):
    out = []
    for h in t.get("hard_cores", []):
        o = h.get("track_offset_um", [0, 0])
        x, y = h["origin_um"][0] + o[0], h["origin_um"][1] + o[1]
        out.append((x, y, x + h["outline_um"][0], y + h["outline_um"][1]))
    for c in t.get("contents", []):
        for cc in [c] + list(c.get("physical_parts", [])):
            if cc.get("lef") and "origin_um" in cc:
                x, y = cc["origin_um"]
                out.append((x, y, x + cc["outline_um"][0], y + cc["outline_um"][1]))
    return out


def install(SR, targets, plan=None):
    import numpy as np
    CP = SR.CP
    state = {}

    def singletons(self):
        # every core is its own cluster: the targets move cores one by one (the hubs have no abutted pair)
        self.CL = [[i] for i in range(self.n)]
        self.cid = list(range(self.n))
        self.m = self.n
    orig_clusters = CP.TypeModel._clusters

    def clusters(self):
        orig_clusters(self)
        if self.name not in targets or len(self.CL) == self.n:
            return
        orig_clusters_singletons(self)

    def orig_clusters_singletons(self):
        # reuse the original code on boxes spread far apart, then restore the real boxes
        keep = self.org0.copy()
        self.org0 = keep + np.arange(self.n)[:, None] * np.array([1e6, 1e6])
        orig_clusters(self)
        shift = self.org0 - keep
        self.org0 = keep
        for attr in ("cbb", "cpos", "cpos0"):
            v = getattr(self, attr, None)
            if v is None:
                continue
            for k, cl in enumerate(self.CL):
                if v.ndim == 2 and v.shape[0] == len(self.CL):
                    v[k, :2] = v[k, :2] - shift[cl[0]]
                    if v.shape[1] == 4:
                        v[k, 2:] = v[k, 2:] - shift[cl[0]]
    CP.TypeModel._clusters = clusters

    def edge_flips(M, cores, W, H, cfg, windows=None):
        pos = M.cbb[:, :2].copy()
        flips = {}
        for inst, new in targets.get(M.name, {}).items():
            i = M.idx[inst]
            k = M.cid[i]
            if len(M.CL[k]) != 1:
                raise SystemExit(f"KV_HUBREPACK: {M.name}: {inst} is in a multi-core cluster")
            pos[k] = pos[k] + (np.array(new, float) - M.org0[i])
            flips[k] = dict(inst=inst, rel="R0")
        state[M.name] = pos
        state["hops"] = SR.ft_hops(M.t)
        state["cur"] = M.name
        return flips, None

    def one_pass(M, items, axis, W, H, cfg, partners, fixed_k, windows=None, fix_ft=False, grow=True):
        one_pass.relaxed = 0
        return state[M.name].copy(), (W if axis == "x" else H), [0.0] * len(items), []

    one_pass.relaxed = 0

    def make_free_map(R0, R1, WH0, WH1):
        # the outline is unchanged and the moves are not monotone: a free point stays, unless a moved core now covers it
        W1, H1 = WH1

        def f(x, y):
            nx, ny = SR._push_out(x, y, R1, W1, H1)
            return [round(min(max(nx, 0.0), W1), 4), round(min(max(ny, 0.0), H1), 4)]
        return f
    base_resite = SR.resite_under_cores

    def resite_under_cores(t, cfg):
        from rows_kv_pvreseat import rebalance
        out = base_resite(t, cfg)
        return out + rebalance(SR, t, state["hops"], float(cfg.get("reach_limit_um", 405.0)))
    base_add_ft = SR.add_ft_regs

    def add_ft_regs(M, t0, tnew, reach, add_max, *a, **kw):
        # buried points leave the macros BEFORE the hop split, so a hop the re-site lengthens still gets its stage (recorded)
        ns = reseat_spine_pins(t0, tnew, all_boxes(tnew))
        if ns:
            print("KV_HUBREPACK reset-spine pins re-seated", state["cur"], ns, flush=True)
        n = resite_buried(SR, tnew, all_boxes(tnew))
        if n:
            print("KV_HUBREPACK resited buried points", state["cur"], n, flush=True)
        return base_add_ft(M, t0, tnew, reach, add_max, *a, **kw)
    SR.add_ft_regs = add_ft_regs
    SR.make_free_map = make_free_map
    SR.resite_under_cores = resite_under_cores
    SR.edge_flips = edge_flips
    SR.one_pass = one_pass
    SR.legalize_type = SR._legalize_type


def regen_chain_sites(t0, t):
    """internal stations whose register count the legalizer raised keep len(bit_sites_um) == len(regs_um) (ft_bit_sites refuses a
    mismatch at kit gen): each stage takes the base pattern of the stage at the same relative position, moved with its register.
    Only chains that were consistent in the base are touched.  -> [station indices regenerated]"""
    done = []
    base = t0.get("internal_stations") or []
    for i, s in enumerate(t.get("internal_stations") or []):
        sites, regs = s.get("bit_sites_um"), s.get("regs_um") or []
        if not sites or i >= len(base) or len(sites) == len(regs):
            continue
        s0 = base[i]
        regs0, sites0 = s0.get("regs_um") or [], s0.get("bit_sites_um") or []
        if not regs0 or len(regs0) != len(sites0):
            continue
        new = []
        for j, r in enumerate(regs):
            k = min(len(regs0) - 1, int(round(j * (len(regs0) - 1) / max(1, len(regs) - 1))))
            dx, dy = r[0] - regs0[k][0], r[1] - regs0[k][1]
            new.append([[round(p[0] + dx, 4), round(p[1] + dy, 4)] + list(p[2:]) for p in sites0[k]])
        s["bit_sites_um"] = new
        done.append(i)
    return done


BAND_MOVES = {}                              # {type: [band move records]} of KV_HUBREPACK_TARGETS "band:NAME" keys
STABLE_TAP_RADIUS_UM = 200.0                 # --stable-tap-names: nearest legal site search radius for a covered tap
STABLE_TAPS = []                             # set by parse_args: [True] with --stable-tap-names


def parse_args(argv):
    """PLAN_IN PLAN_OUT REPORT [--plan-dir DIR] [--stable-tap-names] -> (pin, pout, report); anything else is refused.  Sets PLAN_DIR
    and STABLE_TAPS."""
    pos, pdir, rest = [], None, list(argv)
    STABLE_TAPS[:] = []
    while rest:
        a = rest.pop(0)
        if a == "--stable-tap-names":
            STABLE_TAPS[:] = [True]
        elif a == "--plan-dir" and rest:
            pdir = rest.pop(0)
        elif a.startswith("--plan-dir="):
            pdir = a.split("=", 1)[1]
        elif a.startswith("-"):
            raise SystemExit("KV_HUBREPACK: unknown or incomplete argument %s" % a)
        else:
            pos.append(a)
    if len(pos) != 3:
        raise SystemExit("KV_HUBREPACK: want PLAN_IN PLAN_OUT REPORT [--plan-dir DIR] [--stable-tap-names], got %s" % pos)
    PLAN_DIR[:] = []
    if pdir is not None:
        if not Path(pdir).is_dir():
            raise SystemExit("KV_HUBREPACK: --plan-dir %s is not a directory" % pdir)
        PLAN_DIR[:] = [str(Path(pdir).resolve())]
    return pos


def check_refs(plan, types, root):
    """every file the type records name (REF_KEYS) must resolve; a missing one stops the row and names it"""
    missing = []

    def walk(o, key, tn):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, k, tn)
        elif isinstance(o, list):
            for v in o:
                walk(v, key, tn)
        elif key in REF_KEYS and isinstance(o, str) and o and not find(root, o):
            missing.append("%s %s=%s" % (tn, key, o))
    for tn in types:
        walk(plan["partition_types"][tn], None, tn)
    if missing:
        raise SystemExit("KV_HUBREPACK: %d referenced file(s) missing (searched %s): %s" % (
            len(missing), PLAN_DIR + [str(root), str(root) + "/physical/die_plan/qwen_kvsys[/plan_of_record]"] + EXTRA_ROOTS,
            sorted(set(missing))[:8]))


def relativize_bins(plan, types, root):
    """the legalizer resolves --bins-dir and records ABSOLUTE sink_bins_file paths: rewrite those inside the tree repo-relative
    (a gate's output must not name its fork or work directory) -> {type: relative path}"""
    out, top = {}, Path(root).resolve()
    for tn in types:
        ck = (plan["partition_types"].get(tn) or {}).get("clock") or {}
        f = ck.get("sink_bins_file")
        if f and Path(f).is_absolute():
            try:
                ck["sink_bins_file"] = out[tn] = str(Path(f).resolve().relative_to(top))
            except ValueError:
                pass
    return out


def bins_dir_for(pdir, pout, root):
    """where the legalizer writes the new sink bins.  Inside the tree: <plan dir>/street_rule_bins (writable in a gate fork, and it
    survives the gate; the output's work/ directory does not).  Plan dir outside the tree (unit use): beside the output."""
    try:
        return str((Path(pdir).resolve() / "street_rule_bins").relative_to(Path(root).resolve()))
    except ValueError:
        return str(Path(pout).resolve().parent / "street_rule_bins")


def plan_dir_of(pin, root):
    """the directory the plan's sidecars (core_conns, pin tables, bins) live in: beside the input plan when it is there, else the
    launch tree's plan_of_record.  A row that is not first in a gate chain gets its input in the gate's work/ directory, where
    street_rule would see no core link and no sidecar and say nothing."""
    if PLAN_DIR:
        return Path(PLAN_DIR[0])
    d = Path(pin).resolve().parent
    por = Path(root) / "physical" / "die_plan" / "qwen_kvsys" / "plan_of_record"
    return d if (d / "core_conns.json").exists() or not (por / "core_conns.json").exists() else por


def connectivity_check(RS, plan, types, die_dir, repo, pdir):
    """what the legalizer will see for every type it is asked to move, with the same functions and search order it uses.  FATAL (it
    otherwise adds no link station and says nothing): a hard core whose pin table resolves to nothing; no core_conns file at all; a
    type with a real (non landing) hard core but no core_conns entry, or an entry with no link that has pins.  A type made of
    landing macros only (cl_*, e.g. kv3_hub_Ei) has no core-to-core links: reported "no", not fatal.
    -> {type: {connectivity_found, links_seen, cores, pinless: []}}"""
    RS.REF_DIRS[:] = [str(pdir)]
    conns = RS.load_conns(die_dir, None, pdir, ())
    searched = [str(pdir), str(die_dir), str(repo)]
    if not conns:
        raise SystemExit("KV_HUBREPACK: no core_conns.json found (searched %s)" % searched)
    out, bad = {}, []
    for tn in types:
        t = plan["partition_types"][tn]
        key = next((k for k in (tn, re.sub(r"__cl[0-9a-f]{8}.*$", "", tn), re.sub(r"__.*$", "", tn)) if conns.get(k)), None)
        cc = conns.get(key) or {}
        buses, pinless = {}, []
        for h in t.get("hard_cores", []):
            try:
                pl = RS.core_pins(h, die_dir, repo)
            except (OSError, ValueError, KeyError) as e:
                pl = []
                bad.append("%s %s: pin table unreadable: %s" % (tn, h["inst"], e))
            if not pl:
                pinless.append(h.get("pins_file") or h.get("lef") or h["inst"])
            buses[h["inst"]] = {p[0] for p in pl}
        links = sum(len(d or ()) for inst, ports in cc.items() if inst in buses for p, d in ports.items() if p in buses[inst])
        out[tn] = dict(connectivity_found="yes" if links else "no", conns_key=key, links_seen=links, cores=len(buses), pinless=pinless)
        if pinless:
            bad.append("%s: %d hard core(s) with no pins, first missing sidecar %s (searched %s)" % (tn, len(pinless), pinless[0], searched))
        elif not links and any(not h["inst"].startswith("cl_") for h in t.get("hard_cores", [])):
            bad.append("%s: %s (searched %s)" % (tn, "no core_conns entry" if key is None else "core_conns entry %s matches no pin" % key, searched))
    if bad:
        raise SystemExit("KV_HUBREPACK connectivity missing: " + "; ".join(bad[:6]))
    return out


def reprice_lane_table(plan, plan_path):
    """latency.lanes rows of lanes whose crossed ft slots gained stages: stations / natural / pad / cycles from schema's lane_latency
    (the function G0 compares against).  -> {lane: [cycles before, cycles after]}"""
    import schema as S
    P = S.Plan(plan, Path(plan_path))
    table = (plan.get("latency") or {}).get("lanes") or {}
    out = {}
    for lid, row in table.items():
        want = P.lane_latency(lid)
        if want["cycles"] == row.get("cycles"):
            continue
        out[lid] = [row.get("cycles"), want["cycles"]]
        for k in ("stations", "natural", "pad", "cycles"):
            if k in row and k in want:
                row[k] = int(want[k])
    return out


def stable_tap_names(orig, out, pin, types, root):
    """--stable-tap-names on the legalised output `out` (in place): -> ({type: tap_freeze record}, [refusal lines])"""
    import apply_hard_core_move_override as HC
    freeze, bad = {}, []
    for tn in types:
        t0, t1 = orig["partition_types"][tn], out["partition_types"][tn]
        o0 = {h["inst"]: h for h in t0.get("hard_cores") or []}
        moved = [HC.rect(h) for h in t1.get("hard_cores") or []
                 if h["inst"] in o0 and list(map(float, h["origin_um"])) != list(map(float, o0[h["inst"]]["origin_um"]))]
        try:
            before = HC.tap_list(orig, pin, tn)
            sm = HC.freeze_taps(out, pin, tn, before, moved, None, nearest_um=STABLE_TAP_RADIUS_UM, resite_illegal=True)
        except (ValueError, KeyError, TypeError, ImportError) as e:
            bad.append("%s: --stable-tap-names refused: %r" % (tn, e))
            continue
        for f in HC.collector_findings_new(t0, t1, tn):
            bad.append("%s: collector_reach %s %s -> %s %s um (%s)" % (tn, f["kind"], f["src"], f["dst"], f["hop_um"], f["why"]))
        freeze[tn] = dict(mode="explicit", taps=len(before), site_moves=sm, moved_cores=len(moved))
        print("KV_HUBREPACK STABLE-TAP-NAMES", tn, "taps", len(before), "frozen; site moves", len(sm),
              ["%s %s->%s" % (m["name"], m["from"], m["to"]) for m in sm[:6]], flush=True)
    return freeze, bad


def band_rects(t):
    """{band name: [rects]} of the type's landing bands"""
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    return {n: [list(map(float, r)) for r in (b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else []))]
            for n, b in (lc.get("bands") or {}).items() if isinstance(b, dict)}


def apply_band_moves(t, moves):
    """shift landing bands of t in place: moves {NAME: [dx, dy]} -> [record]; SystemExit on an unknown band"""
    bands = (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {})
    recs = []
    for name, (dx, dy) in moves.items():
        b = bands.get(name)
        if not isinstance(b, dict) or not (b.get("rect_um") or b.get("rects_um")):
            raise SystemExit("KV_HUBREPACK band move: no landing band %s with a rect" % name)
        old = band_rects(t)[name]
        sh = lambda r: [round(r[0] + dx, 4), round(r[1] + dy, 4), round(r[2] + dx, 4), round(r[3] + dy, 4)]
        if b.get("rect_um"):
            b["rect_um"] = sh(b["rect_um"])
        if b.get("rects_um"):
            b["rects_um"] = [sh(r) for r in b["rects_um"]]
        recs.append(dict(band=name, offset_um=[dx, dy], **{"from": old, "to": band_rects(t)[name]}))
    return recs


def _ov(a, b, eps=1e-6):
    return a[0] < b[2] - eps and b[0] < a[2] - eps and a[1] < b[3] - eps and b[1] < a[3] - eps


def _own_ring(t, name, rects, inst, footprint):
    """hard_ring_seat represents a single landing ring as both a band and a hard core."""
    if inst != "cl_" + name or len(rects) != 1:
        return False
    band = t["clock"]["landing_contract"]["bands"][name]
    local = "u_cland_" + name
    if band.get("hard_core") != inst or band.get("instance") != local:
        return False
    physical = "u_bound." + local
    matches = [h for h in t.get("hard_cores") or []
               if h["inst"] == inst or h.get("physical_inst") == physical]
    return (len(matches) == 1 and matches[0]["inst"] == inst and matches[0].get("physical_inst") == physical
            and all(abs(a - b) < 1e-6 for a, b in zip(rects[0], footprint)))


def band_move_findings(t0, t1, names, core_rects):
    """landing / G0-equivalent checks of moved bands on the final layout: inside the outline, off every other core footprint, off every
    other band (an overlap the input plan already had is not new) -> [lines]"""
    W, H = (float(v) for v in t1["outline_um"])
    b0, b1, bad = band_rects(t0), band_rects(t1), []
    for n in names:
        for r in b1.get(n, []):
            if r[0] < -1e-6 or r[1] < -1e-6 or r[2] > W + 1e-6 or r[3] > H + 1e-6:
                bad.append("band %s rect %s leaves the outline" % (n, r))
            for inst, c in core_rects.items():
                if _ov(r, c) and not _own_ring(t1, n, b1[n], inst, c):
                    bad.append("band %s rect %s overlaps hard core %s %s" % (n, r, inst, [round(v, 3) for v in c]))
            for m, rs in b1.items():
                if m == n:
                    continue
                for o in rs:
                    if _ov(r, o) and not any(_ov(r0, o0) for r0 in b0.get(n, []) for o0 in b0.get(m, [])):
                        bad.append("band %s rect %s overlaps band %s %s" % (n, r, m, o))
    return bad


def finalize(pin, pout, report=None, types=None, tol=0.1):
    """re-derive and receipt the name-kept tap site moves of PLAN_OUT against PLAN_IN on the FINAL plan (the last write) -> (freeze,
    [refusal lines]).  Types: the given ones, else every type whose output is a frozen explicit table that differs from the input."""
    import apply_hard_core_move_override as HC
    base, final = json.loads(Path(pin).read_text()), json.loads(Path(pout).read_text())
    if types is None:
        types = [tn for tn, t in final["partition_types"].items()
                 if (t.get("clock") or {}).get("tap_mode") == "explicit" and tn in base["partition_types"]
                 and (base["partition_types"][tn].get("clock") or {}).get("tap_mode") != "explicit"]
    freeze, bad = {}, []
    for tn in types:
        t0, t1 = base["partition_types"][tn], final["partition_types"][tn]
        try:
            b = HC.tap_list(base, pin, tn)
            a = HC.tap_list(final, pin, tn)           # explicit mode: taps.explicit_tap_sites re-validates the frozen table
        except (ValueError, KeyError, TypeError, ImportError) as e:
            bad.append("%s: finalize: taps not solved: %r" % (tn, e))
            continue
        if [n for n, _x, _y in b] != [n for n, _x, _y in a]:
            bad.append("%s: finalize: tap names / order differ from PLAN_IN (%d -> %d): not a name-kept freeze" % (tn, len(b), len(a)))
            continue
        o0 = {h["inst"]: h for h in t0.get("hard_cores") or []}
        moved = [HC.rect(h) for h in t1.get("hard_cores") or []
                 if h["inst"] in o0 and list(map(float, h["origin_um"])) != list(map(float, o0[h["inst"]]["origin_um"]))]
        clear = 8.64
        try:
            import schema as S
            clear = float(S.type_tap_clear(t1))
        except (ImportError, AttributeError):
            pass
        grown = [(r[0] - clear, r[1] - clear, r[2] + clear, r[3] + clear) for r in moved]
        try:                                            # the FINAL layout's obstacles (pad_ram halos, new stations / cores, keepouts)
            from placement_obstacles import placement_boxes
            fboxes = list(placement_boxes(t1, halo=clear).values())
        except (ImportError, AttributeError, KeyError, TypeError, ValueError):
            fboxes = [(r[0] - clear, r[1] - clear, r[2] + clear, r[3] + clear) for r in (HC.rect(h) for h in t1.get("hard_cores") or [])]
        fboxes += [(k[0] - clear, k[1] - clear, k[2] + clear, k[3] + clear) for k in ((t1.get("clock") or {}).get("keepouts_um") or [])]
        sm = []
        for (n, x0, y0), (_n, x1, y1) in zip(b, a):
            if ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 <= tol:
                continue
            if not any(HC.inside((x0, y0), g) for g in grown + fboxes):
                bad.append("%s: finalize: tap %s moved (%g,%g)->(%g,%g) but its old site is legal in the final layout (under no moved "
                           "core or obstacle)" % (tn, n, x0, y0, x1, y1))
                continue
            sm.append(dict(name=n, **{"from": [x0, y0], "to": [x1, y1]}))
        bm = {n: dict(**{"from": r0, "to": band_rects(t1).get(n)}) for n, r0 in band_rects(t0).items() if band_rects(t1).get(n) != r0}
        if bm:
            crects = {h["inst"]: HC.rect(h) for h in t1.get("hard_cores") or []}
            bad += ["%s: %s" % (tn, x) for x in band_move_findings(t0, t1, list(bm), crects)]
        for f in HC.collector_findings_new(t0, t1, tn):
            bad.append("%s: collector_reach %s %s -> %s %s um (%s)" % (tn, f["kind"], f["src"], f["dst"], f["hop_um"], f["why"]))
        freeze[tn] = dict(mode="explicit", taps=len(a), site_moves=sm, moved_cores=len(moved), band_moves=bm)
    if not bad:
        write_receipt(pin, pout, report, freeze)
    return freeze, bad


def write_receipt(pin, pout, report, freeze):
    """PLAN_OUT.receipt.json bound to the written plan (tap_rebind.py reads its tap_freeze through the receipt chain)"""
    import apply_hard_core_move_override as HC
    rc = {"schema": "opentallas.rows_kv_hubrepack.v1", "tool": "rows_kv_hubrepack.py", "plan_in": str(Path(pin).resolve()),
          "plan_in_sha256": HC.sha256_file(pin), "out": str(Path(pout).resolve()), "out_sha256": HC.sha256_file(pout),
          "report": str(Path(report).resolve()) if report else None, "tap_freeze": freeze,
          "note": "plan_in = the row's PLAN_IN (the tap-name base); the legaliser read PLAN_IN + content moves / pad_ram / ft windows "
                  "(<PLAN_IN stem>_hubrepack_in.json beside it)"}
    Path(str(pout) + ".receipt.json").write_text(json.dumps(rc, indent=1) + "\n")


def main(argv):
    pin, pout, report = parse_args(argv)
    root = Path.cwd()
    tools = Path(os.environ.get("OT_KVS_TOOLS") or root / "tools" / "die_plan")
    sys.path.insert(0, str(tools))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    EXTRA_ROOTS[:] = [str(plan_dir_of(pin, root))]
    plan = json.loads(Path(pin).read_text())
    orig = copy.deepcopy(plan) if STABLE_TAPS else None
    types = [t for t in (os.environ.get("KV_HUBREPACK_TYPES") or ",".join(HUBS)).split(",") if t in plan["partition_types"]]
    if not types and not os.environ.get("KV_HUBREPACK_TARGETS"):
        raise SystemExit("KV_HUBREPACK: no hub type in the plan")
    solved, targets = {}, {}
    given = os.environ.get("KV_HUBREPACK_TARGETS")     # {type: {inst: [dx, dy]}}: designed moves instead of the solver (hgi study)
    if given:
        for tn, mv in json.loads(Path(given).read_text()).items():
            check_refs(plan, [tn], root)
            t = plan["partition_types"][tn]
            bmv = {k[5:]: v for k, v in mv.items() if k.startswith("band:")}
            mv = {k: v for k, v in mv.items() if not k.startswith("band:")}
            if bmv:
                t0b = copy.deepcopy(t)
                brec = apply_band_moves(t, bmv)
                fin = {h["inst"]: (lambda o: (o[0], o[1], o[0] + (h["outline_um"][1] if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90") else h["outline_um"][0]),
                                               o[1] + (h["outline_um"][0] if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90") else h["outline_um"][1])))(
                       [h["origin_um"][0] + (mv.get(h["inst"]) or [0, 0])[0], h["origin_um"][1] + (mv.get(h["inst"]) or [0, 0])[1]])
                       for h in t.get("hard_cores") or []}
                bb = band_move_findings(t0b, t, list(bmv), fin)
                if bb:
                    raise SystemExit("KV_HUBREPACK band move refused (%s): %s" % (tn, bb[:6]))
                BAND_MOVES[tn] = brec
                print("KV_HUBREPACK band moves", tn, [(r["band"], r["offset_um"]) for r in brec], flush=True)
            origin = {h["inst"]: h["origin_um"] for h in t["hard_cores"]}
            targets[tn] = {i: [round(origin[i][0] + d[0], 4), round(origin[i][1] + d[1], 4)] for i, d in mv.items()}
            W, H = t["outline_um"]
            sb = short_table(macros_of(t, root), W, H)
            solved[tn] = dict(type=tn, moves=mv, short_before=sb, loaded_before=sum(1 for r in sb if r["pins"] >= 64))
        types = []
    check_refs(plan, list(targets) if given else types, root)
    for tn in types:
        t = plan["partition_types"][tn]
        macros, rec = solve_type(t, tn, root)
        solved[tn] = rec
        targets[tn] = targets_of(macros)
        rec["content_moved"] = apply_content_moves(t, macros)
        pr = t.get("pad_ram")
        if isinstance(pr, dict):
            pr.update(clear_um=PAD_RAM_CLEAR, edge_um=PAD_RAM_CLEAR)
            rec["pad_ram"] = dict(clear_um=PAD_RAM_CLEAR, edge_um=PAD_RAM_CLEAR)
        print("KV_HUBREPACK", tn, "moves", len(rec["moves"]), "short", len(rec["short_before"]), "->", len(rec["short_after"]),
              "loaded", rec["loaded_before"], "->", rec["loaded_after"], "stuck", rec["stuck"], flush=True)
    # beside the INPUT plan: street_rule reads core_conns and the pin sidecars from the plan's directory (written elsewhere it sees no
    # core link, adds no link station and says nothing)
    pin2 = str(plan_dir_of(pin, root) / (Path(pin).stem + "_hubrepack_in.json"))
    types = types or list(targets)
    injected = {tn: inject_ft_windows(plan, tn, plan["partition_types"][tn]) for tn in targets}
    Path(pin2).write_text(json.dumps(plan))
    if os.environ.get("KV_HUBREPACK_SOLVE_ONLY") == "1":
        for tn in types:
            for h in plan["partition_types"][tn]["hard_cores"]:
                if h["inst"] in targets[tn]:
                    h["origin_um"] = targets[tn][h["inst"]]
        Path(pout).write_text(json.dumps(plan))
        Path(report).write_text(json.dumps(dict(solve=solved), indent=1))
        return 0
    import street_rule as SR
    pdir = plan_dir_of(pin, root)
    die_dir = root / "physical" / "die_plan" / "qwen_kvsys"
    conn = connectivity_check(SR.RS, plan, [t for t in types if targets[t]], die_dir if die_dir.is_dir() else pdir, root, pdir)
    for tn, c in conn.items():
        print("KV_HUBREPACK connectivity", tn, "found", c["connectivity_found"], "links seen", c["links_seen"], flush=True)
    install(SR, targets, plan)
    todo = [t for t in types if targets[t]]
    cmd = ["legalize", pin2, "--types", ",".join(todo), "--die", "qwen_kvsys", "--repo", ".", "--out-plan", pout, "--event", report,
           "--out", report + ".rows.json", "--rs-halving", "off", "--jobs", os.environ.get("KV_HUBREPACK_JOBS", "5"),
           "--set", "rounds=1", "--set", "attempts=1", "--set", "face_passes=0", "--set", "resite_under=1", "--set", "add_regs=16",
           "--set", "reticle_fit=0", "--set", "reset_resel=" + os.environ.get("KV_HUBREPACK_RESET_RESEL", "1"),
           "--bins-dir", bins_dir_for(pdir, pout, root)]
    rc = SR.main(cmd)
    rec = json.loads(Path(report).read_text())
    out = json.loads(Path(pout).read_text())
    for tn, keys in injected.items():                  # the synthetic ft windows never reach the plan
        slots = out["partition_types"][tn].get("ft_slots") or []
        for k, wk in keys:
            if k < len(slots):
                slots[k].pop(wk, None)
            plan["partition_types"][tn]["ft_slots"][k].pop(wk, None)
    rec["bins_relativized"] = relativize_bins(out, types, root)
    Path(pout).write_text(json.dumps(out, indent=1) + "\n")
    bad = []
    for r in rec["rows"]:
        tn = r["type"]
        if tn not in solved:
            continue
        s = solved[tn]
        s["legalizer"] = {k: r.get(k) for k in ("applied", "reason", "moved_cores", "cycles_added", "ft_hops_over", "links_over_reach",
                                               "timing_over", "points_under_cores", "overlaps", "overlaps_base", "tap_check",
                                               "reset_resel", "eq_violations", "stations", "long_links_lengthened")}
        if not r.get("applied"):
            bad.append((tn, r.get("reason")))
        W, H = out["partition_types"][tn]["outline_um"]
        m1 = macros_of(out["partition_types"][tn], root)
        s["short_final"] = short_table(m1, W, H)
        s["loaded_final"] = sum(1 for x in s["short_final"] if x["pins"] >= 64)
        s["regs_within_50um_final"] = reg_near(out["partition_types"][tn], m1)
    regen = {}
    for r in rec["rows"]:
        tn = r["type"]
        if r.get("applied"):
            t1 = out["partition_types"][tn]
            idx = regen_chain_sites(plan["partition_types"][tn], t1)
            if idx:
                regen[tn] = idx
                try:                  # grid / macro legaliser of the new bank sites (the one write_type and NORMALIZE use)
                    import core_place as CP
                    CP.resite_station_banks(plan["partition_types"][tn], t1, {})
                except (ImportError, AttributeError) as e:
                    print("KV_HUBREPACK bank legaliser unavailable", e, flush=True)
    mism = {tn: [i for i, s in enumerate(out["partition_types"][tn].get("internal_stations") or [])
                 if s.get("bit_sites_um") and len(s["bit_sites_um"]) != len(s.get("regs_um") or [])] for tn in solved
            if tn in out["partition_types"]}
    rec["chain_sites_regenerated"] = regen
    rec["chain_site_mismatch_left"] = {k: v for k, v in mism.items() if v}
    print("KV_HUBREPACK chain sites regenerated", regen, "mismatch left", rec["chain_site_mismatch_left"], flush=True)
    if regen:
        Path(pout).write_text(json.dumps(out, indent=1) + "\n")
    if out.get("latency"):
        lanes = reprice_lane_table(out, pout)
        if lanes:
            Path(pout).write_text(json.dumps(out, indent=1) + "\n")
        rec["lanes_repriced"] = lanes
        print("KV_HUBREPACK lanes repriced", len(lanes), dict(list(lanes.items())[:8]), flush=True)
    for r in rec["rows"]:
        if r["type"] in conn:
            conn[r["type"]]["link_stations_added"] = len((r.get("cycles_added") or {}).get("new_link_stations") or [])
    rec["connectivity"] = conn
    for tn, c in conn.items():
        print("KV_HUBREPACK connectivity", tn, "found", c["connectivity_found"], "links", c["links_seen"], "link stations added",
              c.get("link_stations_added"), flush=True)
    rec["hubrepack"] = solved
    rec["self_check"] = self_check(out, solved, root)
    for tn, rows in rec["self_check"].items():
        for line in rows:
            print("KV_HUBREPACK SELF-CHECK FAIL", tn, line, flush=True)
    print("KV_HUBREPACK self-check (demand-target channels, reserved sites on macros): %d finding(s) on %d hub type(s)" % (
        sum(map(len, rec["self_check"].values())), sum(1 for t in solved if t in HUBS)), flush=True)
    applied = [r["type"] for r in rec["rows"] if r.get("applied")]
    rec["tap_types"] = applied
    rec["intended_drops"] = ["partition_types.%s.clock.added_taps* # TAP-ADDED-RENUMBER: the legaliser renumbers the added taps" % t
                             for t in applied]
    rec["band_moves"] = BAND_MOVES
    Path(report).write_text(json.dumps(rec))
    for tn, s in solved.items():
        print("KV_HUBREPACK", tn, "applied", (s.get("legalizer") or {}).get("applied"), "loaded short", s["loaded_before"], "->",
              s.get("loaded_final"), (s.get("legalizer") or {}).get("reason"), flush=True)
    if bad:
        raise SystemExit("KV_HUBREPACK not applied: %s" % bad)
    if rec["self_check"]:
        raise SystemExit("KV_HUBREPACK self-check failed: %s" % {t: "%d finding(s), first: %s" % (len(v), v[0]) for t, v in rec["self_check"].items()})
    if STABLE_TAPS:                                    # after every other refusal: a receipt is only ever written for a row that passed
        out = json.loads(Path(pout).read_text())
        had_added = [t for t in applied if (orig["partition_types"][t].get("clock") or {}).get("added_taps")]
        freeze, sbad = stable_tap_names(orig, out, pin, applied, root)
        fbad = []
        if not sbad:
            Path(pout).write_text(json.dumps(out, indent=1) + "\n")
            freeze, fbad = finalize(pin, pout, report, list(freeze))  # the receipt is written by the finalize step (last write)
        rec["tap_freeze"] = freeze
        if sbad or fbad:
            # never leave the renumbered (unfrozen) legalised plan at PLAN_OUT: keep it aside as evidence
            Path(pout).replace(str(pout) + ".refused")
            Path(report).write_text(json.dumps(rec))
            raise SystemExit("KV_HUBREPACK --stable-tap-names refused (PLAN_OUT moved to %s.refused): %s" % (pout, (sbad + fbad)[:6]))
        # the names are kept, but freeze_taps still drops clock.added_taps (folded into the explicit table): declared for COMPOSEDROP
        rec["intended_drops"] = ["partition_types.%s.clock.added_taps* # STABLE-TAP-NAMES: folded into the frozen explicit table" % t
                                 for t in had_added]
        Path(report).write_text(json.dumps(rec))
    return rc


def finalize_main(argv):
    """rows_kv_hubrepack.py finalize PLAN_IN PLAN_OUT [--types T,..]: the last write of a caller that edited PLAN_OUT"""
    pos, types = [], None
    rest = list(argv)
    while rest:
        a = rest.pop(0)
        if a == "--types" and rest:
            types = [t for t in rest.pop(0).split(",") if t]
        elif a.startswith("-"):
            raise SystemExit("KV_HUBREPACK finalize: unknown argument %s" % a)
        else:
            pos.append(a)
    if len(pos) != 2:
        raise SystemExit("KV_HUBREPACK finalize: want PLAN_IN PLAN_OUT [--types T,..], got %s" % pos)
    tools = Path(os.environ.get("OT_KVS_TOOLS") or Path.cwd() / "tools" / "die_plan")
    sys.path.insert(0, str(tools))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    freeze, bad = finalize(pos[0], pos[1], None, types)
    for tn, f in freeze.items():
        print("KV_HUBREPACK FINALIZE", tn, "taps", f["taps"], "site moves", len(f["site_moves"]), flush=True)
    if bad:
        print("KV_HUBREPACK FINALIZE REFUSED (no receipt written):", *bad[:12], sep="\n  ", file=sys.stderr)
        return 2
    print("KV_HUBREPACK FINALIZE OK receipt", pos[1] + ".receipt.json", flush=True)
    return 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["finalize"]:
        sys.exit(finalize_main(sys.argv[2:]))
    sys.exit(main(sys.argv[1:]))
