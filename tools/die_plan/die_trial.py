#!/usr/bin/env python3
"""Trial die runs (early full-chip prototype) from a die_plan.json: every partition as an abstract, the die clock tree,
the die global route, die STA on budget stand-ins and die IR -- integration problems found long before G4.

    die_trial.py kit    PLAN.json --out DIR [--views VIEWDIR] [--leaf-um 600] [--rep-um 450] [--coarse-um 0.72]
    die_trial.py report DIR                       # parse grt / clock / psm / sta outputs -> DIR/trial.json
    die_trial.py clock  DIR                       # clock skew post-processing only (DIR/clock/*)

KIT (DIR/):
  abstracts/<module>.lef  partition abstract per TYPE: exact plan outline + every plan pin (buses, ft slots; the same
                          rectangles as the G3 kit io.tcl), interior clock-tap / reset pins on M7, the kit's M7 PG
                          stripes as VDD/VSS pins, OBS M1..M3 over the whole outline (partition logic) and OBS over every
                          planned hard core / ROM macro (type hard_cores[] origin/outline) up to the core view's top
                          layer (parsed from its LEF; M5 when no view).  A closed partition view in VIEWDIR/<type>/
                          <module>.lef replaces the abstract (none exist today for s81 / s81_head).
  grt/                    die global route of every die-level net on the abstracts: the ft slot crossings of every
                          partition instance (one net per bit, slot in pin -> out pin, the route the partition's
                          stations sit on), the reset spine (root -> every arst_n tap).  Capacity = the plan's budget:
                          M4..M7 at type ft_track_frac (default 0.25: the rest is the partition's own logic), M8 / M9
                          at layer_budget.cut_avail (0.6) of the PG-free tracks, die PG stripes and the die clock
                          H-tree (5 tracks per wire: 2W2S NDR + shields) as M8 / M9 obstructions.  M1-M3 get coarse
                          tracks (--coarse-um) so the GRT gcell stays die-sized; they are not routed.
  clock/                  die clock H-tree from the spine root to every partition clock tap (schema.tap_grid + core
                          taps): recursive bisection of the die (longer axis first), empty branches pruned, a branch
                          buffer at every node, repeaters every --rep-um along each leg, a leaf driver per leaf region
                          (<= --leaf-um) driving its taps.  ctree.v + place.tcl + ctree_<corner>.tcl: OpenROAD
                          estimate_parasitics -placement (M8/M9 RC, 2W NDR = R/2) and per-tap / per-node arrival at
                          SS / TT / FF.  `clock` then computes insertion and seam tap-to-tap skew with CPPR (common
                          path to the lowest common tree node removed) and a flat OCV derate on the uncommon path.
  psm/                    die PDN (die.pg.grid on M8 / M9 strapping the abstracts' M7 PG pins) + PDNSim with an
                          estimated per-partition power (set_pdnsim_inst_power) and C4 power bumps on a regular grid
                          outside the die IO windows (die_io.json).
  sta/                    budget stand-ins for die_sta.py (DIE-STA): PARTS/<module>/6_final.v per type = one face
                          flop per pin bit (in: pin -> D, out: QN -> pin; ft: in pin -> station 0, last station -> out
                          pin), each clocked from its nearest plan tap; die top = die_sta.py top (gen_rtl.die_top);
                          spine_<corner>.json = the clock tree's per-tap arrival as source latency offsets.

All runs are read-only diagnostics; nothing is written into the plan.  Heavy steps run in docker (openroad/orfs image)
through ot-run on a 1 TB host: DIR/run_<step>.sh.
"""
import argparse
import collections
import hashlib
import json
import math
import os
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import die_sta  # noqa: E402
import gen_rtl  # noqa: E402
import schema as S  # noqa: E402
from kit_fit import kit_core_area  # noqa: E402

IMAGE = os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:latest")
PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7"
TECH_LEF = f"{PLAT}/lef/asap7_tech_1x_201209.lef"
SC_LEF = f"{PLAT}/lef/asap7sc7p5t_28_R_1x_220121a.lef"
ROOT = HERE.parent.parent
BUF = "BUFx24_ASAP7_75t_R"
# DIE-QC-11 opt-in --clock-cell inv: clock inverter with the BUFx24 footprint (1.62 x 0.27 um, same legal sites), so an
# inverter tree cancels the rise/fall delay asymmetry stage by stage (measured on QC trial8 BUF-only: fall-rise 3.8 ps
# per stage TT, 652 ps at 165 stages = duty 1.28 -> the low phase vanishes)
CLK_INV = "CKINVDCx16_ASAP7_75t_R"
# --clock-cell inv2 (DIE-QC-11): every leg has an EVEN number of inverter stages (priced in leg_ps / snake chains), plus a
# 2-stage root, so every node and tap has true polarity by construction (no tap parity inverters, no parity skew)
EVEN_LEGS = False
# CLK-TOOL-8 opt-in --clock-edge-alt (inv2 only; DIE-HEAD-26 duty): with even legs every branch-node driver (the heavy,
# fanout >= 2 stage) has the same output polarity, so its rise/fall asymmetry adds up once per tree level and never
# cancels (HEAD hk4 inv2: ~3 ps TT / ~6 ps FF per level, 49.5 / 98.7 ps fall-rise at 15 levels, 88 / 226 taps outside
# duty 45-55; routed both-edge fit rms 2.2 ps).  With EDGE_ALT the region DME labels every node with a polarity P
# (0 = true): P = 0 at a leaf / tap node, else (height above the leaves) % 2, region roots forced 0, and every leg's
# inverter count is rounded up to the parity P_parent xor P_child instead of to even (priced in the same DME delay
# calls), so consecutive branch drivers alternate polarity and their asymmetries cancel pairwise.  Taps and every node
# above the region DME stay true polarity: no tap parity inverters.  Default False = byte-identical.
EDGE_ALT = False
# per-stage asymmetry (fall - rise at an inverted output, unitless) of a light (one-leg) and a heavy (branch) stage used
# to choose node polarities: routed fits on CKINVDCx16 trees give light ~ +, heavy ~ - of similar size (HEAD hk4 FF
# +2.8 / -3.3 ps), so the structural default is (+1, -1)
EDGE_B = (1.0, -1.0)
_LEG_PAR = 0                         # required inverter-count parity of the leg being priced (EVEN_LEGS; 0 = even)


class leg_parity:
    """context: price / place the legs inside with inverter-count parity par (EDGE_ALT); par 0 = the inv2 even rule"""
    def __init__(self, par):
        self.par = int(par) & 1

    def __enter__(self):
        global _LEG_PAR
        self.old, _LEG_PAR = _LEG_PAR, self.par
        return self

    def __exit__(self, *exc):
        global _LEG_PAR
        _LEG_PAR = self.old
        return False


def node_pol(nd):
    """EDGE_ALT polarity label of a tree node (absent = 0 = true polarity)"""
    return int(nd.get("pol", 0))
FLOP = "DFFHQNx1_ASAP7_75t_R"
NDR_TRACKS = 5                       # clock wire 2W2S + a shield each side (hbm_arch clock_htree.py)
TAP_LOAD_FF = 3.0                    # partition tap buffer input (ASSUMED: BUFx24 A ~ 2-3 fF)
OCV = (0.03, 0.05)                   # flat clock OCV derates reported (ASSUMED; no project OCV table)
CORNER_LIB = {"SS": "SS", "TT": "TT", "FF": "FF"}
# M8 / M9 setRC (ASAP7 platform setRC.tcl, kohm / fF per um); clock NDR 2W2S: R / 2, C x 1.1 (ASSUMED)
WIRE_R = (8.44765e-3 + 8.89556e-3) / 2 / 2
WIRE_C = (1.03962e-1 + 9.28446e-2) / 2 * 1.1
# DIE-QC-3 opt-in --clock-rc 1x: the die clock is routed at 1x width (no NDR; HEAD/KV/QC recipe), so the model RC is the
# plain ASAP7 platform setRC M8/M9 mean (DIE-QC-2 measured routed ~334 ps/mm vs 199 ps/mm with the NDR model above)
WIRE_RC_1X = ((8.44765e-3 + 8.89556e-3) / 2, (1.03962e-1 + 9.28446e-2) / 2)


def sv(s):
    return gen_rtl.sv_id(s)


# --------------------------------------------------------------------------------------------------------- abstracts
_LEF_TOP = {}


def lef_top_layer(path):
    """highest metal layer named in a LEF (pins + OBS); None if the file is missing."""
    p = (ROOT / path) if path and not Path(path).is_absolute() else Path(path or "")
    if not path or not p.is_file():
        return None
    if str(p) not in _LEF_TOP:
        top = 0
        for m in re.finditer(r"LAYER\s+M(\d+)\b", p.read_text(errors="replace")):
            top = max(top, int(m.group(1)))
        _LEF_TOP[str(p)] = f"M{top}" if top else None
    return _LEF_TOP[str(p)]


_LEF_COVER = {}
CORE_LAYER_BLOCK_COVER = 0.5   # CORE-OBS-COV (COORD 11-12): a core blocks a layer only where its LEF OBS covers > 50%


def _union_area(rects):
    """exact union area of axis-aligned rects: x sweep with an active set, merged y intervals per slab"""
    rects = [r for r in rects if r[2] > r[0] and r[3] > r[1]]
    if not rects:
        return 0.0
    ev = sorted([(r[0], 1, i) for i, r in enumerate(rects)] + [(r[2], 0, i) for i, r in enumerate(rects)])
    active = set()
    area = 0.0
    px = ev[0][0]
    k = 0
    while k < len(ev):
        x = ev[k][0]
        if active and x > px:
            tot, c0, c1 = 0.0, None, None
            for a, b in sorted((rects[i][1], rects[i][3]) for i in active):
                if c1 is None or a > c1:
                    if c1 is not None:
                        tot += c1 - c0
                    c0, c1 = a, b
                elif b > c1:
                    c1 = b
            tot += c1 - c0
            area += tot * (x - px)
        while k < len(ev) and ev[k][0] == x:
            _, kind, i = ev[k]
            (active.add if kind else active.discard)(i)
            k += 1
        px = x
    return area


def lef_layer_cover(path):
    """{layer: OBS coverage in [0, 1]} of a single-macro LEF: union area of its OBS RECTs on that layer / SIZE area
    (CORE-OBS-COV 11-12).  None if the file is missing or has no SIZE.  Pins are not counted (a pin is an access
    point, not a blockage of the through-route tracks)."""
    p = (ROOT / path) if path and not Path(path).is_absolute() else Path(path or "")
    if not path or not p.is_file():
        return None
    key = str(p)
    if key not in _LEF_COVER:
        txt = p.read_text(errors="replace")
        m = re.search(r"\bSIZE\s+([0-9.eE+-]+)\s+BY\s+([0-9.eE+-]+)", txt)
        if not m or float(m.group(1)) * float(m.group(2)) <= 0:
            _LEF_COVER[key] = None
            return None
        size = float(m.group(1)) * float(m.group(2))
        rects = defaultdict(list)
        o = re.search(r"(?m)^[ \t]*OBS\b(.*?)^[ \t]*END[ \t]*$", txt, re.S)
        if o:
            layer = None
            for line in o.group(1).splitlines():
                ml = re.match(r"\s*LAYER\s+(\S+)", line)
                if ml:
                    layer = ml.group(1)
                    continue
                mr = re.match(r"\s*RECT\s+(?:MASK\s+\d+\s+)?([-0-9.eE+]+)\s+([-0-9.eE+]+)\s+([-0-9.eE+]+)\s+([-0-9.eE+]+)", line)
                if mr and layer:
                    a, b, c, d = (float(v) for v in mr.groups())
                    rects[layer].append((min(a, c), min(b, d), max(a, c), max(b, d)))
        _LEF_COVER[key] = {L: min(1.0, _union_area(rs) / size) for L, rs in rects.items()}
    return _LEF_COVER[key]


def die_core_cover(P, L, grow=0.0, thresh=None):
    """CORE-OBS-COV (COORD 11-12) capacity model for checkers: (blocked, partial) die-frame core rects on layer L.
    Same cores, layer range and transforms as die_core_rects, but a core with a LEF view blocks L only when its LEF
    OBS covers > thresh (default CORE_LAYER_BLOCK_COVER) of its area on L; with less it is `partial`
    [(x0, y0, x1, y1, coverage)] (the layer is free minus that OBS share; coverage 0 = free).  A declared obs_max at or
    above L still blocks, and a core without a readable LEF keeps the old solid model.  Physical outputs (abstracts,
    kits) do not use this; die_core_rects is unchanged."""
    thresh = CORE_LAYER_BLOCK_COVER if thresh is None else thresh
    li = int(L[1:])
    top = int(P.layer_budget["partition_signal_max"][1:])
    blocked, partial = [], []
    for n, p in P.parts.items():
        t = P.types[p["type"]]
        w, h = t["outline_um"]
        ox, oy = p["origin_um"]
        o = p.get("orient", "R0")
        cov_by = [lef_layer_cover(hc.get("lef")) for hc in (t.get("hard_cores", []) or [])
                  if "origin_um" in hc and "outline_um" in hc]
        decl = [hc.get("obs_max") for hc in (t.get("hard_cores", []) or []) if "origin_um" in hc and "outline_um" in hc]
        for (x0, y0, x1, y1, tl, _, _), cov, om in zip(core_obs(t), cov_by, decl):
            if li < 4 or li > min(int(tl[1:]), top):
                continue
            if o in ("MY", "R180"):
                x0, x1 = w - x1, w - x0
            if o in ("MX", "R180"):
                y0, y1 = h - y1, h - y0
            r = (ox + x0 - grow, oy + y0 - grow, ox + x1 + grow, oy + y1 + grow)
            if (om and li <= int(om[1:])) or cov is None:
                blocked.append(r)
                continue
            c = cov.get(L, 0.0)
            (blocked if c > thresh else partial).append(r if c > thresh else (*r, c))
    return blocked, partial


def core_obs(t):
    """[(x0, y0, x1, y1, top_layer, module, has_view)] of a type's placed hard cores."""
    out = []
    for h in t.get("hard_cores", []) or []:
        if "origin_um" not in h or "outline_um" not in h:
            continue
        ox, oy = h["origin_um"]
        dx, dy = h.get("track_offset_um", (0, 0))
        x0, y0 = ox + dx, oy + dy
        w, hh = h["outline_um"]
        if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
            w, hh = hh, w
        view_top = lef_top_layer(h.get("lef"))
        # A declared route ceiling remains an obstruction even when no routed
        # LEF exists. A lower parent/default/abstract may not free those layers.
        claimed = [L for L in (view_top, h.get("obs_max")) if L]
        top = max(claimed, key=lambda L: int(L[1:])) if claimed else "M5"
        out.append((x0, y0, x0 + w, y0 + hh, top, h.get("module", "?"), view_top is not None))
    return out


# ------------------------------------------------------------------------ CLOCK-128-R7: island windows (12.2a / 12.2a1)
# Opt-in (kit --island-sites).  A die clock cell (H-tree node / leg or trunk repeater) on a partition island site is a
# top-owned placement hole + M9->M1 stack (12.2a): the partition abstract must NOT carry solid M1-M3 OBS (nor its M7
# PG stripes) over it.  Windows are plan-computed from the declared site coordinates only (never from a placement):
# site centre +- (cell footprint / 2 + the plan-site snap + margin), snapped OUTWARD to the type's site/row grid,
# transformed into the TYPE frame and united over every instance of the type -> one abstract per type, the SAME
# windows in every instance (12.2a1 type identity).  A window over a planned hard core is NOT opened (the core's
# OBS stays): that site needs an in-core pushdown island (12.2a1), reported as island_in_core.
ISLAND_CELL_UM = (1.62, 0.27)     # BUFx24_ASAP7_75t_R footprint (die_clock_mesh BUF_W x ROW_Y)
ISLAND_BODY_MAX_UM = (2.052, 0.27)  # CKINVDCx20_ASAP7_75t_R, the widest die clock cell (--clock-cell inv*)
ISLAND_SNAP_UM = 0.5              # die_clock_128.SITE_SNAP_UM: plan site -> placed cell
ISLAND_MARGIN_UM = 0.25           # pin stack pads (M2 0.019) + OBS spacing, rounded up
ISLAND_GRID_UM = (0.054, 0.27)    # site width / row height (ASAP7 7.5T)
ISLAND_PG_CUT = ("M7",)           # abstract PG pin layers cut at a window (the pin stack's M7 riser runs there)


def _rsv_rows(P, tn):
    return [r for r in (P.types[tn].get("clock") or {}).get("reserved_sites_um", [])
            if r.get("kind") == "die_clock_tree" and r.get("route_layers")]


def reserved_windows(P, tn):
    """CLKSITE-RESERVE-1115: type-frame die_clock_tree rects of clock.reserved_sites_um that carry route_layers (opt-in).
    These are the windows cut out of the abstract on EVERY layer (plan abstract M1-M3 + M7 PG, closed view M1-M7 +
    implants + M7 PG).  CLKSITE-SPLIT-1120: a split row (stack_um) contributes its stack windows here and its whole rect
    to reserved_low_windows only."""
    out = []
    for r in _rsv_rows(P, tn):
        out += [tuple(s) for s in r["stack_um"]] if r.get("stack_um") else [tuple(r["rect_um"])]
    return out


def reserved_low_windows(P, tn):
    """CLKSITE-SPLIT-1120: {layer: [rect]} -- the whole rect of every split row, cut out of the abstract only on that row's
    route_layers (M1-M2: the die cell's pin access); above them only the stack windows (reserved_windows) are open."""
    out = defaultdict(list)
    for r in _rsv_rows(P, tn):
        if r.get("stack_um"):
            for ln in gen_phys.route_layer_names(r["route_layers"]):
                out[ln].append(tuple(r["rect_um"]))
    return dict(out)


def cut_reserved_lef(txt, windows, low):
    """closed view cut: windows on M1-M7 + M7 PG (abstract_cutout defaults), low {layer: rects} on that layer only"""
    import abstract_cutout
    txt, cst = abstract_cutout.cut_lef_text(txt, windows)
    for ln, rs in sorted((low or {}).items()):
        txt, c2 = abstract_cutout.cut_lef_text(txt, rs, layers=(ln,), pg_layer=None)
        cst = {k: cst.get(k, 0) + c2.get(k, 0) for k in set(cst) | set(c2)}
    return txt, cst


def load_island_sites(paths):
    """[(xy, source)] die-frame island sites from: a die_tree_plan.json (lattice.nodes + lattice.gate.
    leg_repeater_sites), an ot_clock_sites/1 file (sites[] of kind partition), or a die_clock_mesh build mesh.json
    (meta.derived_trunk_sites: the root trunk repeaters the plan has not declared yet)."""
    out = []
    for p in paths:
        d = json.loads(Path(p).read_text())
        tag = Path(p).name
        if isinstance(d.get("lattice"), dict) and d["lattice"].get("cell_sites") is not None:
            for name, site in d["lattice"]["cell_sites"].items():
                out.append((tuple(site["xy_um"]), f"{tag}:cell:{name}"))
        elif isinstance(d.get("lattice"), dict):
            for n in d["lattice"].get("nodes", []):
                out.append((tuple(n["xy_um"]), f"{tag}:node:{n.get('tag')}"))
            for k, r in enumerate(d["lattice"].get("gate", {}).get("leg_repeater_sites", [])):
                out.append((tuple(r["xy_um"]), f"{tag}:leg:{r.get('leg')}:{k}"))
        elif d.get("schema") == "ot_clock_sites/1":
            for s in d.get("sites", []):
                if s.get("kind", "partition") == "partition":
                    # QC-IMPORT-1 opt-in: a site may carry its actual body size cell_um (provider all-cell
                    # islands); absent -> the planned clock body ISLAND_CELL_UM (unchanged)
                    out.append((tuple(s["xy_um"]), f"{tag}:{s.get('name')}") +
                               ((tuple(s["cell_um"]),) if s.get("cell_um") else ()))
        elif isinstance(d.get("meta"), dict) and "derived_trunk_sites" in d["meta"]:
            for s in d["meta"]["derived_trunk_sites"]:
                out.append((tuple(s["xy_um"]), f"{tag}:trunk:{s.get('cell')}"))
        else:
            raise SystemExit(f"die_trial kit --island-sites: {p}: not a die_tree_plan / ot_clock_sites/1 / mesh.json")
    return out


def _snap_out(v, g, up):
    k = v / g
    return round((math.ceil(k - 1e-6) if up else math.floor(k + 1e-6)) * g, 4)


def island_windows(P, sites, cell=ISLAND_CELL_UM, snap=ISLAND_SNAP_UM, margin=ISLAND_MARGIN_UM, grid=ISLAND_GRID_UM, native_origins=False):
    """{type: [type-frame rect]} (union over instances, deduplicated) + per-site record list"""
    rects = {n: P.rect(n) for n in P.parts}
    by_type, recs = defaultdict(set), []
    for site in sites:
        (x, y), src = site[0], site[1]
        c = site[2] if len(site) > 2 else cell      # per-site body size (opt-in), else the planned clock body
        if native_origins:                       # physical tree sites are native lower-left origins
            x, y = x + c[0] / 2, y + c[1] / 2
        hx = c[0] / 2 + snap + margin
        hy = c[1] + snap + margin          # the cell row may lie above or below the site's row line
        w = (x - hx, y - hy, x + hx, y + hy)
        hit = []
        for n, r in rects.items():
            a, b, c, d = max(w[0], r[0]), max(w[1], r[1]), min(w[2], r[2]), min(w[3], r[3])
            if c <= a + 1e-9 or d <= b + 1e-9:
                continue
            tn = P.parts[n]["type"]
            tw, th = P.types[tn]["outline_um"]
            (u0, v0), (u1, v1) = P.to_type(n, (a, b)), P.to_type(n, (c, d))
            u0, u1 = sorted((u0, u1))
            v0, v1 = sorted((v0, v1))
            tr = (max(0.0, _snap_out(u0, grid[0], False)), max(0.0, _snap_out(v0, grid[1], False)),
                  min(tw, _snap_out(u1, grid[0], True)), min(th, _snap_out(v1, grid[1], True)))
            core = [m for (x0, y0, x1, y1, _, m, _) in core_obs(P.types[tn])
                    if x0 < tr[2] and x1 > tr[0] and y0 < tr[3] and y1 > tr[1]]
            hit.append(dict(part=n, type=tn, rect=list(tr), in_core=core))
            if not core:
                by_type[tn].add(tr)
        recs.append(dict(source=src, xy_um=[x, y], parts=hit))
    return {k: sorted(v) for k, v in by_type.items()}, recs


def rect_minus(W, H, holes):
    """[(x0, y0, x1, y1)] covering (0, 0, W, H) minus the union of holes: horizontal bands between hole edges,
    vertically merged where the free x-intervals repeat"""
    ys = sorted({0.0, float(H)} | {min(max(v, 0.0), H) for h in holes for v in (h[1], h[3])})
    bands = []
    for ya, yb in zip(ys, ys[1:]):
        if yb - ya < 1e-9:
            continue
        cov = sorted((h[0], h[2]) for h in holes if h[1] < yb - 1e-9 and h[3] > ya + 1e-9)
        free, cur = [], 0.0
        for a, b in cov:
            if a > cur + 1e-9:
                free.append((cur, min(a, W)))
            cur = max(cur, b)
        if cur < W - 1e-9:
            free.append((cur, float(W)))
        bands.append((ya, yb, tuple(free)))
    out, prev = [], None
    for ya, yb, fr in bands:
        if prev is not None and prev[2] == fr and abs(prev[1] - ya) < 1e-9:
            prev = (prev[0], yb, fr)
            continue
        if prev is not None:
            out += [(a, prev[0], b, prev[1]) for a, b in prev[2]]
        prev = (ya, yb, fr)
    if prev is not None:
        out += [(a, prev[0], b, prev[1]) for a, b in prev[2]]
    return out


def _cut_vertical(rect, holes):
    """split a vertical PG stripe rect (layer of preferred direction y) around the holes it crosses"""
    x0, y0, x1, y1 = rect
    cuts = sorted((h[1], h[3]) for h in holes if h[0] < x1 and h[2] > x0 and h[1] < y1 and h[3] > y0)
    out, cur = [], y0
    for a, b in cuts:
        if a > cur + 1e-9:
            out.append((x0, cur, x1, a))
        cur = max(cur, b)
    if cur < y1 - 1e-9:
        out.append((x0, cur, x1, y1))
    return out


def kit_pg_m7(t):
    """{net: [rect]}: the M7 straps of a partition kit with die-phase PDN (gen_phys.PDN: width 0.288, spacing 0.096, pitch
    8.64, first centre 4.128 in the type frame).  pdngen starts every pair with GROUND (no -starts_with in the kit pdn.tcl):
    VSS is the lower stripe, VDD one width + spacing after it.  Straps live inside CORE_AREA only and reach half the M1
    follow-pin width (0.009) beyond it in y; nothing is at the outline, where the landing pins are (HEAD-HOSTE-VIEW 12-06)."""
    w, h = t["outline_um"]
    try:
        cx0, cy0, cx1, cy1 = kit_core_area(t)
    except ValueError:                          # outline too small for a placement core (unit-test types)
        cx0, cy0, cx1, cy1 = 0.0, 0.0, w, h
    first = cx0 + (4.128 - cx0) % 8.64          # pdngen counts -offset from CORE_AREA: no half pair before it
    if first + 0.528 > cx1:                     # no whole pair inside the core (unit-test types): whole outline
        cx0, cy0, cx1, cy1, first = 0.0, 0.0, w, h, 4.128
    out = {}
    for net, j in (("VDD", 1), ("VSS", 0)):
        rects = []
        c = first + j * (0.288 + 0.096)
        while c + 0.144 <= cx1 + 1e-6:
            rects.append((round(c - 0.144, 4), round(max(0.0, cy0 - 0.009), 4),
                          round(c + 0.144, 4), round(min(h, cy1 + 0.009), 4)))
            c += 8.64
        out[net] = rects
    return out


_CODE_SHA = []


def _abs_code_sha():
    """a tool change invalidates every cache entry: sha of the files that shape an abstract"""
    if not _CODE_SHA:
        h = hashlib.sha256()
        for n in ("die_trial.py", "clock_bay_openings.py", "block_metal.py", "abstract_cutout.py", "clock_bay_legal.py"):
            f = Path(__file__).with_name(n)
            h.update(n.encode() + (f.read_bytes() if f.exists() else b"-"))
        _CODE_SHA.append(h.hexdigest())
    return _CODE_SHA[0]


_STAGE1_FUNCS = ("retarget_lef_macro", "scalar_view_pins", "cut_reserved_lef", "block_metal_obs", "BM_find_map_safe")
_STAGE1_SHA = []


def _abs_stage1_sha():
    """sha of the code that shapes the CLOSED-VIEW abstract (stage 1): the sources of the functions the stage calls + block_metal.py / abstract_cutout.py.
    A change in the bay-opening code does not move it, so a bay-stage change reuses cached abstracts; a change in any stage-1 function invalidates them."""
    if not _STAGE1_SHA:
        import inspect
        h = hashlib.sha256()
        for n in _STAGE1_FUNCS:
            h.update(n.encode() + inspect.getsource(globals()[n]).encode())
        for n in ("block_metal.py", "abstract_cutout.py"):
            f = Path(__file__).with_name(n)
            h.update(n.encode() + (f.read_bytes() if f.exists() else b"-"))
        _STAGE1_SHA.append(h.hexdigest())
    return _STAGE1_SHA[0]


def _abs_key(*parts):
    """closed_view entries key on the stage-1 code sha, every other kind (bay) on the whole abstract-shaping code sha"""
    code = _abs_stage1_sha() if parts and parts[0] == "closed_view" else _abs_code_sha()
    return hashlib.sha256(json.dumps([code, *parts], sort_keys=True, default=str).encode()).hexdigest()


def _abs_cache_get(kind, key):
    """-> {name: bytes} of the entry or None (missing / incomplete entries are a miss)"""
    if not ABS_CACHE:
        return None
    d = Path(ABS_CACHE) / kind / key
    if not (d / "DONE").exists():
        return None
    return {f.name: f.read_bytes() for f in d.iterdir() if f.name != "DONE"}


def _abs_cache_put(kind, key, files):
    if not ABS_CACHE:
        return
    import os, shutil
    d = Path(ABS_CACHE) / kind / key
    if (d / "DONE").exists():
        return
    tmp = Path(ABS_CACHE) / kind / f".{key}.{os.getpid()}"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    for n, b in files.items():
        (tmp / n).write_bytes(b if isinstance(b, bytes) else b.encode())
    (tmp / "DONE").write_text("1")
    shutil.rmtree(d, ignore_errors=True)
    try:
        tmp.rename(d)
    except OSError:                       # two writers of one key: the other one finished first; the entry is a pure function of its key
        if (d / "DONE").exists():
            shutil.rmtree(tmp, ignore_errors=True)
            return
        raise


def abstract_lef(P, tn, slots_only_pins=False, islands=None, module_name=None, landing_infra=False, reset_infra=False,
                 low_islands=None):
    """partition abstract (see module doc).  Returns (lef text, stats).  islands (CLOCK-128-R7, opt-in): type-frame
    island windows: no M1-M3 OBS and no ISLAND_PG_CUT PG stripe inside them.  low_islands {layer: rects}
    (CLKSITE-SPLIT-1120): further holes on that layer only (split reserved rows: whole rect on M1-M2)."""
    t = P.types[tn]
    w, h = t["outline_um"]
    module_name = module_name or t["module"]
    top = P.layer_budget["partition_signal_max"]
    L = ["VERSION 5.8 ;", 'BUSBITCHARS "[]" ;', 'DIVIDERCHAR "/" ;', f"MACRO {module_name}", "  CLASS BLOCK ;",
         "  ORIGIN 0 0 ;", f"  SIZE {w:.4f} BY {h:.4f} ;"]

    def pin(name, d, use, rects):
        out = [f"  PIN {name}", f"    DIRECTION {d} ;", f"    USE {use} ;", "    PORT"]
        for ln, x0, y0, x1, y1 in rects:
            out += [f"      LAYER {ln} ;", f"        RECT {x0:.4f} {y0:.4f} {x1:.4f} {y1:.4f} ;"]
        return out + ["    END", f"  END {name}"]
    dirs = {}
    for b in t.get("buses", []):
        dirs[b["name"]] = "INPUT" if b["dir"] == "in" else "OUTPUT"
    for sl in t.get("ft_slots", []):
        dirs[sl["name"] + "_i"], dirs[sl["name"] + "_o"] = "INPUT", "OUTPUT"
    npins = 0
    for bus, bit, ln, x, y, f in sorted(gen_phys.type_pins(P, tn), key=lambda p: (p[0], p[1])):
        lw = gen_phys.LAYER_W.get(ln, 0.04) / 2
        pl = gen_phys.PIN_LEN_UM
        r = {"E": (x - pl, y - lw, x, y + lw), "W": (x, y - lw, x + pl, y + lw),
             "N": (x - lw, y - pl, x + lw, y), "S": (x - lw, y, x + lw, y + pl)}[f]
        L += pin(f"{bus}[{bit}]", dirs.get(bus, "INPUT"), "SIGNAL", [(ln, *r)])
        npins += 1
    tw = gen_phys.LAYER_W.get(top, 0.032) / 2
    feed = gen_phys.htree_feed_pin(P, tn)
    for name, x, y in gen_phys.die_tap_pins(P, tn):
        if feed and name == feed[0]:       # arm D: the one feed pin on the trunk layer
            hf = gen_phys.HTREE_FEED_HALF_UM
            L += pin(name, "INPUT", "CLOCK", [(feed[3], x - hf, y - hf, x + hf, y + hf)])
            continue
        half=gen_phys.tap_pin_height(P,tn,name)/2
        L += pin(name, "INPUT", "SIGNAL" if name == "arst_n" else "CLOCK",
                 [(top, x - tw, y - half, x + tw, y + half)])
    if reset_infra:
        import reset_route
        for p in reset_route.scalar_pins(P, tn):
            x,y = p["xy_um"]
            half = gen_phys.tap_pin_height(P, tn, p["name"])/2
            L += pin(p["name"], "OUTPUT", "SIGNAL",
                     [(p["layer"], x-tw, y-half, x+tw, y+half)])
    if reset_infra:
        # the bind's bound-only reset-spine wrapper pins (plan reset_spine_pins[]: one interior site per bit)
        for name, ln, x, y in gen_phys.reset_spine_pin_sites(P, tn):
            hw = gen_phys.LAYER_W.get(ln, 0.032) / 2
            d = "INPUT" if name.startswith("ri_") else "OUTPUT" if name.startswith("rs_") else "INOUT"
            L += pin(name, d, "SIGNAL", [(ln, x - hw, y - .216, x + hw, y + .216)])
    if landing_infra:
        import landing_contract
        import landing_route
        for p in landing_route.scalar_pins(P, tn):       # box as landing_contract.io_tcl draws it: on the track, drawn width
            x,y = landing_contract.on_track(P, p['layer'], *p['xy_um'])
            hw,hh = (float(v)/2 for v in landing_contract.pin_size(p['layer']).split())
            L += pin(p['name'], 'INPUT' if p['dir']=='in' else 'OUTPUT',
                     'CLOCK' if p['kind']=='clock' else 'SIGNAL',
                     [(p['layer'], x-hw, y-hh, x+hw, y+hh)])
    # PG: the kit's M7 stripes only, as pdngen builds them (kit_pg_m7)
    for net, rects in kit_pg_m7(t).items():
        rects = [("M7", *r) for r in rects]
        if islands and "M7" in ISLAND_PG_CUT:
            rects = [("M7", *r) for _, *q in rects for r in _cut_vertical(tuple(q), islands)]
        L += pin(net, "INOUT", "POWER" if net == "VDD" else "GROUND", rects)
    cores = core_obs(t)
    if islands or low_islands:
        L += ["  OBS"]
        free_by = {}
        for i in (1, 2, 3):
            holes = tuple(sorted(set(list(islands or []) + list((low_islands or {}).get(f"M{i}", [])))))
            if holes not in free_by:
                free_by[holes] = rect_minus(w, h, list(holes)) if holes else [(0.0, 0.0, w, h)]
            L.append(f"    LAYER M{i} ;")
            L += [f"      RECT {a:.4f} {b:.4f} {c:.4f} {d:.4f} ;" for a, b, c, d in free_by[holes]]
    else:
        L += ["  OBS"] + [f"    LAYER M{i} ;\n      RECT 0 0 {w:.4f} {h:.4f} ;" for i in (1, 2, 3)]
    by_layer = defaultdict(list)
    for x0, y0, x1, y1, tl, _, _ in cores:
        for i in range(4, min(int(tl[1:]), int(top[1:])) + 1):
            by_layer[i].append((x0, y0, x1, y1))
    for i in sorted(by_layer):
        L.append(f"    LAYER M{i} ;")
        L += [f"      RECT {a:.4f} {b:.4f} {c:.4f} {d:.4f} ;" for a, b, c, d in by_layer[i]]
    L += ["  END", f"END {module_name}", "END LIBRARY", ""]
    st = dict(pins=npins, cores=len(cores), cores_with_view=sum(1 for c in cores if c[6]),
              core_area_um2=round(sum((c[2] - c[0]) * (c[3] - c[1]) for c in cores), 1),
              core_top_layers=sorted({c[4] for c in cores}))
    if islands:
        st["island_windows"] = len(islands)
    if low_islands:
        st["low_windows"] = {k: len(v) for k, v in sorted(low_islands.items())}
    return "\n".join(L), st


# ------------------------------------------------------------------------------------------------------- clock tree
def clock_taps(P):
    """[(part, port, x_die, y_die)] every partition clock tap (R4 grid + early core taps), snapped as the kit."""
    out = []
    pins, parts = {}, sorted(P.parts.items())
    t0, step = time.time(), int(os.environ.get("OT_CLOCK_TAPS_LOG_EVERY", "25"))
    for k, (n, p) in enumerate(parts):
        tn = p["type"]
        if tn not in pins:      # die_clock_pins(P, tn) depends on the type only (type frame): once per type, not per partition
            pins[tn] = gen_phys.die_clock_pins(P, tn)
        for port, x, y in pins[tn]:
            X, Y = P.to_die(n, (x, y))
            out.append((n, port, round(X, 3), round(Y, 3)))
        if step and (k + 1) % step == 0:
            print(f"clock_taps: {k + 1}/{len(parts)} partitions, {len(pins)} types, {time.time() - t0:.0f} s", file=sys.stderr, flush=True)
    return out



# ------------------------------------------------------------------------------------- tree cell site legality (opt-in)
TAP_PIN_SNAP = False      # kit --snap-tap-pins (set from the CLI)


def snap_track(v, pitch=0.08, offset=0.04):
    """nearest M8/M9 track centre (platform tracks: offset 0.04, pitch 0.08, plan make_tracks.tcl)"""
    return round((v - offset) / pitch) * pitch + offset


def snap_track_y(v, rails=(2.16, 0.24, 0.06)):
    """M8 y track nearest to v whose centre is >= rail half width + clearance from every die M8 PG rail centre
    (rails every 2.16 um, 0.48 wide, VDD/VSS alternate; kit psm/pdn.tcl ot_pg grids).  rails=None: plain snap_track"""
    t = snap_track(v)
    if not rails:
        return t
    rp, rh, rc = rails
    k, n = round((t - 0.04) / 0.08), 0
    while abs(t - round(t / rp) * rp) < rh + rc - 1e-9 and n < 400:
        n += 1
        t = (k + ((n + 1) // 2) * (1 if n % 2 else -1)) * 0.08 + 0.04
    return t


# DIE-INTEG-1201 --tap-pins-pg-clear: the die clock's top ports (root + tap stand-ins for the partition's M7 clock pin)
# go on M8, 2W wide, clear of the die M8 PG stripes by the 5-track clock footprint.  The legacy form (0.04 x 0.32 on M9 at
# the pin's x) ignores the die M9 PG: HEAD 10,419 of 14,177 and KV 14,172 of 21,043 tap ports lie under a 12.96-um M9
# stripe, i.e. on PG metal of the same layer.  M8 is the layer over the M7 pin; its stripes are narrow.
TAP_PIN_PG_CLEAR = False
TAP_PIN_W_UM = 2 * 0.04                                  # 2W (NDR_TRACKS comment: 2W2S + shields)
TAP_PIN_LEN_UM = 0.32
TAP_PIN_PG_GAP_UM = (NDR_TRACKS * 0.08 - TAP_PIN_W_UM) / 2     # footprint edge: 0.16 um
# --tap-pin-pg-gap-um: None = the 0.16 um clock-NDR footprint above (byte-identical to before); a number = the stub-to-PG gap used
# instead (the hard rule is the M8 spacing 0.04 um; 0.16 is a clock-quality choice: 2W2S + shields)
TAP_PIN_PG_GAP_OVERRIDE = None


def die_m8_stripes(P):
    """sorted (y0, y1, x0, x1) of every die M8 PG stripe.  A plan without die.pg.domains: the die grid (pg_stripes).  A plan with domains: the
    pdngen model of the real PDN script (pg_regions.model_rects, the ONE PDN RULE): the domain stripes sit on the DIE lattice (offset + n*pitch/2
    from the die origin, not from the domain's lower edge), the die grid exists only outside the domain regions (pg_regions.regions), and a stripe
    end on an inner region edge is trimmed to its last same-net crossing, and die.pg.domains[].gaps_um is cut (model_rects), so model and PDN cannot differ."""
    import pg_regions
    if not (P.die.get("pg", {}).get("domains") or []):
        return sorted((b, d, a, c) for L, a, b, c, d in pg_stripes(P) if L == "M8")
    die = dict(P.die, outline_um=[P.W, P.H])
    # a stripe the die grid already had keeps the float values pg_stripes gave it (pos += pitch drifts by ~1e-9 um at 25 mm): tap_pin_pg_clear
    # decides exact 0.16 um clearances with a 1e-9 tolerance, so re-deriving the same metal from integer dbu would flip taps that sit on that edge
    keep = {tuple(round(v, 6) for v in t): t for t in ((b, d, a, c) for L, a, b, c, d in pg_stripes(P) if L == "M8")}
    out = []
    for _n, L, x0, y0, x1, y1 in pg_regions.model_rects(die):
        if L == "M8":
            t = (y0 / pg_regions.DBU, y1 / pg_regions.DBU, x0 / pg_regions.DBU, x1 / pg_regions.DBU)
            out.append(keep.get(tuple(round(v, 6) for v in t), t))
    return sorted(out)


def tap_pin_pg_clear(stripes, x, y, track=(0.04, 0.08), width=TAP_PIN_W_UM, length=TAP_PIN_LEN_UM,
                     gap=None, search_um=20.0, ywin=None, accept=None):
    """(x, y) of the M8 clock port nearest the wanted point: x unchanged, y on the M8 track nearest y whose width-wide
    metal keeps `gap` from every stripe of `stripes` (die_m8_stripes) that spans the port's x range"""
    if gap is None:
        gap = TAP_PIN_PG_GAP_UM if TAP_PIN_PG_GAP_OVERRIDE is None else TAP_PIN_PG_GAP_OVERRIDE
    offset, pitch = track
    near = [(a, b) for a, b, p, q in stripes
            if p < x + length / 2 and q > x - length / 2 and b > y - search_um - 2 and a < y + search_um + 2]
    k0 = round((y - offset) / pitch)
    for n in range(int(search_um / pitch) + 1):
        for k in sorted({k0 + n, k0 - n}, key=lambda k: (abs(offset + k * pitch - y), k)):
            c = offset + k * pitch
            if ywin is not None and not (ywin[0] - 1e-9 <= c <= ywin[1] + 1e-9):
                continue           # DIE-S81: the stub centre must stay where it touches the block's own terminal
            if accept is not None and not accept(c):
                continue           # DIE-S81: another tap stub or an M8 obstruction of the abstract is in the way
            if all(c + width / 2 + gap <= a + 1e-9 or c - width / 2 - gap >= b - 1e-9 for a, b in near):
                return x, round(c, 4)
    raise ValueError(f"--tap-pins-pg-clear: no PG-free M8 track within {search_um} um of ({x}, {y})")


TAP_M8_PORTS = None           # kit --tap-m8-ports FILE (needs --tap-pins-pg-clear): None = every tap port takes the M8 stub; a set = only those, the rest M9
TAP_STUB_ON_TERMINAL = False   # kit --tap-stub-on-terminal (set from the CLI; needs --tap-pins-pg-clear)
TAP_TERMINAL_LEF = None        # callable(part) -> kit abstract LEF path of the part's type (set by write_kit with the switch)
TAP_STUB_MOVED = []            # (port, from (x, y), to (x, y)) of every stub moved onto its terminal


_LEF_PINS_ALL = {}      # (path, mtime_ns, size) -> {pin: [(layer, x0, y0, x1, y1)]}: one pass per LEF for every pin (LEF-ONEPASS)


def _lef_pins_all(path):
    """every pin of the file -> its PORT rectangles, exactly what lef_pin_rects(path, pin) of the former per-pin reader returned for that pin:
    the rectangles of every PIN block named `pin` in file order, the pin closed at the first OBS met while it is the current pin (its LAYER state is its own)"""
    st = os.stat(path)
    key = (str(path), st.st_mtime_ns, st.st_size)
    got = _LEF_PINS_ALL.get(key)
    if got is not None:
        return got
    out, layers, closed, cur = {}, {}, set(), None
    with open(path, errors="replace") as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if t[0] == "PIN":
                cur = t[1]
                out.setdefault(cur, [])
            elif cur is not None and cur not in closed and t[0] == "LAYER":
                layers[cur] = t[1]
            elif cur is not None and cur not in closed and t[0] == "RECT" and layers.get(cur):
                v = [float(a) for a in (t[1:5] if t[1] != "MASK" else t[3:7])]
                out[cur].append((layers[cur], *v))
            elif t[0] == "OBS":
                if cur is not None:
                    closed.add(cur)
    _LEF_PINS_ALL[key] = out
    return out


def lef_pin_rects(path, pin):
    """[(layer, x0, y0, x1, y1)] um of the PORT rectangles of one LEF pin (type frame)"""
    return list(_lef_pins_all(path).get(pin, ()))


def stub_on_terminal(P, stripes, part, pin, x, y, lef, width=TAP_PIN_W_UM, length=TAP_PIN_LEN_UM, ok=None):
    """(x, y) of the M8 tap stub: the PG-clear stub position, moved onto the block's own terminal when it misses it.  Reads the
    terminal (LEF pin `pin`, M7/M8 rectangles) of the type abstract, places the stub's centre on a track inside the terminal; the PG
    clearance still holds and ok(x, y) (None: always) must accept the place (no other tap stub, no M8 obstruction of the abstract).
    No terminal rectangle: unchanged.  A stub that already touches the terminal and is accepted stays.  Raises when no track works"""
    rects = [r for r in lef_pin_rects(lef, pin) if r[0] in ("M7", "M8")]
    if not rects:
        return tap_pin_pg_clear(stripes, snap_track(x), y)
    best = None
    for L, a, b, c, d in rects:
        (x0, y0), (x1, y1) = P.to_die(part, (a, b)), P.to_die(part, (c, d))
        r = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        dist = max(r[0] - x, 0, x - r[2]) + max(r[1] - y, 0, y - r[3])
        if best is None or dist < best[0]:
            best = (dist, r)
    r = best[1]
    sx, sy = tap_pin_pg_clear(stripes, snap_track(x), y)
    if sx - length / 2 < r[2] and sx + length / 2 > r[0] and sy - width / 2 < r[3] and sy + width / 2 > r[1] \
            and (ok is None or ok(sx, sy)):
        return sx, sy                                     # already on the terminal
    nx = sx if (sx - length / 2 < r[2] and sx + length / 2 > r[0]) else snap_track((r[0] + r[2]) / 2)
    lo, hi = r[1] + width / 2, r[3] - width / 2
    ywin = (lo, hi) if hi >= lo else ((r[1] + r[3]) / 2,) * 2
    return tap_pin_pg_clear(stripes, nx, y, ywin=(ywin[0] - 0.04, ywin[1] + 0.04) if hi < lo else ywin,
                            accept=(lambda c: ok(nx, c)) if ok else None)


def tap_stub_record():
    """kit.json tap_stub_moved: how many tap stubs moved onto their terminal, and the first 50"""
    return dict(count=len(TAP_STUB_MOVED), first=[list(map(str, m)) for m in TAP_STUB_MOVED[:50]])


TAP_STUB_GAP_UM = 0.04          # M8 min spacing between two tap stubs
TAP_STUB_OBS = None             # callable(part, (x0, y0, x1, y1) die um) -> True when an M8 obstruction of the abstract is in the box


def tap_terminal_resolver(P, abs_dir, smod):
    """callable(part) -> abstract LEF path of the part's type under abs_dir (None when the file is missing): what write_kit hands to
    TAP_TERMINAL_LEF"""
    from pathlib import Path
    return lambda part: (lambda f: str(f) if f.is_file() else None)(Path(abs_dir) / f"{smod[P.parts[part]['type']]}.lef")


def tap_stub_obs_resolver(P, abs_dir, smod):
    """callable(part, box) -> True when an OBS rectangle of the abstract's M8 layer overlaps `box` (die um; the part's M8 OBS read
    once per type from abs_dir, tested in the type frame)"""
    import block_metal as BM
    cache = {}

    def f(part, box):
        tn = P.parts[part]["type"]
        if tn not in cache:
            lef = tap_terminal_resolver(P, abs_dir, smod)(part)
            rs = []
            if lef:
                rs = [tuple(r) for r in BM.lef_parts(open(lef).read())[2].get("M8", [])]      # nm, type frame
            cache[tn] = BM.Index(rs)
        (x0, y0), (x1, y1) = P.to_type(part, (box[0], box[1])), P.to_type(part, (box[2], box[3]))
        q = (int(round(min(x0, x1) * 1000)), int(round(min(y0, y1) * 1000)), int(round(max(x0, x1) * 1000)), int(round(max(y0, y1) * 1000)))
        return any(True for _ in cache[tn].near(q))
    return f


def stub_box(x, y, width=TAP_PIN_W_UM, length=TAP_PIN_LEN_UM):
    return (x - length / 2, y - width / 2, x + length / 2, y + width / 2)


class StubRegistry:
    """the M8 tap stubs placed so far: ok(x, y) is False when a new stub would touch / come within TAP_STUB_GAP_UM of another"""

    def __init__(self, gap=TAP_STUB_GAP_UM):
        self.gap, self.g = gap, {}

    def _cells(self, b):
        for i in range(int((b[0] - self.gap) // 1.0), int((b[2] + self.gap) // 1.0) + 1):
            for j in range(int((b[1] - self.gap) // 1.0), int((b[3] + self.gap) // 1.0) + 1):
                yield i, j

    def add(self, key, x, y):
        b = stub_box(x, y)
        for c in self._cells(b):
            self.g.setdefault(c, []).append((key, b))

    def remove(self, key, x, y):
        for c in self._cells(stub_box(x, y)):
            self.g[c] = [t for t in self.g.get(c, []) if t[0] != key]

    def ok(self, key, x, y):
        b, gp = stub_box(x, y), self.gap
        return not any(k != key and b[0] < o[2] + gp and b[2] > o[0] - gp and b[1] < o[3] + gp and b[3] > o[1] - gp
                       for c in self._cells(b) for k, o in self.g.get(c, []))


WRITTEN_PORTS = []          # (tap, layer, x, y, box x0, y0, x1, y1) as clock_port_lines wrote them (after snap_track / snap_track_y), die frame
PORT_CHECK_VIEWS = None     # {type: abstract LEF} of the closed types (set by write_kit): the written ports are checked against these pins


TAP_M9_PORT_FIX = False       # kit --tap-m9-port-fix (default OFF; DIE-HEAD private patch TAPFIX, COORD 12-24): an M9 tap port that misses the block clock pin after the snap moves to an overlapping M9 track, else to an M8 stub
TAP_M9_TRY_TRACK = False      # (a) retarget to an overlapping M9 track: off by default (helper C: 335 of 491 taps have none; the pin sits midway between tracks)
TAP_STUB_IGNORE_MODEL_PG = os.environ.get("OT_TAP_STUB_IGNORE_MODEL_PG", "0") == "1"   # arm switch: stub_on_terminal skips the die M8 strap MODEL check (not metal in the stack13 flow); real block metal, TAP_STUB_OBS, the registry and spacing stay
TAP_M9_FIXED = []             # (port, "M9"|"M8", from (x, y), to (x, y))
TAP_M9_UNFIXED = []           # (port, why): no legal M9 track and no legal M8 stub (the TAP_PORT_PIN gate then stops the kit)
M9_PORT_W_UM, M9_PORT_L_UM = 0.04, 0.32
M9_PORT_GAP_UM = 0.04         # M9 min spacing between two tap ports


def m9_port_box(x, y):
    return (x - M9_PORT_W_UM / 2, y - M9_PORT_L_UM / 2, x + M9_PORT_W_UM / 2, y + M9_PORT_L_UM / 2)


_PIN_CACHE = {}
_PIN_NAMES = []           # filled by clock_port_lines with every tap pin name


def pin_die_rects(P, part, pin, lef):
    """die-frame rectangles of the M7/M8 port shapes of LEF pin `pin` of `part`'s abstract"""
    out = []
    if lef not in _PIN_CACHE:        # one pass over the LEF for every tap pin name (a per-tap scan of the serdes LEF takes minutes)
        _PIN_CACHE[lef] = _lef_pin_rects(lef, set(_PIN_NAMES))[0]
    for L, a, b, c, d in [(L_, *v) for L_, *v in _PIN_CACHE[lef].get(pin, ())]:
        if L not in ("M7", "M8"):
            continue
        (x0, y0), (x1, y1) = P.to_die(part, (a, b)), P.to_die(part, (c, d))
        out.append((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
    return out


def m9_overlaps(box, rects, eps=1e-9):
    """True when the M9 box has a POSITIVE-area overlap with a pin rectangle (a 4 nm gap or an edge touch is a miss)"""
    return any(box[0] < r[2] - eps and box[2] > r[0] + eps and box[1] < r[3] - eps and box[3] > r[1] + eps for r in rects)


def m9_port_ok(box, taken, gap=M9_PORT_GAP_UM, eps=1e-9):
    """no other written M9 port within `gap` of box (die um)"""
    return not any(box[0] < o[2] + gap - eps and box[2] > o[0] - gap + eps and box[1] < o[3] + gap - eps and box[3] > o[1] - gap + eps for o in taken)


def m9_port_on_pin(rects, x, y, taken, kmax=3):
    """(x, y) of an on-grid M9 port overlapping a pin rectangle: x on a track nearest the snapped x (+-kmax tracks), y = the snapped y moved
    inside the pin's y range on the M8 y track grid; None when no track gives a positive overlap with legal spacing to `taken`"""
    cands = []
    for r in rects:
        ylo, yhi = r[1] + M9_PORT_L_UM / 2, r[3] - M9_PORT_L_UM / 2
        yy = snap_track_y(min(max(y, ylo), yhi)) if yhi >= ylo else snap_track_y((r[1] + r[3]) / 2)
        for k in sorted(range(-kmax, kmax + 1), key=abs):
            xx = snap_track(x) + k * 0.08
            b = m9_port_box(xx, yy)
            if m9_overlaps(b, [r]) and m9_port_ok(b, taken):
                cands.append((abs(k), abs(yy - y), xx, yy))
    return min(cands)[2:] if cands else None


TAP_STAGE_PIN_FIX = False     # kit --tap-stage-pin-fix (default OFF; DIE-HEAD private patch TAPFIX2): a START-stage anchor tap (extra tap, part not in the plan) must overlap its anchor M7 pin
ANCHOR_PIN_HALF_UM = (0.2, 0.105)   # ASSUMED: start_clk_anchor.py stand-in pin RECT 0..0.4 x 0.03..0.24 of a 0.4 x 0.27 macro placed at (x-0.2, y-0.135): centred on the tap point (taps.tsv x, y).  With real START cells (OT_START_GL) the pin differs: re-derive


def stage_anchor_rect(x, y):
    return (x - ANCHOR_PIN_HALF_UM[0], y - ANCHOR_PIN_HALF_UM[1], x + ANCHOR_PIN_HALF_UM[0], y + ANCHOR_PIN_HALF_UM[1])


def stage_tap_on_pin(pr, x, y0, taken, kmax=4):
    """M9 y of a stage tap whose snapped y left the pin: the M8 y track nearest the pin y whose 0.04 x 0.32 box overlaps the pin with legal spacing
    to `taken`; else the unsnapped pin y; None when neither works"""
    cands = [snap_track(y0) + k * 0.08 for k in range(-kmax, kmax + 1)] + [y0]
    for yy in sorted(cands, key=lambda v: (abs(v - y0), v != cands[-1])):
        b = m9_port_box(x, yy)
        if m9_overlaps(b, [pr]) and m9_port_ok(b, taken):
            return yy
    return None


def _clock_port_lines_base(P, root_xy, tap_ports):
    """the place_pin lines of the die clock's top ports (root first), before the --tap-overrides moves"""
    del WRITTEN_PORTS[:]
    ports = [("root", *root_xy)] + [(tp, x, y) for tp, x, y, *_ in tap_ports]
    extra = {t[0]: (t[3], t[4]) for t in tap_ports}
    out = []
    base = {}
    reg = StubRegistry()
    del _PIN_NAMES[:]
    _PIN_NAMES.extend({v[1] for v in extra.values() if v and v[1]})
    STR = [None]       # die_m8_stripes(P) once, only when an M8 fallback is needed
    del TAP_M9_FIXED[:], TAP_M9_UNFIXED[:]
    if TAP_PIN_PG_CLEAR:
        sel = ports
        if TAP_M8_PORTS is not None:    # --tap-m8-ports: only the listed ports take the M8 stub, the rest the M9 branch below
            unknown = sorted(set(TAP_M8_PORTS) - {tp for tp, _x, _y in ports})
            if unknown:
                raise ValueError(f"--tap-m8-ports: not a tap port of this kit: {', '.join(unknown)}")
            sel = [q for q in ports if q[0] in TAP_M8_PORTS]
        stripes = die_m8_stripes(P)
        base = {tp: tap_pin_pg_clear(stripes, snap_track(x), y) for tp, x, y in sel}
        if TAP_STUB_ON_TERMINAL and TAP_TERMINAL_LEF is not None:
            for tp, (bx, by) in base.items():
                reg.add(tp, bx, by)
            for tp, x, y in sel:
                if tp not in extra:
                    continue
                part, pin = extra[tp]
                lef = TAP_TERMINAL_LEF(part)
                if not lef:
                    continue
                why = set()

                def ok(cx, cy, tp=tp, part=part, why=why):
                    if not reg.ok(tp, cx, cy):
                        why.add("another tap stub within M8 spacing")
                        return False
                    if TAP_STUB_OBS is not None and TAP_STUB_OBS(part, stub_box(cx, cy)):
                        why.add("an M8 obstruction of the abstract")
                        return False
                    return True
                try:
                    nxy = stub_on_terminal(P, stripes, part, pin, x, y, lef, ok=ok)
                except ValueError as e:
                    raise ValueError(f"--tap-stub-on-terminal: {tp}: {e}" + (f" (refused by: {'; '.join(sorted(why))})" if why else "")) from None
                if nxy != base[tp]:
                    reg.remove(tp, *base[tp])
                    reg.add(tp, *nxy)
                    TAP_STUB_MOVED.append((tp, base[tp], nxy))
                    base[tp] = nxy
        if len(base) == len(ports):
            for tp, x, y in ports:
                x, y = base[tp]
                out.append(f"place_pin -pin_name {tp} -layer M8 -location {{{x:.3f} {y:.3f}}} "
                           f"-pin_size {{{TAP_PIN_LEN_UM:g} {TAP_PIN_W_UM:g}}}")
                WRITTEN_PORTS.append((tp, "M8", x, y, *stub_box(x, y)))
            return out
    for i, (tp, x, y) in enumerate(ports):
        if tp in base:       # --tap-m8-ports: a listed port keeps its M8 stub, in the order of the port list
            x, y = base[tp]
            out.append(f"place_pin -pin_name {tp} -layer M8 -location {{{x:.3f} {y:.3f}}} "
                       f"-pin_size {{{TAP_PIN_LEN_UM:g} {TAP_PIN_W_UM:g}}}")
            WRITTEN_PORTS.append((tp, "M8", x, y, *stub_box(x, y)))
            continue
        if i and TAP_PIN_SNAP:    # DIE-ROUTE-ABS-1: on-track terminal (M9 x track, M8 y track) -> no off-track M8 jog / min step
            x0_, y0_ = x, y
            x, y = snap_track(x), snap_track_y(y)
            if TAP_STAGE_PIN_FIX and tp in extra and extra[tp][0] not in P.parts:
                pr = stage_anchor_rect(x0_, y0_)
                taken = [w[4:8] for w in WRITTEN_PORTS if w[1] == "M9"]
                if not m9_overlaps(m9_port_box(x, y), [pr]):
                    yy = stage_tap_on_pin(pr, x, y0_, taken)
                    if yy is not None:
                        TAP_M9_FIXED.append((tp, "M9", (x, y), (x, yy), "stage-anchor"))
                        y = yy
                    else:                       # M8 stub over the anchor pin, same registry
                        why = set()
                        if STR[0] is None:
                            STR[0] = [] if TAP_STUB_IGNORE_MODEL_PG else die_m8_stripes(P)
                        nx = snap_track((pr[0] + pr[2]) / 2)
                        try:
                            sxy = tap_pin_pg_clear(STR[0], nx, y0_, ywin=(pr[1] + TAP_PIN_W_UM / 2, pr[3] - TAP_PIN_W_UM / 2),
                                                   accept=lambda c: reg.ok(tp, nx, c))
                            ok_ = reg.ok(tp, *sxy) and m9_overlaps(stub_box(*sxy), [pr])
                        except ValueError as e:
                            sxy, ok_ = None, False
                            why.add(str(e))
                        if ok_:
                            reg.add(tp, *sxy)
                            TAP_M9_FIXED.append((tp, "M8", (x, y), sxy, "stage-anchor"))
                            out.append(f"place_pin -pin_name {tp} -layer M8 -location {{{sxy[0]:.3f} {sxy[1]:.3f}}} "
                                       f"-pin_size {{{TAP_PIN_LEN_UM:g} {TAP_PIN_W_UM:g}}}")
                            WRITTEN_PORTS.append((tp, "M8", sxy[0], sxy[1], *stub_box(*sxy)))
                            continue
                        TAP_M9_UNFIXED.append((tp, "stage anchor: " + ("; ".join(sorted(why)) or "no M9 track and no M8 stub overlaps the anchor pin")))
            if TAP_M9_PORT_FIX and tp in extra and extra[tp][0] in P.parts:
                if TAP_TERMINAL_LEF is None:
                    raise ValueError("--tap-m9-port-fix needs the terminal LEF (--tap-stub-on-terminal)")   # a START-stage tap (--extra-taps) is no plan part: untouched
                part, pin = extra[tp]
                lef = TAP_TERMINAL_LEF(part)
                rects = pin_die_rects(P, part, pin, lef) if lef else []
                if not rects:      # --tap-m9-port-fix is asked for: a tap whose pin cannot be looked up is no silent pass
                    raise ValueError(f"--tap-m9-port-fix: {tp}: no M7/M8 pin rectangle of {part}.{pin} (terminal LEF {lef or 'missing'})")
                taken = [w[4:8] for w in WRITTEN_PORTS if w[1] == "M9"]
                if not m9_overlaps(m9_port_box(x, y), rects):
                    nxy = m9_port_on_pin(rects, x, y, taken) if TAP_M9_TRY_TRACK else None
                    if nxy is not None:
                        TAP_M9_FIXED.append((tp, "M9", (x, y), nxy))
                        x, y = nxy
                    else:           # (b) legal M8 stub on the terminal, same registry / obstruction checks as the TAP_STUB_ON_TERMINAL block
                        why = set()

                        def ok(cx, cy, tp=tp, part=part, why=why):
                            if not reg.ok(tp, cx, cy):
                                why.add("another tap stub within M8 spacing")
                                return False
                            if TAP_STUB_OBS is not None and TAP_STUB_OBS(part, stub_box(cx, cy)):
                                why.add("an M8 obstruction of the abstract")
                                return False
                            return True
                        try:
                            if STR[0] is None:
                                STR[0] = [] if TAP_STUB_IGNORE_MODEL_PG else die_m8_stripes(P)
                            sxy = stub_on_terminal(P, STR[0], part, pin, x0_, y0_, lef, ok=ok)
                            ok_ = ok(*sxy) and m9_overlaps(stub_box(*sxy), rects)
                        except ValueError as e:
                            sxy, ok_ = None, False
                            why.add(str(e))
                        if ok_:
                            reg.add(tp, *sxy)
                            TAP_M9_FIXED.append((tp, "M8", (x, y), sxy) + (("model-PG-ignored",) if TAP_STUB_IGNORE_MODEL_PG else ()))
                            out.append(f"place_pin -pin_name {tp} -layer M8 -location {{{sxy[0]:.3f} {sxy[1]:.3f}}} "
                                       f"-pin_size {{{TAP_PIN_LEN_UM:g} {TAP_PIN_W_UM:g}}}")
                            WRITTEN_PORTS.append((tp, "M8", sxy[0], sxy[1], *stub_box(*sxy)))
                            continue
                        TAP_M9_UNFIXED.append((tp, "; ".join(sorted(why)) or "no M9 track overlaps the pin and no M8 stub"))
        out.append(f"place_pin -pin_name {tp} -layer M9 -location {{{x:.3f} {y:.3f}}} -pin_size {{0.04 0.32}}")
        WRITTEN_PORTS.append((tp, "M9", x, y, x - 0.02, y - 0.16, x + 0.02, y + 0.16))
    return out


TAP_OVERRIDES_FILE = ""       # v2g: kit input --tap-overrides FILE (TSV type<TAB>tap<TAB>dx_um<TAB>dy_um, type frame); NOT read from the environment
TAP_OVERRIDES_REC = [None]
TAP_OVERRIDE_MAX_UM = 0.5


def load_tap_overrides(path=None):
    """{tap: (type, dx, dy)} of the --tap-overrides file (type-frame um).  A missing file, a line that is not type/tap/dx/dy, a non-finite or |d| > TAP_OVERRIDE_MAX_UM
    shift, an empty file or a tap named twice is a hard stop (SystemExit), never a silent no-op.  No file configured: {}"""
    path = path if path is not None else TAP_OVERRIDES_FILE
    if not path:
        return {}
    p = Path(path)
    if not p.is_file():
        raise SystemExit(f"--tap-overrides: file not found: {p}")
    out = {}
    for n, ln in enumerate(p.read_text().splitlines(), 1):
        if not ln.strip() or ln.startswith("#") or ln.startswith("type\t"):
            continue
        c = ln.split("\t")
        try:
            if len(c) != 4 or not c[0] or not c[1]:
                raise ValueError("need type, tap, dx_um, dy_um")
            dx, dy = float(c[2]), float(c[3])
            if not (math.isfinite(dx) and math.isfinite(dy)) or max(abs(dx), abs(dy)) > TAP_OVERRIDE_MAX_UM:
                raise ValueError(f"shift {dx}, {dy} um not finite or beyond {TAP_OVERRIDE_MAX_UM} um")
        except ValueError as e:
            raise SystemExit(f"--tap-overrides: {p}:{n}: {e}: {ln[:120]}") from None
        if c[1] in out:
            raise SystemExit(f"--tap-overrides: {p}:{n}: tap {c[1]} listed twice")
        out[c[1]] = (c[0], dx, dy)
    if not out:
        raise SystemExit(f"--tap-overrides: {p} has no override line")
    return out


def apply_tap_overrides(P, tap_ports, out, written, ov):
    """-> (out2, written2, applied): `out` (place_pin lines) and `written` (WRITTEN_PORTS) with every override of `ov` {tap: (type, dx, dy)} applied.  The type-frame shift is
    converted to the die frame through P.to_die (so a flipped instance moves the right way); each tap must be a written port of a plan part of the named type"""
    meta = {t[0]: t for t in tap_ports}
    widx = {w[0]: i for i, w in enumerate(written)}
    out, written, applied = list(out), list(written), []
    for tp, (tn, dx, dy) in sorted(ov.items()):
        if tp not in meta or tp not in widx:
            raise SystemExit(f"--tap-overrides: tap {tp} is not a written tap port of this kit")
        part = meta[tp][3]
        if part not in P.parts or P.parts[part]["type"] != tn:
            raise SystemExit(f"--tap-overrides: tap {tp} is of part {part} (type {P.parts.get(part, {}).get('type')}), not type {tn}")
        o, m = P.to_die(part, (0.0, 0.0)), P.to_die(part, (dx, dy))
        ddx, ddy = m[0] - o[0], m[1] - o[1]
        w = written[widx[tp]]
        nw = (w[0], w[1], w[2] + ddx, w[3] + ddy, w[4] + ddx, w[5] + ddy, w[6] + ddx, w[7] + ddy)
        pat = re.compile(r"^(place_pin -pin_name " + re.escape(tp) + r" -layer " + w[1] + r" -location \{)([-\d.]+) ([-\d.]+)(\}.*)$")
        hit = [i for i, ln in enumerate(out) if pat.match(ln)]
        if len(hit) != 1:
            raise SystemExit(f"--tap-overrides: {tp}: {len(hit)} place_pin lines match (want 1)")
        mm = pat.match(out[hit[0]])
        out[hit[0]] = f"{mm.group(1)}{nw[2]:.3f} {nw[3]:.3f}{mm.group(4)}"
        written[widx[tp]] = nw
        applied.append((tp, tn, w[1], dx, dy, ddx, ddy))
    return out, written, applied


def check_tap_overrides(P, tap_ports, base_out, base_written, out, written, applied):
    """kit-end check of the placed pins: the written place_pin lines and WRITTEN_PORTS equal base + table.  Same number of lines and ports; exactly the listed taps differ;
    each differing port moved by the TYPE-frame table value, measured back through P.to_type (a path independent of the P.to_die the move used: a wrong frame conversion
    shows) to 1 nm; each differing place_pin line carries the written port's location (3 decimals); every other line is the base text.  Raises SystemExit; -> {ports, differ}"""
    if len(out) != len(base_out) or len(written) != len(base_written):
        raise SystemExit(f"--tap-overrides check: {len(out)} lines / {len(written)} ports, base had {len(base_out)} / {len(base_written)}")
    want = {a_[0]: a_ for a_ in applied}
    bw = {w[0]: w for w in base_written}
    meta = {t[0]: t for t in tap_ports}
    differ = [w[0] for w in written if w != bw.get(w[0])]
    if sorted(differ) != sorted(want):
        raise SystemExit(f"--tap-overrides check: ports that differ from base {sorted(differ)[:5]} are not the listed taps {sorted(want)[:5]}")
    wr = {w[0]: w for w in written}
    for tp, (_tp, _tn, _ly, dx, dy, _ddx, _ddy) in want.items():
        part, b, w = meta[tp][3], bw[tp], wr[tp]
        for i in (2, 4, 6):
            n0, n1 = P.to_type(part, (b[i], b[i + 1])), P.to_type(part, (w[i], w[i + 1]))
            if abs(n1[0] - n0[0] - dx) > 1e-3 or abs(n1[1] - n0[1] - dy) > 1e-3:
                raise SystemExit(f"--tap-overrides check: {tp} moved ({n1[0] - n0[0]:.4f}, {n1[1] - n0[1]:.4f}) in the type frame, table says ({dx}, {dy})")
    pat = re.compile(r"^place_pin -pin_name (\S+) -layer \S+ -location \{([-\d.]+) ([-\d.]+)\}")
    nlines = 0
    for lb, lo in zip(base_out, out):
        if lb == lo:
            continue
        nlines += 1
        m = pat.match(lo)
        if not m or m.group(1) not in want:
            raise SystemExit(f"--tap-overrides check: a place_pin line changed that is not a listed tap: {lo[:100]}")
        w = wr[m.group(1)]
        if f"{w[2]:.3f}" != m.group(2) or f"{w[3]:.3f}" != m.group(3):
            raise SystemExit(f"--tap-overrides check: {m.group(1)} line says ({m.group(2)}, {m.group(3)}), the written port is ({w[2]:.3f}, {w[3]:.3f})")
        mb = pat.match(lb)
        if mb.group(1) != m.group(1):
            raise SystemExit(f"--tap-overrides check: line for {mb.group(1)} became a line for {m.group(1)}")
    if nlines != len(want):
        raise SystemExit(f"--tap-overrides check: {nlines} place_pin lines differ from base, {len(want)} listed")
    return dict(ports=len(written), differ=len(differ))


def _clock_port_lines_with_overrides(P, root_xy, tap_ports):
    """clock_port_lines + the --tap-overrides move and its kit-end check (kit.json tap_overrides)"""
    out = _clock_port_lines_base(P, root_xy, tap_ports)
    ov = load_tap_overrides()
    if not ov:
        return out
    base_written = list(WRITTEN_PORTS)
    out2, written2, applied = apply_tap_overrides(P, tap_ports, out, base_written, ov)
    chk = check_tap_overrides(P, tap_ports, out, base_written, out2, written2, applied)
    WRITTEN_PORTS[:] = written2
    TAP_OVERRIDES_REC[0] = dict(file=TAP_OVERRIDES_FILE, sha256=hashlib.sha256(Path(TAP_OVERRIDES_FILE).read_bytes()).hexdigest(), n=len(applied), check=chk,
                                applied=[[a[0], a[1], a[2], a[3], a[4], round(a[5], 6), round(a[6], 6)] for a in applied])
    print(f"TAP-OVERRIDES: {len(applied)} tap ports moved ({TAP_OVERRIDES_FILE}), check {chk}", flush=True)
    return out2


def clock_port_lines(P, root_xy, tap_ports):
    """the place_pin lines of the die clock's top ports (root first), with the --tap-overrides moves applied and checked"""
    return _clock_port_lines_with_overrides(P, root_xy, tap_ports)


def fixed_ft_rects(t):
    """Union explicit fixed FT cell envelopes into contiguous column rectangles.

    bit_sites_um are lower-left coordinates; bit_site_cell_um is the checked
    allocation envelope. Coalescing touching vertical cells preserves their
    exact occupied region and avoids millions of repeated spatial-index rows.
    """
    from ft_bit_sites import validate_slot
    columns = defaultdict(list)
    for slot in t.get("ft_slots", []) or []:
        if "bit_sites_um" not in slot:
            continue
        validate_slot(slot)
        width, height = slot["bit_site_cell_um"]
        for stage in slot["bit_sites_um"]:
            for x, y in stage:
                columns[(x, width)].append((y, y + height))
    rects = []
    for (x, width), intervals in sorted(columns.items()):
        lo, hi = None, None
        for a, b in sorted(intervals):
            if lo is None:
                lo, hi = a, b
            elif a <= hi + 1e-8:
                hi = max(hi, b)
            else:
                rects.append((x, lo, x + width, hi))
                lo, hi = a, b
        if lo is not None:
            rects.append((x, lo, x + width, hi))
    return rects


FT_CELL_KEEPOUT_UM = 0.54     # 2 rows: clock.reserved_sites_um rects carry a 0.25-um margin round the clock cell body


def planned_point_rects(t, halo):
    """Type-frame rects no die clock cell may sit in (--clock-point-keepouts UM, FABLE-PD-KV-HG1 B-2): the type build turns
    every die clock cell site into a placement blockage, so a cell on a planned register point moves that register.
    -> fixed FT bit cells grown by FT_CELL_KEEPOUT_UM, and a +-halo box round every count-aligned START reader / writer
    stage and every ft / internal station centre that is not on the type face."""
    w, h = t["outline_um"]
    g = FT_CELL_KEEPOUT_UM
    rects = [(x0 - g, y0 - g, x1 + g, y1 + g) for x0, y0, x1, y1 in fixed_ft_rects(t)]
    pts = []
    for s in list(t.get("ft_slots", []) or []) + list(t.get("internal_stations", []) or []):
        pts += [q for q in s.get("regs_um") or [] if 1e-6 < q[0] < w - 1e-6 and 1e-6 < q[1] < h - 1e-6]
    ck = t.get("clock") or {}
    for key in ("landing_reader_start", "landing_writer_start"):
        for br in ((ck.get(key) or {}).get("branches") or {}).values():
            pts += [sg["xy_um"] for sg in br.get("stages") or [] if isinstance(sg.get("xy_um"), (list, tuple))]
    for x, y in sorted(set((round(q[0], 3), round(q[1], 3)) for q in pts)):
        rects.append((x - halo, y - halo, x + halo, y + halo))
    return rects


def soft_macro_boxes(t):
    """[(x0, y0, x1, y1)] type-frame bodies of a type's placed macros that are NOT hard_cores (SRAMs and PHY abstracts
    declared in contents / physical_parts with a LEF or physical master).  A die clock cell on one is a short
    (S81CLK 12-01: 856 of 169,332 cells of the S81 c085 tree)."""
    hard = t.get("hard_cores", []) or []
    out = []
    for c in gen_phys.pg_placed_blocks(t):
        if any(c is h for h in hard) or not (c.get("lef") or c.get("physical_master")):
            continue
        if "origin_um" not in c or "outline_um" not in c:
            continue
        (x, y), (w, h) = c["origin_um"], c["outline_um"]
        if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        out.append((x, y, x + w, y + h))
    return out


class SiteMap:
    """Legal sites for die clock-tree cells (FALLBACK-HEAD 10-26, 12.2a1): inside a partition, never inside a planned
    hard-core outline (+halo) and never inside a reserved PHY power domain (die.pg.domains with VDDPHY).  Geometry only:
    moves a requested point to the nearest legal channel point; no timing value is used."""
    bay = None          # --bay-dme: clock_bay_legal.BayNear (set by clock_site): a mapped block point also needs a bay by it
    def __init__(self, P, halo=2.16, bucket=250.0):
        self.W, self.H, self.b = P.W, P.H, bucket
        self.parts = []
        self.forb = []
        for n, p in P.parts.items():
            t = P.types[p["type"]]
            w, h = t["outline_um"]
            ox, oy = p["origin_um"]
            self.parts.append((ox, oy, ox + w, oy + h))
            for x0, y0, x1, y1, *_ in core_obs(t):
                a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                self.forb.append((min(a[0], b[0]) - halo, min(a[1], b[1]) - halo,
                                  max(a[0], b[0]) + halo, max(a[1], b[1]) + halo, "core"))
        macro = {}                              # placed SRAM / PHY macros outside hard_cores (same halo)
        for n, p in P.parts.items():
            tn = p["type"]
            if tn not in macro:
                macro[tn] = soft_macro_boxes(P.types[tn])
            for x0, y0, x1, y1 in macro[tn]:
                a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                self.forb.append((min(a[0], b[0]) - halo, min(a[1], b[1]) - halo,
                                  max(a[0], b[0]) + halo, max(a[1], b[1]) + halo, "macro"))
        # Declared die channels are top-owned clock/reset placement space.
        # A strip recut can free the old clock sites outside all new partition
        # outlines. Keep those sites legal; core and PHY exclusions below still
        # apply, including wherever a channel rectangle crosses either one.
        self.parts.extend(tuple(ch["rect_um"]) for ch in P.die.get("channels", []) or []
                          if ch.get("rect_um") and ch.get("clock_channel") is not False)
        # A reserved gap (seal ring / ESD) is not a clock placement island.
        # The existing explicit flag also excludes native bodies that cross it.
        for ch in P.die.get("channels", []) or []:
            if ch.get("clock_channel") is False and ch.get("rect_um"):
                self.forb.append((*ch["rect_um"], "reserved_channel"))
        if CLOCK_TYPE_KEEPOUTS:                 # DIE-QC-47 opt-in: a type's clock.keepouts_um (e.g. a bare PHY body)
            for n, p in P.parts.items():        # is no die clock-cell site either (same halo as a hard core)
                for x0, y0, x1, y1 in (P.types[p["type"]].get("clock", {}) or {}).get("keepouts_um", []) or []:
                    a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                    self.forb.append((min(a[0], b[0]) - halo, min(a[1], b[1]) - halo,
                                      max(a[0], b[0]) + halo, max(a[1], b[1]) + halo, "keepout"))
        # DIE-CLOCK-KEEPOUT (11-29, review-1 F7): a type's clock.die_clock_keepouts_um are type-frame rects no die
        # clock cell may take (+ the hard-core halo), always on.  Unlike clock.keepouts_um (opt-in, and read by the
        # type's own tap / reset derivation) this key is die-clock-only, so the plan carries the carve instead of a
        # private wrapper's environment.  Types without the key: unchanged.
        for n, p in P.parts.items():
            for x0, y0, x1, y1 in (P.types[p["type"]].get("clock", {}) or {}).get("die_clock_keepouts_um", []) or []:
                a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                self.forb.append((min(a[0], b[0]) - halo, min(a[1], b[1]) - halo,
                                  max(a[0], b[0]) + halo, max(a[1], b[1]) + halo, "keepout"))
        if CLOCK_TYPE_KEEPOUTS:                 # FABLE-DIE-S81: landing band rects of every
            bh = 0.54                           # type are no die clock-cell site (ring-ff fills them); 2-row halo
            for n, p in P.parts.items():
                lc = ((P.types[p["type"]].get("clock", {}) or {}).get("landing_contract") or {})
                for bd in (lc.get("bands") or {}).values():
                    rs = [bd["rect_um"]] if bd.get("rect_um") else []
                    for k in ("rects_um", "band_fixed_um", "multi_rect_um"):
                        v = bd.get(k)
                        rs += [r for r in (v.values() if isinstance(v, dict) else v or []) if isinstance(r, list) and len(r) == 4]
                    for x0, y0, x1, y1 in rs:
                        a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                        self.forb.append((min(a[0], b[0]) - bh, min(a[1], b[1]) - bh,
                                          max(a[0], b[0]) + bh, max(a[1], b[1]) + bh, "band"))
        if CLOCK_TYPE_KEEPOUTS:
            fixed = {}
            for n, p in P.parts.items():
                tn = p["type"]
                if tn not in fixed:
                    fixed[tn] = fixed_ft_rects(P.types[tn])
                for x0, y0, x1, y1 in fixed[tn]:
                    a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                    self.forb.append((min(a[0], b[0]), min(a[1], b[1]),
                                      max(a[0], b[0]), max(a[1], b[1]), "ft_fixed"))
        if CLOCK_POINT_KEEPOUT_UM:              # FABLE-DIE-KV opt-in: planned register points are no die clock-cell site
            ph, fixed = float(CLOCK_POINT_KEEPOUT_UM), {}
            for n, p in P.parts.items():
                tn = p["type"]
                if tn not in fixed:
                    fixed[tn] = planned_point_rects(P.types[tn], ph)
                for x0, y0, x1, y1 in fixed[tn]:
                    a, b = P.to_die(n, (x0, y0)), P.to_die(n, (x1, y1))
                    self.forb.append((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]), "plan_point"))
        # HEAD-DIECLOCK-PHYFLOOR 11-25: a type's phy_pg_floor_um raises its PHY region floor to that type y (gen_phys
        # pg_domain regions: blocks below it are CORE supply), so the part of a die PHY domain rect below the floor of the
        # partition it covers is core placement space here too.  Without it, a die domain rect drawn at the old floor
        # strands the die clock leaves of that type's taps at the stale edge (S81 HEAD W8 hd_serdes: rect at type y 150,
        # floor 400, taps up to y 236 -> the y145 wall).  Types without the key: unchanged.
        floors = []
        for n, p in P.parts.items():
            t = P.types[p["type"]]
            fl = t.get("phy_pg_floor_um")
            if fl is not None:
                w, h = t["outline_um"]
                a, b = P.to_die(n, (0.0, 0.0)), P.to_die(n, (w, min(float(fl), h)))
                floors.append((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))
        for d in P.die.get("pg", {}).get("domains", []) or []:
            if any("PHY" in str(v) for v in d.get("nets", [])) and d.get("rect_um"):
                for x0, y0, x1, y1 in _rect_minus(tuple(d["rect_um"]), floors):
                    self.forb.append((x0 - halo, y0 - halo, x1 + halo, y1 + halo, "phy"))
        self.idx = {}
        for k, r in enumerate(self.forb):
            for i in range(int(r[0] // bucket), int(r[2] // bucket) + 1):
                for j in range(int(r[1] // bucket), int(r[3] // bucket) + 1):
                    self.idx.setdefault((i, j), []).append(k)

    def hits(self, q):
        return [self.forb[k] for k in self.idx.get((int(q[0] // self.b), int(q[1] // self.b)), ())
                if self.forb[k][0] < q[0] < self.forb[k][2] and self.forb[k][1] < q[1] < self.forb[k][3]]

    def in_part(self, q, m=0.5):
        # DIE-S81-16: bucket index of the partition rects (built on first use; a rect that contains q lies in q's bucket),
        # same boolean as the linear scan over every partition, which was ~70 % of the merge-mode DME runtime (snake_leg)
        pi = self.__dict__.get("_pidx")
        if pi is None or self.__dict__.get("_pidx_n") != len(self.parts):
            pi = {}
            for r in self.parts:
                for i in range(int(r[0] // self.b), int(r[2] // self.b) + 1):
                    for j in range(int(r[1] // self.b), int(r[3] // self.b) + 1):
                        pi.setdefault((i, j), []).append(r)
            self._pidx, self._pidx_n = pi, len(self.parts)
        return any(r[0] + m <= q[0] <= r[2] - m and r[1] + m <= q[1] <= r[3] - m
                   for r in pi.get((int(q[0] // self.b), int(q[1] // self.b)), ()))

    def why(self, q):
        h = self.hits(q)
        if h:
            return h[0][4]
        if not self.in_part(q):
            return "outside"
        return None if self.bay is None or self.bay.near(q) else "nobay"

    def legal(self, q):
        return self.why(q) is None

    def nearest(self, p, axis=None):
        """nearest legal point; axis 'x'/'y' = prefer sliding along that leg axis (perpendicular moves cost 3x)."""
        p = (float(p[0]), float(p[1]))
        if self.legal(p):
            return p
        if self.bay is not None:        # nearest geometric site, then (when no bay is by it) the nearest legal bay
            near, self.bay = self.bay, None
            try:
                g = self.nearest(p, axis)
            finally:
                self.bay = near
            if near.near(g):
                return g
            b = near.nearest(g, self.legal)
            if b is None:
                raise ValueError(f"no die clock bay site near {p}")
            return b
        def cost(q):
            dx, dy = abs(q[0] - p[0]), abs(q[1] - p[1])
            return dx + dy + (2 * dy if axis == "x" else 2 * dx if axis == "y" else 0)
        e = 0.6
        front, seen, best = [p], set(), []
        # DIE-S1-OTHERS 12-07: the search depth / width were fixed (6 rounds, 40 points): a point deep inside a large blocked
        # region (KV (3662, 25036), S81 (6996, 8389)) found no site.  OT_CLK_SITE_ROUNDS / OT_CLK_SITE_FRONT widen it; the
        # defaults are the old values (byte-identical kits).
        for _ in range(int(os.environ.get("OT_CLK_SITE_ROUNDS", "6"))):
            nxt = []
            for q in front:
                cands = []
                for r in self.hits(q):
                    cands += [(r[0] - e, q[1]), (r[2] + e, q[1]), (q[0], r[1] - e), (q[0], r[3] + e)]
                if not self.hits(q) and not self.in_part(q):
                    for r in self.parts:
                        cands.append((min(max(q[0], r[0] + 1.0), r[2] - 1.0), min(max(q[1], r[1] + 1.0), r[3] - 1.0)))
                    cands.sort(key=lambda c: abs(c[0] - q[0]) + abs(c[1] - q[1]))
                    cands = cands[:3]
                for c in cands:
                    c = (round(min(max(c[0], 0.0), self.W), 3), round(min(max(c[1], 0.0), self.H), 3))
                    if c in seen:
                        continue
                    seen.add(c)
                    (best if self.legal(c) else nxt).append(c)
            if best:
                return min(best, key=cost)
            front = sorted(nxt, key=cost)[:int(os.environ.get("OT_CLK_SITE_FRONT", "40"))]
        raise ValueError(f"no legal clock-tree site near {p}")

    def slide(self, p, toward, step=0.54):
        """first legal point on the straight/L Manhattan leg from p back toward `toward` (the parent's ideal point):
        a buffer moved along its own incoming leg keeps every root->descendant Manhattan length unchanged."""
        p = (float(p[0]), float(p[1]))
        if self.legal(p):
            return p
        pts = [p, (toward[0], p[1]), (toward[0], toward[1])] if abs(p[1] - toward[1]) > 1e-6 and abs(p[0] - toward[0]) > 1e-6 \
            else [p, (toward[0], toward[1])]
        for a, b in zip(pts, pts[1:]):
            L = abs(b[0] - a[0]) + abs(b[1] - a[1])
            n = int(L / step)
            for k in range(1, n + 1):
                f = k / n
                q = (round(a[0] + (b[0] - a[0]) * f, 3), round(a[1] + (b[1] - a[1]) * f, 3))
                if self.legal(q):
                    return q
        return None


# CLK-TOOL-7 opt-ins migrated from the HBM street_body clock build (Codex codex/hbm-clock-0300 build_street_body.py
# monkeypatch adapters body_sites.py + adaptive_detour_v2.py; OWNER 12.17(2): ot_clk is the only die clock path).
# Default off = byte-identical trees.
# CLOCK_BODY_SITES (--clock-body-sites): clock_site() offsets every partition / keep-out rectangle by the native clock
#   cell body ISLAND_CELL_UM (1.62 x 0.27 um) so a placed cell origin keeps its whole body legal (body_sites.py), also
#   without --region-dme-actual-max.
# CHAIN_HOP_MAX_UM (--chain-hop-max UM): chain_ps prices a candidate chain with any hop > UM as infinite, so DME
#   elongation / snake candidates that would need a repeater span beyond the reach rule are never chosen (body_sites.py).
# DETOUR_ADAPTIVE (--detour-adaptive): legal_detour retries a failed A* with the search box widened to the connected
#   blocking macro wall (abutting hard cores whose halos touch), first at the default grid then at 2.16 um
#   (adaptive_detour_v2.py: the 600-um box clipped the route around the 1635-um HBM VM core).
CLOCK_BODY_SITES = False
# DETOUR_SEAM_PASS (--detour-seam-pass, HBM-CLKLOC-3): A* wire routes may CROSS the thin 'outside' sliver at the seam of two
#   abutting partitions (in_part margin + the body offset: 2.16 um wide). On the 5.4-um grid a sliver can hold a whole grid
#   column/row, a false wall that made legal detours fail (HBM T019). Cell sites are unchanged: repeaters still need legal().
DETOUR_SEAM_PASS = False
SEAM_PROBE_UM = 2.7
# CLOCK_TYPE_KEEPOUTS (--clock-type-keepouts, DIE-QC-47): SiteMap also forbids every partition type's clock.keepouts_um
#   rectangle (+ the hard-core halo) for die clock cells. QC bare PHY slots carry no hard_cores, so without this the die
#   tree placed 89 cells inside native SerDes/UCIe bodies (Codex reach_safe phy_window_census). Default off: byte-identical.
CLOCK_TYPE_KEEPOUTS = False
# CLOCK_POINT_KEEPOUT_UM (--clock-point-keepouts UM, FABLE-DIE-KV): SiteMap also forbids planned_point_rects of every type
#   (fixed FT bit cells, START reader / writer stages, station centres). KV HG1: 223 planned points and 2,958 FT bit cells lay
#   in die clock cell sites. Default None: byte-identical.
CLOCK_POINT_KEEPOUT_UM = None
CHAIN_HOP_MAX_UM = None
DETOUR_ADAPTIVE = False
DETOUR_STATS = []


def clock_site(P):
    """Physical DME uses native 1.62x0.27 cell origins, not zero-area points.
    This is the body-site adapter measured on HBM, shared without a runtime monkeypatch.
    """
    site = SiteMap(P)
    if BAY_DME and BAY_MAPS:
        import clock_bay_legal
        site.bay = clock_bay_legal.BayNear(P, BAY_MAPS)
    if DME_ACTUAL_MAX_UM is None and not CLOCK_BODY_SITES:
        # a die clock island (channel with clock_channel true) has rows and supply only inside its rectangle: the whole cell
        # must lie in it, not just its lower-left corner (in_part's 0.5 um margin let a 2.052-um inverter stick out 1.55 um)
        isl = {tuple(c["rect_um"]) for c in P.die.get("channels", []) or [] if c.get("rect_um") and c.get("clock_channel") is True}
        site.parts = [(a, b, c - (ISLAND_BODY_MAX_UM[0] - 0.5), d - max(0.0, ISLAND_BODY_MAX_UM[1] - 0.5)) if (a, b, c, d) in isl else (a, b, c, d) for a, b, c, d in site.parts]
        return site
    w, h = ISLAND_CELL_UM
    site.parts = [(a,b,c-w,d-h) for a,b,c,d in site.parts]
    site.forb = [(r[0]-w,r[1]-h,*r[2:]) for r in site.forb]
    site.idx = {}
    for k,r in enumerate(site.forb):
        for i in range(int(r[0]//site.b),int(r[2]//site.b)+1):
            for j in range(int(r[1]//site.b),int(r[3]//site.b)+1):
                site.idx.setdefault((i,j),[]).append(k)
    site.native_body_um = [w,h]
    return site


def balance_legalize(nodes, site, radius_um=800.0, step=1.08, tol_um=2.0, select=None, extra_wire_w=0.1, skip_regions=None):
    """DIE-KV-3 (link_htree + --tree-site-slide/--tree-site-legal): legal sites for the region H-tree buffers that KEEP the
    tree balanced.  The feed-leg slide (sliding a branch node back along its incoming leg) lengthens one child leg and
    shortens the other when the split axis is collinear with that leg (KV sys_c: +800 um / 490 ps), so region H-tree nodes
    (rib nodes + region roots) are placed bottom-up as zero-skew (DME-style, Manhattan) merge points instead: a leaf sits
    on the legal site nearest its ideal point; a node's subtree wire S = leg + S(kid) (leaf: mean last-mile to its taps);
    a two-kid node takes the legal point nearest its ideal point on the locus |P-C1| + S1 = |P-C2| + S2 (scanned on
    rows/columns through the ideal point within radius_um).  Geometry only, no timing value, no pads/trims/detours.
    Returns stats (moved, merge points off-balance > tol_um and their worst imbalance).
    select (DIE-QC-3 opt-in, --slice-balance): node ids to process instead of the link_htree rib/region-root set; then
    every selected kid counts (also region roots), a non-merge node keeps its current legal site, and a fixed node on a
    plan spine column (spine == 'column') only moves ALONG its column, between its two kids (the column is legal); a merge
    point is the legal candidate (locus points + first legal point on each axis ray + current site) with the least
    imbalance_um + extra_wire_w x added wire (a locus point 600 um away behind a core is not worth 20 um of imbalance)."""
    if select is None:
        H = sorted((i for i, n in nodes.items() if n.get("rib") is not None or n.get("region_root") is not None), reverse=True)
        if skip_regions:    # DIE-QC-4 --region-dme-only: those region roots carry a DME tree instead (attach_region_dme)
            H = [i for i in H if nodes[i].get("region_root") not in skip_regions]
    else:
        H = sorted(select, reverse=True)
    Hs = set(H)
    S = {}
    st = dict(nodes=len(H), moved=0, unbalanced=0, worst_imbalance_um=0.0)
    md = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    for i in H:
        nd = nodes[i]
        ideal = tuple(nd["req_xy"])
        kids = [k for k in nd["kids"] if k in Hs and (select is not None or nodes[k].get("region_root") is None)]
        colnode = (select is not None and nd.get("spine") == "column" and len(kids) == 2
                   and abs(nodes[kids[0]]["x"] - nd["x"]) < 1e-6 and abs(nodes[kids[1]]["x"] - nd["x"]) < 1e-6)
        if select is not None and nd.get("fixed") and not colnode:
            best = (nd["x"], nd["y"])
            S[i] = max([md(best, (nodes[k]["x"], nodes[k]["y"])) + S[k] for k in kids], default=0.0)
            continue
        if len(kids) == 2:
            (c1, c2) = [(nodes[k]["x"], nodes[k]["y"]) for k in kids]
            s1, s2 = S[kids[0]], S[kids[1]]
            dl = s2 - s1
            best = None
            if colnode:             # along the column only: y with |y-y1| + S1 = |y-y2| + S2 (clamped between the kids)
                ya, yb = c1[1], c2[1]
                y = (ya + yb + dl) / 2 if ya < yb else (ya + yb - dl) / 2
                y = min(max(y, min(ya, yb)), max(ya, yb))
                best = (nd["x"], y)
                if not site.legal(best):
                    best = (nd["x"], nd["y"])
            elif site.legal(ideal) and abs(md(ideal, c1) - md(ideal, c2) - dl) <= tol_um:
                best = ideal
            else:
                cand = []
                nst = int(radius_um / step)
                for k in range(-nst, nst + 1):
                    for ax in (0, 1):
                        o = 1 - ax          # scan coordinate o fixed, solve coordinate ax
                        q = [0.0, 0.0]
                        q[o] = ideal[o] + k * step
                        h = dl - (abs(q[o] - c1[o]) - abs(q[o] - c2[o]))
                        a, b = c1[ax], c2[ax]
                        if abs(a - b) < 1e-9:
                            continue
                        v = (h + a + b) / 2 if a < b else (a + b - h) / 2
                        if min(a, b) - 1e-9 <= v <= max(a, b) + 1e-9:
                            q[ax] = v
                            cand.append((md(q, ideal), round(q[0], 3), round(q[1], 3)))
                if select is None:
                    for _, x, y in sorted(cand):
                        if 0 <= x <= site.W and 0 <= y <= site.H and site.legal((x, y)):
                            best = (x, y)
                            break
                else:       # select mode: a far locus point costs wire (insertion, OCV); trade it against imbalance
                    pool = [(x, y) for _, x, y in sorted(cand)[:400]] + [(nd["x"], nd["y"])]
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):      # first legal point on each axis ray
                        for j in range(1, int(radius_um / step) + 1):
                            q = (round(ideal[0] + dx * j * step, 3), round(ideal[1] + dy * j * step, 3))
                            if site.legal(q):
                                pool.append(q)
                                break
                    span = md(c1, c2)

                    def cost(q):
                        return (abs(md(q, c1) + s1 - md(q, c2) - s2) + extra_wire_w * (md(q, c1) + md(q, c2) - span)
                                + 0.01 * md(q, ideal))
                    ok = [q for q in pool if 0 <= q[0] <= site.W and 0 <= q[1] <= site.H and site.legal(q)]
                    best = min(ok, key=cost) if ok else None
            if best is None:
                best = site.nearest(ideal) if select is None else (nd["x"], nd["y"])
            imb = abs(md(best, c1) + s1 - md(best, c2) - s2)
            if imb > tol_um:
                st["unbalanced"] += 1
                st["worst_imbalance_um"] = max(st["worst_imbalance_um"], round(imb, 1))
            nd["balance_imbalance_um"] = round(imb, 1)
            S[i] = max(md(best, c1) + s1, md(best, c2) + s2)
        else:
            best = site.nearest(ideal) if select is None else (nd["x"], nd["y"])
            if kids:
                S[i] = md(best, (nodes[kids[0]]["x"], nodes[kids[0]]["y"])) + S[kids[0]]
            else:
                tl = nd["taps"]
                S[i] = sum(md(best, t[2:4]) for t in tl) / len(tl) if tl else 0.0
        if md(best, ideal) > 1e-6:
            st["moved"] += 1
        nd["x"], nd["y"] = round_legal(site, best) if select is not None else (round(best[0], 3), round(best[1], 3))
    return st


TAP_REHOME_PACK_UM = 8.64     # physical_pack may move a cell this far after the tree builder chose its site
TAP_REHOME_STEP_UM = 1.08


def tap_reach_rehome(nodes, site, max_um, rep_um=250.0, step=TAP_REHOME_STEP_UM, margin=TAP_REHOME_PACK_UM):
    """S81CLK 12-01: a local H-tree leaf driver whose tap edge would exceed the actual reach is re-sited.  Its site
    comes from SiteMap.nearest, which answers the first legal point its obstacle walk meets, not the closest one: behind
    a macro or a PHY domain it can pick the far side (S81 lk_EN2: leaf 370 um north of its taps, 9 tap edges
    405..530 um) although a legal site within reach of all of them exists.  Only leaves over (max_um - margin) move;
    DME leaves (physical_leg: legal by construction) are untouched, so a tree without such a leaf is unchanged.  Among
    the legal points within the limit of EVERY tap of the leaf the choice keeps the planned insertion wire (parent leg +
    mean last mile of the ideal point), then the shortest worst tap.  No cell is added and no parity changes.  A leaf
    with no such point stays and is listed in 'unfixed' (the actual-reach guard then fails the build, as before)."""
    lim = max_um - margin
    md = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    st = dict(schema="ot_clock_tap_rehome/1", max_um=max_um, limit_um=lim, moved=[], unfixed=[])
    for i, nd in sorted(nodes.items()):
        tl = nd.get("taps") or []
        if not tl or nd.get("physical_leg"):
            continue
        pts = [(t[2], t[3]) for t in tl]
        old = (nd["x"], nd["y"])
        worst = max(md(old, q) for q in pts)
        if worst <= lim:
            continue
        par = None if nd["parent"] is None else (nodes[nd["parent"]]["x"], nodes[nd["parent"]]["y"])
        ideal = tuple(nd.get("req_xy") or old)
        wire = lambda q: (md(par, q) if par else 0.0) + sum(md(q, t) for t in pts) / len(pts)
        want = wire(ideal)
        # intersection of the taps' L1 balls: a rectangle in u = x + y, v = x - y
        ul, uh = max(x + y for x, y in pts) - lim, min(x + y for x, y in pts) + lim
        vl, vh = max(x - y for x, y in pts) - lim, min(x - y for x, y in pts) + lim
        cand = []
        if ul <= uh and vl <= vh:
            for a in range(int(math.ceil((ul + vl) / 2 / step)), int(math.floor((uh + vh) / 2 / step)) + 1):
                x = a * step
                lo, hi = max(ul - x, x - vh), min(uh - x, x - vl)
                for b in range(int(math.ceil(lo / step)), int(math.floor(hi / step)) + 1):
                    q = (round(x, 3), round(b * step, 3))
                    if 0 <= q[0] <= site.W and 0 <= q[1] <= site.H:
                        cand.append((abs(wire(q) - want), max(md(q, t) for t in pts), q))
        best = None
        for score in sorted(cand):
            q = score[2]
            if not site.legal(q):
                continue
            q = round_legal(site, q)
            if max(md(q, t) for t in pts) > lim:
                continue
            if par and leg_blocked_run(site, par, q) > rep_um:
                best = best or q                # parent leg crosses a wide body: only if nothing better exists
                continue
            best = q
            break
        if best is None:
            st["unfixed"].append(dict(node=i, worst_um=round(worst, 3), taps=len(tl),
                                      part=sorted({t[0] for t in tl})))
            continue
        nd["x"], nd["y"] = best
        rec = dict(node=i, old=list(old), new=list(best), worst_before_um=round(worst, 3),
                   worst_after_um=round(max(md(best, t) for t in pts), 3),
                   insertion_wire_delta_um=round(wire(best) - wire(old), 3), part=sorted({t[0] for t in tl}))
        nd["tap_rehome"] = rec
        st["moved"].append(rec)
    return st


# DIE-KV-2 10-27 (slid-root leg fix): a site-slid node can end up on the far side of a hard core from its kid (the slide
# keeps every root->node length, so it is chosen even when the kid leg then crosses the core).  On such a leg the straight
# repeaters snap to the core edges and leave a span of the core's length (KV G2 r3715: 800 um, 764 ps slew).  A leg whose
# straight path runs > rep_um through forbidden rects cannot meet the repeater spacing on that path, so it is routed on a
# LEGAL detour path (shortest Manhattan path over legal sites, bend penalty) and its repeaters are spaced evenly along that
# path.  Legs without such a stretch are unchanged (byte-identical).  Geometry only, no timing value.
# a leg is re-routed only when its straight placement would leave an unrepeated span > DETOUR_SPAN_X * rep_um and the
# straight leg runs > rep_um through forbidden rects (KV G2 c3500 rep 250: exactly 1 leg, r3715)
DETOUR_SPAN_X = 2.0


def leg_blocked_run(site, a, b, step=1.08):
    """longest contiguous stretch (um along the leg) of the straight leg a->b inside forbidden rects"""
    L = abs(b[0] - a[0]) + abs(b[1] - a[1])
    if L <= 0:
        return 0.0
    n = max(1, int(L / step))
    run = best = 0.0
    for k in range(n + 1):
        f = k / n
        if site.hits((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)):
            run += L / n
            best = max(best, run)
        else:
            run = 0.0
    return best


def legal_detour(site, a, b, step=5.4, margin=600.0, turn_um=20.0):
    """legal_detour_astar; with DETOUR_ADAPTIVE a failed search is retried around the connected blocking macro wall.
    HBM-CLKLOC-3: memoized per site (a pure function of the site's fixed keep-outs and the arguments), INCLUDING a
    None result, so DME pricing does not re-run the A* (and the wall retry) for a leg it already found unroutable."""
    key = (tuple(a), tuple(b), step, margin, turn_um, bool(DETOUR_ADAPTIVE), bool(DETOUR_SEAM_PASS))
    memo = getattr(site, "_legal_detour_memo", None)
    if memo is None:
        memo = site._legal_detour_memo = {}
    _dme_beat("detours")
    if key in memo:
        r = memo[key]
        return list(r) if r is not None else None
    _dme_beat("astar")
    route = legal_detour_astar(site, a, b, step=step, margin=margin, turn_um=turn_um)
    if route is None and DETOUR_ADAPTIVE:
        route = _detour_wall(site, a, b, step, margin, turn_um)
    memo[key] = tuple(route) if route is not None else None
    return route


def _wall_components(site):
    """connected components of the site's keep-out rectangles (touching/overlapping), cached on the site object:
    [(rect index set, bbox)]"""
    cc = getattr(site, "_wall_cc", None)
    if cc is None:
        rects = list(site.forb)
        # Fixed FT envelopes can contribute hundreds of thousands of small
        # rectangles. Discover the same touching/overlapping edges locally,
        # rather than scanning every pending rectangle for each wall member.
        bucket = getattr(site, "b", 250.0) / 4.0
        spatial = defaultdict(list)
        def buckets(r):
            for x in range(math.floor(r[0] / bucket), math.floor(r[2] / bucket) + 1):
                for y in range(math.floor(r[1] / bucket), math.floor(r[3] / bucket) + 1):
                    yield x, y
        for i, r in enumerate(rects):
            for key in buckets(r):
                spatial[key].append(i)
        pending = set(range(len(rects)))
        cc = []
        while pending:
            first = pending.pop()
            ids, todo = [first], [first]
            while todo:
                u = rects[todo.pop()]
                nearby = {i for key in buckets(u) for i in spatial[key]} & pending
                hit = [i for i in sorted(nearby) if u[0] <= rects[i][2] and rects[i][0] <= u[2] and
                       u[1] <= rects[i][3] and rects[i][1] <= u[3]]
                for i in hit:
                    pending.remove(i)
                    ids.append(i)
                    todo.append(i)
            cc.append((set(ids), (min(rects[i][0] for i in ids), min(rects[i][1] for i in ids),
                                  max(rects[i][2] for i in ids), max(rects[i][3] for i in ids))))
        site._wall_cc = cc = (rects, cc)
    return cc


def _detour_wall(site, a, b, step, margin, turn_um):
    """DETOUR_ADAPTIVE retry: widen the A* box to the outward faces of the connected walls the direct box crosses"""
    x0, x1 = sorted((a[0], b[0]))
    y0, y1 = sorted((a[1], b[1]))
    blockers = [r for r in site.forb if r[0] < x1 + step and r[2] > x0 - step and r[1] < y1 + step and r[3] > y0 - step]
    if not blockers:
        return None
    rects, cc = _wall_components(site)
    blocker_set = {tuple(r) for r in blockers}
    seed = {i for i, r in enumerate(rects) if tuple(r) in blocker_set}
    blockers = [box for ids, box in cc if ids & seed]
    escape = []
    for r in blockers:      # a wall crossing the direct box is bypassed above/below or left/right: nearest outward face
        choices = [max(0., y0 - r[1]), max(0., r[3] - y1), max(0., x0 - r[0]), max(0., r[2] - x1)]
        positive = [v for v in choices if v > step]
        if positive:
            escape.append(min(positive) + 2 * step)
    needed = max([margin] + escape)
    extent = max(max(r[2] - r[0], r[3] - r[1]) for r in blockers) + 2 * step
    margins = sorted({round(max(needed, margin + step), 3), round(max(extent, needed), 3)})
    for grid in sorted({step, min(step, 2.16)}, reverse=True):
        for m in margins:
            route = legal_detour_astar(site, a, b, step=grid, margin=m, turn_um=turn_um)
            if route is not None:
                DETOUR_STATS.append(dict(a=list(a), b=list(b), old_margin_um=margin, new_margin_um=m, grid_um=grid,
                                         blockers=len(blockers)))
                return route
    DETOUR_STATS.append(dict(a=list(a), b=list(b), old_margin_um=margin, failed=True, blockers=len(blockers)))
    return None


def _in_seam(site, q):
    """q is off every partition but both sides along one axis are legal sites: a seam sliver, not a keep-out or the die edge"""
    if site.why(q) != "outside":
        return False
    d = SEAM_PROBE_UM
    return (site.legal((q[0] - d, q[1])) and site.legal((q[0] + d, q[1]))) or \
           (site.legal((q[0], q[1] - d)) and site.legal((q[0], q[1] + d)))


def legal_detour_astar(site, a, b, step=5.4, margin=600.0, turn_um=20.0):
    """CLK-TOOL-REACH-SPEED: legal_detour_astar_fast (same route) unless OT_REACH_DETOUR_LEGACY=1 or DETOUR_SEAM_PASS"""
    if os.environ.get("OT_REACH_DETOUR_LEGACY") == "1" or DETOUR_SEAM_PASS:
        return legal_detour_astar_legacy(site, a, b, step=step, margin=margin, turn_um=turn_um)
    if os.environ.get("OT_REACH_DETOUR_RECORD"):
        return _rd_recorded(site, a, b, None, step, margin, turn_um, None, kind="legal")
    return legal_detour_astar_fast(site, a, b, step=step, margin=margin, turn_um=turn_um)


def legal_detour_astar_legacy(site, a, b, step=5.4, margin=600.0, turn_um=20.0):
    """shortest Manhattan polyline a -> b whose grid points are legal sites (A*, bend penalty turn_um); None if none in
    the leg bbox + margin.  The endpoints themselves may be illegal (slide-fallback nodes)."""
    import heapq
    x0, y0 = max(0.0, min(a[0], b[0]) - margin), max(0.0, min(a[1], b[1]) - margin)
    x1, y1 = min(site.W, max(a[0], b[0]) + margin), min(site.H, max(a[1], b[1]) + margin)
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1

    def pt(i, j):
        return (round(x0 + i * step, 3), round(y0 + j * step, 3))

    def cell(q):
        return (min(nx - 1, max(0, int(round((q[0] - x0) / step)))), min(ny - 1, max(0, int(round((q[1] - y0) / step)))))
    s, g = cell(a), cell(b)
    ok = {}

    def legal(c):
        if c == s or c == g:
            return True
        if c not in ok:
            q = pt(*c)
            ok[c] = site.legal(q) or (DETOUR_SEAM_PASS and _in_seam(site, q))
        return ok[c]

    def h(c):
        return (abs(c[0] - g[0]) + abs(c[1] - g[1])) * step
    best, prev = {(s, None): 0.0}, {}
    pq = [(h(s), 0.0, s, None)]
    end = None
    while pq:
        _, c0, c, d = heapq.heappop(pq)
        if c == g:
            end = (c, d)
            break
        if c0 > best.get((c, d), 1e30):
            continue
        for dv in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (c[0] + dv[0], c[1] + dv[1])
            if not (0 <= q[0] < nx and 0 <= q[1] < ny) or not legal(q):
                continue
            c1 = c0 + step + (turn_um if d is not None and d != dv else 0.0)
            if c1 < best.get((q, dv), 1e30):
                best[(q, dv)] = c1
                prev[(q, dv)] = (c, d)
                heapq.heappush(pq, (c1 + h(q), c1, q, dv))
    if end is None:
        return None
    st = [end]
    while st[-1] in prev:
        st.append(prev[st[-1]])
    path = [pt(*c) for c, _ in reversed(st)]
    # exact endpoints; a short jog joins each endpoint to its grid point (Manhattan: corner at (grid x, end y))
    path = [tuple(a), (path[0][0], a[1])] + path + [(path[-1][0], b[1]), tuple(b)]
    out = [path[0]]
    for k in range(1, len(path)):
        v = path[k]
        if abs(v[0] - out[-1][0]) < 1e-6 and abs(v[1] - out[-1][1]) < 1e-6:
            continue
        if len(out) >= 2:
            u, w = out[-2], out[-1]
            if (abs(u[0] - w[0]) < 1e-6 and abs(w[0] - v[0]) < 1e-6) or (abs(u[1] - w[1]) < 1e-6 and abs(w[1] - v[1]) < 1e-6):
                out[-1] = v
                continue
        out.append(v)
    return out


def polyline_points(poly, fracs):
    """(points at the given arc-length fractions of a Manhattan polyline, its length)"""
    seg = [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(poly, poly[1:])]
    tot = sum(seg)
    res = []
    for f in fracs:
        t, k = f * tot, 0
        while k < len(seg) - 1 and t > seg[k]:
            t -= seg[k]
            k += 1
        a, b = poly[k], poly[k + 1]
        u = t / seg[k] if seg[k] > 0 else 0.0
        res.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
    return res, tot


# DIE-QC-24 opt-in repeater leg rules (COORD 10-28 21:00; default off = byte-identical netlist/placement).
# Root cause (trial15, results/die_qc24_1028): a region-DME leg whose L route crosses an A0 hard core (+halo) on a blocked
# run shorter than route_um (480) is accepted as is; the evenly spaced repeater that lands inside the core is then moved by
# site.nearest() to the closest core EDGE in ANY direction -- 28 repeaters went 146.8 um sideways (462 x 1162-um core, the
# short way out is perpendicular to the leg), a 2 x 147-um wire spur the delay model never sees (+73 ps routed leg).
# REP_ON_LEG (--rep-on-leg): a blocked repeater slides ALONG its own planned leg polyline to the nearest legal point
# (between its upstream neighbour and the leg end), so the leg wire stays the planned wire; site.nearest only if the leg
# has no legal point left.  REP_OFF_LEG_MAX_UM (--rep-off-leg-max UM): guard -- the kit FAILS if any leg repeater is
# placed more than UM off its planned leg (Manhattan distance to the leg polyline / straight-leg bbox).
REP_ON_LEG = False
REP_OFF_LEG_MAX_UM = None


def poly_slide(site, poly, f, lo, step=0.54):
    """nearest legal point to arc fraction f ALONG the Manhattan polyline poly, searched on arc (lo, L - step]
    -> (x, y, arc) or None"""
    _, L = polyline_points(poly, [])
    if L <= 0:
        return None
    t0 = f * L
    n = int(L / step) + 1
    for s in range(0, n + 1):
        for t in ((t0 + s * step, t0 - s * step) if s else (t0,)):
            if lo < t <= L - step:
                q, _ = polyline_points(poly, [t / L])
                q = (round(q[0][0], 3), round(q[0][1], 3))
                if site.legal(q):
                    return q[0], q[1], t
    return None


def off_leg_um(c, poly):
    """Manhattan distance of point c to the leg polyline (a non-axis segment counts as its bbox: any L route in it)"""
    def d(a, b):
        cx = min(max(c[0], min(a[0], b[0])), max(a[0], b[0]))
        cy = min(max(c[1], min(a[1], b[1])), max(a[1], b[1]))
        return abs(c[0] - cx) + abs(c[1] - cy)
    return min(d(a, b) for a, b in zip(poly, poly[1:]))


def straight_leg_span(site, p, nd, nrep):
    """longest unrepeated span (um) of the default straight placement of a leg (repeaters snapped by site.nearest)"""
    ax = "x" if abs(nd["x"] - p["x"]) >= abs(nd["y"] - p["y"]) else "y"
    pts = [(p["x"], p["y"])] + [site.nearest((p["x"] + (nd["x"] - p["x"]) * (j + 1) / (nrep + 1),
                                              p["y"] + (nd["y"] - p["y"]) * (j + 1) / (nrep + 1)), ax)
                                for j in range(nrep)] + [(nd["x"], nd["y"])]
    return max(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(pts, pts[1:]))


# CLK-TOOL-4 opt-in reach-legal leg placement (--rep-reach-max UM; default None = byte-identical netlist/placement).
# Root cause (S81 go16, CLK-TOOL-4 10-29): every leg WITHOUT a plan-given physical path (global FEED legs, plain region
# legs) gets ceil(L/rep_um)-1 evenly spaced repeaters that site.nearest() snaps out of hard cores; a core wider than the
# reach then leaves one unrepeated span across it (7 S81 feed legs: 457.38 um > 450, found only by the post-build
# --rep-actual-max guard).  With REP_REACH_MAX_UM set, a non-snake leg whose snapped chain has a span > UM is re-placed:
# (1) on its own path (planned route/detour, else the straight or either L route) with the fewest repeaters that keep
# every span <= UM, spread to the smallest feasible max span; (2) if no such placement exists, on the shortest REACH
# detour (legal grid cells, straight overfly jumps <= UM, bend penalty), same placement rule; (3) else the kit FAILS.
# Every changed leg records nd['reach_fix'] (before/after spans, repeaters, wire) and meta.reach_fix the totals, so the
# added stages/wire are visible to the planner, CA regeneration and the die STA (which measures the routed result).
REP_REACH_MAX_UM = None
# --rep-reach-report FILE (FABLE-DIE-S81 11-16, with --rep-reach-max): a leg with no legal placement within reach is
# appended to FILE as one JSON line (node, a, b, span_um, span, error) and keeps its default chain, so one kit run lists
# EVERY such leg instead of stopping at the first.  Default None = fail closed, as before.
REP_REACH_REPORT = None


def chain_spans(chain):
    return [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(chain, chain[1:])]


def reach_place(site, poly, reach, nmin=0, even=False, step=0.54):
    """repeater points on Manhattan polyline poly (ends = the leg's driver/load, assumed legal) with every
    consecutive Manhattan span <= reach: the fewest repeaters (>= nmin; stage count n+1 even when even) placed to
    minimise the largest arc span -> [(x, y)] or None when no legal placement within reach exists.  Points are legal
    sites ON the polyline (arc samples every ~step um plus its corners), so the leg wire stays the path wire."""
    import bisect
    _, L = polyline_points(poly, [])
    acc, cand = 0.0, set()
    for a, b in zip(poly, poly[1:]):
        acc += abs(b[0] - a[0]) + abs(b[1] - a[1])
        if 0 < acc < L:
            cand.add(round(acc, 6))
    n = int(L / step)
    for k in range(1, n + 1):
        cand.add(round(k * L / (n + 1), 6))
    arcs = sorted(cand)
    pts = dict(zip(arcs, polyline_points(poly, [t / L for t in arcs])[0])) if L > 0 else {}
    ok = [t for t in arcs if site.legal((round(pts[t][0], 3), round(pts[t][1], 3)))]

    def greedy(s):
        out, pos = [], 0.0
        while L - pos > s + 1e-9:
            k = bisect.bisect_right(ok, pos + s + 1e-9) - 1
            if k < 0 or ok[k] <= pos + 1e-9:
                return None
            pos = ok[k]
            out.append(pos)
        return out
    g = greedy(reach)
    if g is None:
        return None
    need = max(len(g), nmin)
    if even and (need + 1) % 2 != _LEG_PAR:
        need += 1
    lo, hi, best = L / (need + 1), reach, g
    for _ in range(40):
        mid = (lo + hi) / 2
        r = greedy(mid)
        if r is not None and len(r) <= need:
            hi, best = mid, r
        else:
            lo = mid
    best = list(best)
    while len(best) < need:             # split the largest span at the legal point nearest its middle
        ch = [0.0] + best + [L]
        # The longest span may be an unavoidable macro overflight with no
        # legal interior site. Add parity/minimum-count stages to the largest
        # splittable span instead of rejecting a physically legal chain.
        split = []
        for k in range(len(ch) - 1):
            inside = ok[bisect.bisect_right(ok, ch[k] + 1e-9):bisect.bisect_left(ok, ch[k + 1] - 1e-9)]
            if inside:
                split.append((ch[k + 1] - ch[k], k, inside))
        if not split:
            return None
        _, k, inside = max(split, key=lambda item: (item[0], -item[1]))
        m = (ch[k] + ch[k + 1]) / 2
        best = sorted(best + [min(inside, key=lambda t: abs(t - m))])
    q = [(round(pts[t][0], 3), round(pts[t][1], 3)) for t in best]
    if max(chain_spans([poly[0]] + q + [poly[-1]])) > reach + 1e-6:
        return None
    return q


def reach_detour(site, a, b, reach, step=5.4, margin=600.0, turn_um=20.0, max_expand=2_000_000):
    """CLK-TOOL-REACH-SPEED: same route as reach_detour_legacy (the grid A* below) over a vectorised legality grid;
    OT_REACH_DETOUR_LEGACY=1 selects the legacy function"""
    if os.environ.get("OT_REACH_DETOUR_LEGACY") == "1":
        return reach_detour_legacy(site, a, b, reach, step, margin, turn_um, max_expand)
    cdir = os.environ.get("OT_REACH_DETOUR_CACHE")
    if os.environ.get("OT_REACH_DETOUR_RECORD"):
        return _rd_recorded(site, a, b, reach, step, margin, turn_um, max_expand)
    if not cdir or getattr(site, "bay", None) is not None:
        return reach_detour_fast(site, a, b, reach, step, margin, turn_um, max_expand)
    key = _rd_cache_key(site, a, b, reach, step, margin, turn_um, max_expand)
    path = os.path.join(cdir, key + ".json")
    try:
        with open(path) as fh:
            ent = json.load(fh)
    except (OSError, ValueError):
        ent = None
    if ent is not None:
        why = _rd_cache_check(ent, key, site, a, b, margin)
        if why is None:
            return None if ent["route"] is None else [tuple(q) for q in ent["route"]]
        print(f"reach_detour cache: dropping {path}: {why}; recomputing", file=sys.stderr, flush=True)
    route = reach_detour_fast(site, a, b, reach, step, margin, turn_um, max_expand)
    try:
        os.makedirs(cdir, exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "w") as fh:
            json.dump({"v": 1, "key": key, "route_sha": _rd_route_sha(route), "route": route}, fh)
        os.replace(tmp, path)
    except OSError:
        pass
    return route


def _rd_route_sha(route):
    return hashlib.sha256(json.dumps(route).encode()).hexdigest()


def _rd_cache_check(ent, key, site, a, b, margin):
    """None when a cache entry may be used, else the reason it must not: the entry names its own key and the sha of its
    route; a route must start at a and end at b, run on axis-parallel segments (no gap), stay inside the search box, and
    its bends (all but the two first / last vertices, which sit on the leg's own coordinates) must be legal sites"""
    if not isinstance(ent, dict) or ent.get("v") != 1:
        return "unknown entry format"
    if ent.get("key") != key:
        return "entry key differs from its file key"
    route = ent.get("route")
    if ent.get("route_sha") != _rd_route_sha(route):
        return "route sha mismatch"
    if route is None:
        return None
    try:
        pts = [(float(p[0]), float(p[1])) for p in route]
    except (TypeError, ValueError, IndexError):
        return "route is not a point list"
    if len(pts) < 2 or pts[0] != (float(a[0]), float(a[1])) or pts[-1] != (float(b[0]), float(b[1])):
        return "route does not run from a to b"
    x0, y0 = max(0.0, min(a[0], b[0]) - margin), max(0.0, min(a[1], b[1]) - margin)
    x1, y1 = min(site.W, max(a[0], b[0]) + margin), min(site.H, max(a[1], b[1]) + margin)
    for p in pts:
        if not (x0 - 1e-6 <= p[0] <= x1 + 1e-6 and y0 - 1e-6 <= p[1] <= y1 + 1e-6):
            return f"vertex {p} outside the search box"
    for u, w in zip(pts, pts[1:]):
        if abs(u[0] - w[0]) > 1e-6 and abs(u[1] - w[1]) > 1e-6:
            return f"gap: segment {u} -> {w} is not axis-parallel"
    nx, ny = int((x1 - x0) / 5.4) + 1, int((y1 - y0) / 5.4) + 1

    def cell_pt(q):         # the start / goal cell is legal by definition (its point may not be a site)
        i = min(nx - 1, max(0, int(round((q[0] - x0) / 5.4))))
        j = min(ny - 1, max(0, int(round((q[1] - y0) / 5.4))))
        return (round(x0 + i * 5.4, 3), round(y0 + j * 5.4, 3))
    ca, cb = cell_pt(a), cell_pt(b)
    forced = {ca, cb, (ca[0], float(a[1])), (cb[0], float(b[1]))}      # the cells and the two joints to a / b are not grid sites
    for p in pts[1:-1]:
        if p not in forced and not site.legal(p):
            return f"bend {p} is not a legal site"
    return None


def _rd_recorded(site, a, b, reach, step, margin, turn_um, max_expand, kind="reach"):
    """OT_REACH_DETOUR_RECORD=<dir>: evidence for the legacy-vs-new identity check.  Runs the new search, appends one line
    {site, a, b, reach, step, margin, turn_um, max_expand, route, sec} to <dir>/calls.jsonl and pickles each site
    once to <dir>/site<site>.pkl (a bay site is not pickled: site null); tools/die_plan/reach_detour_verify.py replays a sample of the calls with the legacy function"""
    import pickle
    d = os.environ["OT_REACH_DETOUR_RECORD"]
    os.makedirs(d, exist_ok=True)
    reg = _rd_recorded.__dict__.setdefault("sites", {})        # id(site) -> (index, site kept alive)
    if id(site) not in reg or reg[id(site)][1] is not site:
        reg[id(site)] = (len(reg), site)
        if getattr(site, "bay", None) is None:
            pk = os.path.join(d, f"site{reg[id(site)][0]}.pkl")
            with open(pk + ".tmp", "wb") as fh:
                pickle.dump(site, fh, protocol=4)
            os.replace(pk + ".tmp", pk)
    sid = reg[id(site)][0] if getattr(site, "bay", None) is None else None
    t0 = time.time()
    if kind == "legal":
        route = legal_detour_astar_fast(site, a, b, step=step, margin=margin, turn_um=turn_um)
    else:
        route = reach_detour_fast(site, a, b, reach, step, margin, turn_um, max_expand)
    with open(os.path.join(d, "calls.jsonl"), "a") as fh:
        fh.write(json.dumps(dict(kind=kind, site=sid, a=list(a), b=list(b), reach=reach, step=step, margin=margin, turn_um=turn_um,
                                 max_expand=max_expand, route=route, sec=round(time.time() - t0, 3))) + "\n")
    return route


RD_CACHE_VERSION = "reach_detour_fast-1"


def _rd_cache_key(site, a, b, reach, step, margin, turn_um, max_expand):
    """sha256 of everything the route depends on: the arguments, the search box, and the partition / forbidden rectangles
    that touch the box (an edit outside the box leaves the key unchanged)"""
    x0, y0 = max(0.0, min(a[0], b[0]) - margin), max(0.0, min(a[1], b[1]) - margin)
    x1, y1 = min(site.W, max(a[0], b[0]) + margin), min(site.H, max(a[1], b[1]) + margin)

    def near(r):
        return r[0] <= x1 + 1.0 and r[2] >= x0 - 1.0 and r[1] <= y1 + 1.0 and r[3] >= y0 - 1.0
    parts = sorted(tuple(float(v) for v in r[:4]) for r in site.parts if near(r))
    forb = sorted(tuple(float(v) for v in r[:4]) for r in site.forb if near(r))
    blob = json.dumps([RD_CACHE_VERSION, [float(v) for v in a], [float(v) for v in b], reach, step, margin, turn_um,
                       max_expand, site.W, site.H, parts, forb])
    return hashlib.sha256(blob.encode()).hexdigest()


def _rd_polyline(path, a, b):
    path = [tuple(a), (path[0][0], a[1])] + path + [(path[-1][0], b[1]), tuple(b)]
    out = [path[0]]
    for v in path[1:]:
        if abs(v[0] - out[-1][0]) < 1e-6 and abs(v[1] - out[-1][1]) < 1e-6:
            continue
        if len(out) >= 2:
            u, w = out[-2], out[-1]
            if (abs(u[0] - w[0]) < 1e-6 and abs(w[0] - v[0]) < 1e-6) or (abs(u[1] - w[1]) < 1e-6 and abs(w[1] - v[1]) < 1e-6):
                out[-1] = v
                continue
        out.append(v)
    return out


def _rd_legal_grid(site, xs, ys, s, g):
    """bool grid [i, j] == site.legal((xs[i], ys[j])) (start s and goal g cells forced legal), built from the forbidden /
    partition rectangles by index ranges (the same strict / inclusive comparisons as SiteMap.hits / in_part on the very
    same float coordinates); a SiteMap.bay (python, per point) is asked only for the cells the geometry admits"""
    import numpy as np
    X, Y = np.asarray(xs, dtype=float), np.asarray(ys, dtype=float)
    ok = np.zeros((len(xs), len(ys)), dtype=bool)
    m = 0.5
    for r in site.parts:
        i0, i1 = int(np.searchsorted(X, r[0] + m, "left")), int(np.searchsorted(X, r[2] - m, "right"))
        j0, j1 = int(np.searchsorted(Y, r[1] + m, "left")), int(np.searchsorted(Y, r[3] - m, "right"))
        if i0 < i1 and j0 < j1:
            ok[i0:i1, j0:j1] = True
    for r in site.forb:
        i0, i1 = int(np.searchsorted(X, r[0], "right")), int(np.searchsorted(X, r[2], "left"))
        j0, j1 = int(np.searchsorted(Y, r[1], "right")), int(np.searchsorted(Y, r[3], "left"))
        if i0 < i1 and j0 < j1:
            ok[i0:i1, j0:j1] = False
    if site.bay is not None:
        for i, j in zip(*np.nonzero(ok)):
            if not site.bay.near((xs[i], ys[j])):
                ok[i, j] = False
    ok[s[0], s[1]] = True
    ok[g[0], g[1]] = True
    return ok


def _rd_next_legal(ok, jmax):
    """for each of the four directions (rank order of the dv tuples (-1,0) (0,-1) (0,1) (1,0)) a uint16 (nx, ny) array:
    k = distance (1..jmax) to the first legal cell in that direction inside the box, 0 when none within jmax"""
    import numpy as np
    nx, ny = ok.shape
    out = []
    for axis, sign in ((0, -1), (1, -1), (1, 1), (0, 1)):
        a = ok if axis == 0 else ok.T          # lines along axis 0 of a
        n = a.shape[0]
        idx = np.arange(n, dtype=np.int64).reshape(-1, 1)
        if sign > 0:
            cand = np.where(a, idx, n + jmax + 5)
            nxt = np.minimum.accumulate(cand[::-1], axis=0)[::-1]       # first legal index >= i
            nxt = np.vstack([nxt[1:], np.full((1, a.shape[1]), n + jmax + 5)])
            k = nxt - idx
        else:
            cand = np.where(a, idx, -(n + jmax + 5))
            nxt = np.maximum.accumulate(cand, axis=0)
            nxt = np.vstack([np.full((1, a.shape[1]), -(n + jmax + 5)), nxt[:-1]])
            k = idx - nxt
        k = np.where(k <= jmax, k, 0)
        k = k if axis == 0 else k.T
        out.append(np.ascontiguousarray(k.astype(np.uint16)))
    return out


_RD_FALLBACK_NOTED = False


def _rd_note_fallback(why):
    """one line per process (stderr) when reach_detour runs the python A* instead of the C one (same routes, ~3.5x slower)"""
    global _RD_FALLBACK_NOTED
    if not _RD_FALLBACK_NOTED:
        _RD_FALLBACK_NOTED = True
        print(f"reach_detour: python A* fallback ({why}); same routes, about 3.5x slower than the C A*", file=sys.stderr, flush=True)


def reach_detour_fast(site, a, b, reach, step=5.4, margin=600.0, turn_um=20.0, max_expand=2_000_000):
    """reach_detour_legacy with SiteMap.legal replaced by a vectorised grid (_rd_legal_grid) and the per-direction scan
    for the first legal cell by a table (_rd_next_legal); heap tuples (f, g, cell, dir) are ordered exactly as in the legacy
    function (cell index i*ny+j orders like the (i, j) tuple, the dir code like the dv tuple), so the path is the same"""
    import heapq
    x0, y0 = max(0.0, min(a[0], b[0]) - margin), max(0.0, min(a[1], b[1]) - margin)
    x1, y1 = min(site.W, max(a[0], b[0]) + margin), min(site.H, max(a[1], b[1]) + margin)
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    jmax = max(1, int((reach - 2 * step) / step))
    xs = [round(x0 + i * step, 3) for i in range(nx)]
    ys = [round(y0 + j * step, 3) for j in range(ny)]

    def cell(q):
        return (min(nx - 1, max(0, int(round((q[0] - x0) / step)))), min(ny - 1, max(0, int(round((q[1] - y0) / step)))))
    s, g = cell(a), cell(b)
    ok = _rd_legal_grid(site, xs, ys, s, g)
    tabs = _rd_next_legal(ok, jmax)
    del ok
    cells = _rd_search_cells(nx, ny, tabs, s, g, step, turn_um, max_expand, jmax)
    return None if cells is None else _rd_polyline([(xs[i], ys[j]) for i, j in cells], a, b)


def _rd_search_cells(nx, ny, tabs, s, g, step, turn_um, max_expand, jmax):
    """the grid A* over the next-legal tables: [(i, j)] start..goal or None; the C search when it can be built, else the
    python loop below (same routes; one stderr line per process says why)"""
    import heapq
    import numpy as np
    why = "OT_REACH_NO_C=1"
    if os.environ.get("OT_REACH_NO_C") != "1":
        try:
            import reach_astar_c
            return reach_astar_c.solve(nx, ny, tabs, s, g, step, turn_um, max_expand)
        except ImportError as e:
            why = f"reach_astar_c not importable ({e})"
        except reach_astar_c.ReachAstarUnavailable as e:
            why = f"no C A* ({e})"
    _rd_note_fallback(why)
    nxt = [t.astype(np.uint8).tobytes() if jmax <= 255 else t.ravel().tolist() for t in tabs]
    STEP = (-ny, -1, 1, ny)                        # flat-index delta of one cell per direction code
    gi, gj = g
    sc, gc = s[0] * ny + s[1], gi * ny + gj
    best, prev = {sc * 5 + 4: 0.0}, {}
    pq = [((abs(s[0] - gi) + abs(s[1] - gj)) * step, 0.0, sc, -1)]
    end, n = None, 0
    pop, push = heapq.heappop, heapq.heappush
    while pq:
        _, c0, c, d = pop(pq)
        if c == gc:
            end = (c, d)
            break
        if c0 > best.get(c * 5 + (4 if d < 0 else d), 1e30):
            continue
        n += 1
        if n > max_expand:
            return None
        for dc in range(4):
            k = nxt[dc][c]
            if not k:
                continue
            q = c + STEP[dc] * k
            c1 = c0 + k * step + (turn_um if d >= 0 and d != dc else 0.0)
            key = q * 5 + dc
            if c1 < best.get(key, 1e30):
                best[key] = c1
                prev[key] = (c, d)
                qi, qj = divmod(q, ny)
                push(pq, (c1 + (abs(qi - gi) + abs(qj - gj)) * step, c1, q, dc))
    if end is None:
        return None
    st = [end]
    while True:
        c, d = st[-1]
        p = prev.get(c * 5 + (4 if d < 0 else d))
        if p is None:
            break
        st.append(p)
    return [divmod(c, ny) for c, _ in reversed(st)]


def legal_detour_astar_fast(site, a, b, step=5.4, margin=600.0, turn_um=20.0):
    """legal_detour_astar_legacy over the same vectorised grid and C search as reach_detour_fast: single-cell moves (jmax 1,
    no expansion cap); with DETOUR_SEAM_PASS the legality needs _in_seam per point, so that case stays on the legacy search"""
    x0, y0 = max(0.0, min(a[0], b[0]) - margin), max(0.0, min(a[1], b[1]) - margin)
    x1, y1 = min(site.W, max(a[0], b[0]) + margin), min(site.H, max(a[1], b[1]) + margin)
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    xs = [round(x0 + i * step, 3) for i in range(nx)]
    ys = [round(y0 + j * step, 3) for j in range(ny)]

    def cell(q):
        return (min(nx - 1, max(0, int(round((q[0] - x0) / step)))), min(ny - 1, max(0, int(round((q[1] - y0) / step)))))
    s, g = cell(a), cell(b)
    ok = _rd_legal_grid(site, xs, ys, s, g)
    tabs = _rd_next_legal(ok, 1)
    del ok
    cells = _rd_search_cells(nx, ny, tabs, s, g, step, turn_um, 1 << 60, 1)
    return None if cells is None else _rd_polyline([(xs[i], ys[j]) for i, j in cells], a, b)


def reach_detour_legacy(site, a, b, reach, step=5.4, margin=600.0, turn_um=20.0, max_expand=2_000_000):
    """shortest Manhattan polyline a -> b over legal grid cells where a straight run may overfly illegal cells for at
    most reach - 2*step um between two legal cells (bend penalty turn_um; bends only on legal cells); None if none in
    the leg bbox + margin.  The repeaters then go on legal points along it (reach_place)."""
    import heapq
    x0, y0 = max(0.0, min(a[0], b[0]) - margin), max(0.0, min(a[1], b[1]) - margin)
    x1, y1 = min(site.W, max(a[0], b[0]) + margin), min(site.H, max(a[1], b[1]) + margin)
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    jmax = max(1, int((reach - 2 * step) / step))

    def pt(i, j):
        return (round(x0 + i * step, 3), round(y0 + j * step, 3))

    def cell(q):
        return (min(nx - 1, max(0, int(round((q[0] - x0) / step)))), min(ny - 1, max(0, int(round((q[1] - y0) / step)))))
    s, g = cell(a), cell(b)
    ok = {}

    def legal(c):
        if c == s or c == g:
            return True
        if c not in ok:
            ok[c] = site.legal(pt(*c))
        return ok[c]

    def h(c):
        return (abs(c[0] - g[0]) + abs(c[1] - g[1])) * step
    best, prev = {(s, None): 0.0}, {}
    pq = [(h(s), 0.0, s, None)]
    end, n = None, 0
    while pq:
        _, c0, c, d = heapq.heappop(pq)
        if c == g:
            end = (c, d)
            break
        if c0 > best.get((c, d), 1e30):
            continue
        n += 1
        if n > max_expand:
            return None
        for dv in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for k in range(1, jmax + 1):
                q = (c[0] + dv[0] * k, c[1] + dv[1] * k)
                if not (0 <= q[0] < nx and 0 <= q[1] < ny):
                    break
                if not legal(q):
                    continue
                c1 = c0 + k * step + (turn_um if d is not None and d != dv else 0.0)
                if c1 < best.get((q, dv), 1e30):
                    best[(q, dv)] = c1
                    prev[(q, dv)] = (c, d)
                    heapq.heappush(pq, (c1 + h(q), c1, q, dv))
                break           # first legal cell in this direction: a longer jump never beats stepping on it
    if end is None:
        return None
    st = [end]
    while st[-1] in prev:
        st.append(prev[st[-1]])
    path = [pt(*c) for c, _ in reversed(st)]
    path = [tuple(a), (path[0][0], a[1])] + path + [(path[-1][0], b[1]), tuple(b)]
    out = [path[0]]
    for v in path[1:]:
        if abs(v[0] - out[-1][0]) < 1e-6 and abs(v[1] - out[-1][1]) < 1e-6:
            continue
        if len(out) >= 2:
            u, w = out[-2], out[-1]
            if (abs(u[0] - w[0]) < 1e-6 and abs(w[0] - v[0]) < 1e-6) or (abs(u[1] - w[1]) < 1e-6 and abs(w[1] - v[1]) < 1e-6):
                out[-1] = v
                continue
        out.append(v)
    return out


# S81-CLOCK-WINDOW-1119: search boxes (leg bbox + margin, um) of the reach detour, widened in turn until a route admits
# a reach-legal placement.  The first value is the former fixed margin, so a leg that fixed before fixes identically.
REACH_DETOUR_MARGINS = (600.0, 1200.0, 2400.0, 4800.0)


def reach_fix_leg(site, p, nd, poly, chain, reach, rep_um, even):
    """CLK-TOOL-4: (points, poly, info) re-placing one leg whose snapped chain has a span > reach (see REP_REACH_MAX_UM);
    raises ValueError when neither the leg's own path nor a reach detour admits a placement"""
    a, b = (p["x"], p["y"]), (nd["x"], nd["y"])
    before = max(chain_spans(chain))
    L0 = polyline_points(poly, [])[1] if poly is not None else _man(a, b)
    own = [poly] if poly is not None else (
        [[a, b]] if abs(a[0] - b[0]) < 1e-6 or abs(a[1] - b[1]) < 1e-6 else [[a, (b[0], a[1]), b], [a, (a[0], b[1]), b]])
    tried = []
    searches = [("on_path", own), ("reach_detour", None)]
    if DETOUR_ADAPTIVE:
        # The jump-grid search may miss a legal path, and its fixed local box
        # cannot escape a wide PHY wall. Reuse the existing site-legal wall
        # detour, then require the same reach/parity placement proof below.
        searches.append(("site_detour", None))
    for kind, cands in searches:
        if cands is None and kind == "reach_detour":
            # S81-CLOCK-WINDOW-1119 (node 942, D8g): the leg bbox + 600 um can lie wholly inside a PHY wall whose legal
            # street is just outside the box (serdes lk_ES1: wall x 26.0-29.7 mm, box edge 29.56 mm), so the search sees
            # no path although an off-path legal detour exists.  Widen the box in turn (REACH_DETOUR_MARGINS) and take the
            # first route that admits a reach-legal placement; the placement rule below is unchanged.
            route = None
            for mg in REACH_DETOUR_MARGINS:
                route = reach_detour(site, a, b, reach, margin=mg)
                if route is None:
                    tried.append(f"reach_detour@{mg:g}")
                    continue
                nmin = max(0, int(math.ceil(polyline_points(route, [])[1] / rep_um)) - 1)
                if reach_place(site, route, reach, nmin, even) is not None:
                    break
                tried.append(f"reach_detour@{mg:g}:no_placement")
                route = None
            cands = [route] if route is not None else []
        elif cands is None:
            route = legal_detour(site, a, b) if kind == "site_detour" else reach_detour(site, a, b, reach)
            cands = [route] if route is not None else []
        res = []
        for q in cands:
            Lq = polyline_points(q, [])[1]
            r = reach_place(site, q, reach, max(0, int(math.ceil(Lq / rep_um)) - 1), even)   # same count rule as every leg
            tried.append(kind)
            if r is not None:
                res.append((len(r), Lq, r, q))
        if res:
            nrep, Lq, r, q = min(res, key=lambda t: (t[1], t[0]))
            after = max(chain_spans([a] + r + [b]))
            info = dict(kind="reach_detour" if kind == "site_detour" else kind,
                        span_before_um=round(before, 3), span_after_um=round(after, 3),
                        nrep_before=len(chain) - 2, nrep_after=nrep, wire_before_um=round(L0, 3),
                        wire_after_um=round(Lq, 3), added_wire_um=round(Lq - L0, 3),
                        added_stages=nrep - (len(chain) - 2))
            if kind == "site_detour":
                info["route_source"] = "site_legal_adaptive"
            return r, q, info
    raise ValueError(f"--rep-reach-max {reach:g}: leg to node {nd.get('id')} ({a} -> {b}, span {before:.2f} um) has no "
                     f"legal repeater placement within reach on its path or a reach detour ({tried})")


REP_REACH_BALANCE = True        # with REP_REACH_MAX_UM: pad the other branches so relative arrivals are unchanged
REACH_PAD_TOL_PS = 0.5


def reach_balance(nodes, site, rep_um, even, keep_parity=False):
    """CLK-TOOL-4 (with --rep-reach-max): price every reach-fixed leg with the die stage model (chain_ps, the calibrated
    STAGE_1X_TT when --region-dme-stage-cal is given) against the chain it replaces, then keep every root->node RELATIVE
    arrival of the built tree: added delay A(n) on the root->n path, D = max A over tap-bearing nodes, every tap-bearing
    node needs D - A(n); the need is padded as high in the tree as it is common (pad(n) = minneed(subtree n) -
    minneed(subtree parent)), each pad as a plan-computed snake on that leg (snake_leg, priced on the snapped chain).
    A pad leg that cannot take a snake (reach-fixed leg, no snake in range, odd inv2 stage count) passes its pad to
    its kids; a node with taps that still cannot be padded is a recorded residual.
    keep_parity (C-DIECLOCK-TRUNK-UNPINNED, HEAD clk_tile7/8 11-29: TRUNK-PIN 4844 "inv_parity" violations, every one at or
    below one of 19 pads that added ONE stage): under clock_cell inv (no inv2 even rule) a pad snake was free to change its
    leg's stage count by an odd number, which flips inv_parity of the node and of everything below it AFTER tree_eco /
    fix_parity fixed the parities of the tree of record.  With keep_parity every pad keeps the stage-count parity of the
    leg it replaces (a snake of the other parity is not a candidate; a leg without one passes its pad to its kids), so
    reach_balance changes no node's inv_parity.  tree_netlist sets it for an inverting cell with a pinned set.
    -> report dict"""
    global EVEN_LEGS
    kids = defaultdict(list)
    for i, nd in nodes.items():
        if nd["parent"] is not None:
            kids[nd["parent"]].append(i)
    add, cur, cur_wire, cur_stages = {}, {}, {}, {}
    for i, nd in sorted(nodes.items()):
        if nd["parent"] is None:
            continue
        p = nodes[nd["parent"]]
        _, _, _, _, fix, chain = _leg_layout(i, nd, p, site, rep_um, even)
        if chain is None:
            continue
        cur[i] = chain_ps(chain)
        actual = [(p["x"],p["y"])] + list(fix) + [(nd["x"],nd["y"])] if fix is not None else chain
        cur_wire[i] = sum(chain_spans(actual))
        cur_stages[i] = len(actual)-1
        if fix is not None:
            d = chain_ps([(p["x"], p["y"])] + list(fix) + [(nd["x"], nd["y"])]) - cur[i]
            nd["reach_fix"]["added_ps_model"] = round(d, 3)
            add[i] = d
    rep = dict(model=list(STAGE_1X_TT), fixed_legs=len(add), added_ps_model=sorted(round(v, 3) for v in add.values()),
               pads=0, pad_wire_um=0.0, residual=[])
    if not add:
        return rep
    root = next(i for i, nd in nodes.items() if nd["parent"] is None)
    A = {root: 0.0}
    order = [root]
    for i in order:
        for k in kids[i]:
            A[k] = A[i] + add.get(k, 0.0)
            order.append(k)
    D = max(A[i] for i in order if nodes[i]["taps"]) if any(nodes[i]["taps"] for i in order) else max(A.values())
    mn = {}
    for i in reversed(order):
        v = [D - A[i]] if nodes[i]["taps"] else []
        v += [mn[k] for k in kids[i] if mn[k] is not None]
        mn[i] = min(v) if v else None
    pend = {root: mn[root] or 0.0}       # pad still owed to the subtree, beyond the pads above it
    old_even = EVEN_LEGS
    EVEN_LEGS = bool(even) or bool(keep_parity)
    try:
        for i in order:
            owe = pend.pop(i, 0.0)
            if i != root and owe > REACH_PAD_TOL_PS:
                nd, p = nodes[i], nodes[nodes[i]["parent"]]
                r = None
                cost = cur.get(i, 0.) + add.get(i, 0.)
                # CLK-TOOL-8 EDGE_ALT: this leg's parity (0 = even: unchanged); restored even if a leg builder raises
                # keep_parity (not inv2): the pad keeps this leg's own stage-count parity
                with leg_parity(node_pol(nd) ^ node_pol(p) if even else cur_stages.get(i, 0) if keep_parity else 0):
                    if i in cur:
                        pa, q = (p["x"], p["y"]), (nd["x"], nd["y"])
                        r = snake_leg(site, pa, q, cost + owe, rep_um, plain_ps=cost)
                        if r is not None and (EVEN_LEGS and (len(r[0]) + 1) % 2 != _LEG_PAR or
                                max(chain_spans([pa]+list(r[0])+[q])) > REP_REACH_MAX_UM + 1e-6):
                            r = None
                    if r is not None:
                        if nd.get("physical_leg") or DME_ACTUAL_MAX_UM is not None:
                            # physical_leg wins over snake during export. Replace the
                            # immutable planned chain explicitly, priced on these
                            # same cells; a snake key alone would silently do nothing.
                            pl = physical_leg(site,pa,q,rep_um,[pa]+list(r[0])+[q])
                            nd["physical_leg"] = pl
                if r is not None:
                    nd["snake"] = [list(x) for x in r[0]]
                    wire_delta = sum(chain_spans([pa]+list(r[0])+[q])) - cur_wire[i]
                    nd["reach_pad"] = dict(pad_ps=round(owe, 3), got_ps=round(r[1] - cost, 3),
                                           added_wire_um=round(wire_delta, 3),
                                           added_stages=len(r[0])+1-cur_stages[i])
                    rep["pads"] += 1
                    rep["pad_wire_um"] = round(rep["pad_wire_um"] + wire_delta, 3)
                    owe -= r[1] - cost
                    if abs(owe) <= REACH_PAD_TOL_PS:
                        owe = 0.0
                    if owe < 0:          # overshoot: the snake's delay quantum; record, never negative pads below
                        rep["residual"].append(dict(node=i, residual_ps=round(owe, 3), why="snake overshoot"))
                        owe = 0.0
                if owe > REACH_PAD_TOL_PS and nd["taps"]:
                    rep["residual"].append(dict(node=i, residual_ps=round(owe, 3),
                                                why="pad not placeable on a leg carrying taps"))
            if nodes[i]["taps"] and mn[i] is not None and (D - A[i]) - mn[i] > REACH_PAD_TOL_PS:
                rep["residual"].append(dict(node=i, residual_ps=round((D - A[i]) - mn[i], 3),
                                            why="taps on a node above a later (reach-fixed) kid"))
            for k in kids[i]:
                if mn[k] is None:
                    continue
                pend[k] = owe + (mn[k] - (mn[i] or 0.0))
    finally:
        EVEN_LEGS = old_even
    rep["D_ps_model"] = round(D, 3)
    rep["residual_max_ps"] = max([abs(r["residual_ps"]) for r in rep["residual"]], default=0.0)
    return rep

def build_htree(P, taps, leaf_um=600.0, full_depth=False, regions=None):
    """explicit H-tree: nodes {id: dict(x, y, parent, level, kids, taps)} rooted at the spine root.  Region bisection
    along the longer axis at the region midpoint; the child node sits at the child region centre (the leg runs along
    the split axis, so every node-to-node leg is a straight M8 (H) or M9 (V) run).  The first leg goes from the spine
    root to the first child centre (root need not be the centre).  Regions without taps are pruned.
    full_depth (opt-in, FALLBACK-HEAD 10-26): keep bisecting a single-tap region down to leaf_um, so every leaf sits at
    the same depth (equal-length H-tree by construction) and the leaf->tap leg is <= ~leaf_um (default unchanged)."""
    W, H = P.W, P.H
    root = P.clock.get("spine", {}).get("root_um") or [W / 2, H / 2]
    nodes = {}
    fd_now = [full_depth]

    def mk(x, y, parent, level, region):
        i = len(nodes)
        nodes[i] = dict(id=i, x=round(x, 3), y=round(y, 3), parent=parent, level=level, kids=[], taps=[],
                        region=[round(v, 3) for v in region])
        if parent is not None:
            nodes[parent]["kids"].append(i)
        return i

    def rec(nid, region, tlist):
        x0, y0, x1, y1 = region
        if max(x1 - x0, y1 - y0) <= leaf_um or (len(tlist) <= 1 and not fd_now[0]):
            nodes[nid]["taps"] = tlist
            return
        if x1 - x0 >= y1 - y0:
            xm = (x0 + x1) / 2
            halves = [((x0, y0, xm, y1), [t for t in tlist if t[2] < xm]), ((xm, y0, x1, y1), [t for t in tlist if t[2] >= xm])]
        else:
            ym = (y0 + y1) / 2
            halves = [((x0, y0, x1, ym), [t for t in tlist if t[3] < ym]), ((x0, ym, x1, y1), [t for t in tlist if t[3] >= ym])]
        for reg, tl in halves:
            if not tl:
                continue
            cx, cy = (reg[0] + reg[2]) / 2, (reg[1] + reg[3]) / 2
            px, py = nodes[nid]["x"], nodes[nid]["y"]
            # keep legs straight: move along the split axis only (the other coordinate is shared by construction,
            # except below the off-centre spine root, where an L-leg via a corner node is used)
            if abs(px - cx) > 1e-6 and abs(py - cy) > 1e-6:
                mid = mk(cx, py, nid, nodes[nid]["level"] + 1, reg)
                nodes[mid]["corner"] = True
                c = mk(cx, cy, mid, nodes[nid]["level"] + 1, reg)
            else:
                c = mk(cx, cy, nid, nodes[nid]["level"] + 1, reg)
            rec(c, reg, tl)
    r = mk(root[0], root[1], None, 0, (0, 0, W, H))
    if not regions:
        rec(r, (0.0, 0.0, W, H), list(taps))
        return nodes
    # FALLBACK-S81-2 10-26 (opt-in --region-trees): landed-region fallback clock.  A die reference tree (same
    # bisection) reaches one ROOT per clock region (region bbox centre); below it an equal-depth local tree
    # (full-depth bisection of the region bbox, leaf_um) feeds that region's partition entries.  Same-region pairs share
    # the region root; every cross-region port is a landed crossing (|d| <= P/2 window), so the reference tree needs no
    # balance.  No pads, trims or post-measurement values.
    rt = defaultdict(list)
    for t in taps:
        rt[regions[t[0]]].append(t)
    box = {}
    for rn, tl in rt.items():
        rs = [(P.parts[n]["origin_um"][0], P.parts[n]["origin_um"][1],
               P.parts[n]["origin_um"][0] + P.types[P.parts[n]["type"]]["outline_um"][0],
               P.parts[n]["origin_um"][1] + P.types[P.parts[n]["type"]]["outline_um"][1]) for n in {t[0] for t in tl} if n in P.parts]
        box[rn] = (min(a[0] for a in rs), min(a[1] for a in rs), max(a[2] for a in rs), max(a[3] for a in rs))
    pseudo = [(rn, "__region_root__", (b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for rn, b in sorted(box.items())]
    rec(r, (0.0, 0.0, W, H), pseudo)
    for nid in [i for i, nd in nodes.items() if nd["taps"] and nd["taps"][0][1] == "__region_root__"]:
        ps, nodes[nid]["taps"] = nodes[nid]["taps"], []
        for rn, _, cx, cy in ps:
            px, py = nodes[nid]["x"], nodes[nid]["y"]
            lv = nodes[nid]["level"] + 1
            if abs(px - cx) > 1e-6 and abs(py - cy) > 1e-6:
                mid = mk(cx, py, nid, lv, box[rn])
                nodes[mid]["corner"] = True
                c = mk(cx, cy, mid, lv, box[rn])
            else:
                c = mk(cx, cy, nid, lv, box[rn])
            nodes[c]["region_root"] = rn
            fd_now[0] = True
            rec(c, box[rn], rt[rn])
            fd_now[0] = full_depth
    return nodes


def build_spine_fishbone(P, taps, col_um=60.0, merge_um=800.0, matched=False, station_max_taps=24):
    """LAND-HEAD-3 (opt-in --tree-form spine_fishbone, COORD 10-27 ruling A): LOW-INSERTION landed-form die clock in which
    every landed pair splits late.  Two levels, both straight M8/M9 legs, no padding/detour:
      (1) SPINE: a 1-D zero-skew (DME) binary tree along the vertical spine line x = clock.spine.root_um[0] that feeds one
          RIB ROOT per rib row; rib rows = the tap y of every partition that touches the spine line (spine/ctl/host rows).
          Adjacent rib roots are paired bottom-up; the merge point on the segment is the equal-length point, so every rib
          root sits at the same spine length by construction (an out-of-segment merge is clamped and reported).
      (2) RIBS: from each rib root a horizontal trunk E and W along the rib row; one trunk node per tap column (taps within
          col_um share it); a vertical stub to a leaf node per tap row.  Every tap belongs to its nearest rib row.
    A landed pair in the same rib then shares the trunk up to its own column (unshared = one column pitch + stubs) and a
    spine pair shares the spine down to its DME merge (insertion of the whole tree ~ spine half-span + longest rib)."""
    sx = (P.clock.get("spine", {}).get("root_um") or [P.W / 2, P.H / 2])[0]
    ry_root = (P.clock.get("spine", {}).get("root_um") or [P.W / 2, P.H / 2])[1]
    ribs = set()
    for n, p in P.parts.items():
        w = P.types[p["type"]]["outline_um"][0]
        if p["origin_um"][0] - 1e-3 <= sx <= p["origin_um"][0] + w + 1e-3:
            ribs.update(round(t[3], 3) for t in taps if t[0] == n)
    cnt = collections.Counter(round(t[3], 3) for t in taps)
    keep = []
    for r in sorted(ribs):                       # rows closer than merge_um (a PHY strip beside its station row) share
        if keep and r - keep[-1][-1] < merge_um:  # one rib: the row with the most taps carries it
            keep[-1].append(r)
        else:
            keep.append([r])
    ribs = sorted(max(g, key=lambda r: (cnt[r], -r)) for g in keep)
    by_rib = defaultdict(list)
    for t in taps:
        by_rib[min(ribs, key=lambda r: (abs(r - t[3]), r))].append(t)
    nodes = {}

    def mk(x, y, parent, level, **kw):
        i = len(nodes)
        nodes[i] = dict(id=i, x=round(x, 3), y=round(y, 3), parent=parent, level=level, kids=[], taps=[],
                        region=[0.0, 0.0, P.W, P.H], **kw)
        if parent is not None:
            nodes[parent]["kids"].append(i)
        return i
    # (1) spine DME (1-D): items (y, length below, structure)
    # LAND-HEAD-3 matched=True (12.13b phase-matched rib heads): (a) a rib with <= station_max_taps taps (a station row,
    # pitch ~1.4 mm, too long for a travelling rib) is a 1-D zero-skew DME along the row; (b) on a channel rib the spine
    # partition entry gets a detour leg equal to the column-0 trunk + mean stub, so it is in phase with o0/b0;
    # (c) the spine DME balances the rib HEAD lengths (the entries that cross between ribs), not just the rib roots.
    head_len, row_dme = {}, {}
    if matched:
        for r in ribs:
            tl = by_rib[r]
            if len(tl) <= station_max_taps:
                its = sorted(((t[2], abs(t[3] - r), ("tap", t)) for t in tl), key=lambda v: v[0])
                while len(its) > 1:
                    nx = []
                    for k2 in range(0, len(its) - 1, 2):
                        (xa, la_, sa), (xb, lb_, sb) = its[k2], its[k2 + 1]
                        D = xb - xa
                        xa2 = min(max((D + lb_ - la_) / 2, 0.0), D)
                        nx.append((xa + xa2, max(la_ + xa2, lb_ + D - xa2), ("m", xa + xa2, sa, sb)))
                    if len(its) % 2:
                        nx.append(its[-1])
                    its = nx
                row_dme[r] = its[0]
                head_len[r] = abs(its[0][0] - sx) + its[0][1]
            else:
                cx0 = min((abs(t[2] - sx) for t in tl if abs(t[2] - sx) > col_um), default=0.0)
                stubs = [abs(t[3] - r) for t in tl if abs(abs(t[2] - sx) - cx0) <= col_um]
                head_len[r] = cx0 + (sum(stubs) / len(stubs) if stubs else 0.0)
    items = [(r, head_len.get(r, 0.0), ("rib", r)) for r in ribs]
    clamp = 0.0
    while len(items) > 1:
        nxt = []
        for k in range(0, len(items) - 1, 2):
            (ya, la, sa), (yb, lb, sb) = items[k], items[k + 1]
            D = yb - ya
            xa = (D + lb - la) / 2
            da = db = 0.0
            if xa < 0 or xa > D:
                clamp = max(clamp, abs(min(xa, D - xa)))
                if matched:       # matched: balance by a detour leg on the shorter side (no clamp skew)
                    db, da = (la - lb - D, 0.0) if xa < 0 else (0.0, lb - la - D)
                xa = min(max(xa, 0.0), D)
            nxt.append((ya + xa, max(la + xa + da, lb + D - xa + db), ("m", ya + xa, sa, sb, da, db)))
        if len(items) % 2:
            nxt.append(items[-1])
        items = nxt
    top_y, top_len, top = items[0]
    root = mk(sx, ry_root, None, 0, spine=True)
    rib_root = {}

    def place(st, parent, level):
        if st[0] == "rib":
            i = parent if (abs(nodes[parent]["y"] - st[1]) < 1e-6 and abs(nodes[parent]["x"] - sx) < 1e-6) else \
                mk(sx, st[1], parent, level, spine=True)
            rib_root[st[1]] = i
            return
        _, y, sa, sb, da, db = st
        i = parent if abs(nodes[parent]["y"] - y) < 1e-6 else mk(sx, y, parent, level, spine=True)
        for ch, det in ((sa, da), (sb, db)):
            par = i
            if det > 1e-6:      # detour node beside the spine at the child's y: leg = |dy| + det/2, back det/2
                par = mk(sx + det / 2 if sx + det / 2 < P.W else sx - det / 2, ch[1], i, nodes[i]["level"] + 1,
                         spine=True, detour_um=round(det, 1))
            place(ch, par, nodes[par]["level"] + 1)
    place(top, root, 1)
    # (2) ribs
    for r in ribs:
        r0 = rib_root[r]
        if r in row_dme:          # matched station row: 1-D zero-skew DME hung below the rib root
            xr, _, st = row_dme[r]
            top = mk(xr, r, r0, nodes[r0]["level"] + 1, rib=r) if abs(xr - nodes[r0]["x"]) > 1e-6 else r0
            stk = [(st, top)]
            while stk:
                s2, par = stk.pop()
                if s2[0] == "tap":
                    t = s2[1]
                    lf = mk(t[2], t[3], par, nodes[par]["level"] + 1, rib=r)
                    nodes[lf]["taps"].append(t)
                else:
                    i = mk(s2[1], r, par, nodes[par]["level"] + 1, rib=r) if abs(s2[1] - nodes[par]["x"]) > 1e-6 else par
                    stk += [(s2[2], i), (s2[3], i)]
            continue
        for side in (-1, 1):
            tl = [t for t in by_rib[r] if (t[2] - sx) * side > 1e-6 or (side == 1 and abs(t[2] - sx) <= 1e-6)]
            tl.sort(key=lambda t: abs(t[2] - sx))
            cols = []
            for t in tl:
                if cols and abs(t[2] - cols[-1][0][2]) <= col_um:
                    cols[-1].append(t)
                else:
                    cols.append([t])
            prev = r0
            for c in cols:
                cx = sum(t[2] for t in c) / len(c)
                if abs(cx - sx) <= col_um and prev == r0 and matched and head_len.get(r, 0) > 2 * col_um:
                    h2 = head_len[r] / 2
                    q = mk(sx, r + h2 if r + h2 < P.H else r - h2, r0, nodes[r0]["level"] + 1, rib=r, detour_um=round(h2 * 2, 1))
                    tn = mk(sx, r, q, nodes[q]["level"] + 1, rib=r)
                    for t in c:
                        nodes[tn]["taps"].append(t)
                    continue
                if abs(cx - sx) <= col_um and prev == r0:
                    tn = r0
                else:
                    tn = mk(cx, r, prev, nodes[prev]["level"] + 1, rib=r)
                    prev = tn
                rows = defaultdict(list)
                for t in c:
                    rows[round(t[3], 1)].append(t)
                for yy, tt in sorted(rows.items()):
                    if abs(yy - r) <= col_um:
                        nodes[tn]["taps"] += tt
                    else:
                        lf = mk(nodes[tn]["x"], yy, tn, nodes[tn]["level"] + 1, rib=r)
                        nodes[lf]["taps"] += tt
    nodes[0]["spine_dme"] = dict(ribs=ribs, merge_len_um=round(top_len, 1), top_merge_y=round(top_y, 3),
                                 root_feed_um=round(abs(top_y - ry_root), 1), clamp_um=round(clamp, 1))
    return nodes


def _legal_on_line(site, q, along, tol=1.0):
    """legal clock site, or a sample sitting in the <0.5-um abutment sliver between two partitions with legal points
    tol um either side ALONG the line (a wire runs straight through an abutment edge)."""
    if site.legal(q):
        return True
    d = (tol, 0.0) if along == "x" else (0.0, tol)
    return site.why(q) == "outside" and site.legal((q[0] - d[0], q[1] - d[1])) and site.legal((q[0] + d[0], q[1] + d[1]))


def find_spine_column(site, box, step=2.16, dy=10.0):
    """x of the full-height legal column of `box` nearest its centre (QC-SLICECLK-3): every sample every dy um from
    y0+dy/2 to y1-dy/2 is a legal clock-tree site.  None if the region has no such column."""
    x0, y0, x1, y1 = box
    xc = (x0 + x1) / 2
    ys = [y0 + dy / 2 + i * dy for i in range(max(1, int((y1 - y0) / dy)))]
    n = int((x1 - x0) / 2 / step)
    for k in range(n + 1):
        for x in ((xc,) if k == 0 else (xc - k * step, xc + k * step)):
            if x0 + 1.0 <= x <= x1 - 1.0 and all(_legal_on_line(site, (x, y), "y") for y in ys):
                return round(x, 3)
    return None


def find_spine_row(site, xa, xb, y_want, dx=10.0, step=1.08, reach=3000.0):
    """y of the legal horizontal row over [xa, xb] nearest y_want (shared top spine along the slice band)."""
    xs = [xa + i * dx for i in range(int((xb - xa) / dx) + 1)] + [xb]
    for k in range(int(reach / step) + 1):
        for y in ((y_want,) if k == 0 else (y_want - k * step, y_want + k * step)):
            if 0 < y < site.H and all(_legal_on_line(site, (x, y), "x") for x in xs):
                return round(y, 3)
    return None


def build_slice_spine_tree(P, taps, regions, leaf_um=600.0, site=None, top_leaf_um=50.0, rows=None, region_dme=False,
                           dme_rep_um=None, dme_route_um=480.0, dme_delay_rep_um=None):
    """QC-SLICECLK-3 opt-in (--slice-spine, needs --region-trees): clock follows the slice band (METHODOLOGY 12.13b).
    - top: ONE shared horizontal spine at the legal row y_s nearest the common region centre; a 1-D equal-length
      bisection along it (full depth to top_leaf_um) reaches every region's spine column x_r at (x_r, y_s);
    - per region: a vertical leg on its full-height legal column to (x_r, yc), then every y-bisection level ON that
      column (no slide: siblings stay equal), until the strip height <= region width; then one equal horizontal leg to
      the strip centre (same length for every strip of the region) and a full-depth local bisection to leaf_um;
    - a region without a full-height legal column falls back to the stock equal-depth local tree from its bbox centre.
    rows (opt-in, qc_slice_clock_rows/1 of INFRA-FIRST-QC-R35): the plan's reserved geometry wins: column x = the
    region's top tap x (slices[].spine_x, HUB feed col), spine row = top.rows.T3_tap.y.
    Nodes on the spine / columns carry fixed=True (never slid); local nodes carry their split axis; the site pass (balanced_site) moves them where root->kid lengths change least.
    -> (nodes, info)"""
    W, H = P.W, P.H
    root = P.clock.get("spine", {}).get("root_um") or [W / 2, H / 2]
    nodes = {}

    def mk(x, y, parent, level, region, **kw):
        i = len(nodes)
        nodes[i] = dict(id=i, x=round(x, 3), y=round(y, 3), parent=parent, level=level, kids=[], taps=[],
                        region=[round(v, 3) for v in region], **kw)
        if parent is not None:
            nodes[parent]["kids"].append(i)
        return i

    def link(nid, x, y, region, **kw):
        """straight or L leg (corner node on the parent's row) from nid to (x, y)"""
        px, py, lv = nodes[nid]["x"], nodes[nid]["y"], nodes[nid]["level"] + 1
        if abs(px - x) > 1e-6 and abs(py - y) > 1e-6:
            nid = mk(x, py, nid, lv, region, corner=True, **kw)
        return mk(x, y, nid, lv, region, **kw)

    def local(nid, region, tlist):          # stock full-depth bisection (= build_htree.rec with full_depth)
        x0, y0, x1, y1 = region
        if max(x1 - x0, y1 - y0) <= leaf_um:
            nodes[nid]["taps"] = tlist
            return
        if x1 - x0 >= y1 - y0:
            xm = (x0 + x1) / 2
            halves = [((x0, y0, xm, y1), [t for t in tlist if t[2] < xm]), ((xm, y0, x1, y1), [t for t in tlist if t[2] >= xm])]
        else:
            ym = (y0 + y1) / 2
            halves = [((x0, y0, x1, ym), [t for t in tlist if t[3] < ym]), ((x0, ym, x1, y1), [t for t in tlist if t[3] >= ym])]
        nodes[nid]["split"] = "x" if x1 - x0 >= y1 - y0 else "y"
        for reg, tl in halves:
            if tl:
                c = link(nid, (reg[0] + reg[2]) / 2, (reg[1] + reg[3]) / 2, reg)
                local(c, reg, tl)

    rt = defaultdict(list)
    for t in taps:
        rt[regions[t[0]]].append(t)
    box = {}
    for rn, tl in rt.items():
        rs = [(P.parts[n]["origin_um"][0], P.parts[n]["origin_um"][1],
               P.parts[n]["origin_um"][0] + P.types[P.parts[n]["type"]]["outline_um"][0],
               P.parts[n]["origin_um"][1] + P.types[P.parts[n]["type"]]["outline_um"][1]) for n in {t[0] for t in tl} if n in P.parts]
        box[rn] = (min(a[0] for a in rs), min(a[1] for a in rs), max(a[2] for a in rs), max(a[3] for a in rs))
    site = site or SiteMap(P)
    if rows:
        tapx = {t["region"]: t["x"] for t in rows["top"]["taps"]}
        col = {rn: tapx.get(rn) for rn in box}
    else:
        col = {rn: find_spine_column(site, b) for rn, b in sorted(box.items())}
    xcol = {rn: (col[rn] if col[rn] is not None else round((b[0] + b[2]) / 2, 3)) for rn, b in box.items()}
    ycs = sorted((b[1] + b[3]) / 2 for b in box.values())
    y_want = ycs[len(ycs) // 2]
    xa, xb = min(xcol.values()), max(xcol.values())
    y_s = rows["top"]["rows"]["T3_tap"]["y"] if rows else find_spine_row(site, xa, xb, y_want)
    if y_s is None:
        raise ValueError(f"no legal horizontal spine row over x {xa}-{xb} near y {y_want}")
    r = mk(root[0], root[1], None, 0, (0, 0, W, H), fixed=True)
    s0 = link(r, (xa + xb) / 2, y_s, (xa, y_s, xb, y_s), fixed=True, spine="top")

    def spine1d(nid, a, b, items):
        if b - a <= top_leaf_um:
            for rn, x in items:
                c = link(nid, x, y_s, box[rn], fixed=True, spine="top")
                nodes[c]["region_entry"] = rn
            return
        m = (a + b) / 2
        nodes[nid]["split"] = "x"
        for lo, hi in ((a, m), (m, b)):
            it = [(rn, x) for rn, x in items if (lo <= x < hi or (hi == b and x == b))]
            if it:
                c = link(nid, (lo + hi) / 2, y_s, (lo, y_s, hi, y_s), fixed=True, spine="top")
                spine1d(c, lo, hi, it)
    half = max(xb - xa, top_leaf_um) / 2 + 1e-3
    spine1d(s0, (xa + xb) / 2 - half, (xa + xb) / 2 + half, sorted((rn, x) for rn, x in xcol.items()))
    info = dict(spine_row_y_um=y_s, spine_x_um=[xa, xb], top_leaf_um=top_leaf_um, regions={},
                rows_source=(rows.get("lane"), rows.get("schema")) if rows else None)

    def column(nid, rn, y0, y1, tlist):
        b = box[rn]
        if y1 - y0 <= (b[2] - b[0]) + 1e-6:
            ysc = (y0 + y1) / 2
            s = nid
            if abs(nodes[nid]["x"] - (b[0] + b[2]) / 2) > 1e-6:
                s = link(nid, (b[0] + b[2]) / 2, ysc, (b[0], y0, b[2], y1), strip_root=rn)
            local(s, (b[0], y0, b[2], y1), tlist)
            return
        ym = (y0 + y1) / 2
        nodes[nid]["split"] = "y"
        for lo, hi, tl in ((y0, ym, [t for t in tlist if t[3] < ym]), (ym, y1, [t for t in tlist if t[3] >= ym])):
            if tl:
                c = link(nid, xcol[rn], (lo + hi) / 2, (b[0], lo, b[2], hi), fixed=True, spine="column")
                column(c, rn, lo, hi, tl)

    for e in [i for i, nd in list(nodes.items()) if nd.get("region_entry")]:
        rn = nodes[e]["region_entry"]
        b = box[rn]
        xc, yc = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        if region_dme:             # DIE-QC-3 opt-in: legal-site DME region tree, fed straight from the spine entry
            if EDGE_ALT:
                raise ValueError("--clock-edge-alt: the slice-spine region DME is not supported (use link_htree)")
            dn, droot, dst = dme_region_tree(site, rt[rn], rep_um=dme_rep_um, delay_rep_um=dme_delay_rep_um)
            ids = {}

            def attach(j, parent, lv):
                d = dn[j]
                kw = dict(region_root=rn, dme_root=True) if j == droot else {}
                if d.get("part_root"):
                    kw["part_root"] = d["part_root"]
                i = mk(d["x"], d["y"], parent, lv, b, **kw)
                ids[j] = i
                pa, q = (nodes[parent]["x"], nodes[parent]["y"]), (d["x"], d["y"])
                if abs(pa[0] - q[0]) > 1e-6 and abs(pa[1] - q[1]) > 1e-6:     # L route through the channels
                    best = None
                    for cn in ((q[0], pa[1]), (pa[0], q[1])):
                        r = max(leg_blocked_run(site, pa, cn), leg_blocked_run(site, cn, q))
                        if best is None or r < best[0]:
                            best = (r, cn)
                    if best[0] <= dme_route_um and best[0] < leg_blocked_run(site, pa, q):
                        nodes[i]["route"] = [list(pa), list(best[1]), list(q)]
                nodes[i]["taps"] = list(d["taps"])
                for k in d["kids"]:
                    attach(k, i, lv + 1)
            attach(droot, e, nodes[e]["level"] + 1)
            info["regions"][rn] = dict(mode="dme", box=[round(v, 3) for v in b], dme=dst,
                                       dme_root_um=[dn[droot]["x"], dn[droot]["y"]], dme_S_um=round(dn[droot]["S"], 1))
            continue
        if col[rn] is None:        # fallback: stock local tree from the bbox centre
            c = link(e, xc, yc, b, region_root=rn)
            local(c, b, rt[rn])
            info["regions"][rn] = dict(mode="local", box=[round(v, 3) for v in b])
            continue
        c = link(e, xcol[rn], yc, b, fixed=True, spine="column", region_root=rn) if abs(yc - y_s) > 1e-6 else e
        nodes[c]["region_root"] = rn
        column(c, rn, b[1], b[3], rt[rn])
        info["regions"][rn] = dict(mode="spine_column", box=[round(v, 3) for v in b], column_x_um=xcol[rn],
                                   strip_leg_um=round(abs(xcol[rn] - xc), 3), feed_leg_um=round(abs(yc - y_s), 3))
    return nodes, info


ABS_CACHE = None     # --abstract-cache DIR: finished per-type abstracts / bay-opening results taken over by input hash
KIT_WORKERS = 1     # DIE-PROTO-1 opt-in --kit-workers: per-type abstracts + STA stand-ins in a fork pool (same bytes, order kept)
_KIT_POOL = None


def _kit_pool_job(k):
    fn, args, kw = _KIT_POOL[k]
    return fn(*args, **kw)


def kit_map(calls):
    """[(fn, args, kw)] -> [fn(*args, **kw)] in order.  KIT_WORKERS > 1 runs them in a fork pool: abstract_lef and
    standin_netlist are per-type pure functions of the loaded plan, so results are identical to the serial loop
    (test_die_trial_kit_workers checks byte equality)."""
    global _KIT_POOL
    if KIT_WORKERS <= 1 or len(calls) <= 1:
        return [fn(*args, **kw) for fn, args, kw in calls]
    import multiprocessing as mp
    _KIT_POOL = list(calls)
    try:
        with mp.get_context("fork").Pool(min(KIT_WORKERS, len(calls))) as pool:
            return pool.map(_kit_pool_job, range(len(calls)), chunksize=1)
    finally:
        _KIT_POOL = None


DME_WORKERS = 1     # DIE-QC-20 opt-in --region-dme-workers: region DME trees computed in parallel (fork pool), attached in order
_DME_POOL_JOBS = None


def dme_log_on():
    """DIE-QC-63/CLK: DME progress log is default ON (stderr only; trees unchanged).  OT_CLK_DME_LOG=0 turns it off.
    The QC source kit4 ran 13 h with an empty kit.log (log was opt-in), so a slow kit could not be told from a hung one."""
    return os.environ.get("OT_CLK_DME_LOG", "1") not in ("0", "")


DME_HEARTBEAT_S = float(os.environ.get("OT_CLK_DME_HEARTBEAT_S", "60") or 60)
_DME_HB = dict(region=None, t0=0.0, last=0.0, merges=0, joins=0, detours=0, astar=0, fallbacks=0, bounded=0)


def _dme_beat(kind):
    """DIE-QC-63/CLK heartbeat: count DME work items and print one progress line per DME_HEARTBEAT_S seconds while a
    region tree is being built (log only: no value used by the tree is read or written here)"""
    hb = _DME_HB
    hb[kind] += 1
    if hb["region"] is None:
        return
    now = time.time()
    if now - hb["last"] >= DME_HEARTBEAT_S:
        hb["last"] = now
        print(f"[dme] progress region={hb['region']} sec={now - hb['t0']:.0f} merges={hb['merges']} "
              f"joins={hb['joins']} detours={hb['detours']} astar={hb['astar']} fallbacks={hb['fallbacks']} "
              f"bounded={hb['bounded']} pid={os.getpid()}",
              file=sys.stderr, flush=True)


def _dme_timed(site, tl, kw, rn=None):
    """dme_region_tree; HBM-CLKLOC-3 env OT_CLK_DME_LOG (default on since DIE-QC-63/CLK, =0 off): one stderr line
    per region start/done (name, taps, seconds) plus a heartbeat line every DME_HEARTBEAT_S seconds inside a region,
    so slow regions can be named while a kit runs (log only; the tree is unchanged)"""
    if not dme_log_on():
        with region_bound(rn):
            return dme_region_tree(site, tl, **kw)
    t0 = time.time()
    _DME_HB.update(region=rn, t0=t0, last=t0, merges=0, joins=0, detours=0, astar=0, fallbacks=0, bounded=0)
    print(f"[dme] start region={rn} taps={len(tl)} pid={os.getpid()}", file=sys.stderr, flush=True)
    try:
        with region_bound(rn):
            res = dme_region_tree(site, tl, **kw)
    finally:
        hb = dict(_DME_HB)
        _DME_HB["region"] = None
    print(f"[dme] done region={rn} taps={len(tl)} sec={time.time() - t0:.1f} merges={hb['merges']} "
          f"joins={hb['joins']} detours={hb['detours']} astar={hb['astar']} fallbacks={hb['fallbacks']} "
          f"bounded={hb['bounded']}", file=sys.stderr, flush=True)
    return res


def _dme_pool_job(k):
    site, tl, kw, rn = _DME_POOL_JOBS[k]
    return _dme_timed(site, tl, kw, rn)


def feed_edge_pol(nodes, extra_load=None):
    """CLK-TOOL-8 EDGE_ALT, the region FEED (link_fishbone/link_htree feed=True nodes; unbalanced by design, its phase
    offsets are absorbed by the count-aligned ring, so a +-1 stage parity change on a feed leg needs no rebalancing):
    top-down, every feed node below the root takes the polarity P that brings the running edge sum E (EDGE_B model:
    +b at an inverted stage output, -b at a true one; one uncancelled light stage per even leg) closest to 0.  Non-feed
    nodes stay true polarity (balanced region trees keep equal legs).  extra_load {node: loads attached later (the
    region DME root)}.  Sets nd['pol'] on inverted feed nodes; -> report dict"""
    bl, bh = EDGE_B
    kids = defaultdict(list)
    for i, nd in nodes.items():
        if nd["parent"] is not None:
            kids[nd["parent"]].append(i)

    def b(i):
        fo = len(kids[i]) + len(nodes[i]["taps"]) + int((extra_load or {}).get(i, 0))
        return bh if fo >= 2 else bl
    root = next(i for i, nd in nodes.items() if nd["parent"] is None)
    E = {root: bl - b(root)}                 # 2-stage inv2 root: inverted first stage, true root driver
    E0 = dict(E)
    order = [root]
    flipped = 0
    for i in order:
        for k in sorted(kids[i]):
            order.append(k)
            pp = node_pol(nodes[i])
            even0 = bl * (1.0 if not pp else -1.0)      # even leg: its one uncancelled light stage (output 1 - pp)
            E0[k] = E0[i] + bl - b(k)                    # inv2 reference (every node true, every leg even)
            if not nodes[k].get("feed"):
                E[k] = E[i] + (even0 if pp == 0 else 0.0) - b(k)     # true node: leg parity = pp
                continue
            c = {}
            for P in (0, 1):
                sg = 1.0 if P else -1.0
                c[P] = E[i] + (even0 if P == pp else 0.0) + sg * b(k)
            P = min((0, 1), key=lambda q: (round(abs(c[q]), 9), q))
            if P:
                nodes[k]["pol"] = 1
                flipped += 1
            E[k] = c[P]
    feed = [i for i in order if nodes[i].get("feed")]
    return dict(feed_nodes=len(feed), inverted=flipped, model=list(EDGE_B),
                feed_edge_max_inv2=round(max((abs(E0[i]) for i in feed), default=0.0), 3),
                feed_edge_max=round(max((abs(E[i]) for i in feed), default=0.0), 3))


# FABLE-DIE-QC 11-16 opt-in OT_CLK_DME_TEMPLATE=1 (per-type region clock tree): a region that is ONE partition takes the DME
# tree of the first region of the same type (same options, same per-port early values), moved by the partition transform
# (translation; y mirror for an MX / R0 pair), instead of its own embedding.  Every instance of a type then has the same
# tree topology, leg lengths and stage counts, so its tap offsets differ only by routed RC (QC S4q9c: +-129 ps between
# the 10 instances of cbn_q01 with one embedding per instance).  A copy is used only if every cell site of the moved
# tree is legal where the template's was; otherwise the region keeps its own embedding (counted in the stats).
DME_TEMPLATE = os.environ.get("OT_CLK_DME_TEMPLATE", "0") not in ("", "0")
DME_TEMPLATE_TYPES = None      # {partition: type}, set by clock_kit
# FABLE-DIE-QC-R 11-16 OT_CLK_DME_TEMPLATE=2: the template tree is embedded on the sites that are legal in EVERY instance
# (_dme_template_site), so no copy is refused for an illegal site (S4q9m comb_t: 17 regions of cbn_q00 / cbx_q10_h / cbf_q11
# kept their own tree and those three types kept a 55..69 ps instance spread while every fully copied type was under 5 ps).
DME_TEMPLATE_COMMON = os.environ.get("OT_CLK_DME_TEMPLATE", "0") == "2"
# KV-CLK-R2 11-17 opt-in OT_CLK_DME_TEMPLATE_XMIRROR=1: the template also copies onto an x-mirrored instance (MY / R180 of an
# R0 / MX template; x' = -x + dx), returned as the 4-tuple (dx, sy, cy, -1.0).  KV e7: every hg / pc type sits R0 / MX / MY /
# R180, so only the MX copy was taken and the MY / R180 pair kept its own embedding (tol up to 66 ps on kv3_pc_v1, 50 on kv3_hg).
DME_TEMPLATE_XMIRROR = os.environ.get("OT_CLK_DME_TEMPLATE_XMIRROR", "0") not in ("", "0")
# Compound PC+PHY regions retain their logical CA ID while copying repeated physical subtrees.
DME_TEMPLATE_COMPOUND = os.environ.get("OT_CLK_DME_TEMPLATE_COMPOUND", "0") not in ("", "0")


def _xf4(xf):
    """(dx, sy, cy, sx) of a template xform (3-tuple = sx +1)"""
    return (xf[0], xf[1], xf[2], xf[3] if len(xf) > 3 else 1.0)


def _dme_template_site(site, ctaps, xfs, pad=5.0):
    """SiteMap copy for a template region: a point is legal iff it is legal for the template and, moved by every copy's xf,
    legal for that copy.  parts = the template partition rect cut to every copy's own rect (moved back); forb = the keep-outs
    near the template plus every copy's keep-outs moved back.  None when a partition rect cannot be found."""
    import copy

    groups = defaultdict(list)
    for t in ctaps:
        groups[t[0]].append(t)
    if DME_TEMPLATE_COMPOUND and len(groups) > 1:
        pieces = [_dme_template_site(site, ts, xfs, pad) for ts in groups.values()]
        if any(q is None for q in pieces):
            return None
        ts = copy.copy(site)
        ts.parts = sorted({tuple(r) for q in pieces for r in q.parts})
        ts.forb = sorted({tuple(r) for q in pieces for r in q.forb})
        ts.idx = {}
        for k, r in enumerate(ts.forb):
            for i in range(int(r[0] // ts.b), int(r[2] // ts.b) + 1):
                for j in range(int(r[1] // ts.b), int(r[3] // ts.b) + 1):
                    ts.idx.setdefault((i, j), []).append(k)
        ts.__dict__.pop("_pidx", None)
        ts.__dict__.pop("_pidx_n", None)
        return ts
    if not hasattr(site, "parts") or not hasattr(site, "forb"):
        return None
    cx = sum(t[2] for t in ctaps) / len(ctaps)
    cy0 = sum(t[3] for t in ctaps) / len(ctaps)
    area = lambda r: (r[2] - r[0]) * (r[3] - r[1])
    own = lambda x, y: min((r for r in site.parts if r[0] <= x <= r[2] and r[1] <= y <= r[3]), key=area, default=None)
    near = lambda r, q: r[0] < q[2] + pad and r[2] > q[0] - pad and r[1] < q[3] + pad and r[3] > q[1] - pad
    rect = own(cx, cy0)
    if rect is None:
        return None
    rect = tuple(rect[:4])
    forb = [r for r in site.forb if near(r, rect)]
    for xf in xfs:
        dx, sy, cy, sx = _xf4(xf)
        q = own(sx * cx + dx, sy * cy0 + cy)
        if q is None:
            return None
        back = lambda r: (min(sx * (r[0] - dx), sx * (r[2] - dx)), min(sy * (r[1] - cy), sy * (r[3] - cy)),
                          max(sx * (r[0] - dx), sx * (r[2] - dx)), max(sy * (r[1] - cy), sy * (r[3] - cy)))
        b = back(q)
        rect = (max(rect[0], b[0]), max(rect[1], b[1]), min(rect[2], b[2]), min(rect[3], b[3]))
        forb += [back(r) + tuple(r[4:]) for r in site.forb if near(r, q)]
    if rect[2] <= rect[0] or rect[3] <= rect[1]:
        return None
    ts = copy.copy(site)
    ts.parts = [rect]
    ts.forb = sorted(set(forb))
    ts.idx = {}
    for k, r in enumerate(ts.forb):
        for i in range(int(r[0] // ts.b), int(r[2] // ts.b) + 1):
            for j in range(int(r[1] // ts.b), int(r[3] // ts.b) + 1):
                ts.idx.setdefault((i, j), []).append(k)
    ts.__dict__.pop("_pidx", None)
    ts.__dict__.pop("_pidx_n", None)
    return ts


def _dme_template_part_roles(taps):
    """Unique type -> partition roles of a compound region; ambiguity forbids copying."""
    if not DME_TEMPLATE_TYPES:
        return None
    parts = {t[0] for t in taps}
    roles = {DME_TEMPLATE_TYPES.get(p): p for p in parts}
    return roles if None not in roles and len(roles) == len(parts) else None


def _dme_template_tap_key(t, compound):
    return (DME_TEMPLATE_TYPES[t[0]], t[1]) if compound else t[1]


def _dme_template_xform(ctaps, itaps, tol=2e-3):
    """taps [(part, port, x, y)] of the template and of the instance -> (dx, sy, cy) with x' = x + dx, y' = sy * y + cy,
    or None when the port sets differ or the instance is not a translate / y-mirror image of the template"""
    compound = len({t[0] for t in ctaps}) > 1 or len({t[0] for t in itaps}) > 1
    if compound:
        cr, ir = _dme_template_part_roles(ctaps), _dme_template_part_roles(itaps)
        if not DME_TEMPLATE_COMPOUND or cr is None or ir is None or set(cr) != set(ir):
            return None
    c = {_dme_template_tap_key(t, compound): t for t in ctaps}
    i = {_dme_template_tap_key(t, compound): t for t in itaps}
    if set(c) != set(i) or len(c) != len(ctaps) or len(i) != len(itaps):
        return None
    k0 = sorted(c)[0]
    for sx in ((1.0, -1.0) if DME_TEMPLATE_XMIRROR else (1.0,)):
        dx = i[k0][2] - sx * c[k0][2]
        if any(abs(i[k][2] - sx * c[k][2] - dx) > tol for k in c):
            continue
        for sy in (1.0, -1.0):
            cy = i[k0][3] - sy * c[k0][3]
            if all(abs(i[k][3] - sy * c[k][3] - cy) <= tol for k in c):
                return (dx, sy, cy) if sx > 0 else (dx, sy, cy, sx)
    return None


def _dme_template_copy(site, tree, ctaps, itaps, xf):
    """the template tree (dme_region_tree result) moved by xf onto the instance taps; None if a moved cell site is illegal"""
    dn, droot, dst = tree
    dx, sy, cy, sx = _xf4(xf)
    compound = len({t[0] for t in ctaps}) > 1
    cpart, ipart = ctaps[0][0], itaps[0][0]
    if compound:
        cr, ir = _dme_template_part_roles(ctaps), _dme_template_part_roles(itaps)
        if not DME_TEMPLATE_COMPOUND or cr is None or ir is None or set(cr) != set(ir):
            return None
        pmap = {p: ir[ty] for ty, p in cr.items()}
    else:
        pmap = {cpart: ipart}
    imap = {_dme_template_tap_key(t, compound): t for t in itaps}
    mv = lambda x, y: (round(sx * x + dx, 3), round(sy * y + cy, 3))
    out = []
    for d in dn:
        q = mv(d["x"], d["y"])
        if site.legal((d["x"], d["y"])) and not site.legal(q):
            return None
        n = dict(d, x=q[0], y=q[1], kids=list(d["kids"]), taps=[imap[_dme_template_tap_key(t, compound)] for t in d["taps"]])
        if d.get("part_root") in pmap:
            n["part_root"] = pmap[d["part_root"]]
        if d.get("snakes"):
            n["snakes"] = {k: [list(mv(*pt)) for pt in v] for k, v in d["snakes"].items()}
            if any(not site.legal(tuple(pt)) for k, v in n["snakes"].items() for pt in v[1:-1]):
                return None
        out.append(n)
    st = json.loads(json.dumps(dst, default=str))
    for et in st.get("early_taps") or []:
        if isinstance(et, dict) and et.get("part") in pmap:
            et["part"] = pmap[et["part"]]
    st["template_of"] = cpart
    return out, droot, st


def attach_region_dme(nodes, site, taps, regions, rep_um=None, delay_rep_um=None, route_um=480.0, only=None, early=None,
                      snake=None, early_mode="hang", merge_only=None):
    """DIE-QC-3 opt-in (--tree-form link_htree --region-dme): hang one legal-site DME tree (dme_region_tree) under every
    LEGALIZED feed-end node that carries region_root; legs that cross a core take the L corner through the channels
    (same rule as the slice-spine form).  Runs after the site pass, so nothing it places slides afterwards."""
    rt = defaultdict(list)
    for t in taps:
        rt[regions[t[0]]].append(t)
    st = {}
    jobs = []
    lfb = collections.Counter()      # REGION-LEG-FALLBACK counts by fallback
    if EDGE_ALT and any(nd.get("feed") for nd in nodes.values()):
        # CLK-TOOL-8: feed polarities first (the DME root leg below a feed end is laid with its parity)
        dme_ends = {e: 1 for e, nd in nodes.items() if nd.get("region_root") is not None and rt.get(nd["region_root"])
                    and (only is None or nd["region_root"] in only)}
        root0 = next(i for i, nd in nodes.items() if nd["parent"] is None)
        nodes[root0]["edge_alt_feed"] = feed_edge_pol(nodes, dme_ends)
    for e in [i for i, nd in list(nodes.items()) if nd.get("region_root") is not None]:
        rn = nodes[e]["region_root"]
        if not rt.get(rn) or (only is not None and rn not in only):   # DIE-QC-4 --region-dme-only: listed regions only
            continue
        sn = bool(snake) and (snake == "all" or rn in snake)    # DIE-QC-9 --region-dme-snake: listed regions (or all)
        # DIE-QC-19 opt-in --region-dme-early-merge-only: listed regions take early_mode 'merge' (A0-entry rooting: the
        # deep core sink is a DME sink with its declared early as sink delay, so the merge point sits at the core entry
        # and the shallow glue subtree joins there); every other region keeps early_mode
        em = "merge" if (merge_only and rn in merge_only) else early_mode
        jobs.append((e, rn, sn, dict(rep_um=rep_um, delay_rep_um=delay_rep_um, early=early,
                                     **({"snake": True} if sn else {}), **({"early_mode": em} if em != "hang" else {}),
                                     **({"modes": DME_MODES_SEL} if DME_MODES_SEL else {}),
                                     **({"street": True} if (DME_STREET == "all" or (DME_STREET and rn in DME_STREET))
                                        else {}),
                                     **({"street_pair": True} if (DME_STREET_PAIR and rn in DME_STREET_PAIR) else {}),
                                     **({"split": DME_SPLIT[rn]} if (DME_SPLIT and rn in DME_SPLIT) else {}),
                                     **({"merge_parts": True} if (DME_MERGE_PARTS and rn in DME_MERGE_PARTS) else {}),
                                     **({"seam_groups": DME_SEAM_GROUPS[rn]} if (DME_SEAM_GROUPS and rn in DME_SEAM_GROUPS)
                                        else {}),
                                     **({"vgap": True} if (DME_VGAP == "all" or (DME_VGAP and rn in DME_VGAP)) else {}),
                                     **({"vgap_avoid": DME_VGAP_AVOID[rn]} if (DME_VGAP_AVOID and rn in DME_VGAP_AVOID)
                                        else {}))))
    # DIE-QC-20 opt-in DME_WORKERS > 1: dme_region_tree is a pure function of (site, region taps, options), so the region
    # trees are computed in a fork pool and attached below in the same order (same nodes / ids as the serial loop)
    global _DME_POOL_JOBS
    # FABLE-DIE-QC opt-in DME_TEMPLATE: jobs whose region is one partition of a type seen before copy that template
    tmpl = {}                # job index -> (template job index, xform)
    if DME_TEMPLATE and DME_TEMPLATE_TYPES:
        npart = defaultdict(int)
        for _pn, _rn in regions.items():
            npart[_rn] += 1
        first = {}
        for jk, (e, rn, sn, kw) in enumerate(jobs):
            pn = rt[rn][0][0]
            ty = DME_TEMPLATE_TYPES.get(pn)
            compound = npart[rn] != 1 or any(t[0] != pn for t in rt[rn])
            if ty is None:
                continue
            if compound:
                roles = _dme_template_part_roles(rt[rn])
                if not DME_TEMPLATE_COMPOUND or roles is None or len(roles) != npart[rn]:
                    continue
                ty = ("compound", tuple(sorted(roles)))
            ev = tuple(sorted((_dme_template_tap_key(t, compound), (early or {}).get((t[0], t[1])))
                              for t in rt[rn])) if isinstance(early, dict) else None
            key = (ty, ev, json.dumps({k: v for k, v in kw.items() if k != "early"}, sort_keys=True, default=str))
            if key not in first:
                first[key] = jk
                continue
            xf = _dme_template_xform(rt[jobs[first[key]][1]], rt[rn])
            if xf is not None:
                tmpl[jk] = (first[key], xf)
    own = [jk for jk in range(len(jobs)) if jk not in tmpl]
    trees = {}
    tsite = {}               # template job index -> site common to the template and its copies (DME_TEMPLATE_COMMON)
    if DME_TEMPLATE_COMMON and tmpl:
        grp = defaultdict(list)
        for jk, (cj, xf) in tmpl.items():
            grp[cj].append(xf)
        for cj, xfs in grp.items():
            ts = _dme_template_site(site, rt[jobs[cj][1]], xfs)
            if ts is not None:
                tsite[cj] = ts
    if DME_WORKERS > 1 and len(own) > 1:
        import multiprocessing as mp
        _DME_POOL_JOBS = [(tsite.get(jk, site), rt[jobs[jk][1]], jobs[jk][3], jobs[jk][1]) for jk in own]
        try:
            with mp.get_context("fork").Pool(min(DME_WORKERS, len(own))) as pool:
                # DIE-QC-63/CLK: imap (ordered, chunksize 1) = the same list as pool.map, with one line per collected tree
                t0 = time.time()
                for k, tr in enumerate(pool.imap(_dme_pool_job, range(len(own)), chunksize=1)):
                    trees[own[k]] = tr
                    if dme_log_on():
                        print(f"[dme] collected {len(trees)}/{len(own)} sec={time.time() - t0:.0f}",
                              file=sys.stderr, flush=True)
        finally:
            _DME_POOL_JOBS = None
    tstat = dict(copied=0, illegal=0)
    for jk, (e, rn, sn, kw) in enumerate(jobs):
        if jk in tmpl and jk not in trees:
            cj, xf = tmpl[jk]
            if cj not in trees:
                trees[cj] = _dme_timed(tsite.get(cj, site), rt[jobs[cj][1]], jobs[cj][3], jobs[cj][1])
            cp = _dme_template_copy(site, trees[cj], rt[jobs[cj][1]], rt[rn], xf)
            if cp is None:
                tstat["illegal"] += 1
            else:
                tstat["copied"] += 1
                trees[jk] = cp
        if jk not in trees:
            trees[jk] = _dme_timed(tsite.get(jk, site), rt[rn], kw, rn)
        dn, droot, dst = trees[jk]

        def attach(j, parent, snake_pts=None):
            d = dn[j]
            i = len(nodes)
            nodes[i] = dict(id=i, x=round(d["x"], 3), y=round(d["y"], 3), parent=parent, level=nodes[parent]["level"] + 1,
                            kids=[], taps=list(d["taps"]), region=list(nodes[e].get("region_box", nodes[e]["region"])),
                            dme=rn, **({"part_root": d["part_root"]} if d.get("part_root") else {}),
                            **({"pol": int(d["P"])} if EDGE_ALT else {}))
            nodes[i]["req_xy"] = [nodes[i]["x"], nodes[i]["y"]]
            nodes[parent]["kids"].append(i)
            pa, q = (nodes[parent]["x"], nodes[parent]["y"]), (nodes[i]["x"], nodes[i]["y"])
            if DME_ACTUAL_MAX_UM is not None and delay_rep_um:
                # DIE-QC-52: an EMPTY snake (the deeper-root fallback in dme_region_tree: "no elongated chain beats
                # one plain stage", priced as leg_ps(0.0)) is the plain leg, not a 1-stage explicit chain; under inv2
                # the explicit [pa, q] chain had odd parity and aborted gen52 after 3.6 h ("odd inverter parity")
                with leg_parity(node_pol(nodes[i]) ^ node_pol(nodes[parent])):
                    pl, snake_pts, fb = region_leg(site, pa, q, delay_rep_um, snake_pts, rn)
                nodes[i]["physical_leg"] = pl
                if fb:
                    nodes[i]["leg_fallback"] = fb
                    lfb[fb] += 1
            if snake_pts:       # DIE-QC-9: elongated leg = explicit legal buffer chain (tree_netlist places it as is)
                nodes[i]["snake"] = [list(x) for x in snake_pts]
            elif abs(pa[0] - q[0]) > 1e-6 and abs(pa[1] - q[1]) > 1e-6:
                best = None
                for cn in ((q[0], pa[1]), (pa[0], q[1])):
                    r = max(leg_blocked_run(site, pa, cn), leg_blocked_run(site, cn, q))
                    if best is None or r < best[0]:
                        best = (r, cn)
                if best[0] <= route_um and best[0] < leg_blocked_run(site, pa, q):
                    nodes[i]["route"] = [list(pa), list(best[1]), list(q)]
            for k in d["kids"]:
                attach(k, i, (d.get("snakes") or {}).get(k))
        with region_bound(rn):
            attach(droot, e)
        st[rn] = dict(merges=dst.get("merges"), imbalanced=dst.get("imbalanced"), spread=dst.get("spread_um"),
                      **({"early_taps": dst["early_taps"]} if dst.get("early_taps") else {}),
                      **({k: dst[k] for k in ("snakes", "snake_wire_um", "snake_buffers")} if sn else {}),
                      **({k: dst[k] for k in ("snake_max_leg_um", "snake_legs_over_cap", "snake_cap_rebuilt") if k in dst}
                         if sn else {}),
                      **({"template_of": dst["template_of"]} if dst.get("template_of") else {}))
    if lfb:
        print(f"REGION-LEG-FALLBACK {sum(lfb.values())} region DME legs had no legal chain as laid and took a fallback "
              f"{dict(lfb)}", file=sys.stderr, flush=True)
    if DME_TEMPLATE and DME_TEMPLATE_TYPES and dme_log_on():
        print(f"[dme] template: {tstat['copied']} regions copied, {tstat['illegal']} kept their own tree (illegal site), "
              f"{len(jobs) - len(tmpl)} embedded", file=sys.stderr, flush=True)
    return st


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ------------------------------------------------------------------ DIE-QC-3 opt-in: legal-site DME region trees (bug ii)
def _split_cut(pts, mode="gap"):
    """binary cut of a point list -> (left idx, right idx).  mode 'gap': the cut at any coordinate gap (either axis,
    >= 1/4 of the points each side) with the least sum of the two bboxes' half-perimeters; 'median': equal halves on
    the axis with the least half-perimeter sum."""
    n = len(pts)
    best = None
    for ax in (0, 1):
        order = sorted(range(n), key=lambda i: (pts[i][ax], pts[i][1 - ax]))
        if mode == "median":
            ks = [(n + 1) // 2]
        else:
            lo_n = max(1, n // 4)
            ks = [k for k in range(lo_n, n - lo_n + 1) if 0 < k < n and pts[order[k - 1]][ax] != pts[order[k]][ax]]
        for k in ks:
            a, b = [pts[i] for i in order[:k]], [pts[i] for i in order[k:]]
            hp = sum(max(p[0] for p in g) - min(p[0] for p in g) + max(p[1] for p in g) - min(p[1] for p in g)
                     for g in (a, b))
            if best is None or hp < best[0] - 1e-9:
                best = (hp, order[:k], order[k:])
    if best is None:            # all points equal: split by count
        order = list(range(n))
        return order[:n // 2], order[n // 2:]
    return best[1], best[2]


def _street_cut(pts, gap_um=None):
    """HBM-CLKLOC-4 street (fishbone) topology cut -> (left idx, right idx).  x-clusters split by a gap > gap_um are
    streets; with >= 2 streets the cut is the street boundary that halves the point count best (ties: the wider gap),
    so streets are never split and the upper merges run across the streets (spine); inside one street the cut is the
    y median (rib: a balanced 1-D tree along the street)."""
    g = DME_STREET_GAP_UM if gap_um is None else gap_um
    n = len(pts)
    order = sorted(range(n), key=lambda i: (pts[i][0], pts[i][1]))
    cuts = [k for k in range(1, n) if pts[order[k]][0] - pts[order[k - 1]][0] > g]
    if cuts:
        k = min(cuts, key=lambda k: (abs(2 * k - n), -(pts[order[k]][0] - pts[order[k - 1]][0]), k))
        return order[:k], order[k:]
    order = sorted(range(n), key=lambda i: (pts[i][1], pts[i][0]))
    k = (n + 1) // 2
    return order[:k], order[k:]


def _leg_detours(site, a, b, rep_um):
    """True if tree_netlist would re-route the leg a -> b on a legal detour (its straight placement leaves a span >
    DETOUR_SPAN_X x rep_um and runs > rep_um through forbidden rects): the detour adds wire DME did not price."""
    L = _man(a, b)
    if L <= 2 * rep_um or not hasattr(site, "hits"):
        return False
    if leg_blocked_run(site, a, b) <= rep_um:
        return False
    nrep = max(0, int(math.ceil(L / rep_um)) - 1)
    return straight_leg_span(site, dict(x=a[0], y=a[1]), dict(x=b[0], y=b[1]), nrep) > DETOUR_SPAN_X * rep_um


def merge_point(site, c1, s1, c2, s2, radius_um=800.0, step=1.08, extra_wire_w=0.1, pool_n=400, rep_um=None):
    """DME merge on legal sites: the legal point q minimising |(|q-c1| + s1) - (|q-c2| + s2)| + extra_wire_w x (added
    wire over |c1-c2|) + 0.01 x |q - ideal|.  Candidates: the zero-skew locus scanned on rows/columns through the ideal
    point within radius_um (points outside the kids' bbox = elongated merge, standard DME detour wiring) + the first
    legal point on each axis ray from the ideal point.  ideal = the zero-skew point on the kids' shortest path (or the
    later kid when |s1 - s2| > |c1 - c2|).  -> (q, imbalance_um, extra_wire_um)"""
    md = _man
    D_ = md(c1, c2)
    dl = s2 - s1
    # ideal: on the shortest path c1 -> c2 at distance t from c1 with t + s1 = D - t + s2
    t = min(max((D_ + dl) / 2, 0.0), D_)
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    if D_ > 0:
        fx = min(t, abs(dx))          # x first, then y (any monotone path: pick the L through the bbox centre side)
        ideal = (c1[0] + math.copysign(fx, dx), c1[1] + math.copysign(t - fx, dy))
    else:
        ideal = c1
    cand = []
    nst = int(radius_um / step)
    for k in range(-nst, nst + 1):
        for ax in (0, 1):
            o = 1 - ax
            q = [0.0, 0.0]
            q[o] = ideal[o] + k * step
            h = dl - (abs(q[o] - c1[o]) - abs(q[o] - c2[o]))
            a, b = c1[ax], c2[ax]
            if abs(a - b) < 1e-9:
                continue
            v = (h + a + b) / 2 if a < b else (a + b - h) / 2
            if min(a, b) - 1e-9 <= v <= max(a, b) + 1e-9:
                q[ax] = v
                cand.append((md(q, ideal), round(q[0], 3), round(q[1], 3)))
    pool = [(x, y) for _, x, y in sorted(cand)[:pool_n]] + [ideal, c1, c2]
    for ddx, ddy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for j in range(1, nst + 1):
            q = (round(ideal[0] + ddx * j * step, 3), round(ideal[1] + ddy * j * step, 3))
            if 0 <= q[0] <= site.W and 0 <= q[1] <= site.H and site.legal(q):
                pool.append(q)
                break

    def cost(q):
        return (abs(md(q, c1) + s1 - md(q, c2) - s2) + extra_wire_w * (md(q, c1) + md(q, c2) - D_)
                + 0.01 * md(q, ideal))
    ok = [q for q in pool if 0 <= q[0] <= site.W and 0 <= q[1] <= site.H and site.legal(q)]
    if not ok:
        ok = [site.nearest(ideal)]
    q = min(ok, key=cost)
    return q, abs(md(q, c1) + s1 - md(q, c2) - s2), md(q, c1) + md(q, c2) - D_


def leg_len(site, a, b, rep_um):
    """routed length of the tree leg a -> b as tree_netlist builds it: Manhattan, or the legal-detour polyline when
    the straight placement would leave an unrepeatable span over a core (_leg_detours)."""
    if rep_um and _leg_detours(site, a, b, rep_um):
        poly = legal_detour(site, a, b)
        if poly is not None:
            return polyline_points(poly, [])[1]
    return _man(a, b)


def merge_point_routed(site, c1, s1, c2, s2, radius_um=800.0, step=1.08, extra_wire_w=0.1, rep_um=None, iters=3):
    """merge_point with the netlist's legal detours priced: a leg that tree_netlist will detour adds its extra length
    to that kid's depth and the zero-skew point is solved again (<= iters times).  -> (q, imbalance, extra, la, lb)"""
    e1 = e2 = 0.0
    for _ in range(iters):
        q, _, _ = merge_point(site, c1, s1 + e1, c2, s2 + e2, radius_um, step, extra_wire_w)
        la, lb = leg_len(site, q, c1, rep_um), leg_len(site, q, c2, rep_um)
        n1, n2 = la - _man(q, c1), lb - _man(q, c2)
        if abs(n1 - e1) < 1.0 and abs(n2 - e2) < 1.0:
            break
        e1, e2 = n1, n2
    return q, abs(la + s1 - lb - s2), la + lb - _man(c1, c2), la, lb


DME_MODES = ("gap", "median", "greedy")
DME_PHYS_TOPK = None  # HBM-CLKLOC-1 opt-in --region-dme-physical-topk K: physical (A*) pricing only on the K best
#   Manhattan-priced merge / snake candidates; the chosen leg is still priced AND emitted on its physical chain
DME_MODES_SEL = None  # HBM-CLKLOC-1 opt-in --region-dme-modes: embed only these topology modes per partition (default all)
# BUFx24 stage on a 1x M8/M9 leg, d = d0 + k1 L + k2 L^2 (ps, um): OpenSTA fit on 1x ladders (DIE-QC-3 cal1x, resid <= 4 ps)
STAGE_1X_TT = (20.8281, 0.013984, 0.00033554)
# DIE-QC-21 opt-in --region-dme-stage-cal FILE: a stage model calibrated on ROUTED legs of the actual clock cell replaces
# STAGE_1X_TT in the DME delay model (leg_ps / chain_ps / snake_leg / merge_point_delay), adds a per-extra-fanout term
# at every binary merge node (its cell drives two legs: QC trial13b inv2 +10.9 ps TT, unmodelled before, so branchy glue
# subtrees arrived later than modelled and merge-mode core taps came ~50 ps late), and prices the tap leg with the fitted
# wire coefficients.  Default None = the uncalibrated model (byte-identical trees).
DME_FANOUT_PS = 0.0
TAP_WIRE_CAL = None


def load_stage_cal(path):
    """--region-dme-stage-cal: JSON {"leg": [d0, k1, k2, kf], "tap": [k1, k2]} (TT ps; um) -> sets the DME model globals"""
    global STAGE_1X_TT, DME_FANOUT_PS, TAP_WIRE_CAL
    c = json.loads(Path(path).read_text())
    d0, k1, k2, kf = (float(x) for x in c["leg"])
    STAGE_1X_TT = (d0, k1, k2)
    DME_FANOUT_PS = kf
    TAP_WIRE_CAL = tuple(float(x) for x in c["tap"])
    return c


def leg_ps(L, rep_um):
    """delay of a buffered leg of length L (um): n = ceil(L / rep_um) equal stages (n - 1 repeaters + the child node
    buffer), as tree_netlist places them"""
    n = max(1, int(math.ceil(L / rep_um - 1e-9)))
    if EVEN_LEGS and n % 2 != _LEG_PAR:
        n += 1
    d0, k1, k2 = STAGE_1X_TT
    return n * d0 + k1 * L + k2 * L * L / n


def tap_wire_ps(d_um):
    """DIE-QC-9 (with --region-dme-snake): delay of the unbuffered tap leg from the leaf driver to a core pin d um away
    (often inside the core outline: QC vmr pins sit ~100 um in), wire part of STAGE_1X_TT only.  The DIE-QC-3/8 delay
    DME priced this leg as d (um read as ps): ~100 model ps too late for an in-core pin, so the tree delivered those pins
    ~150 ps TT early (trial6/7 measured).  Kept behind the opt-in so trial6 stays reproducible."""
    _, k1, k2 = STAGE_1X_TT
    if TAP_WIRE_CAL is not None:    # DIE-QC-21 --region-dme-stage-cal: fitted routed tap-leg wire
        k1, k2 = TAP_WIRE_CAL
    return k1 * d_um + k2 * d_um * d_um


def leaf_sink_ps(d_um, delay_rep_um, priced, early_merge):
    """DME leaf sink delay of a tap leg d um long.  Delay mode (delay_rep_um) with snake / actual-max, or with merge-mode
    early sinks (DIE-CORETAP-1119 / FABLE-PD-KV-0845): tap_wire_ps (model ps), so a ps sink offset adds to ps.  The
    historical form (d um read as ps) is kept only for delay trees without early sinks, snake or actual-max (byte-
    reproducible stock trees); with merge early it made KV in-core pc pins (136.6 / 47.4 um) look 137 / 47 ps slow and
    the tree delivered 1.83 x planned + 85 ps."""
    if delay_rep_um and (priced or early_merge):
        return tap_wire_ps(d_um)
    return d_um


def chain_ps(pts):
    """delay (model ps) of a leg whose buffers sit at pts[1:] (pts[0] = driver): one STAGE_1X_TT stage per consecutive
    pair, stage length = Manhattan between the two buffers (what the router connects).  leg_ps is the even-split case."""
    if CHAIN_HOP_MAX_UM is not None and any(_man(a, b) > CHAIN_HOP_MAX_UM + 1e-6 for a, b in zip(pts, pts[1:])):
        return float("inf")
    d0, k1, k2 = STAGE_1X_TT
    s = 0.0
    for a, b in zip(pts, pts[1:]):
        L = _man(a, b)
        s += d0 + k1 * L + k2 * L * L
    return s


DME_SEAM_GROUPS = None   # HEAD-94 opt-in --region-dme-seam-groups FILE.json: {region: [[part/port, part/port, ...], ...]}
DME_MERGE_PARTS = None   # HEAD-94 opt-in --region-dme-merge-parts REGIONS: {region}; one DME tree over all its partitions
DME_ACTUAL_MAX_UM = None  # opt-in: one legal physical chain drives both DME cost and emitted buffers
# HEAD-LEP0N-BAL opt-in --region-dme-actual-max-region REG:UM[,REG:UM] (with --region-dme-actual-max): the listed regions
# build, price and emit their physical DME legs with stage bound UM instead of the die-wide bound.  Reason (HEAD FREG
# die-proto 11-12): the stage model is fitted on <= ~150 um legs; a 300 um stage (repeaters snapped off a hard-core column)
# routes +17..+31 ps slower than the model, so a region with long core crossings balances on the model and spreads on the
# routed clock (lep0N 37 ps model vs 160 ps routed).  A tighter bound makes those crossings channel detours with stages
# inside the fitted range.  Regions not listed are byte-identical (the cache key carries the bound).
DME_ACTUAL_MAX_REGION = None    # {region: um}
_REGION_BOUND = None            # bound of the region being built (set by region_bound)


class region_bound:
    """context: physical legs built inside use the --region-dme-actual-max-region bound of region rn, if listed"""
    def __init__(self, rn):
        self.v = (DME_ACTUAL_MAX_REGION or {}).get(rn)

    def __enter__(self):
        global _REGION_BOUND
        self.old, _REGION_BOUND = _REGION_BOUND, (self.v if self.v is not None else _REGION_BOUND)
        return self

    def __exit__(self, *exc):
        global _REGION_BOUND
        _REGION_BOUND = self.old
        return False


def parse_region_um(spec):
    """'REG:UM[,REG:UM]' -> {REG: float(UM)} (finite, positive)"""
    out = {}
    for item in (spec or "").split(","):
        if not item.strip():
            continue
        rn, _, v = item.strip().rpartition(":")
        if not rn:
            raise ValueError(f"--region-dme-actual-max-region item {item!r}: REG:UM")
        um = float(v)
        if not math.isfinite(um) or um <= 0:
            raise ValueError(f"--region-dme-actual-max-region {rn}: bound must be finite and positive")
        out[rn] = um
    return out


def region_leg(site, pa, q, rep_um, snake_pts, region):
    """REGION-LEG-FALLBACK (HEAD-TILE-R4 11-29): one region DME leg -> (physical_leg, snake points kept, fallback or None).
    The leg is laid as the DME placed it (its snake, else the plain leg).  If that has no legal chain (HEAD hd_tile under
    the pocket carve keepouts: "no legal channel detour", clk_dme5 died after 52 min), the leg retries as the plain leg
    (the snake is dropped, so the leg is early by the snake delay and reach_balance re-pads it), then through each legal L
    corner.  Only when every form fails does it raise, naming the region and both ends."""
    pa, q = tuple(pa), tuple(q)
    try:
        return physical_leg(site, pa, q, rep_um, [pa] + list(snake_pts) + [q] if snake_pts else None), snake_pts, None
    except ValueError as exc:
        first = exc
    tries = [("plain", None)] if snake_pts else []
    if abs(pa[0] - q[0]) > 1e-6 and abs(pa[1] - q[1]) > 1e-6:
        tries += [("corner", [pa, cn, q]) for cn in ((q[0], pa[1]), (pa[0], q[1])) if site.legal(cn)]
    for how, pts in tries:
        try:
            return physical_leg(site, pa, q, rep_um, pts), None, how
        except ValueError:
            pass
    raise ValueError(f"{first.args[0] if first.args else first}: region {region} leg ({pa[0]:.3f}, {pa[1]:.3f}) -> "
                     f"({q[0]:.3f}, {q[1]:.3f}), {_man(pa, q):.1f} um" + (f", snake {len(snake_pts)} pts" if snake_pts else "")
                     + f"; fallbacks {[h for h, _ in tries] or 'none'} failed")


def physical_leg(site, a, b, rep_um, points=None):
    """Immutable physical leg: exact legal repeater chain, stage count and fitted delay.
    Reach repairs are derived from actual snapped geometry, with paired insertions
    on inv2 legs. The same returned chain is stored on the node and emitted intact.
    """
    a, b = tuple(a), tuple(b)
    bound = float(_REGION_BOUND if _REGION_BOUND is not None else DME_ACTUAL_MAX_UM)
    if not math.isfinite(bound) or bound <= 0:
        raise ValueError("DME actual reach bound must be finite and positive")
    key = (a, b, float(rep_um), bool(EVEN_LEGS) if not _LEG_PAR else ("par", 1), bound, tuple(STAGE_1X_TT),
           tuple(tuple(q) for q in points) if points is not None else None)
    cache = getattr(site, "_physical_leg_cache", None)
    if cache is None:
        cache = site._physical_leg_cache = {}
    if key in cache:
        hit = cache[key]
        if isinstance(hit, ValueError):     # HBM-CLKLOC-3 negative cache: the same leg failed before
            raise ValueError(*hit.args)
        return hit
    try:
        result = _physical_leg_build(site, a, b, rep_um, points, bound)
    except ValueError as exc:
        cache[key] = exc
        raise
    cache[key] = result
    return result


def _physical_leg_build(site, a, b, rep_um, points, bound):
    """physical_leg body (uncached)"""
    if points is None:
        L = _man(a, b)
        n = max(1, int(math.ceil(L / rep_um - 1e-9)))
        if EVEN_LEGS and n % 2 != _LEG_PAR:
            n += 1
        axis = "x" if abs(a[0]-b[0]) >= abs(a[1]-b[1]) else "y"
        pts = [a] + [round_legal(site, site.nearest((a[0]+(b[0]-a[0])*j/n,
                                                  a[1]+(b[1]-a[1])*j/n), axis)) for j in range(1,n)] + [b]
    else:
        pts = [tuple(q) for q in points]
        if not pts or _man(pts[0], a) > 1e-6 or _man(pts[-1], b) > 1e-6:
            raise ValueError("physical leg endpoint mismatch")
    chain = [pts[0]]
    repairs = []
    for aa, bb in zip(pts, pts[1:]):
        if _man(aa, bb) <= bound + 1e-6:
            chain.append(bb)
            continue
        poly = legal_detour(site, aa, bb)
        if poly is None:
            raise ValueError("no legal channel detour for physical clock leg")
        length = polyline_points(poly, [])[1]
        # Adding an even number of inverters preserves the leg polarity. The
        # geometry sets the initial count; finer sampling handles grid corners.
        step = 2 if EVEN_LEGS else 1
        nadd = max(step, int(math.ceil(length/bound))-1)
        nadd += (-nadd) % step
        solution = None
        # A stage at each 5.4-um routing-grid point is the finite geometry limit.
        maxadd = max(nadd, int(math.ceil(length/5.4))+step)
        for count in range(nadd, maxadd+1, step):
            raw, _ = polyline_points(poly, [(j+1)/(count+1) for j in range(count)])
            placed = []
            for q in raw:
                q = (round(round(q[0]/0.054)*0.054, 6), round(round(q[1]/0.54)*0.54, 6))
                candidates = [(round(q[0]+dx*0.054,6), round(q[1]+dy*0.54,6))
                              for dy in (0,1,-1,2,-2) for dx in (0,1,-1,2,-2,3,-3)]
                occupied = pts + chain + placed
                z = next((z for z in candidates if site.legal(z) and not any(
                    abs(z[0]-r[0]) < 2.16 and abs(z[1]-r[1]) < .269 for r in occupied)), None)
                if z is None:
                    break
                placed.append(z)
            if len(placed) != count:
                continue
            actual = [aa] + placed + [bb]
            if max(_man(x,y) for x,y in zip(actual,actual[1:])) <= bound + 1e-6:
                solution = placed
                break
        if solution is None:
            raise ValueError("no reachable legal clock chain on channel detour")
        repairs.append(dict(old_um=_man(aa,bb), added=len(solution), poly=tuple(poly)))
        chain += solution + [bb]
    if EVEN_LEGS and (len(chain)-1) % 2 != _LEG_PAR:
        raise ValueError("physical clock chain has odd inverter parity")
    if any(not site.legal(q) for q in chain):
        raise ValueError("physical clock chain contains illegal site")
    result = dict(chain=tuple(chain), stages=len(chain)-1, delay_ps=chain_ps(chain),
                  wire_um=sum(_man(x,y) for x,y in zip(chain,chain[1:])), repairs=tuple(repairs))
    return result


def physical_pack(site, place, max_displacement=8.64, pinned=()):
    """Prebuild native-body home allocation (the existing clock_body_bays recipe).
    All homes are fixed before final leg costs and placement are published.
    No later placement overlay may move these cells.
    pinned (C-DIECLOCK-TRUNK-UNPINNED): instance names whose current xy is their home (a pinned trunk node of the tree of
    record): each one whose xy is on the body grid, legal and clear of the pinned homes reserved before it keeps that xy exactly, reserved
    before every other cell packs; a pinned cell that cannot keep its xy packs as usual (the TRUNK-PIN assert reports it).
    """
    W,H = ISLAND_CELL_UM
    occ = defaultdict(list)
    B = 8.64
    def buckets(q):
        for i in range(math.floor(q[0]/B),math.floor((q[0]+W-1e-8)/B)+1):
            for j in range(math.floor(q[1]/B),math.floor((q[1]+H-1e-8)/B)+1):
                yield i,j
    def clear(q):
        return site.legal(q) and not any(abs(q[0]-p[0]) < W-1e-8 and abs(q[1]-p[1]) < H-1e-8
                                        for b in buckets(q) for p in occ[b])
    shifts = sorted([(31*i,j) for i in range(-5,6) for j in range(-16,17)],
                    key=lambda d:(abs(d[0]*.054)+abs(d[1]*.54),abs(d[1]),d))
    fixed = {}
    pin = set(pinned or ())
    on_grid = lambda q: abs(q[0]/.054-round(q[0]/.054)) < 1e-6 and abs(q[1]/.54-round(q[1]/.54)) < 1e-6
    for name,x,y in place:
        if name in pin and on_grid((x,y)) and clear((x,y)):
            fixed[name] = (x,y)
            for b in buckets((x,y)):
                occ[b].append((x,y))
    result = []
    for name,x,y in place:
        if name in fixed:
            result.append((name,*fixed[name]))
            continue
        anchor = round_legal(site,(x,y))
        home = None
        for dx,dy in shifts:
            q = (round(anchor[0]+dx*.054,6),round(anchor[1]+dy*.54,6))
            if _man(q,(x,y)) <= max_displacement+1e-6 and clear(q):
                home = q
                break
        if home is None:
            raise ValueError(f"no native clock body bay within {max_displacement} um of {name}")
        for b in buckets(home):
            occ[b].append(home)
        result.append((name,*home))
    return result


def placed_leg_ps(site, a, b, rep_um):
    return physical_leg(site,round_legal(site,a),round_legal(site,b),rep_um)["delay_ps"] \
        if DME_ACTUAL_MAX_UM is not None else leg_ps(_man(a,b),rep_um)


def _snake_pts(pa, q, u, h, rep_um, shape="dogleg"):
    """elongated leg pa -> q, pushed h um outside the pa/q bounding box along axis direction u (adds 2h of wire):
    'dogleg' = one turning buffer w at the bbox mid-edge + h u (waypoints pa, w, q: >= 1 extra stage);
    'hairpin' = waypoints pa, pa + h u, q + h u, q (>= 2 extra stages).  Every waypoint is a buffer (the router
    joins buffers by Manhattan wire, so the turn must be a buffer) and each piece gets ceil(len / rep_um) equal stages."""
    if shape == "dogleg":
        m = [(pa[0] + q[0]) / 2, (pa[1] + q[1]) / 2]
        for ax in (0, 1):
            if u[ax]:
                m[ax] = (max(pa[ax], q[ax]) if u[ax] > 0 else min(pa[ax], q[ax])) + u[ax] * h
        w = [pa, tuple(m), q]
    else:
        w = [pa, (pa[0] + u[0] * h, pa[1] + u[1] * h), (q[0] + u[0] * h, q[1] + u[1] * h), q]
    pts = [pa]
    for a, b in zip(w, w[1:]):
        L = _man(a, b)
        if L < 1e-6:
            continue
        n = max(1, int(math.ceil(L / rep_um - 1e-9)))
        path = [a, (b[0], a[1]), b]
        p, _ = polyline_points(path, [j / n for j in range(1, n + 1)])
        pts += [tuple(x) for x in p]
    return pts


def snake_leg(site, pa, q, target_ps, rep_um, h_max=3000.0, step=1.08, plain_ps=None):
    """DIE-QC-9 opt-in (--region-dme-snake, COORD 10-28 ruling: standard zero-skew DME wire elongation, plan-computed,
    part of the tree): the buffer chain pa -> q whose chain_ps is closest to target_ps (> leg_ps of the plain leg).
    Shapes (_snake_pts) dogleg / hairpin x the 4 axis directions; h by bisection on the ideal chain, then a local
    scan with every buffer snapped to the nearest LEGAL site and the delay re-priced on the snapped chain (honest: the
    reported delay is that of the placed buffers).  Kept only if it beats the plain leg.  Ties: least snap distance,
    then least wire.  -> (repeater points [excluding pa and q], chain ps, added wire um over the plain leg) or None"""
    L0 = _man(pa, q)
    plain = placed_leg_ps(site, pa, q, rep_um) if plain_ps is None else plain_ps
    best = None
    cand = []
    for shape in ("dogleg", "hairpin"):
        for u in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            lo, hi = 0.0, h_max
            if chain_ps(_snake_pts(pa, q, u, hi, rep_um, shape)) < target_ps:
                continue
            for _ in range(40):
                m = (lo + hi) / 2
                if chain_ps(_snake_pts(pa, q, u, m, rep_um, shape)) < target_ps:
                    lo = m
                else:
                    hi = m
            for k in range(-6, 7):
                h = max(0.0, hi + k * step)
                raw = _snake_pts(pa, q, u, h, rep_um, shape)
                if not all(0 <= x <= site.W and 0 <= y <= site.H for x, y in raw):
                    continue
                pts, snap = [pa], 0.0
                try:
                    for x in raw[1:-1]:
                        y = x if site.legal(x) else site.nearest(x)
                        y = round_legal(site, y)
                        snap += _man(x, y)
                        pts.append(y)
                except ValueError:
                    # An optional snake may enter a continuous legal sliver with no native row site.
                    # Reject this candidate just as physical_leg below rejects an unplaceable chain.
                    continue
                pts.append(q)
                if EVEN_LEGS and (len(pts) - 1) % 2 != _LEG_PAR:
                    continue            # inv2: odd stage count would flip polarity (EDGE_ALT: the leg's parity)
                if snake_leaves_vgap(pa, q, pts):
                    continue            # HBM-CLKLOC-5: a gap-column rib snake stays inside the PG-free gaps
                if DME_ACTUAL_MAX_UM is not None and DME_PHYS_TOPK:
                    cand.append(((round(abs(chain_ps(pts) - target_ps), 1), round(snap, 1)), pts))
                    continue
                if DME_ACTUAL_MAX_UM is not None:
                    try:
                        placed = physical_leg(site, pa, q, rep_um, pts)
                    except ValueError:
                        continue
                    pts = list(placed["chain"])
                    if snake_leaves_vgap(pa, q, pts):
                        continue
                ps = chain_ps(pts)
                wire = sum(_man(a, b) for a, b in zip(pts, pts[1:]))
                key = (round(abs(ps - target_ps), 1), round(snap, 1), wire)
                if best is None or key < best[0]:
                    best = (key, pts[1:-1], ps, wire - L0)
    for _, pts in sorted(cand, key=lambda c: c[0])[:DME_PHYS_TOPK or 0]:
        try:
            placed = physical_leg(site, pa, q, rep_um, pts)
        except ValueError:
            continue
        pts = list(placed["chain"])
        if snake_leaves_vgap(pa, q, pts):
            continue                    # HBM-CLKLOC-5: gap-column rib snake stays inside the PG-free gaps
        ps = chain_ps(pts)
        wire = sum(_man(a, b) for a, b in zip(pts, pts[1:]))
        key = (round(abs(ps - target_ps), 1), 0.0, wire)
        if best is None or key < best[0]:
            best = (key, pts[1:-1], ps, wire - L0)
    if best is None or abs(best[2] - target_ps) >= abs(plain - target_ps):
        return None
    return best[1], best[2], best[3]


def _par_leg_ps(site, a, b, rep_um, par):
    """placed_leg_ps of a leg with inverter-count parity par (CLK-TOOL-8 EDGE_ALT; par 0 = the default rule)"""
    with leg_parity(par):
        return placed_leg_ps(site, a, b, rep_um)


def merge_point_delay(site, c1, s1, c2, s2, rep_um, radius_um=800.0, step=1.08, extra_ps_um=0.03, par1=0, par2=0):
    """delay-aware DME merge (opt-in --region-dme delay): s1/s2 are subtree delays (ps); candidates = the length-locus
    pool of merge_point (depths converted at the repeated-line ps/um) + every legal point on the kids' shortest L path;
    the legal point with the least |leg_ps(L1) + s1 - leg_ps(L2) - s2| + extra_ps_um x added wire wins (stage counts
    priced: a short leg still costs a whole stage).  -> (q, imbalance_ps, extra_um)"""
    md = _man
    a = leg_ps(rep_um, rep_um) / rep_um
    pool = []
    q0, _, _ = merge_point(site, c1, s1 / a, c2, s2 / a, radius_um, step, 0.1)
    pool.append(q0)
    D_ = md(c1, c2)
    for path in ([c1, (c2[0], c1[1]), c2], [c1, (c1[0], c2[1]), c2]):
        n = int(D_ / (4 * step)) + 1
        for j in range(n + 1):
            pt, _ = polyline_points(path, [j / n]) if D_ > 0 else ([c1], 0)
            q = (round(pt[0][0], 3), round(pt[0][1], 3))
            if 0 <= q[0] <= site.W and 0 <= q[1] <= site.H and site.legal(q):
                pool.append(q)
    for dx in (-2, -1, 1, 2):          # around the length solution
        for dy in (-2, -1, 1, 2):
            q = (round(q0[0] + dx * 4 * step, 3), round(q0[1] + dy * 4 * step, 3))
            if 0 <= q[0] <= site.W and 0 <= q[1] <= site.H and site.legal(q):
                pool.append(q)

    if DME_ACTUAL_MAX_UM is not None and DME_PHYS_TOPK:
        def fast(q):
            return (abs(leg_ps(md(q, c1), rep_um) + s1 - leg_ps(md(q, c2), rep_um) - s2)
                    + extra_ps_um * (md(q, c1) + md(q, c2) - D_))
        pool = sorted(dict.fromkeys(pool), key=fast)
        pool, rest = pool[:DME_PHYS_TOPK], pool[DME_PHYS_TOPK:]
    else:
        rest = []

    def cost(q):
        try:
            return (abs(_par_leg_ps(site, q, c1, rep_um, par1) + s1 - _par_leg_ps(site, q, c2, rep_um, par2) - s2)
                    + extra_ps_um * (md(q, c1) + md(q, c2) - D_))
        except ValueError:
            if DME_ACTUAL_MAX_UM is None:
                raise
            return float("inf")
    q = min(pool, key=cost)
    if not math.isfinite(cost(q)) and rest and DME_PHYS_FALLBACK_CHUNK:
        # HBM-CLKLOC-5 opt-in --region-dme-physical-fallback K: price the rest in fast order, K at a time, and stop at
        # the first chunk with a reachable candidate (C10e: walled street merges priced the whole pool with an A*
        # detour per candidate on every join_down step -> T011/T018 street DME > 60 min)
        for j in range(0, len(rest), DME_PHYS_FALLBACK_CHUNK):
            q = min(rest[j:j + DME_PHYS_FALLBACK_CHUNK], key=cost)
            if math.isfinite(cost(q)):
                break
    elif not math.isfinite(cost(q)) and rest:
        # HBM-CLKLOC-2: all K fast-ranked candidates unreachable -> price the rest of the same pool physically (exactly
        # the full-pool rule without topk), so topk never fails a merge the default would place
        q = min(rest, key=cost)
    if not math.isfinite(cost(q)):
        raise ValueError("no reachable physical DME merge candidate")
    return (q, abs(_par_leg_ps(site, q, c1, rep_um, par1) + s1 - _par_leg_ps(site, q, c2, rep_um, par2) - s2),
            md(q, c1) + md(q, c2) - D_)


DME_PHYS_FALLBACK_CHUNK = None   # HBM-CLKLOC-5 opt-in --region-dme-physical-fallback K (None = full rest pool)
DME_JOIN_BUDGET = int(os.environ.get("OT_CLK_DME_JOIN_BUDGET", "4096") or 4096)  # DIE-S81-16: join() calls per top-level
# merge before the bounded monotone join-down takes over (DIE-QC-64/CLK: env override, default 4096 = unchanged)
# DIE-QC-64/CLK opt-in wall bound per region tree (env OT_CLK_DME_REGION_MAX_S, default 0 = off = byte-identical): once a
# region has run longer than this, every further top-level join of that region goes straight to the bounded join_mono()
# (the same fallback the join budget uses), so a region can no longer spend hours in join ping-pong.  Logged per region
# ([dme] done ... bounded=N) and in stats join_bounded.
DME_REGION_MAX_S = float(os.environ.get("OT_CLK_DME_REGION_MAX_S", "0") or 0)
SNAKE_TOL_PS = 1.0      # DIE-QC-9 --region-dme-snake: a delay-mode merge imbalanced by more than this is elongated
# DIE-QC-23 opt-in --region-dme-snake-cap UM (COORD 10-28 19:26, structural long-snake fix; default None = byte-identical).
# In early-mode 'merge' regions with --region-dme-snake, a core tap's declared early is a deep DME sink; the stock build
# merges it with whatever glue taps the spatial cut puts beside it, so EVERY such low glue subtree gets its own snake
# (trial14: 1787 snake legs, 179 > 1.2 mm, up to 1.8 mm with 7 buffers; the 9 identical 1.8 mm replicas route -15..+41
# ps off the calibrated model, residual sd 9.6 ps < 400 um -> 19.0 ps > 1.6 mm).  Those snakes sit on glue-to-glue
# UNSHARED paths (glue intra hold).  With the cap set, the merge point moves up in every partition whose stock tree has
# a snake leg longer than the cap: the non-early (glue) taps are built into one tree first and each early core sink is
# then joined at the glue root (join(): it descends only where the depths meet), so the elongation lands on the glue
# root leg (shared by every glue tap) once per core; the rebuild is kept only if its longest snake leg is shorter.  The kept
# tree's snake legs longer than the cap are counted in the stats (snake_legs_over_cap; reported, never hidden).
DME_SNAKE_CAP_UM = None
# HBM-CLKLOC-4 opt-in --region-dme-street REGIONS|all: street-region (fishbone) DME form.  For listed regions the taps are
# grouped by STREET (x clusters split by a gap > DME_STREET_GAP_UM), partitions ignored: each street is a 1-D balanced
# rib (y-median cuts, every leg inside the street), and the street roots are merged by x cuts only (the spine, which
# runs in the channel where the rib roots meet).  Default None = unchanged (byte-identical trees).
DME_STREET = None
DME_STREET_GAP_UM = 200.0
# CLKLOC-4 opt-in --region-dme-street-column: every street's rib is ONE column (all its tap drivers at the same x, so
# rib legs are straight vertical runs); with --region-dme-street-vlayer L the column is the centre of the nearest gap
# between L's vertical die PG stripes (C9a: rib columns under an M9 stripe had no M9 track in their GRT gcell, routed on
# M7, ~2x the modelled leg delay).  DME_STREET_VGAPS = sorted gap centres (set from the plan in clock_kit).
DME_STREET_COLUMN = False
DME_STREET_VLAYER = None
# DIE-CORETAP-1119 opt-in --region-dme-sink-offsets FILE (FABLE-CLOSURE-STRATEGY lever 2): per-PORT core tap delivery
# offsets {"t_<part>__<port>" | "<part>/<port>": ps TT, + = early, - = late} as DME sink delays (early mode merge), in place
# of the plan-derived early of every core tap: only the listed ports move, never a whole region over mixed core types.
DME_SINK_OFFSETS = None
STAMPED_TREE_JSON = None      # CLKSITE-RESERVE-1115 opt-in (kit --tree-json): replace the built die clock tree by a stamped tree.json
DME_STREET_VGAPS = None
# HBM-CLKLOC-5: half width of the narrowest PG-free gap of DME_STREET_VLAYER (M9 on HBM d44f: 17.28-um stripe pitch,
# 12.96-um stripes -> 4.32-um gaps, half 2.16).  A snake on a vertical leg that runs ON a gap column keeps every buffer
# inside a gap (C9d T002: a 41-um dogleg snake jogged the rib leg 20.7 um sideways under an M9 stripe -> M7, +194 ps).
DME_STREET_VGAP_HALF = None
# HBM-CLKLOC-5 --region-dme-street-col-snake: what a snake on a gap-column rib leg may do.  'gap' (default with -vlayer)
# = every buffer inside some PG-free gap; 'same' = inside the leg's own gap (vertical elongation only); 'off' = gap-column
# rib legs are never snaked (the merge balances on its point / the spine legs, residual imbalance reported).
DME_STREET_COL_SNAKE = "gap"
# HBM-CLKLOC-6 opt-in --region-dme-street-pair REGIONS (with --region-dme-street-column): adjacent streets of a listed
# region are paired left to right (0+1, 2+3, ...) and each PAIR shares ONE rib column between them (one shared node per
# rib row instead of two parallel columns): half the long vertical clock legs in a region crossed by many feed legs
# (HBM T010 C10h: column legs routed +100..+726 ps over model).  Default None = unchanged.
DME_STREET_PAIR = None
# HBM-CLKLOC-6 opt-in --region-dme-split REG:K[,REG:K]: the taps of every partition of a listed region are cut into K
# equal-count groups along the long axis of their bbox (sub-regions); each group is embedded as its own DME tree (all
# modes) and the group roots are joined by the region partition merge (gap cuts): short, symmetric top legs instead of
# one greedy tree over a 7.8-mm region (HBM T010 C10i: a 3.3-mm top hairpin leg routed +256 ps over model).
DME_SPLIT = None
# HBM-CLKLOC-6 opt-in --region-dme-vgap REGIONS|all (with --region-dme-street-vlayer L): every DME driver point (leaf
# drivers, merge points, hang taps) of a listed region is moved to the nearest PG-free vertical gap centre of L (<= one
# gap pitch, only onto a legal site), so the vertical run of every leg (L legs turn at the child x) sits in a gap with an
# L track.  HBM d44f M9 PG covers 75 % of x (12.96-um stripes every 17.28 um): greedy-region vertical legs off a gap
# routed on M7 at ~2x the modelled delay (C10i T026 / T061 / T046: +110..+263 ps per leg).  Default None = unchanged.
DME_VGAP = None
# HBM-CLKLOC-7 opt-in --region-dme-vgap-avoid REG:X[:X..][,REG:X]: with --region-dme-vgap, the DME points of REG never
# snap onto the PG-free gap whose centre is within half a gap pitch of X (um); the nearest other gap within one pitch is
# taken instead.  Use: keep a region's own legs off the gap column a die feed-through leg already runs in (HBM T010: its
# worst legs shared the x 14200 M9 gap with the T010 -> T008 feed leg, routed +115..+149 ps over model).  Default None.
DME_VGAP_AVOID = None


def _split_n(split):
    """HBM-CLKLOC-7: number of sub-regions of a --region-dme-split spec (int K, or (KX, KY) grid)"""
    return int(split[0]) * int(split[1]) if isinstance(split, (tuple, list)) else int(split)


def _vgap_snap(site, q, avoid=None):
    """HBM-CLKLOC-6 --region-dme-vgap: q moved to the nearest legal PG-free gap centre x (same y) within one gap pitch,
    else q unchanged.  HBM-CLKLOC-7: gaps within half a pitch of any x in `avoid` are skipped (--region-dme-vgap-avoid);
    an avoided gap is then searched up to two pitches away"""
    import bisect
    gp = DME_STREET_VGAPS
    if not gp:
        return q
    i = bisect.bisect_left(gp, q[0])
    pitch = min((b - a for a, b in zip(gp, gp[1:])), default=0.0)
    if avoid:
        cand = sorted((gp[j] for j in range(i - 3, i + 3) if 0 <= j < len(gp)
                       and not any(abs(gp[j] - x) <= pitch / 2 + 1e-6 for x in avoid)),
                      key=lambda g: (abs(g - q[0]), g))
    else:
        cand = sorted((gp[j] for j in range(i - 2, i + 2) if 0 <= j < len(gp)), key=lambda g: (abs(g - q[0]), g))
    for g in cand:
        if abs(g - q[0]) > (2 if avoid else 1) * pitch + 1e-6:
            break
        r = (round(g, 6), q[1])
        if site.legal(r):
            return r
    return q


def street_vgaps(P, layer):
    """centres of the gaps between the vertical die PG stripes of `layer` (pg_stripes), sorted"""
    iv = sorted((a, b) for L, a, _, b, _ in pg_stripes(P) if L == layer and P.layers[L]["dir"] == "V")
    out, end = [], None
    for a, b in iv:
        if end is not None and a > end + 1e-6:
            out.append(round((end + a) / 2, 4))
        end = b if end is None else max(end, b)
    return out


def street_vgap_half(P, layer):
    """half width of the narrowest gap between the vertical die PG stripes of `layer` (None without gaps)"""
    iv = sorted((a, b) for L, a, _, b, _ in pg_stripes(P) if L == layer and P.layers[L]["dir"] == "V")
    w, end = [], None
    for a, b in iv:
        if end is not None and a > end + 1e-6:
            w.append(a - end)
        end = b if end is None else max(end, b)
    return round(min(w) / 2, 4) if w else None


def _on_vgap(x):
    import bisect
    gp = DME_STREET_VGAPS
    i = bisect.bisect_left(gp, x)
    return any(abs(gp[j] - x) <= DME_STREET_VGAP_HALF + 1e-6 for j in (i - 1, i) if 0 <= j < len(gp))


def snake_leaves_vgap(pa, q, pts):
    """HBM-CLKLOC-5 (with --region-dme-street-vlayer): True if a snake chain `pts` of the vertical leg pa -> q, which
    runs on a PG-free gap column, puts a buffer outside every gap (the leg would route under a stripe, off that layer)"""
    if not DME_STREET_VGAPS or not DME_STREET_VGAP_HALF or abs(pa[0] - q[0]) > 1e-3 or not _on_vgap(pa[0]):
        return False
    if DME_STREET_COL_SNAKE == "off":
        return True
    if DME_STREET_COL_SNAKE == "same":
        return any(abs(x[0] - pa[0]) > DME_STREET_VGAP_HALF + 1e-6 for x in pts)
    return any(not _on_vgap(x[0]) for x in pts)


def _street_columns(site, taps, pos, gap_um, pair=False):
    """CLKLOC-4 --region-dme-street-column: {tap key: driver point}; taps clustered into streets on their legal
    driver point (x gap > gap_um); per street one column x = the median driver x, moved to the nearest PG-free vertical
    gap centre (DME_STREET_VGAPS) when every driver of the street is legal there; a tap whose column point is illegal,
    or more than gap_um / 2 off its own driver x (a wide non-street cluster: the tap edge would outgrow the reach), keeps
    its own point"""
    import bisect
    pts = sorted(((pos(t), t) for t in taps), key=lambda z: (z[0][0], z[0][1]))
    groups, cur = [], []
    for z in pts:
        if cur and z[0][0] - cur[-1][0][0] > gap_um:
            groups.append(cur)
            cur = []
        cur.append(z)
    if cur:
        groups.append(cur)
    lim = {}
    if pair:            # HBM-CLKLOC-6 --region-dme-street-pair: streets 0+1, 2+3, ... share one column (reach widened)
        groups = [groups[i] + (groups[i + 1] if i + 1 < len(groups) else []) for i in range(0, len(groups), 2)]
    drv = {}
    for gi, g in enumerate(groups):
        xs = sorted(z[0][0] for z in g)
        cx = xs[len(xs) // 2]
        if pair:
            cx = (xs[0] + xs[-1]) / 2
            lim[gi] = (xs[-1] - xs[0]) / 2 + gap_um / 2
        if DME_STREET_VGAPS:
            gp = DME_STREET_VGAPS
            i = bisect.bisect_left(gp, cx)
            for c in sorted((gp[j] for j in (i - 2, i - 1, i, i + 1) if 0 <= j < len(gp)), key=lambda v: abs(v - cx)):
                if all(site.legal((c, z[0][1])) for z in g):
                    cx = c
                    break
        for q, t in g:
            c = (cx, q[1])
            drv[(t[0], t[1])] = c if site.legal(c) and abs(cx - q[0]) <= lim.get(gi, gap_um / 2) + 1e-6 else q
    return drv


def dme_region_tree(site, taps, radius_um=800.0, extra_wire_w=0.1, modes=DME_MODES, rep_um=None, delay_rep_um=None,
                    early=None, snake=False, early_mode="hang", street=False, street_pair=False, split=None,
                    vgap=False, vgap_avoid=None, merge_parts=False, seam_groups=None):
    """DIE-QC-3 opt-in (--region-dme): a region clock tree built ON legal sites, so nothing slides after balancing.
    Embedding: bottom-up DME with Manhattan length as the delay proxy (repeated 1x line: delay ~ linear in length);
    every merge point is the legal zero-skew point from merge_point() (no slide, no snake; an elongated merge point is
    reported as extra wire); a pair too unequal in depth for a snake-free merge is joined by join() lower down.  A leaf is one tap: its driver sits at the tap (nearest legal point).
    Topology: per partition, each of `modes` is embedded and the one with the least root->tap length spread (then
    wire) is kept: 'gap' / 'median' = recursive _split_cut of the taps, 'greedy' = Edahiro-style matching (merge the
    pair with the least max(|c1-c2|, |S1-S2|), the wire a snake-free zero-skew merge needs).  Above the partitions:
    'gap' cuts over the partition roots.  Geometry only: no timing value.
    -> (tree nodes [dict(x, y, kids, taps, S, Smin, part_root)], root index, stats)"""
    out = []
    if early_mode not in ("hang", "merge"):
        raise ValueError(f"early_mode {early_mode!r}: hang | merge")
    # DIE-S81-14 opt-in early_mode='merge': an early core tap is an ordinary DME sink whose declared early (model ps) is a
    # sink delay, so the bottom-up zero-skew merges deliver it early by construction (binary merges, no upper-node hang
    # legs / star nodes; a pair with no zero-skew point is joined lower down or snaked like any other).  'hang' = DIE-QC-8.
    sink_early = early if (early and delay_rep_um and early_mode == "merge") else None

    drv = {}            # CLKLOC-4 --region-dme-street-column: per-tap driver point on its street column

    def leaf(t):
        if (t[0], t[1]) in drv:
            q = drv[(t[0], t[1])]
        else:
            q = (t[2], t[3]) if site.legal((t[2], t[3])) else site.nearest((t[2], t[3]))
            q = round_legal(site, q)
            if vgap:        # HBM-CLKLOC-6 --region-dme-vgap: driver on a PG-free gap column
                q = _vgap_snap(site, q, vgap_avoid)
        d = _man(q, (t[2], t[3]))
        sd = leaf_sink_ps(d, delay_rep_um, snake or DME_ACTUAL_MAX_UM is not None, bool(sink_early))
        if sink_early:      # DIE-S81-14 --region-dme-early-mode merge: declared early = DME sink delay (zero-skew merge)
            sd += float(sink_early.get((t[0], t[1]), 0.0))
        out.append(dict(x=q[0], y=q[1], kids=[], taps=[t], S=sd, Smin=sd, W=d,
                        **({"P": 0, "H": 0, "F": (-EDGE_B[0], -EDGE_B[0])} if EDGE_ALT else {})))
        return len(out) - 1

    def merge(a, b, force_P=None):
        _dme_beat("merges")
        A, B = out[a], out[b]
        rad = min(max(radius_um, _man((A["x"], A["y"]), (B["x"], B["y"])) / 2), 4000.0)
        alt = {}
        pa_ = pb_ = 0
        if EDGE_ALT:            # CLK-TOOL-8: node polarity P chosen to centre the subtree edge sum F, legs priced P^P_kid
            H = 1 + max(A["H"], B["H"])

            def span(P):
                # F = sum of sigma * b from this node's driver down to every tap (sigma +1 at an inverted output):
                # this (heavy, 2-leg) driver + per kid leg the one uncancelled light stage of an even leg + the kid's F
                sg = 1.0 if P else -1.0
                v = []
                for K in (A, B):
                    add = sg * EDGE_B[1] + (-sg * EDGE_B[0] if P == K["P"] else 0.0)
                    v += [K["F"][0] + add, K["F"][1] + add]
                return min(v), max(v)
            P = (min((0, 1), key=lambda c: (round(max(map(abs, span(c))), 9), c != H % 2)) if force_P is None
                 else int(force_P))
            alt = {"P": P, "H": H, "F": span(P)}
            pa_, pb_ = P ^ A["P"], P ^ B["P"]
        if delay_rep_um:        # delay-aware: S / Smin are ps, legs priced by leg_ps (stage counts included)
            q, imb, ex = merge_point_delay(site, (A["x"], A["y"]), A["S"], (B["x"], B["y"]), B["S"], delay_rep_um, rad,
                                           **({"par1": pa_, "par2": pb_} if EDGE_ALT else {}))
            q = round_legal(site, q)
            if vgap:        # HBM-CLKLOC-6 --region-dme-vgap: merge point on a PG-free gap column (legs priced from it)
                q = _vgap_snap(site, q, vgap_avoid)
            la, lb = _man(q, (A["x"], A["y"])), _man(q, (B["x"], B["y"]))
            da = _par_leg_ps(site, q, (A["x"], A["y"]), delay_rep_um, pa_)
            db = _par_leg_ps(site, q, (B["x"], B["y"]), delay_rep_um, pb_)
            if DME_ACTUAL_MAX_UM is not None:
                with leg_parity(pa_):
                    la = physical_leg(site,q,(A["x"],A["y"]),delay_rep_um)["wire_um"]
                with leg_parity(pb_):
                    lb = physical_leg(site,q,(B["x"],B["y"]),delay_rep_um)["wire_um"]
            snakes, sw = {}, 0.0
            if snake and abs(da + A["S"] - db - B["S"]) > SNAKE_TOL_PS:
                # DIE-QC-9 opt-in: no zero-skew legal point -> elongate the fast kid's leg (plan-computed hairpin of
                # legal buffer sites, priced on the placed chain); the merge point itself is unchanged
                fast, Fx, slow_t = (a, A, db + B["S"]) if da + A["S"] < db + B["S"] else (b, B, da + A["S"])
                with leg_parity(pa_ if fast == a else pb_):
                    r = snake_leg(site, q, (Fx["x"], Fx["y"]), slow_t - Fx["S"], delay_rep_um)
                if r is not None:
                    pts, ps, sw = r
                    snakes[fast] = [list(x) for x in pts]
                    if fast == a:
                        da, la = ps, la + sw
                    else:
                        db, lb = ps, lb + sw
                    imb = abs(da + A["S"] - db - B["S"])
            fo = DME_FANOUT_PS      # DIE-QC-21 --region-dme-stage-cal: this node's cell drives two legs (one extra fanout)
            out.append(dict(x=q[0], y=q[1], kids=[a, b], taps=[], S=max(da + A["S"], db + B["S"]) + fo,
                            Smin=min(da + A["Smin"], db + B["Smin"]) + fo, W=la + lb + A["W"] + B["W"], imb=imb, ex=ex,
                            **({"snakes": snakes, "snake_um": sw} if snakes else {}), **alt))
            return len(out) - 1
        if EDGE_ALT:
            raise ValueError("--clock-edge-alt needs the delay-priced region DME (--region-dme delay)")
        q, imb, ex, da, db = merge_point_routed(site, (A["x"], A["y"]), A["S"], (B["x"], B["y"]), B["S"], rad, 1.08,
                                                extra_wire_w, rep_um=rep_um)
        q2 = round_legal(site, q)
        if q2 != q:
            q = q2
            da, db = leg_len(site, q, (A["x"], A["y"]), rep_um), leg_len(site, q, (B["x"], B["y"]), rep_um)
        out.append(dict(x=q[0], y=q[1], kids=[a, b], taps=[], S=max(da + A["S"], db + B["S"]),
                        Smin=min(da + A["Smin"], db + B["Smin"]), W=da + db + A["W"] + B["W"], imb=imb, ex=ex))
        return len(out) - 1

    def reach_of(A, B):
        r = _man((A["x"], A["y"]), (B["x"], B["y"]))
        return leg_ps(r, delay_rep_um) - leg_ps(0.0, delay_rep_um) if delay_rep_um else r

    class _JoinBudget(Exception):
        pass

    jcalls, jfall, jbound = [0], [], []
    t_region = time.time()

    def join(a, b, depth=0):
        """merge a and b; when no snake-free zero-skew point exists (|S_a - S_b| > |a - b|), the shallow subtree is
        merged DOWN into the deep one instead (with the deep root's kid nearest to it, recursively), and the deep
        root is re-embedded over the result and its other kid: the depths meet where they match.
        DIE-S81-16: the re-embedding (join of the new node with the other kid) can descend into the node it has just
        built, so a pair whose depths never meet ping-pongs to the depth cap with 2 calls per level (2^25 worst case;
        go14 merge mode spent >2 h here).  Calls are counted per top-level join; one that needs more than
        DME_JOIN_BUDGET calls is discarded and redone by join_mono() (bounded, logged in stats join_fallbacks).  Any
        join that finishes within the budget is unchanged (same nodes, same ids: the whole output is byte-identical)."""
        _dme_beat("joins")
        if depth:
            jcalls[0] += 1
            if jcalls[0] > DME_JOIN_BUDGET:
                raise _JoinBudget
            return join_down(a, b, depth)
        jcalls[0] = 0
        if DME_REGION_MAX_S > 0 and time.time() - t_region > DME_REGION_MAX_S:
            # DIE-QC-64/CLK opt-in wall bound: this region is over its time, so the bounded join-down is used directly
            jbound.append(1)
            _DME_HB["bounded"] += 1
            return join_mono(a, b)
        n0 = len(out)
        try:
            return join_down(a, b, 0)
        except _JoinBudget:
            del out[n0:]            # orphans of the discarded attempt (never referenced by kept nodes)
            gap = abs(out[a]["S"] - out[b]["S"])
            r = join_mono(a, b)
            jfall.append((round(gap, 1), round(out[r].get("imb", 0.0), 1)))
            _DME_HB["fallbacks"] += 1
            return r

    def join_down(a, b, depth):
        A, B = out[a], out[b]
        reach = reach_of(A, B)
        if abs(A["S"] - B["S"]) <= reach + 1e-6 or depth > 24:
            return merge(a, b)
        if A["S"] > B["S"]:
            a, b, A, B = b, a, B, A
        if not B["kids"]:
            return merge(a, b)
        k = min(B["kids"], key=lambda c: _man((A["x"], A["y"]), (out[c]["x"], out[c]["y"])))
        o = [c for c in B["kids"] if c != k][0]
        return join(join(a, k, depth + 1), o, depth + 1)

    def join_mono(a, b):
        """DIE-S81-16 bounded join-down (standard DME): the shallow subtree a descends into the deep one b only while
        the deep side's nearest kid is still at least as deep as a (strict progress: one level per call, never back
        into a node built on the way), merges where the depths meet, and the deep side is re-embedded by plain
        merges up the same path; any residual gap is the merge's own delay balance (the fast leg is snaked when
        --region-dme-snake is on, else it is reported as imbalance).  Calls <= depth of b."""
        A, B = out[a], out[b]
        if abs(A["S"] - B["S"]) <= reach_of(A, B) + 1e-6:
            return merge(a, b)
        if A["S"] > B["S"]:
            a, b, A, B = b, a, B, A
        if not B["kids"]:
            return merge(a, b)
        k = min(B["kids"], key=lambda c: _man((A["x"], A["y"]), (out[c]["x"], out[c]["y"])))
        if out[k]["S"] + reach_of(A, out[k]) + 1e-6 < A["S"]:
            return merge(a, b)          # the depths meet at b: merge here, the fast side takes the detour
        o = [c for c in B["kids"] if c != k][0]
        return merge(join_mono(a, k), o)

    def build(items, pos, mk_leaf, mode):
        if mode != "greedy":
            if len(items) == 1:
                return mk_leaf(items[0])
            ps_ = [pos(it) for it in items]
            l, r = _street_cut(ps_) if mode == "street" else _split_cut(ps_, mode)
            return join(build([items[i] for i in l], pos, mk_leaf, mode), build([items[i] for i in r], pos, mk_leaf, mode))
        live = [mk_leaf(it) for it in items]
        while len(live) > 1:
            best = None
            for a in range(len(live)):
                A = out[live[a]]
                for b in range(a + 1, len(live)):
                    B = out[live[b]]
                    c = max(_man((A["x"], A["y"]), (B["x"], B["y"])) * (0.33 if delay_rep_um else 1.0), abs(A["S"] - B["S"]))
                    if best is None or c < best[0] - 1e-9:
                        best = (c, a, b)
            _, a, b = best
            m = join(live[a], live[b])
            live = [x for k, x in enumerate(live) if k not in (a, b)] + [m]
        return live[0]
    byp = defaultdict(list)
    late = []           # DIE-QC-8 opt-in --region-dme-early: early core taps hang from an upper node (below)
    for t in taps:
        if early and delay_rep_um and early_mode == "hang" and early.get((t[0], t[1]), 0.0) > 0.0:
            late.append(t)
        else:
            byp[t[0]].append(t)
    if late and not byp:
        byp[late[0][0]] = late
        late = []
    if seam_groups and not street:
        # HEAD-94 opt-in --region-dme-seam-groups: each group ["part/port", ...] (a seam launch tap and its capture tap in a
        # sibling partition) is lifted out of its partition tree into its OWN small DME subtree, joined at the region
        # partition-root cut like any partition root, so the pair shares every clock node above its subtree (CRPR cancels it)
        # and its non-common path is the subtree only.  Everything else keeps its per-partition tree.
        for gi, grp in enumerate(seam_groups):
            want = [tuple(g.split("/", 1)) for g in grp]
            mem = [t for pn in sorted(byp) for t in byp[pn]
                   if any(t[0] == wp and (str(t[1]) == wt or str(t[1]).endswith("__" + wt)) for wp, wt in want)]
            if len(mem) < 2 or len({t[0] for t in mem}) < 2:
                # a declared group that does not match is a plan/tap-name error, never a silent no-op
                raise ValueError(f"--region-dme-seam-groups group {grp}: matched {len(mem)} tap(s) in "
                                 f"{len({t[0] for t in mem})} partition(s) of this region (need >= 2 taps in >= 2 partitions)")
            if True:
                ids = {id(t) for t in mem}
                for pn in list(byp):
                    byp[pn] = [t for t in byp[pn] if id(t) not in ids]
                    if not byp[pn]:
                        del byp[pn]
                byp[f"seam#{gi}"] = mem
    if merge_parts and not street and len(byp) > 1:
        # HEAD-94 opt-in --region-dme-merge-parts: ONE DME tree over every partition of the region (sink identities and
        # the per-tap partition name are untouched; only the topology grouping changes).  A seam launch flop and its
        # capture flop in a sibling partition (strip / o_shim) then merge at the lowest geometric node of one tree
        # instead of meeting only at the partition-root cut, so CRPR cancels the shared branch.
        byp = {"+".join(sorted(byp)): [t for k_ in sorted(byp) for t in byp[k_]]}
        modes = tuple(m for m in modes if m == "greedy") or tuple(modes)   # nearest-pair merging keeps a seam pair together
    if street:          # HBM-CLKLOC-4 --region-dme-street: one street-topology tree over the whole region (no partitions)
        byp = {"street": [t for v in byp.values() for t in v]}
        modes = ("street",)
    elif split and _split_n(split) > 1:      # HBM-CLKLOC-6 --region-dme-split: K equal-count sub-regions per partition
        k_ = _split_n(split)
        nb = {}
        for pn in sorted(byp):
            tl = byp[pn]
            if isinstance(split, (tuple, list)):    # HBM-CLKLOC-7 grid KXxKY: KX equal-count x columns, KY y rows each
                kx, ky = int(split[0]), int(split[1])
                tl = sorted(tl, key=lambda t: (t[2], t[3], t[1]))
                g = 0
                for cx in range(kx):
                    col = sorted(tl[cx * len(tl) // kx:(cx + 1) * len(tl) // kx], key=lambda t: (t[3], t[2], t[1]))
                    for cy in range(ky):
                        sub = col[cy * len(col) // ky:(cy + 1) * len(col) // ky]
                        if sub:
                            nb[f"{pn}#s{g}"] = sub
                        g += 1
                continue
            xs, ys = [t[2] for t in tl], [t[3] for t in tl]
            ax = 0 if (max(xs) - min(xs)) >= (max(ys) - min(ys)) else 1
            tl = sorted(tl, key=lambda t: ((t[2], t[3]) if ax == 0 else (t[3], t[2]), t[1]))
            n_ = len(tl)
            for g in range(k_):
                sub = tl[g * n_ // k_:(g + 1) * n_ // k_]
                if sub:
                    nb[f"{pn}#s{g}"] = sub
        byp = nb
    def snake_legs(r_):
        legs, stack = [], [r_]
        while stack:
            d = out[stack.pop()]
            stack += d["kids"]
            for k_, pts in (d.get("snakes") or {}).items():
                ch = [(d["x"], d["y"])] + [tuple(x) for x in pts] + [(out[k_]["x"], out[k_]["y"])]
                legs.append(sum(_man(a, b) for a, b in zip(ch, ch[1:])))
        return legs

    def max_snake_leg(r_):
        return max(snake_legs(r_), default=0.0)

    cap_rebuilt = []
    proots, pick = [], defaultdict(int)
    for pn in sorted(byp):
        tl = sorted(byp[pn], key=lambda t: (t[2], t[3], t[1]))
        if street:
            # CLKLOC-4: streets are clustered on the legal driver point of each tap (where leaf() puts it, i.e. in the
            # street / channel), not on the tap pin, which can sit deep inside the hard core
            def tpos(t):
                q = (t[2], t[3]) if site.legal((t[2], t[3])) else site.nearest((t[2], t[3]))
                return round_legal(site, q)
            if DME_STREET_COLUMN:
                drv.update(_street_columns(site, tl, tpos, DME_STREET_GAP_UM, pair=street_pair))

                def tpos(t):
                    return drv[(t[0], t[1])]
        else:
            def tpos(t):
                return (t[2], t[3])
        tries = [build(tl, tpos, leaf, m) for m in modes]
        ear = ([t for t in tl if float(sink_early.get((t[0], t[1]), 0.0)) > 0.0]
               if (DME_SNAKE_CAP_UM is not None and snake and sink_early) else [])
        gl = [t for t in tl if t not in ear]
        if ear and gl and max(max_snake_leg(r_) for r_ in tries) > DME_SNAKE_CAP_UM + 1e-6:
            # DIE-QC-23 --region-dme-snake-cap: only a partition whose stock tree has a snake leg over the cap is rebuilt
            # glue tree first, early core sinks joined at its root; a rebuild is kept only if its longest snake leg is
            # shorter (trial15: applying it to every partition re-embedded glue trees that had no long snake: c_*_tf_00
            # routed glue spread 19.5 -> 136 ps)
            alt = []
            for m in modes:
                r_ = build(gl, lambda t: (t[2], t[3]), leaf, m)
                for t in sorted(ear, key=lambda t: (-float(sink_early[(t[0], t[1])]), t[1])):
                    r_ = join(r_, leaf(t))
                alt.append(r_)
            if max(max_snake_leg(r_) for r_ in alt) < max(max_snake_leg(r_) for r_ in tries):
                tries = alt
                cap_rebuilt.append(pn)
        k = min(range(len(tries)), key=lambda j: (round(out[tries[j]]["S"] - out[tries[j]]["Smin"], 1), out[tries[j]]["W"]))
        pick[modes[k]] += 1
        out[tries[k]]["part_root"] = pn
        proots.append(tries[k])
    root = build(proots, lambda i: (out[i]["x"], out[i]["y"]), lambda i: i, "gap")
    if EDGE_ALT and out[root]["P"]:
        # CLK-TOOL-8: the region root feeds the true-polarity tree above -> its merge is redone with P forced 0 (same
        # kids, its two legs re-priced with the kid parities)
        root = merge(*out[root]["kids"], force_P=0)
    if EDGE_ALT and late:
        raise ValueError("--clock-edge-alt: hang-mode early taps (--region-dme-early, early_mode hang) are not supported")
    early_rows = []
    if late:
        # DIE-QC-8 opt-in (12.3 v5.0 macro insertion-delay balancing): a core tap with declared early e (model ps) is
        # delivered early BY CONSTRUCTION: it hangs from the kept-tree node j whose subtree delay S_j best matches
        # e + leg_ps(j -> tap) (arrival at j = S_root - S_j, so the tap arrives e before the other taps); no pads.
        # A shortfall (root not deep enough) is reported, never hidden.
        kept, stack = [], [root]
        while stack:
            i = stack.pop()
            kept.append(i)
            stack += out[i]["kids"]
        for t in sorted(late, key=lambda t: ((-early[(t[0], t[1])],) if snake else ()) + (t[0], t[1])):
            e = float(early[(t[0], t[1])])
            q = (t[2], t[3]) if site.legal((t[2], t[3])) else site.nearest((t[2], t[3]))
            q = round_legal(site, q)
            if vgap:
                q = _vgap_snap(site, q, vgap_avoid)
            d = _man(q, (t[2], t[3]))
            dw = d
            if snake:       # DIE-QC-9: the tap leg in ps (see tap_wire_ps), not um
                d = tap_wire_ps(d)

            def miss(j):
                return out[j]["S"] - e - placed_leg_ps(site,(out[j]["x"],out[j]["y"]),q,delay_rep_um) - d
            cand = [j for j in kept if out[j]["kids"]]
            if snake and cand and max(miss(j) for j in cand) < -SNAKE_TOL_PS:
                # DIE-QC-9: no node is deep enough for this early -> a new top node at the old root's site; the leg
                # down to the old root is elongated (in place: a dogleg out and back on legal sites) so the new
                # root is exactly deep enough; the early tap then hangs from it like any other
                rq = (out[root]["x"], out[root]["y"])
                need = e + placed_leg_ps(site,rq,q,delay_rep_um) + d - out[root]["S"]
                r = snake_leg(site, rq, rq, max(need, leg_ps(0.0, delay_rep_um)), delay_rep_um)
                if r is None:   # no elongated chain beats one plain stage (stage quantum): take the plain stage
                    r = ([], leg_ps(0.0, delay_rep_um), 0.0)
                if r is not None:
                    pts, ps, sw = r
                    out.append(dict(x=rq[0], y=rq[1], kids=[root], taps=[], S=out[root]["S"] + ps,
                                    Smin=out[root]["Smin"] + ps, W=out[root]["W"] + sw, imb=0.0, ex=0.0,
                                    snakes={root: [list(x) for x in pts]}, snake_um=sw,
                                    **({"part_root": out[root]["part_root"]} if out[root].get("part_root") else {})))
                    root = len(out) - 1
                    kept.append(root)
                    cand.append(root)
            if snake and any(miss(j) >= 0 for j in cand):
                # DIE-QC-9 --region-dme-snake: hang where the tap would be early by MORE than e, then elongate the
                # hang leg by the miss (a too-shallow node cannot be fixed by wire, so it is chosen only if nothing else)
                j = min((j for j in cand if miss(j) >= 0), key=lambda j: (round(miss(j), 3), j))
            else:
                j = min(cand, key=lambda j: (round(abs(miss(j)), 3), j), default=root)
            m0 = miss(j)
            out.append(dict(x=q[0], y=q[1], kids=[], taps=[t], S=d, Smin=d, W=dw))
            out[j]["kids"].append(len(out) - 1)
            row = dict(part=t[0], port=t[1], early_model_ps=round(e, 2), node_S_ps=round(out[j]["S"], 2),
                       leg_um=round(_man((out[j]["x"], out[j]["y"]), q), 1), miss_ps=round(m0, 2),
                       root_S_ps=round(out[root]["S"], 2))
            if snake and m0 > SNAKE_TOL_PS:
                jq = (out[j]["x"], out[j]["y"])
                r = snake_leg(site, jq, q, placed_leg_ps(site,jq,q,delay_rep_um) + m0, delay_rep_um)
                if r is not None:
                    pts, ps, sw = r
                    out[j].setdefault("snakes", {})[len(out) - 1] = [list(x) for x in pts]
                    out[j]["snake_um"] = out[j].get("snake_um", 0.0) + sw
                    row.update(snake_um=round(sw, 1), miss_ps=round(out[j]["S"] - e - ps - d, 2), miss_unsnaked_ps=round(m0, 2))
            early_rows.append(row)
    st = dict(merges=0, imbalanced=0, worst_imbalance_um=0.0, extra_wire_um=0.0, topology=dict(pick))
    if snake:
        st.update(snakes=0, snake_wire_um=0.0, snake_buffers=0)
    if sink_early:
        early_rows = [dict(part=t[0], port=t[1], early_model_ps=round(float(sink_early[(t[0], t[1])]), 2), mode="merge")
                      for t in taps if float(sink_early.get((t[0], t[1]), 0.0)) > 0.0]
    if early_rows:
        st["early_taps"] = early_rows
    stack = [root]
    while stack:                       # stats of the kept tree only
        d = out[stack.pop()]
        stack += d["kids"]
        if d.get("snakes") and snake:
            st["snakes"] += len(d["snakes"])
            st["snake_buffers"] += sum(len(v) for v in d["snakes"].values())
            st["snake_wire_um"] = round(st["snake_wire_um"] + d.get("snake_um", 0.0), 1)
        if d["kids"]:
            st["merges"] += 1
            st["extra_wire_um"] += d["ex"]
            if d["imb"] > 2.0:
                st["imbalanced"] += 1
                st["worst_imbalance_um"] = max(st["worst_imbalance_um"], round(d["imb"], 1))
    st["extra_wire_um"] = round(st["extra_wire_um"], 1)
    st["spread_um"] = round(out[root]["S"] - out[root]["Smin"], 1)
    if snake and DME_SNAKE_CAP_UM is not None:     # DIE-QC-23: kept-tree snake leg lengths vs the cap
        legs = snake_legs(root)
        st.update(snake_cap_um=float(DME_SNAKE_CAP_UM), snake_max_leg_um=round(max(legs, default=0.0), 1),
                  snake_legs_over_cap=sum(1 for x in legs if x > DME_SNAKE_CAP_UM + 1e-6),
                  snake_cap_rebuilt=len(cap_rebuilt))
    if jbound:      # DIE-QC-64/CLK: top-level joins sent to join_mono by the opt-in region wall bound
        st["join_bounded"] = len(jbound)
    if jfall:       # DIE-S81-16: top-level joins redone by join_mono (only present when it happened)
        st["join_fallbacks"] = len(jfall)
        st["join_fallback_worst_gap_ps"] = max(g for g, _ in jfall)
        st["join_fallback_worst_imb"] = max(i for _, i in jfall)
    return out, root, st


def round_legal(site, q, nd=3):
    """q rounded to the nd-decimal output grid, staying legal (DIE-QC 10-27): balanced_site's refine walk stops ON
    a halo edge, and rounding 10620.7200000001 -> 10620.72 put 3 QC node buffers 1e-12 um inside a core halo
    (strict-inside test).  Try the 9 neighbours on the 10^-nd grid (nearest first); keep the plain rounding if the
    unrounded point was illegal too (that case is reported by site_legal, not hidden here)."""
    if DME_ACTUAL_MAX_UM is not None:
        def snap(p):
            return (round(round(p[0]/.054)*.054,6), round(round(p[1]/.54)*.54,6))
        r = snap(q)
        if site.legal(r):
            return r
        r = snap(site.nearest(r))
        candidates = [(round(r[0]+dx*.054,6),round(r[1]+dy*.54,6))
                      for dx,dy in sorted(((x,y) for x in (-1,0,1) for y in (-1,0,1)),
                                          key=lambda d:abs(d[0])+abs(d[1]))]
        for p in candidates:
            if site.legal(p):
                return p
        raise ValueError("no native R0 row site for physical clock cell")
    r = (round(q[0], nd), round(q[1], nd))
    if site.legal(r) or not site.legal(q):
        return r
    u = 10.0 ** -nd
    for dx, dy in sorted(((i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)), key=lambda d: abs(d[0]) + abs(d[1])):
        c = (round(r[0] + dx * u, nd), round(r[1] + dy * u, nd))
        if site.legal(c):
            return c
    return r


def balanced_site(site, p, parent, kids, split=None, reach=1300.0, step=2.16, fine=0.54):
    """legal site for an illegal tree node that keeps root->descendant lengths as equal as possible (QC-SLICECLK-3).
    Candidates: the first legal point on each of the 4 axis rays from p (coarse walk, refined back toward p) + the
    nearest legal point.  Cost = worst |change of root->kid length| over the node's kids (taps for a leaf), i.e. the
    imbalance the move adds against the rest of the tree.  A branch node moved back along an incoming leg that is
    perpendicular to its split axis costs 0 (the old --tree-site-slide guarantee); a move ALONG the split axis costs
    2x its length between siblings and is chosen only when nothing cheaper is legal.  -> (point, cost_um) or (None, None)"""
    p = (float(p[0]), float(p[1]))
    if site.legal(p):
        return p, 0.0
    cands = []
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        k = 1
        while k * step <= reach:
            q = (p[0] + dx * k * step, p[1] + dy * k * step)
            if site.legal(q):
                j = 1
                while j * fine < step:          # refine back toward p
                    r = (q[0] - dx * j * fine, q[1] - dy * j * fine)
                    if not site.legal(r):
                        break
                    q = r
                    j += 1
                cands.append(q)        # unrounded: round_legal does the output grid (DIE-QC 10-27)
                break
            k += 1
    try:
        cands.append(site.nearest(p))
    except ValueError:
        pass
    if not cands:
        return None, None

    def cost(q):
        din = (_man(parent, q) - _man(parent, p)) if parent is not None else 0.0
        if not kids:
            return abs(din)
        return max(abs(din + _man(q, k) - _man(p, k)) for k in kids)
    best = min(cands, key=lambda q: (round(cost(q), 3), _man(p, q)))
    return best, round(cost(best), 3)


def path_lengths(nodes):
    """root -> node Manhattan length (um) of every node (for balance self-checks)."""
    L = {}
    for i in sorted(nodes):
        nd = nodes[i]
        if nd["parent"] is None:
            L[i] = 0.0
        else:
            p = nodes[nd["parent"]]
            L[i] = L[nd["parent"]] + abs(p["x"] - nd["x"]) + abs(p["y"] - nd["y"])
    return L


def build_link_fishbone(P, taps, regions, feed, col_um=60.0, local="fishbone", leaf_um=200.0, full=0.0, dme_only=None,
                        dme_feed_centroid=0.0, region_stub=0.0):
    """DIE-KV-2 (opt-in --tree-form link_fishbone --region-trees MAP --feed FEED, METHODOLOGY 12.13 clock follows data):
    the die clock is fed ALONG THE REGION LINKS, not by a die-wide balanced tree.
      (1) FEED: the region feed tree of tools/die_plan/locality.py (feed 'fish': max-bit spanning tree of the region
          crossing graph; FEED json = locality score()['feed'] = {root, parent{child: parent}, tap{'p->c': [x, y]}}).
          The feed runs from the parent region centre to the link's tap point and on to the child region centre in
          straight M8/M9 legs (L corners), so every feed edge is one crossing link: tree-edge crossings share the clock
          down to the parent centre.  No balancing, no pads: the nominal phase offset of each crossing is absorbed by the
          count-aligned ring (MESO-COUNT-1 ruling 20:35; per-crossing K from count_align_plan.py).
      (2) FISHBONE region tree: a trunk along the region's long axis through its centre; one trunk node per tap column
          (taps within col_um share it); a perpendicular stub to a leaf per tap row (leaf delay ~ Manhattan distance).
    Region names come from the map values; every tap's partition must be in the map and every region in the feed.
    local='htree' (DIE-KV-3, opt-in --tree-form link_htree; COORD 21:38 CROSS-DIE NOTE: balanced local tree inside each
    region): instead of (2), a BALANCED H-tree per region rooted at the region centre (= the feed end): full-depth
    bisection of the region bbox along its longer axis down to leaf_um (both halves of a split at the same depth, the child
    node at the child box centre, so every root->leaf path has the same leg lengths and repeater count by construction;
    empty halves pruned); taps hang from their leaf (leaf->tap last-mile leg <= leaf_um).  No trims, pads or detours.
    full=1 (opt-in): empty halves are NOT pruned (tapless leaves), so every branch node drives two equal legs and a sparse
    half loads its parent like a dense one (KV H200B: a 1-tap phy half ran 70-150 ps early against its 12-tap pc half).
    dme_feed_centroid=1 (DIE-QC-11 opt-in, --tree-opt dme_feed_centroid=1, with --region-dme-only): the feed of a DME
    region ends at the CENTROID of that region's taps instead of its partition bbox centre (the DME root hangs from the
    feed end; a region whose bbox is stretched by one far partition, e.g. QC c_W5_bf_01 + io_serdes_2, otherwise feeds
    ~0.7 mm past its cores and back).  Non-DME regions keep the bbox centre (their H-tree bisects the bbox).  Default 0:
    unchanged.  dme_feed_centroid=2 (S81-REGTREE-1 opt-in): the centroid feed end for EVERY region with taps, DME or
    local H-tree (the H-tree then bisects the bbox below the centroid root), so taking a region out of --region-dme-only
    changes only that region's own tree, not the feed or any other region.
    region_stub=1 (DIE-QC-13 opt-in, --tree-opt region_stub=1; 12.16b(iv) reset release follows the clock): the feed end
    of every region that FEEDS other regions becomes a SHARED FEED NODE: the region's own tree (H-tree / DME / fishbone)
    hangs from a stub node at the same point (zero-length leg, one even inverter pair in inv2) instead of from the feed
    end itself.  The shared node then carries no region taps, so a reset-release start port leaves it as a retime flop
    on the clock fork (virtual st: node) instead of from a parent-region leaf ~440 ps below the fork (QC trial10: 60/871
    width start fails, all on slice-head parents).  Regions without feed children are unchanged.  Default 0: unchanged."""
    par = feed["parent"]
    tapxy = {tuple(k.split("->")): v for k, v in feed["tap"].items()}
    rt = defaultdict(list)
    for t in taps:
        rt[regions[t[0]]].append(t)
    box = {}
    for rn in set(regions.values()):
        rs = [(P.parts[n]["origin_um"][0], P.parts[n]["origin_um"][1],
               P.parts[n]["origin_um"][0] + P.types[P.parts[n]["type"]]["outline_um"][0],
               P.parts[n]["origin_um"][1] + P.types[P.parts[n]["type"]]["outline_um"][1])
              for n, r in regions.items() if r == rn and n in P.parts]
        if rs:
            box[rn] = (min(a[0] for a in rs), min(a[1] for a in rs), max(a[2] for a in rs), max(a[3] for a in rs))
    miss = sorted(set(box) - set(par))
    if miss:
        raise SystemExit(f"link_fishbone: regions not in the feed tree: {miss[:5]}")
    nodes = {}

    def mk(x, y, parent, level, reg, **kw):
        i = len(nodes)
        nodes[i] = dict(id=i, x=round(x, 3), y=round(y, 3), parent=parent, level=level, kids=[], taps=[],
                        region=list(reg), **kw)
        if parent is not None:
            nodes[parent]["kids"].append(i)
        return i

    def leg(a, x, y, reg, **kw):
        """straight legs a -> (x, y): horizontal first, then vertical (corner node when both change)"""
        ax, ay = nodes[a]["x"], nodes[a]["y"]
        if abs(ax - x) > 1e-6 and abs(ay - y) > 1e-6:
            a = mk(x, ay, a, nodes[a]["level"] + 1, reg, corner=True, **kw)
        if abs(nodes[a]["x"] - x) > 1e-6 or abs(nodes[a]["y"] - y) > 1e-6:
            a = mk(x, y, a, nodes[a]["level"] + 1, reg, **kw)
        return a
    cen = {r: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for r, b in box.items()}
    if dme_feed_centroid and dme_only:
        # S81-REGTREE-1 opt-in dme_feed_centroid=2: every region with taps (local H-tree regions too) keeps the tap-centroid
        # feed end, so moving a region from DME to the local H-tree leaves the feed, and every other region, unchanged
        for r in sorted(set(rt) if dme_feed_centroid >= 2 else dme_only):
            if rt.get(r) and r in cen and r != feed["root"]:
                cen[r] = (sum(t[2] for t in rt[r]) / len(rt[r]), sum(t[3] for t in rt[r]) / len(rt[r]))
    # DIE-FEED-END (11-29, review-2 B2): a one-partition region whose type declares clock.die_feed_end_um (type frame)
    # ends its feed there, overriding the bbox centre / tap centroid.  HEAD hd_tile: the centroid (y 593.5) put every
    # tile-to-tile feed leg across the elemA core band (367 um hops, max-transition 337 > 320); the top channel above
    # the cores keeps the feed on legal sites.  Types without the key: unchanged.
    for rn in cen:
        ns = [n for n, r in regions.items() if r == rn and n in P.parts]
        if len(ns) == 1:
            fe = (P.types[P.parts[ns[0]]["type"]].get("clock") or {}).get("die_feed_end_um")
            if fe:
                cen[rn] = tuple(P.to_die(ns[0], (float(fe[0]), float(fe[1]))))
    root = feed["root"]
    rr = {root: mk(cen[root][0], cen[root][1], None, 0, box[root], region_root=root, feed=True)}
    order, kids = [root], defaultdict(list)
    for c, p_ in par.items():
        if p_ is not None:
            kids[p_].append(c)
    for x in order:
        for c in sorted(kids[x]):
            t = tapxy.get((x, c)) or [(cen[x][0] + cen[c][0]) / 2, (cen[x][1] + cen[c][1]) / 2]
            a = leg(rr[x], t[0], t[1], box[x], feed=True, feed_edge=f"{x}->{c}")
            a = leg(a, cen[c][0], cen[c][1], box[c], feed=True, feed_edge=f"{x}->{c}")
            nodes[a]["region_root"] = c
            rr[c] = a
            order.append(c)
    if region_stub:            # DIE-QC-13 opt-in: shared feed node; the region's own tree hangs from a stub below it
        for r in list(order):
            if kids.get(r):
                a = rr[r]
                nodes[a].pop("region_root", None)
                nodes[a]["shared_feed"] = r
                rr[r] = mk(nodes[a]["x"], nodes[a]["y"], a, nodes[a]["level"] + 1, box[r], region_root=r,
                           region_stub=True)
    if local == "none":        # DIE-QC-3 opt-in (link_htree + --region-dme): feed only; region trees attached later
        nodes[0]["link_feed"] = dict(root=root, regions=len(box), local="dme",
                                     feed_edges=sum(1 for v in par.values() if v is not None))
        for r in rr:
            nodes[rr[r]]["region_box"] = list(box[r])
        return nodes
    if local == "htree":
        def bisect(nid, reg, tl):
            x0, y0, x1, y1 = reg
            if max(x1 - x0, y1 - y0) <= leaf_um:
                nodes[nid]["taps"] += tl
                return
            if x1 - x0 >= y1 - y0:
                xm = (x0 + x1) / 2
                halves = [((x0, y0, xm, y1), [t for t in tl if t[2] < xm]), ((xm, y0, x1, y1), [t for t in tl if t[2] >= xm])]
            else:
                ym = (y0 + y1) / 2
                halves = [((x0, y0, x1, ym), [t for t in tl if t[3] < ym]), ((x0, ym, x1, y1), [t for t in tl if t[3] >= ym])]
            for rg, sub in halves:
                if sub or full:     # full (opt-in --tree-opt full=1): empty halves kept as tapless branches, so every
                    c = leg(nid, (rg[0] + rg[2]) / 2, (rg[1] + rg[3]) / 2, rg, rib=r)   # node drives 2 equal legs
                    bisect(c, rg, sub)
        for r, tl in rt.items():
            if dme_only and r in dme_only:   # DIE-QC-4 --region-dme-only: DME region tree attached after the site pass
                nodes[rr[r]]["region_box"] = list(box[r])
                continue
            if dme_feed_centroid >= 2 and r != feed["root"]:
                # S81-REGTREE-1: the feed ends at the tap centroid; one common leg to the bbox centre, so the H-tree stays
                # symmetric about its own centre (a leg shared by all the region's taps adds no skew)
                bisect(leg(rr[r], (box[r][0] + box[r][2]) / 2, (box[r][1] + box[r][3]) / 2, box[r], rib=r), box[r], tl)
                continue
            bisect(rr[r], box[r], tl)
        nodes[0]["link_feed"] = dict(root=root, regions=len(box), local="htree", leaf_um=leaf_um,
                                     **({"dme_regions": sorted(dme_only)} if dme_only else {}),
                                     **({"full": True, "tapless_leaves": sum(1 for d in nodes.values() if d.get("rib") is not None
                                                                              and not d["kids"] and not d["taps"])}
                                        if full else {}),
                                     feed_edges=sum(1 for v in par.values() if v is not None),
                                     feed_wire_um=round(sum(abs(nodes[i]["x"] - nodes[n["parent"]]["x"]) +
                                                            abs(nodes[i]["y"] - nodes[n["parent"]]["y"])
                                                            for i, n in nodes.items() if n.get("feed") and
                                                            n["parent"] is not None), 1))
        return nodes
    # (2) fishbone per region
    for r, tl in rt.items():
        b, (cx, cy), r0 = box[r], cen[r], rr[r]
        horiz = (b[2] - b[0]) >= (b[3] - b[1])
        ax_of = (lambda t: t[2]) if horiz else (lambda t: t[3])
        ot_of = (lambda t: t[3]) if horiz else (lambda t: t[2])
        c_ax, c_ot = (cx, cy) if horiz else (cy, cx)
        xy = (lambda a_, o_: (a_, o_)) if horiz else (lambda a_, o_: (o_, a_))
        for side in (-1, 1):
            st = [t for t in tl if (ax_of(t) - c_ax) * side > 1e-6 or (side == 1 and abs(ax_of(t) - c_ax) <= 1e-6)]
            st.sort(key=lambda t: abs(ax_of(t) - c_ax))
            cols = []
            for t in st:
                if cols and abs(ax_of(t) - ax_of(cols[-1][0])) <= col_um:
                    cols[-1].append(t)
                else:
                    cols.append([t])
            prev = r0
            for c in cols:
                ca = sum(ax_of(t) for t in c) / len(c)
                if abs(ca - c_ax) <= col_um and prev == r0:
                    tn = r0
                else:
                    tn = mk(*xy(ca, c_ot), prev, nodes[prev]["level"] + 1, b, rib=r)
                    prev = tn
                rows = defaultdict(list)
                for t in c:
                    rows[round(ot_of(t), 1)].append(t)
                for oo, tt in sorted(rows.items()):
                    if abs(oo - c_ot) <= col_um:
                        nodes[tn]["taps"] += tt
                    else:
                        lf = mk(*xy(nodes[tn]["x" if horiz else "y"], oo), tn, nodes[tn]["level"] + 1, b, rib=r)
                        nodes[lf]["taps"] += tt
    nodes[0]["link_feed"] = dict(root=root, regions=len(box), feed_edges=sum(1 for v in par.values() if v is not None),
                                 feed_wire_um=round(sum(abs(nodes[i]["x"] - nodes[n["parent"]]["x"]) +
                                                        abs(nodes[i]["y"] - nodes[n["parent"]]["y"])
                                                        for i, n in nodes.items() if n.get("feed") and
                                                        n["parent"] is not None), 1))
    return nodes


def _leg_layout(i, nd, p, site, rep_um, even):
    """_leg_layout0 with the leg's inverter-count parity (CLK-TOOL-8 EDGE_ALT: pol(parent) xor pol(node); 0 = even)"""
    with leg_parity(node_pol(nd) ^ node_pol(p) if even else 0):
        return _leg_layout0(i, nd, p, site, rep_um, even)


def _leg_layout0(i, nd, p, site, rep_um, even):
    """repeater layout of the leg parent p -> node nd as tree_netlist places it (moved verbatim out of tree_netlist,
    CLK-TOOL-4): -> (L, nrep, poly, pts, fix_pts, dry_chain); dry_chain (only with REP_REACH_MAX_UM) = the default
    snapped chain p..nd, fix_pts = reach-fixed repeater points or None.  Sets nd detour/reach_fix keys as before."""
    pts = None
    chain = None
    L = abs(p["x"] - nd["x"]) + abs(p["y"] - nd["y"])
    nrep = max(0, int(math.ceil(L / rep_um)) - 1)
    poly = None
    if nd.get("physical_leg"):
        pl = nd["physical_leg"]
        poly = [tuple(q) for q in pl["chain"]]
        if _man(poly[0],(p["x"],p["y"])) > 1e-6 or _man(poly[-1],(nd["x"],nd["y"])) > 1e-6:
            raise ValueError("physical leg changed after DME planning")
        pts, nrep = poly[1:-1], len(poly)-2
        if any(not site.legal(q) for q in poly):
            raise ValueError("physical leg became illegal before export")
        nd["detour"] = [list(q) for q in poly]
        nd["detour_um"] = round(pl["wire_um"]-L, 1)
        chain = list(poly)
        return L, nrep, poly, pts, None, chain       # reach-legal by construction (DME_ACTUAL_MAX_UM)
    if nd.get("snake"):     # DIE-QC-9 --region-dme-snake: plan-computed elongated leg, buffers at the given sites
        pts = [tuple(q) for q in nd["snake"]]
        nrep = len(pts)
        chain = [(p["x"], p["y"])] + pts + [(nd["x"], nd["y"])]
        poly = chain
        nd["detour"] = [[round(a, 3), round(b, 3)] for a, b in chain]
        nd["detour_um"] = round(sum(_man(a, b) for a, b in zip(chain, chain[1:])) - L, 1)
    elif nd.get("route") and site is not None and _man(nd["route"][0], (p["x"], p["y"])) < 1e-3 \
            and _man(nd["route"][-1], (nd["x"], nd["y"])) < 1e-3:    # DIE-QC-3 --region-dme: the leg's L route
        poly = [tuple(q) for q in nd["route"]]
        _, Ld = polyline_points(poly, [])
        nrep = max(0, int(math.ceil(Ld / rep_um)) - 1)
        pts, _ = polyline_points(poly, [(j + 1) / (nrep + 1) for j in range(nrep)])
        nd["detour"] = [[round(a, 3), round(b, 3)] for a, b in poly]
        nd["detour_um"] = round(Ld - L, 1)
    elif site is not None and L > 2 * rep_um and leg_blocked_run(site, (p["x"], p["y"]), (nd["x"], nd["y"])) > rep_um \
            and straight_leg_span(site, p, nd, nrep) > DETOUR_SPAN_X * rep_um:
        poly = legal_detour(site, (p["x"], p["y"]), (nd["x"], nd["y"]))
        if poly is not None:       # slid-root fix: repeaters evenly along the legal detour path
            _, Ld = polyline_points(poly, [])
            nrep = max(0, int(math.ceil(Ld / rep_um)) - 1)
            pts, _ = polyline_points(poly, [(j + 1) / (nrep + 1) for j in range(nrep)])
            nd["detour"] = [[round(a, 3), round(b, 3)] for a, b in poly]
            nd["detour_um"] = round(Ld - L, 1)
    if even and (nrep + 1) % 2 != _LEG_PAR and not nd.get("snake"):
        nrep += 1
        if poly is not None:
            pts, _ = polyline_points(poly, [(j + 1) / (nrep + 1) for j in range(nrep)])
    if even and nd.get("snake") and (nrep + 1) % 2 != _LEG_PAR:
        raise ValueError(f"inv2: snake leg of node {i} has an odd stage count")
    fix_pts = None
    if REP_REACH_MAX_UM is not None and site is not None and not nd.get("snake"):
        # CLK-TOOL-4 opt-in: dry run of the default placement below; re-place the leg if a span exceeds reach
        dry, arc_d = [], 0.0
        on_d = REP_ON_LEG and poly is not None
        Lp_d = polyline_points(poly, [])[1] if on_d else 0.0
        for j in range(nrep):
            f = (j + 1) / (nrep + 1)
            x = p["x"] + (nd["x"] - p["x"]) * f
            y = p["y"] + (nd["y"] - p["y"]) * f
            if poly is not None:
                x, y = pts[j]
                if not site.legal((x, y)):
                    q = poly_slide(site, poly, f, arc_d) if on_d else None
                    if q is not None:
                        x, y, arc_d = q
                    else:
                        x, y = site.nearest((x, y))
                elif on_d:
                    arc_d = max(arc_d, f * Lp_d)
            else:
                x, y = site.nearest((x, y), "x" if abs(nd["x"] - p["x"]) >= abs(nd["y"] - p["y"]) else "y")
            dry.append((x, y))
        chain = [(p["x"], p["y"])] + dry + [(nd["x"], nd["y"])]
        if max(chain_spans(chain)) > REP_REACH_MAX_UM + 1e-6:
            try:
                fix_pts, fix_poly, info = reach_fix_leg(site, p, dict(nd, id=i), poly, chain, REP_REACH_MAX_UM,
                                                        rep_um, even)
            except ValueError as exc:
                if not REP_REACH_REPORT:        # default: fail closed at the first leg
                    raise
                sp = chain_spans(chain)         # --rep-reach-report: list every such leg, keep its default chain
                k = max(range(len(sp)), key=sp.__getitem__)
                row = dict(node=i, a=[p["x"], p["y"]], b=[nd["x"], nd["y"]], span_um=round(sp[k], 2),
                           span=[list(chain[k]), list(chain[k + 1])], error=str(exc))
                nd["reach_unfixed"] = row
                with open(REP_REACH_REPORT, "a") as fh:
                    fh.write(json.dumps(row) + "\n")
                return L, nrep, poly, pts, None, chain
            nrep = len(fix_pts)
            nd["reach_fix"] = {**(nd.get("reach_fix") or {}), **info}   # keeps the reach_balance price
            if info["kind"] == "reach_detour":
                nd["detour"] = [[round(a, 3), round(b, 3)] for a, b in fix_poly]
                nd["detour_um"] = round(info["wire_after_um"] - L, 1)
    return L, nrep, poly, pts, fix_pts, chain


# CLKBAY (DIE-INTEG 12-01, clock_bay_legal): opt-in legalisation of the die clock cells onto block-compatible sites.
#   BAY_MAPS (--bay-maps DIR): {type: free-bay map}: in a mapped type a clock cell sits only on a free bay of the signed /
#   routed view.  ROW_SITES (--clock-row-sites): every other cell inside a partition sits on the block row grid.  BAY_CTX
#   (set by clock_kit) carries the plan and the reach bound.  Module defaults None / False (library callers unchanged); the
#   `kit` command turns ROW_SITES on for built trees (row_sites_default).
BAY_MAPS = None
BAY_MAP_GATE_REC = None      # bay_map_gate.gate record of this kit (kit.json meta)
BM_M3_RESIDUE = False    # --block-metal-m3-residue: the abstract's OBS also gets the real M3 its own OBS does not cover (block_metal.add_obs residue)
BAY_COLUMNS = {}         # --bay-openings + --block-metal: {type: clock_bay_openings.Columns} the legaliser and the cut share
EXTRA_TAPS_MODE = "late"  # --extra-taps-mode: late (die-owned taps never take part in the tree solve) | solve (ordinary sinks)
EXTRA_PART_REGION = None  # {die-owned part: region} of the late attach
EXTRA_TAPS = None        # --extra-taps FILE: die-owned clock taps (die_owned.load_extra_taps)
DIE_CELLS = []           # --die-cells: [(name, x0, y0, x1, y1)] um of die-owned cells (die_owned.load_die_cells)
START_GL = None          # --start-gl: {dir, root_rects} (start_gl.py): REAL START cells instead of the NOT-REAL anchors; None = nothing changes
DIE_CELLS_FILE = None    # the --die-cells file, read ONCE in main (die_owned.read_die_cells_file): the cells are parsed from these bytes, the kit copies and records them
DIE_CELL_MAPS = None     # --die-cell-bays DIR: {type: flop-sized BayMap}
BAY_DME = False          # --bay-dme: the tree builder itself sites on / by bays (clock_site: SiteMap.bay)
BAY_REUSE_UM = 0.0       # --bay-reuse-um: a mapped type's cells first take bays another instance already uses
BAY_CELL_SECS = None     # --bay-cell-secs: per-cell time budget of the bay legaliser (None / 0: none, as before); a cell out of time is listed
BAY_LEVEL_SKEW_UM = None  # --bay-level-skew-um: fail the kit when the legaliser changes the root-to-node wire length of two nodes of one level by more than UM relative to each other
ROW_SITES = False
BAY_CTX = None


def row_sites_default(flag, tree_json=None):
    """kit --clock-row-sites: explicit flag wins; unset = on for a tree this run builds, off for a stamped tree"""
    return bool(flag) if flag is not None else not tree_json


def level_skew(nodes, before, after, limit_um=None):
    """DIE-QC2 12-23 (PR-REVIEW-4 on #828, point 2): the bay legaliser moves cells by bays, not by levels, and reach_balance (the pad of the
    branches next to a reach-fixed leg) ran BEFORE it.  What remains to check is the change of the wire from the root to each node: per level
    the spread (max - min) of (after - before) over its nodes; a node moved 20 um further than its sibling is 20 um of wire later.
    -> {level: spread_um} (worst first in 'worst'); raises ValueError over limit_um (None: report only)"""
    def path(pos, i):
        d, n = 0.0, i
        while nodes[n]["parent"] is not None:
            p = nodes[n]["parent"]
            d += abs(pos[n][0] - pos[p][0]) + abs(pos[n][1] - pos[p][1])
            n = p
        return d
    delta = defaultdict(list)
    for i, nd in nodes.items():
        delta[nd.get("level", 0)].append(path(after, i) - path(before, i))
    spread = {lv: round(max(v) - min(v), 1) for lv, v in sorted(delta.items())}
    worst = max(spread.items(), key=lambda t: t[1]) if spread else (None, 0.0)
    out = dict(per_level_um=spread, worst_level=worst[0], worst_um=worst[1], limit_um=limit_um)
    if limit_um is not None and worst[1] > limit_um + 1e-6:
        raise ValueError(f"--bay-level-skew-um {limit_um:g}: the bay legaliser changed the wire to the nodes of level {worst[0]} by a spread "
                         f"of {worst[1]:g} um: the per-level balance of the tree no longer holds (re-run reach_balance / the die STA)")
    return out


def bayleg_dump_state(base, make_state):
    """OT_BAYLEG_STATE: the inputs of the bay legaliser, pickled once before it runs to <base>.<n> (written to .part and renamed, so a file that
    exists is complete) for offline replay; not a resume point.  make_state is called here so that an error building the state is caught too:
    a dump problem is reported on stderr and never stops the kit.  Returns the path written, or None."""
    part = None
    try:
        import pickle
        state = make_state()
        n = 1
        while os.path.exists(f"{base}.{n}"):
            n += 1
        part = f"{base}.{n}.part"
        with open(part, "wb") as fh:
            pickle.dump(state, fh)
        os.rename(part, f"{base}.{n}")
        print(f"[baylegal] state written {base}.{n}", file=sys.stderr, flush=True)
        return f"{base}.{n}"
    except Exception as exc:                                  # noqa: BLE001 - nothing here may kill the kit
        print(f"[baylegal] state dump failed ({type(exc).__name__}: {exc}); continuing", file=sys.stderr, flush=True)
        try:
            if part and os.path.exists(part):
                os.remove(part)
        except OSError:
            pass
        return None


def bayleg_report_failure(exc, dump_path=None):
    """a LegalError: one stderr line per failed cell (reason: reach / occupied_or_pruned / ..., the edges with length, limit and excess); with
    OT_BAYLEG_DUMP a json {failed, msg} too.  Never raises: the caller re-raises the LegalError itself."""
    try:
        failed = getattr(exc, "failed", None) or []
        print(f"[baylegal] LegalError: {len(failed)} failed cells", file=sys.stderr, flush=True)
        for x in failed:
            print("[baylegal] FAILED " + json.dumps(x, default=str), file=sys.stderr, flush=True)
        if dump_path:
            with open(dump_path, "w") as fh:
                json.dump(dict(failed=failed, msg=str(exc)[:4000]), fh, default=str)
    except Exception as e2:                                   # noqa: BLE001
        print(f"[baylegal] failure report failed ({type(e2).__name__}: {e2})", file=sys.stderr, flush=True)


def bay_legalize(nodes, place, parent_of, node_buf, tap_ports, site):
    """-> place with every cell legal under BAY_MAPS / ROW_SITES (reach and one-cell-per-site inside the choice); node
    xy (and the ends of a recorded detour path) follow their buffers; the report goes to BAY_CTX['report']"""
    import clock_bay_legal
    here = {c for c, _, _ in place}
    pins = defaultdict(list)
    for tp, x, y, part, port, i in tap_ports:
        driver = node_buf[i]
        for c in [f"q{i}_{tp}"] + [f"p{i}_{tp}_{j}" for j in range(64, -1, -1)]:
            if c in here:
                driver = c
                break
        pins[driver].append((x, y))
    # die geometry rules on the whole cell body, from the plain point map (a body-offset clock_site is not offset twice)
    legal, bay_ok = (None, None) if site is None else clock_bay_legal.body_rules(SiteMap(BAY_CTX["P"]))
    before_xy = {i: (nd["x"], nd["y"]) for i, nd in nodes.items()}
    if os.environ.get("OT_BAYLEG_STATE"):
        bayleg_dump_state(os.environ["OT_BAYLEG_STATE"], lambda: dict(
            place=list(place), parent_of=dict(parent_of), pins={k: list(v) for k, v in pins.items()}, reach_um=BAY_CTX["reach_um"],
            reuse_um=BAY_REUSE_UM, row_sites=ROW_SITES, has_site=site is not None, die_cells=list(DIE_CELLS),
            bay_columns_types=sorted(BAY_COLUMNS or {}), cell_secs=BAY_CELL_SECS))
    try:
        place, report = clock_bay_legal.legalize(BAY_CTX["P"], place, parent_of, pins, BAY_MAPS, ROW_SITES,
                                                 BAY_CTX["reach_um"], legal=legal, bay_ok=bay_ok, reuse_um=BAY_REUSE_UM,
                                                 cell_secs=BAY_CELL_SECS,
                                                 bay_check=(lambda tn, a, b: tn not in BAY_COLUMNS or len(BAY_COLUMNS[tn](a, b)) == 2)
                                                 if BAY_COLUMNS else None, blocked=[r[1:] for r in DIE_CELLS])
    except clock_bay_legal.LegalError as e:
        bayleg_report_failure(e, os.environ.get("OT_BAYLEG_DUMP"))
        raise
    BAY_CTX["report"] = report
    xy = {c: (x, y) for c, x, y in place}
    report["level_skew"] = level_skew(nodes, before_xy, {i: xy[node_buf[i]] for i in nodes}, BAY_LEVEL_SKEW_UM)
    for i, nd in nodes.items():
        nd["x"], nd["y"] = xy[node_buf[i]]
    for i, nd in nodes.items():
        if nd.get("detour"):
            p = nodes[nd["parent"]]
            nd["detour"] = [[p["x"], p["y"]]] + [list(q) for q in nd["detour"][1:-1]] + [[nd["x"], nd["y"]]]
    return place


def tree_netlist(nodes, taps, rep_um=450.0, site=None, tap_pad=None, tap_pad_sites=None, clock_cell="buf", pinned=None,
                 tap_pad_cell="buf"):
    """buffered tree: a BUF at every node (branch / leaf driver), repeaters every rep_um along each leg.
    tap_pad (DIE-KV-5 opt-in --tap-pad, METHODOLOGY 12.8 plan-computed per-tap sizing): {tap port: n} puts n BUF cells in
    series between the tap's leaf net and the tap (insertion-delay balancing of a light, pruned branch); default None =
    byte-identical netlist.
    clock_cell='inv' (DIE-QC-11 opt-in --clock-cell inv): every node driver and leg repeater is CLK_INV (same footprint and
    sites), so the rise/fall asymmetry alternates sign stage by stage instead of accumulating; a tap whose root->tap
    inverter count is odd gets ONE CLK_INV at the tap (instance q<node>_<tap>, placed like a tap pad), so every tap sees the
    true clock polarity by construction.  nodes[i]['inv_parity'] = inverter count parity at the node output.
    Default 'buf': byte-identical netlist.
    tap_pad_cell='inv' (DIECLK 12-06, tap_pad_balance.py; tap-pad JSON key "cell": "inv"): the pad cells are CLK_INV and
    every count must be even, so a pad keeps the tap polarity and adds no rise/fall difference (measured 20-stage chains:
    BUFx24 fall - rise +2.65 ps TT per cell, CKINVDCx16 pair 0.06 ps).  Default 'buf': byte-identical netlist.
    pinned: node ids whose buffer keeps its xy through physical_pack (C-DIECLOCK-TRUNK-UNPINNED pinned trunk nodes).
    -> (verilog, placements [(inst, x, y)], tap ports [(port, x, y)], node_buf {node id: inst}, path {tap port: [inst]})"""
    if clock_cell not in ("buf", "inv", "inv2"):
        raise ValueError(f"clock_cell {clock_cell!r}: buf, inv or inv2")
    if tap_pad_cell not in ("buf", "inv"):
        raise ValueError(f"tap_pad_cell {tap_pad_cell!r}: buf or inv")
    if tap_pad_cell == "inv":
        odd = sorted(k for k, n in (tap_pad or {}).items() if int(n) % 2)
        if odd:
            raise ValueError(f"--tap-pad cell inv: odd pad count (polarity) on {odd[:5]}")
    pad_lib = CLK_INV if tap_pad_cell == "inv" else BUF
    even = clock_cell == "inv2"
    if even:
        clock_cell = "inv"
    CELL = CLK_INV if clock_cell == "inv" else BUF
    par_in = {}
    # ECO-RELAY-REACH (HEAD-TILE-R4 11-29, COORD): under the physical-reach model (DME_ACTUAL_MAX_UM) every emitted leg must be one
    # legal chain with hops <= the bound.  tree_eco (drop_chain) leaves moved / re-hung legs without a physical chain, and the HEAD
    # hd_tile pocket kit (4488 keepout rects) exported 69 legs over 405 um (worst 1004, PACK-REACH-DIAG).  Two steps:
    # (1) BEFORE reach_balance: a snake whose chain [parent] + snake + [node] has a hop over the bound is stale (tree_eco moved the
    #     node -- hd_tile leaf 28245 now 830 um from its parent behind a 3-point snake left at the parent -- but kept the base
    #     tree's elongation points).  It is dropped, so reach_balance sees a plain leg it reach-fixes AND balances.
    # (2) AFTER reach_balance: a chain-less, unfixed leg whose plain layout still has a hop over the bound (a keepout piled its
    #     site.nearest repeaters at one end) gets physical_leg (keepout-aware siting + legal-detour repair) with the stage-count
    #     parity of the plain layout it replaces (tree_eco / clksite_stamp set inv_parity from that plain count; repairs add
    #     stages in pairs).  Pinned trunk legs (C-DIECLOCK-TRUNK-UNPINNED), snakes, matching DME routes and reach-fixed legs
    #     keep their layout; a leg whose chain cannot be built legally keeps the plain layout (the post-pack check reports it).
    global EVEN_LEGS
    relay_on = DME_ACTUAL_MAX_UM is not None and site is not None
    pin_ids = set(pinned or ())
    nstale = 0
    if relay_on:
        for i, nd in sorted(nodes.items()):
            if nd["parent"] is None or nd.get("physical_leg") or not nd.get("snake"):
                continue
            p = nodes[nd["parent"]]
            ch = [(p["x"], p["y"])] + [tuple(c) for c in nd["snake"]] + [(nd["x"], nd["y"])]
            if max(_man(a, b) for a, b in zip(ch, ch[1:])) > DME_ACTUAL_MAX_UM + 1e-6:
                nd["stale_snake"] = nd.pop("snake")
                nstale += 1
    if REP_REACH_MAX_UM is not None and REP_REACH_BALANCE and site is not None:
        root0 = next(i for i, nd in nodes.items() if nd["parent"] is None)
        nodes[root0]["reach_balance"] = reach_balance(nodes, site, rep_um, even,
                                                      keep_parity=clock_cell == "inv" and not even and bool(pinned))
    if relay_on:
        nrel = nfail = 0
        for i, nd in sorted(nodes.items()):
            if (nd["parent"] is None or nd.get("physical_leg") or nd.get("snake") or i in pin_ids
                    or nd.get("reach_fix")):
                continue
            p = nodes[nd["parent"]]
            pa, q = (p["x"], p["y"]), (nd["x"], nd["y"])
            r = nd.get("route")
            if r and _man(r[0], pa) < 1e-3 and _man(r[-1], q) < 1e-3:
                continue
            lay = _leg_layout(i, {k: v for k, v in nd.items() if k not in ("detour", "detour_um", "reach_fix")}, p, site,
                              rep_um, even)
            plain, dry = lay[1], lay[5]
            if lay[4] is None and dry and max(_man(a, b) for a, b in zip(dry, dry[1:])) <= DME_ACTUAL_MAX_UM + 1e-6:
                continue
            old_even = EVEN_LEGS
            EVEN_LEGS = True
            try:
                with leg_parity((plain + 1) & 1):
                    pl = physical_leg(site, pa, q, rep_um)
            except ValueError:
                nfail += 1
                continue
            finally:
                EVEN_LEGS = old_even
            if (pl["stages"] - plain - 1) % 2 or not all(site.legal(tuple(c)) for c in pl["chain"]):
                nfail += 1
                continue
            nd["physical_leg"] = pl
            nrel += 1
        if nrel or nfail or nstale:
            print(f"ECO-RELAY-REACH dropped {nstale} stale over-bound snakes before reach_balance; relaid {nrel} over-bound "
                  f"chain-less legs as physical legs (bound {DME_ACTUAL_MAX_UM:g} um); {nfail} could not be built legally "
                  f"(plain layout kept)", flush=True)
    cells, place, wires = [], [], []
    node_buf, parent_of = {}, {}
    off_leg = []
    import clock_multi_driver as CMD
    multi = CMD.used(nodes)
    if multi and (DME_ACTUAL_MAX_UM is not None or BAY_CTX is not None or clock_cell != "buf"):
        raise ValueError("nodes with drivers / cell / wire_um: every cell is placed by the tree; not with a pass that moves cells "
                         "(physical DME, bay legalizer) or adds inverters (--clock-cell inv)")
    k = 0

    def net(i):
        return f"n{i}"
    # node buffers
    for i, nd in nodes.items():
        node_buf[i] = f"b{i}"
    for i, nd in sorted(nodes.items()):
        nrep = 0
        if nd["parent"] is None:
            src = "root"
            if even:            # inv2: 2-stage root (true polarity at the root node)
                cells.append(f"  {CLK_INV} b{i}_r (.A(root), .Y(nr{i}));")
                wires.append(f"nr{i}")
                q0 = (nd["x"] + 1.62, nd["y"])
                if site is not None and not site.legal(q0):
                    q0 = site.nearest(q0)
                place.append((f"b{i}_r", q0[0], q0[1]))
                src = f"nr{i}"
        else:
            p = nodes[nd["parent"]]
            L, nrep, poly, pts, fix_pts, _ = _leg_layout(i, nd, p, site, rep_um, even)
            src = f"{net(nd['parent'])}"
            prev_inst = node_buf[nd["parent"]]
            on_leg = REP_ON_LEG and poly is not None and not nd.get("snake")
            Lp = polyline_points(poly, [])[1] if on_leg else 0.0
            arc = 0.0
            for j in range(nrep):
                f = (j + 1) / (nrep + 1)
                x = p["x"] + (nd["x"] - p["x"]) * f
                y = p["y"] + (nd["y"] - p["y"]) * f
                inst = f"r{i}_{j}"
                if fix_pts is not None:
                    x, y = fix_pts[j]
                elif poly is not None:
                    x, y = pts[j]
                    if not site.legal((x, y)):
                        q = poly_slide(site, poly, f, arc) if on_leg else None
                        if q is not None:
                            x, y, arc = q
                        else:
                            x, y = site.nearest((x, y))
                    elif on_leg:
                        arc = max(arc, f * Lp)
                elif site is not None:
                    x, y = site.nearest((x, y), "x" if abs(nd["x"] - p["x"]) >= abs(nd["y"] - p["y"]) else "y")
                o = f"rn{i}_{j}"
                cells.append(f"  {CELL} {inst} (.A({src}), .Y({o}));")
                wires.append(o)
                place.append((inst, x, y))
                parent_of[inst] = prev_inst
                prev_inst = inst
                src = o
                if REP_OFF_LEG_MAX_UM is not None:
                    leg = (nd["detour"] if fix_pts is not None and nd.get("detour") else
                           poly if poly is not None else [(p["x"], p["y"]), (nd["x"], nd["y"])])
                    d = off_leg_um((x, y), leg)
                    if d > REP_OFF_LEG_MAX_UM:
                        off_leg.append((round(d, 1), inst, nd.get("dme")))
            parent_of[node_buf[i]] = prev_inst
        if clock_cell == "inv":
            pp = (1 if even else 0) if nd["parent"] is None else nodes[nd["parent"]]["inv_parity"]
            nd["inv_parity"] = (pp + (nrep if nd["parent"] is not None else 0) + 1) % 2
            if even and nd["inv_parity"] != node_pol(nd):
                raise ValueError(f"inv2: node {i} odd polarity (even legs violated)")
            if even and nd["inv_parity"] and nd["taps"]:
                raise ValueError(f"inv2 edge-alt: node {i} carries taps at inverted polarity")
        cells.append(f"  {nd.get('cell') or CELL} {node_buf[i]} (.A({src}), .Y({net(i)}));")
        wires.append(net(i))
        place.append((node_buf[i], nd["x"], nd["y"]))
        if nd.get("drivers"):
            c_, p_ = CMD.rows(i, nd, node_buf[i], src, net(i), nd.get("cell") or CELL)
            cells += c_
            place += p_
            parent_of.update({q[0]: prev_inst for q in p_ if nd["parent"] is not None})
    if off_leg:
        off_leg.sort(reverse=True)
        raise ValueError(f"--rep-off-leg-max {REP_OFF_LEG_MAX_UM:g}: {len(off_leg)} leg repeaters placed off their planned "
                         f"leg in {len({r for _, _, r in off_leg})} regions, worst {off_leg[:5]}")
    tap_ports = []
    for i, nd in sorted(nodes.items()):
        for (part, port, x, y) in nd["taps"]:
            tp = f"t_{sv(part)}__{port}"
            tap_ports.append((tp, x, y, part, port, i))
            src = net(i)
            prev_inst = node_buf[i]
            for j in range(int((tap_pad or {}).get(tp, 0))):
                inst, o = f"p{i}_{tp}_{j}", f"pn{i}_{tp}_{j}"
                cells.append(f"  {pad_lib} {inst} (.A({src}), .Y({o}));")
                wires.append(o)
                explicit = tp in (tap_pad_sites or {})
                if explicit:
                    rows = tap_pad_sites[tp]
                    if len(rows) != int((tap_pad or {}).get(tp, 0)):
                        raise ValueError(f"--tap-pad sites {tp}: count does not match pad buffers")
                    q = tuple(rows[j])
                    if len(q) != 2 or not all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                               and math.isfinite(v) for v in q):
                        raise ValueError(f"--tap-pad sites {tp}: finite x/y required")
                    if site is not None and not site.legal(q):
                        raise ValueError(f"--tap-pad sites {tp}: declared site {q} is not legal")
                else:
                    q = (nd["x"] + 0.54 * (j + 1), nd["y"])
                    if site is not None and not site.legal(q):
                        q = site.nearest(q)
                place.append((inst, q[0], q[1]))
                parent_of[inst] = prev_inst
                prev_inst = inst
                src = o
            if clock_cell == "inv" and nd["inv_parity"]:
                inst, o = f"q{i}_{tp}", f"qn{i}_{tp}"
                cells.append(f"  {CLK_INV} {inst} (.A({src}), .Y({o}));")
                wires.append(o)
                npad = int((tap_pad or {}).get(tp, 0))
                q = (nd["x"] + 0.54 * (npad + 1), nd["y"])
                if site is not None and not site.legal(q):
                    q = site.nearest(q)
                place.append((inst, q[0], q[1]))
                parent_of[inst] = prev_inst
                prev_inst = inst
                src = o
            cells.append(f"  assign {tp} = {src};")
    v = ["module ctree (root, " + ", ".join(t[0] for t in tap_ports) + ");", "  input root;"]
    v += [f"  output {t[0]};" for t in tap_ports]
    v += [f"  wire {w};" for w in wires]
    v += [c for c in cells if not c.lstrip().startswith("assign")]
    v += [c for c in cells if c.lstrip().startswith("assign")]
    v.append("endmodule")
    if DME_ACTUAL_MAX_UM is not None:
        # FEED/reach-pad legs have no DME physical_leg yet. Retain their actual
        # emitted pre-pack costs too; treating them as zero packing delta hides
        # the clock cost of native-home motion from the model ledger.
        before_xy = {name:(x,y) for name,x,y in place}
        before_cost = {}
        for i,nd in nodes.items():
            if nd.get("parent") is None:
                continue
            chain = [node_buf[i]]
            target = node_buf[nd["parent"]]
            while chain[-1] != target:
                chain.append(parent_of[chain[-1]])
            before_cost[i] = chain_ps([before_xy[c] for c in reversed(chain)])
        place = physical_pack(site,place,pinned={node_buf[i] for i in (pinned or ()) if i in node_buf})
        if BAY_CTX is not None:
            place = bay_legalize(nodes, place, parent_of, node_buf, tap_ports, site)
        pack_broken = []
        xy = {name:(x,y) for name,x,y in place}
        for i,nd in nodes.items():
            nd["x"],nd["y"] = xy[node_buf[i]]
        for i,nd in nodes.items():
            if nd.get("parent") is None:
                continue
            old = nd.get("physical_leg")
            chain = [node_buf[i]]
            target = node_buf[nd["parent"]]
            while chain[-1] != target:
                chain.append(parent_of[chain[-1]])
            pts = tuple(xy[c] for c in reversed(chain))
            hop = max(_man(a,b) for a,b in zip(pts,pts[1:]))
            if hop > DME_ACTUAL_MAX_UM+1e-6:
                # PACK-REACH-DIAG 11-29: name every broken leg (node, packed hop, pre-pack hop, the cells moved most) so the
                # re-plan can see whether a keepout pushed one cell or the leg itself was planned at the limit
                pre = tuple(before_xy[c] for c in reversed(chain))
                mv = sorted(((round(_man(before_xy[c], xy[c]), 1), c) for c in chain), reverse=True)[:3]
                pack_broken.append((round(hop, 1), i, round(max(_man(a,b) for a,b in zip(pre,pre[1:])), 1), mv))
                continue
            nd["physical_leg"] = dict(chain=pts,stages=len(pts)-1,delay_ps=chain_ps(pts),
                                      wire_um=sum(_man(a,b) for a,b in zip(pts,pts[1:])),
                                      repairs=old.get("repairs",()) if old else (),
                                      packing_delay_delta_ps=chain_ps(pts)-before_cost[i],
                                      prepack_delay_ps=before_cost[i])
            nd["detour"] = [list(q) for q in pts]
            pa = nodes[nd["parent"]]
            nd["detour_um"] = round(nd["physical_leg"]["wire_um"]-_man((pa["x"],pa["y"]),(nd["x"],nd["y"])),1)
        if pack_broken:
            pack_broken.sort(reverse=True)
            raise ValueError("body home allocation broke physical clock reach; re-plan before build: %d legs over %g um, "
                             "worst (packed hop, node, pre-pack hop, [(moved um, cell)]) %s"
                             % (len(pack_broken), DME_ACTUAL_MAX_UM, pack_broken[:8]))
    elif BAY_CTX is not None:
        place = bay_legalize(nodes, place, parent_of, node_buf, tap_ports, site)
    return "\n".join(v) + "\n", place, tap_ports, node_buf, parent_of


EDGES_HDR = "# OT_EDGES v1"   # FLOW-ONEMODEL-2: both-edge clock arrival readout (see clock_edge_readout)


def clock_parity(verilog):
    """{instance: inverter-count parity (0/1) at its Y}, {tap port: parity} of a clock tree netlist (ctree.v form: one
    '.A(net), .Y(net)' cell per line, 'assign tap = net', source port 'root')"""
    drv = {}
    for m in re.finditer(r"^\s+(\S+) (\S+) \(\.A\((\S+)\), \.Y\((\S+)\)\);", verilog, re.M):
        drv[m.group(4)] = (m.group(1), m.group(2), m.group(3))
    par = {"root": 0}

    def parity(net):
        st = []
        while net not in par:
            st.append(net)
            net = drv[net][2]
        v = par[net]
        for n in reversed(st):
            v = (v + ("INV" in drv[n][0])) % 2
            par[n] = v
        return v
    cells = {drv[n][1]: parity(n) for n in drv}
    taps = {m.group(1): parity(m.group(2)) for m in re.finditer(r"assign (\S+) = (\S+);", verilog)}
    return cells, taps


def clock_edge_readout(verilog, path, period=str(die_sta.PERIOD_PS), cells="b*", tap_slew=False, prefix=""):
    """FLOW-ONEMODEL-2 (COORD 10-28): Tcl lines writing the clock arrivals of BOTH source edges at every tap AND every
    clock cell, so every die proof carries measured fall arrivals by construction (no rise + T/2 anywhere).
    PATH gets: header EDGES_HDR; 'T port late early [slew]' = source RISING edge at the tap (period - slack_max_rise,
    slack_min_rise: output delay 0, the root is a data input at 0, so both transitions launch at t=0); 'F port late
    early [slew]' = source FALLING edge at the tap (sampling instant T/2 + F); 'N cell late early' / 'M cell late
    early' = source rise / fall edge at the cell output, POLARITY-RESOLVED: at an odd-inverter-parity output the
    source rise is the Y fall (clock_parity), so N and M stay true source edges in buf, inv and inv2 trees.  Taps must
    be true polarity (die_trial adds the parity inverter); an odd tap raises.  prefix: instance prefix in the routed
    design (combo/clock-only GRT 'ck_'; printed names drop it).  cells: the get_cells glob(s) of the readout."""
    cp, tp = clock_parity(verilog)
    odd_t = sorted(t for t, v in tp.items() if v)
    if odd_t:
        raise ValueError(f"clock_edge_readout: {len(odd_t)} tap(s) of inverted polarity, e.g. {odd_t[:3]}")
    odd = sorted(prefix + c for c, v in cp.items() if v)
    nm = f"[string range [get_full_name $i] {len(prefix)} end]" if prefix else "[get_full_name $i]"
    sl = " [get_property $p slew_max_{e}]" if tap_slew else ""
    return ["set ot_odd [dict create" + "".join(f" {c} 1" for c in odd) + "]",
            f"set fh [open {path} w]",
            f"puts $fh \"{EDGES_HDR} T/N=source rise F/M=source fall (late early), polarity-resolved\"",
            # arrival at a port = period - slack (output delay 0); at a cell output pin = its arrival property
            "foreach p [get_ports t_*] { set n [get_full_name $p]; "
            "set smx [get_property $p slack_max_rise]; set smn [get_property $p slack_min_rise]; "
            f"puts $fh \"T $n [expr {{{period} - $smx}}] [expr {{$smn}}]" + sl.format(e="rise") + "\" }",
            "foreach p [get_ports t_*] { "
            f"puts $fh \"F [get_full_name $p] [expr {{{period} - [get_property $p slack_max_fall]}}] "
            "[get_property $p slack_min_fall]" + sl.format(e="fall") + "\" }",
            f"foreach i [get_cells {cells}] {{ set q [get_pins [get_full_name $i]/Y]; "
            "if {[dict exists $ot_odd [get_full_name $i]]} { set e fall; set g rise } else { set e rise; set g fall }; "
            f"puts $fh \"N {nm} [get_property $q arrival_max_$e] [get_property $q arrival_min_$e]\"; "
            f"puts $fh \"M {nm} [get_property $q arrival_max_$g] [get_property $q arrival_min_$g]\" }}",
            "close $fh"]


def legalize_stamped_nodes(nodes, site):
    """the kit's own legal-site map decides: an illegal node moves to the nearest legal site and every leg with an illegal
    point (or ends that no longer meet its parent / node) loses its chain, so the kit lays the leg out itself"""
    st = dict(nodes=len(nodes), moved=0, chains_dropped=0)
    for i, v in nodes.items():
        if not site.legal((v["x"], v["y"])):
            q = site.nearest((v["x"], v["y"]))
            v["x"], v["y"] = round(q[0], 3), round(q[1], 3)
            v["req_xy"] = [v["x"], v["y"]]
            st["moved"] += 1
    for i, v in nodes.items():
        pl = v.get("physical_leg")
        if not pl:
            continue
        p = nodes.get(v.get("parent"))
        ends_ok = (p is not None and _man(pl["chain"][0], (p["x"], p["y"])) < 1e-6 and
                   _man(pl["chain"][-1], (v["x"], v["y"])) < 1e-6)
        if not ends_ok or any(not site.legal(tuple(q)) for q in pl["chain"]):
            v.pop("physical_leg", None); v.pop("detour", None)
            st["chains_dropped"] += 1
    return st


STAMPED_INFO = {}             # the last load_stamped_tree: meta.trunk_pin record, ids of the parity nodes fix_parity inserted


def trunk_pin_check(nodes, rec, parity_ids=(), tol_um=1e-3):
    """C-DIECLOCK-TRUNK-UNPINNED: every node of the record (tree_eco meta.trunk_pin.nodes {id: [x, y, parent, level,
    inv_parity]}) must still exist (unless listed in rec.pruned) at its recorded xy, with the recorded level and inv_parity,
    under its recorded parent (a parity node fix_parity inserted on the leg is looked through).  -> [violation dict]"""
    if not isinstance(rec.get("nodes"), dict) or not isinstance(rec.get("pruned", []), list):
        raise ValueError("TRUNK-PIN: meta.trunk_pin is not a tree_eco record ({nodes: {id: [x, y, parent, level, inv_parity]}, "
                         f"pruned: [id]}}); keys {sorted(rec)}")
    par_ids = set(parity_ids or ())
    pruned = set(int(i) for i in rec.get("pruned", ()))
    bad = []
    for k, (x, y, parent, level, inv) in sorted(rec.get("nodes", {}).items(), key=lambda kv: int(kv[0])):
        i = int(k)
        v = nodes.get(i)
        if v is None:
            if i not in pruned:
                bad.append(dict(node=i, why="missing"))
            continue
        why = []
        if _man((v["x"], v["y"]), (x, y)) > tol_um:
            why.append(f"xy {[round(v['x'], 3), round(v['y'], 3)]} != {[x, y]}")
        p = v.get("parent")
        while p in par_ids and p in nodes:
            p = nodes[p].get("parent")
        if p != parent:
            why.append(f"parent {p} != {parent}")
        if v.get("level", 0) != level:
            why.append(f"level {v.get('level', 0)} != {level}")
        if (v.get("inv_parity", 0) & 1) != (inv & 1):
            why.append(f"inv_parity {v.get('inv_parity', 0)} != {inv}")
        if why:
            bad.append(dict(node=i, why="; ".join(why)))
    return bad


def enforce_trunk_pin(nodes, rec, parity_ids=()):
    """the post-netlist TRUNK-PIN assert: raise on any violation of trunk_pin_check, listing the nodes, unless the env
    OT_TRUNK_PIN_WAIVE=<reason> is set (then it is logged and recorded).  -> meta dict"""
    if rec.get("waived"):
        print(f"TRUNK-PIN WAIVED in tree_eco: {rec['waived']}", flush=True)
        return dict(waived=rec["waived"])
    bad = trunk_pin_check(nodes, rec, parity_ids)
    m = dict(checked=len(rec.get("nodes", {})), pruned=len(rec.get("pruned", ())), violations=len(bad),
             parity_nodes=len(parity_ids or ()), **({"unpinned_illegal": rec["unpinned_illegal"]}
                                                     if "unpinned_illegal" in rec else {}))
    print("TRUNK-PIN", json.dumps(dict(m, worst=bad[:20])), flush=True)
    if bad:
        waive = os.environ.get("OT_TRUNK_PIN_WAIVE", "").strip()
        if not waive:
            raise ValueError(f"TRUNK-PIN (C-DIECLOCK-TRUNK-UNPINNED): {len(bad)} pinned trunk nodes changed after the kit "
                             f"netlist (set OT_TRUNK_PIN_WAIVE=<reason> to waive): {bad[:50]}")
        print(f"TRUNK-PIN WAIVED (OT_TRUNK_PIN_WAIVE): {waive}", flush=True)
        m["waived"] = waive
        m["violated_nodes"] = [b["node"] for b in bad]
    return m


def load_stamped_tree(path, site=None, rep_um=150.0):
    """CLKSITE-RESERVE-1115: tree.json (tools/die_plan/clksite_stamp_native.py) -> (nodes {int id: node}, taps [(part, port, x, y)]),
    the shape tree_netlist takes.  Names are re-derived by tree_netlist from the node ids (b<id>, r<id>_<k>, q<id>_<tap>)."""
    T = json.loads(Path(path).read_text())
    nodes = {int(k): dict(v) for k, v in T["nodes"].items()}
    by = {}
    for t in T["taps"]:
        by.setdefault(t["node"], []).append((t["part"], t["tap"], t["xy"][0], t["xy"][1]))
    for i, v in nodes.items():
        v["taps"] = by.get(i, [])
        v["kids"] = list(v.get("kids", []))
    st = legalize_stamped_nodes(nodes, site) if site is not None else dict(nodes=len(nodes), moved=0, chains_dropped=0)
    import clock_multi_driver as CMD
    multi = CMD.used(nodes)
    f = CMD.validate(nodes, st["moved"] if multi else 0)
    if f:
        raise ValueError(f"tree with several drivers per net: {len(f)} findings: " + "; ".join(f[:5]))
    STAMPED_INFO.clear()
    STAMPED_INFO["inversions"] = (T.get("meta") or {}).get("inversions")
    STAMPED_INFO["trunk_pin"] = (T.get("meta") or {}).get("trunk_pin")
    if site is not None and not multi:          # exact parity fix on the kit's own site map (clksite_stamp_native.fix_parity)
        import clksite_stamp_native as _csn
        fp = _csn.fix_parity(nodes, rep_um, site)
        st["parity"] = fp["stats"]
        STAMPED_INFO["parity_ids"] = list(fp["ids"])
    print("STAMPED-TREE", json.dumps(st))
    return nodes, [(t["part"], t["tap"], t["xy"][0], t["xy"][1]) for t in T["taps"]]


def sink_offsets_model(path, P, ratio=1.0):
    """{(part, kit port): model ps} of a --region-dme-sink-offsets file; keys t_<part>__<port> or <part>/<port>.
    A key naming no plan part fails (no silent drop)."""
    raw = json.loads(Path(path).read_text())
    raw = raw.get("offsets_ps", raw)
    out = {}
    for k, v in raw.items():
        if k.startswith("t_") and "__" in k:
            part, port = k[2:].rsplit("__", 1)
        elif "/" in k:
            part, port = k.split("/", 1)
        else:
            raise ValueError(f"--region-dme-sink-offsets key {k!r}: t_<part>__<port> or <part>/<port>")
        if part not in P.parts:
            raise ValueError(f"--region-dme-sink-offsets key {k!r}: part {part} not in the plan")
        out[(part, port)] = float(v) / ratio
    return out


TREE_FORMS = ("htree", "spine_fishbone", "link_fishbone", "link_htree")
# schema clock.spine.topology -> die_trial --tree-form values that build that topology (schema enum: htree, fishbone, mesh, link_htree)
TOPOLOGY_FORMS = {"htree": ("htree",), "link_htree": ("link_htree",), "fishbone": ("spine_fishbone", "link_fishbone"), "mesh": ()}


def check_tree_form(P, tree_form, waiver=None):
    """DIE-QC2 12-22: the plan declares its die clock topology (clock.spine.topology; QC link_htree with region map + feed: K, DEPTH and
    sched_lat are planned for exactly that form).  The form the kit builds (the DEFAULT htree included) must be one the topology allows:
    htree: htree; link_htree: link_htree; fishbone: spine_fishbone, or link_fishbone only when the plan carries clock.spine.region_map AND
    feed; mesh or an unknown value: none.  A tree of record used directly (--tree-json) replaces the built tree and is not judged here.
    Anything else is refused unless waived by name (OT_TREE_FORM_WAIVER=<plan topology>:<tree form>[,..]; TRIAL kits only).
    A plan without clock.spine.topology is not judged."""
    clock = getattr(P, "clock", None)                                 # a plan object without clock (minimal fixtures, older plans) declares no topology
    spine = (clock.get("spine") if isinstance(clock, dict) else None) or {}
    topo = spine.get("topology")
    if topo is None or STAMPED_TREE_JSON:
        return None
    ok = TOPOLOGY_FORMS.get(topo, ())
    if topo == "fishbone" and tree_form == "link_fishbone" and not (spine.get("region_map") and spine.get("feed")):
        ok = tuple(f for f in ok if f != "link_fishbone")
    if tree_form in ok:
        return None
    waived = set((waiver if waiver is not None else os.environ.get("OT_TREE_FORM_WAIVER", "")).replace(" ", "").split(","))
    if f"{topo}:{tree_form}" in waived:
        return f"{topo}:{tree_form}"
    raise ValueError(f"--tree-form {tree_form} contradicts the plan's clock.spine.topology {topo} (allowed: {', '.join(ok) or 'none'}; its K / "
                     f"DEPTH / region map / feed are planned for that form); build with one of them or waive by name: "
                     f"OT_TREE_FORM_WAIVER={topo}:{tree_form} (TRIAL only)")


def tree_root(nodes):
    """the root node of a clock tree = its only node without a parent.  A stamped tree may number it freely."""
    roots = [i for i, nd in nodes.items() if nd["parent"] is None]
    if len(roots) != 1:
        raise ValueError(f"clock tree has {len(roots)} roots: {roots[:5]}")
    return nodes[roots[0]]


def clock_kit(P, out, leaf_um, rep_um, full_depth=False, site_legal=False, site_slide=False, regions=None, tree_form="htree",
              tree_opts=None, slice_spine=False, spine_top_leaf_um=50.0, slice_rows=None, tap_pad=None, clock_rc="ndr",
              slice_balance=False, region_dme=False, region_dme_only=None, region_dme_early=None,
              region_dme_early_ff=None, region_dme_snake=None, clock_cell="buf", region_dme_early_mode="hang",
              cell_paths=False, region_dme_early_merge_only=None, rep_actual_max=None):
    check_tree_form(P, tree_form)
    global DME_TEMPLATE_TYPES
    DME_TEMPLATE_TYPES = {n: q["type"] for n, q in P.parts.items()} if DME_TEMPLATE else None
    global EVEN_LEGS, DME_STREET_VGAPS, DME_STREET_VGAP_HALF
    EVEN_LEGS = clock_cell == "inv2"
    if DME_STREET_VLAYER:       # CLKLOC-4 --region-dme-street-vlayer: PG-free vertical gap centres of that layer
        DME_STREET_VGAPS = street_vgaps(P, DME_STREET_VLAYER)
        DME_STREET_VGAP_HALF = street_vgap_half(P, DME_STREET_VLAYER)
        if not DME_STREET_VGAPS:
            raise ValueError(f"--region-dme-street-vlayer {DME_STREET_VLAYER}: no vertical die PG stripes on that layer")
    out = Path(out)
    if region_dme_early and region_dme != "delay":
        raise ValueError("--region-dme-early needs --region-dme delay")
    if region_dme_early_ff and not region_dme_early:
        raise ValueError("--region-dme-early-ff needs --region-dme-early")
    if region_dme_early_mode not in ("hang", "merge"):
        raise ValueError("--region-dme-early-mode: hang | merge")
    if region_dme_early_mode != "hang" and not (region_dme_early or DME_SINK_OFFSETS):
        raise ValueError("--region-dme-early-mode merge needs --region-dme-early or --region-dme-sink-offsets")
    if DME_SINK_OFFSETS and region_dme_early_mode != "merge":
        raise ValueError("--region-dme-sink-offsets needs --region-dme-early-mode merge")
    if region_dme_early_merge_only and not region_dme_early:
        raise ValueError("--region-dme-early-merge-only needs --region-dme-early")
    if region_dme_snake and not (region_dme == "delay" and tree_form == "link_htree" and site_slide and not slice_spine):
        raise ValueError("--region-dme-snake needs --region-dme delay with --tree-form link_htree --tree-site-slide")
    if region_dme_only and not (region_dme and tree_form == "link_htree" and site_slide and not slice_spine):
        raise ValueError("--region-dme-only needs --region-dme with --tree-form link_htree --tree-site-slide")
    wire_r, wire_c = WIRE_RC_1X if clock_rc == "1x" else (WIRE_R, WIRE_C)
    if region_dme and not slice_spine and not (tree_form == "link_htree" and site_slide):
        raise ValueError("--region-dme needs --slice-spine or --tree-form link_htree --tree-site-slide")
    if slice_balance and not slice_spine:
        raise ValueError("--slice-balance needs --slice-spine")
    out.mkdir(parents=True, exist_ok=True)
    taps = clock_taps(P)
    extra = []
    if EXTRA_TAPS:          # die-owned taps (START stage / reset-relay flops): ordinary taps of the nearest block tap's region
        import die_owned
        extra = die_owned.load_extra_taps(EXTRA_TAPS, P)
        if regions:
            regions = die_owned.assign_regions(taps, extra, regions)
        if EXTRA_TAPS_MODE == "solve":
            taps = taps + die_owned.tap_tuples(extra)
        else:
            globals()["EXTRA_PART_REGION"] = {e["part"]: regions[e["part"]] for e in extra} if regions else None
    dme_early = None
    if region_dme_early:    # DIE-QC-8 opt-in: declared core early (TT) in DME model ps = early / measured-over-model ratio
        dme_early = {}
        for n, p in P.parts.items():
            for port, _, _, tp in S.core_taps(P, p["type"]):
                e = S.core_tap_early_ps(P, tp, "TT", P.types[p["type"]])
                if e > 0:
                    dme_early[(n, port)] = e / float(region_dme_early)
                    if region_dme_early_ff:   # DIE-QC-9 opt-in: corner-averaged target (TT and FF in model ps)
                        dme_early[(n, port)] = 0.5 * (dme_early[(n, port)]
                                                      + S.core_tap_early_ps(P, tp, "FF", P.types[p["type"]]) / float(region_dme_early_ff))
    if DME_SINK_OFFSETS:     # DIE-CORETAP-1119: per-port offsets REPLACE the plan-derived early (model ps = ps / RATIO)
        dme_early = sink_offsets_model(DME_SINK_OFFSETS, P, float(region_dme_early or 1.0))
    if slice_spine and tree_form != "htree":
        raise ValueError("--slice-spine and --tree-form %s are exclusive opt-ins" % tree_form)
    site = None
    slid_fallback = 0
    spine_info = None
    balanced = None
    if STAMPED_TREE_JSON:   # C-DIECLOCK-TRUNK-UNPINNED (d4): the stamped / eco tree replaces any built tree below, and nothing
        nodes = None        # after the replacement reads the built one (only `site` is needed: the same map the build used)
        if slice_spine and not regions:
            raise ValueError("--slice-spine needs --region-trees")
        if slice_spine or site_slide or site_legal:
            site = clock_site(P)
    elif slice_spine:         # QC-SLICECLK-3 opt-in: spine-column region trees + shared top spine, no slide along a split axis
        if not regions:
            raise ValueError("--slice-spine needs --region-trees")
        site = clock_site(P)
        nodes, spine_info = build_slice_spine_tree(P, taps, regions, leaf_um, site, spine_top_leaf_um,
                                                    json.loads(Path(slice_rows).read_text()) if slice_rows else None,
                                                    region_dme=region_dme,
                                                    dme_rep_um=rep_um if region_dme == "priced" else None,
                                                    dme_delay_rep_um=rep_um if region_dme == "delay" else None)
        moves = []
        for i, nd in sorted(nodes.items()):
            nd["req_xy"] = [nd["x"], nd["y"]]
            if site.legal((nd["x"], nd["y"])):
                continue
            par = (nodes[nd["parent"]]["x"], nodes[nd["parent"]]["y"]) if nd["parent"] is not None else None
            kids = [(nodes[k]["x"], nodes[k]["y"]) for k in nd["kids"]] + [tuple(t[2:4]) for t in nd["taps"]]
            q, c = balanced_site(site, (nd["x"], nd["y"]), par, kids, nd.get("split"))
            if q is None:
                slid_fallback += 1
                q, c = site.nearest((nd["x"], nd["y"])), None
            moves.append(dict(node=i, fixed=bool(nd.get("fixed")), um=round(_man(q, (nd["x"], nd["y"])), 3),
                              imbalance_um=c))
            nd["x"], nd["y"] = round_legal(site, q)
        if slice_balance:   # DIE-QC-3 opt-in: re-balance the legalized region trees (DME merge on legal sites, bug ii)
            balanced = balance_legalize(nodes, site, select=[i for i, nd in nodes.items()
                                                             if nd["parent"] is not None and nd.get("spine") != "top"])
        L = path_lengths(nodes)
        reg_len = defaultdict(list)
        for i, nd in nodes.items():
            for t in nd["taps"]:
                reg_len[regions[t[0]]].append(L[i] + abs(t[2] - nd["x"]) + abs(t[3] - nd["y"]))
        for rn, v in reg_len.items():     # Manhattan root -> tap incl. the leaf->tap leg (balance self-check, um)
            spine_info["regions"].setdefault(rn, {})["root_to_tap_um"] = [round(min(v), 1), round(max(v), 1)]
        imb = [m["imbalance_um"] for m in moves if m["imbalance_um"] is not None]
        spine_info["moved"] = dict(nodes=len(moves), fixed_nodes=sum(m["fixed"] for m in moves),
                                   max_um=max([m["um"] for m in moves], default=0.0),
                                   sum_um=round(sum(m["um"] for m in moves), 1),
                                   zero_cost=sum(1 for v in imb if v <= 1e-6), max_imbalance_um=max(imb, default=0.0))
    elif tree_form in ("link_fishbone", "link_htree"):
        to = dict(tree_opts or {})
        if tree_form == "link_htree":
            to.update(local="none" if region_dme and not region_dme_only else "htree", leaf_um=leaf_um)
            if region_dme_only:
                to["dme_only"] = set(region_dme_only)
        nodes = build_link_fishbone(P, taps, regions, json.loads(Path(to.pop("feed")).read_text()), **to)
    else:
        nodes = (build_spine_fishbone(P, taps, **(tree_opts or {})) if tree_form == "spine_fishbone" else
                 build_htree(P, taps, leaf_um, full_depth, regions))
    if site_slide and not slice_spine and not STAMPED_TREE_JSON:   # opt-in: slide each buffer back along its OWN incoming leg (equal length by construction)
        site = clock_site(P)
        for nd in nodes.values():
            nd["req_xy"] = [nd["x"], nd["y"]]
        for nd in nodes.values():
            if tree_form == "link_htree" and (nd.get("rib") is not None or (nd.get("region_root") is not None and (
                    not region_dme or (region_dme_only and nd["region_root"] not in region_dme_only)))):
                continue        # region H-tree nodes: balance_legalize below
            if nd["parent"] is None:
                q = site.nearest((nd["x"], nd["y"]))
            else:
                par = nodes[nd["parent"]]["req_xy"]
                q = site.slide(nd["req_xy"], par)
                # one downstream path (single kid, or a leaf with one entry): sliding forward along that leg keeps the
                # length too; take the nearer of the two legal slides
                fwd = (nodes[nd["kids"][0]]["req_xy"] if len(nd["kids"]) == 1 and not nd["taps"] else
                       nd["taps"][0][2:4] if not nd["kids"] and len(nd["taps"]) == 1 else None)
                qf = site.slide(nd["req_xy"], fwd) if fwd is not None else None
                dist = lambda c: abs(c[0] - nd["req_xy"][0]) + abs(c[1] - nd["req_xy"][1])
                if qf is not None and (q is None or dist(qf) < dist(q)):
                    q = qf
                if q is None:
                    slid_fallback += 1
                    q = site.nearest(tuple(nd["req_xy"]))
            nd["x"], nd["y"] = round_legal(site,q) if DME_ACTUAL_MAX_UM is not None else (round(q[0],3),round(q[1],3))
        if tree_form == "link_htree" and region_dme_only:   # DIE-QC-4 opt-in: H-tree regions balanced, listed regions DME
            balanced = balance_legalize(nodes, site, skip_regions=set(region_dme_only))
            balanced["region_dme"] = attach_region_dme(nodes, site, taps, regions,
                                                       rep_um=rep_um if region_dme == "priced" else None,
                                                       delay_rep_um=rep_um if region_dme == "delay" else None,
                                                       only=set(region_dme_only), early=dme_early,
                                                       **({"snake": region_dme_snake} if region_dme_snake else {}),
                                                       **({"early_mode": region_dme_early_mode}
                                                          if region_dme_early_mode != "hang" else {}),
                                                       **({"merge_only": set(region_dme_early_merge_only)}
                                                          if region_dme_early_merge_only else {}))
        elif tree_form == "link_htree" and region_dme:   # DIE-QC-3 opt-in: legal-site DME region trees, no re-slide
            balanced = dict(region_dme=attach_region_dme(nodes, site, taps, regions,
                                                         rep_um=rep_um if region_dme == "priced" else None,
                                                         delay_rep_um=rep_um if region_dme == "delay" else None,
                                                         early=dme_early,
                                                         **({"snake": region_dme_snake} if region_dme_snake else {}),
                                                         **({"early_mode": region_dme_early_mode}
                                                            if region_dme_early_mode != "hang" else {}),
                                                         **({"merge_only": set(region_dme_early_merge_only)}
                                                            if region_dme_early_merge_only else {})))
        elif tree_form == "link_htree":
            balanced = balance_legalize(nodes, site)
    elif site_legal and not slice_spine and not STAMPED_TREE_JSON:   # opt-in: every buffer/repeater on a legal channel site; a one-entry leaf drives AT its entry
        site = clock_site(P)
        for nd in nodes.values():
            nd["req_xy"] = [nd["x"], nd["y"]]
            if tree_form == "link_htree" and (nd.get("rib") is not None or nd.get("region_root") is not None):
                continue        # region H-tree nodes: balance_legalize below
            if len(nd["taps"]) == 1 and site.legal(nd["taps"][0][2:4]):
                q = nd["taps"][0][2:4]
            else:
                q = site.nearest((nd["x"], nd["y"]))
            nd["x"], nd["y"] = round_legal(site,q) if DME_ACTUAL_MAX_UM is not None else (round(q[0],3),round(q[1],3))
        if tree_form == "link_htree":
            balanced = balance_legalize(nodes, site)
    if rep_actual_max is not None and site_slide and not slice_spine and not STAMPED_TREE_JSON:
        rehome = tap_reach_rehome(nodes, site, rep_actual_max, rep_um)
        if rehome["moved"] or rehome["unfixed"]:
            (out / "tap_rehome.json").write_text(json.dumps(rehome, indent=1) + "\n")
            print(f"TAP-REHOME moved {len(rehome['moved'])} leaf drivers, unfixed {len(rehome['unfixed'])}", flush=True)
    # Optional explicit plan bays share the existing tap-pad JSON; ordinary
    # {tap_port: count} inputs retain their old placement path.
    pad_cell = (tap_pad or {}).get("cell", "buf")
    if tap_pad and "cell" in tap_pad:
        tap_pad = {k: v for k, v in tap_pad.items() if k != "cell"}
    pad_sites = dict((tap_pad or {}).get("sites", {}))
    if pad_sites:
        tap_pad = {k: v for k, v in tap_pad.items() if k != "sites"}
        unknown_sites = sorted(set(pad_sites) - set(tap_pad))
        if unknown_sites:
            raise ValueError(f"--tap-pad sites: no count for {unknown_sites[:5]}")
        for port, rows in pad_sites.items():
            if len(rows) != int(tap_pad[port]):
                raise ValueError(f"--tap-pad sites {port}: count does not match pad buffers")
    elif tap_pad and "sites" in tap_pad:
        tap_pad = {k: v for k, v in tap_pad.items() if k != "sites"}
    pin_rec = None
    if STAMPED_TREE_JSON:        # CLKSITE-RESERVE-1115: the stamped tree replaces the one built above (same node/tap shape)
        nodes, taps = load_stamped_tree(STAMPED_TREE_JSON, locals().get("site"), rep_um)
        pin_rec = STAMPED_INFO.get("trunk_pin")
    pin_nodes = {int(k) for k in (pin_rec or {}).get("nodes", {})} & set(nodes)
    late = None
    if extra and EXTRA_TAPS_MODE != "solve":      # die-owned taps: late leaves of the finished tree, nothing else changes
        import die_owned
        late, _ = die_owned.attach_late(nodes, extra, EXTRA_PART_REGION, rep_actual_max or DME_ACTUAL_MAX_UM or 405.0)
    global BAY_CTX
    if BAY_MAPS is not None or ROW_SITES:
        if site is None:
            site = clock_site(P)
        BAY_CTX = dict(P=P, reach_um=rep_actual_max or DME_ACTUAL_MAX_UM or 405.0, report=None)
    try:
        v, place, tap_ports, node_buf, parent_of = tree_netlist(nodes, taps, rep_um, site, tap_pad, pad_sites,
                                                                **({"clock_cell": clock_cell} if clock_cell != "buf" else {}),
                                                                **({"tap_pad_cell": pad_cell} if pad_cell != "buf" else {}),
                                                                **({"pinned": pin_nodes} if pin_nodes else {}))
        bay_report = BAY_CTX["report"] if BAY_CTX else None
    finally:
        BAY_CTX = None
    pin_meta = enforce_trunk_pin(nodes, pin_rec, STAMPED_INFO.get("parity_ids", ())) if pin_rec else None
    if STAMPED_TREE_JSON and not pin_rec:
        print("TRUNK-PIN not checked: the stamped tree carries no meta.trunk_pin record (not a tree_eco output)", flush=True)
    if tap_pad:
        unknown = sorted(set(tap_pad) - {t[0] for t in tap_ports})
        if unknown:
            raise ValueError(f"--tap-pad: not a tap port of this tree: {unknown[:5]}")
    (out / "ctree.v").write_text(v)
    import clock_multi_driver as CMD
    if CMD.used(nodes):
        f = CMD.check(v, place, [t[0] for t in tap_ports], CMD.islands_of(P), site.legal if site is not None else None, STAMPED_INFO.get("inversions"))
        print(f"MULTI-DRIVER {'FAIL' if f else 'PASS'} nets with several drivers {sum(1 for n in nodes.values() if n.get('drivers'))} findings {len(f)}", flush=True)
        if f:
            (out / "multi_driver_findings.txt").write_text("\n".join(f) + "\n")
            raise ValueError(f"several drivers per net: {len(f)} findings: " + "; ".join(f[:5]))
    if DETOUR_ADAPTIVE:     # CLK-TOOL-7: widened-search retries of this process (DME fork workers keep their own)
        (out / "detour_adaptive.json").write_text(json.dumps(DETOUR_STATS, indent=1) + "\n")
    segs = []
    for i, nd in nodes.items():
        if nd["parent"] is not None:
            p = nodes[nd["parent"]]
            if nd.get("detour"):         # slid-root fix: the leg runs on its legal detour path
                for (ax, ay), (bx, by) in zip(nd["detour"], nd["detour"][1:]):
                    segs.append((ax, ay, bx, by, nd["level"]))
            else:
                segs.append((p["x"], p["y"], nd["x"], nd["y"], nd["level"]))
    # leaf -> tap last-mile legs (L: horizontal on M8, then vertical on M9)
    leaf_legs = []
    pad_xy = {inst: (x, y) for inst, x, y in place} if tap_pad else {}
    for tp, x, y, part, port, i in tap_ports:
        nd = nodes[i]
        count = int((tap_pad or {}).get(tp, 0))
        prev = (nd["x"], nd["y"])
        for j in range(count):
            q = pad_xy[f"p{i}_{tp}_{j}"]
            leaf_legs.append((*prev, *q))
            prev = q
        leaf_legs.append((*prev, x, y))
    tcl = [f"read_lef {TECH_LEF}", f"read_lef {SC_LEF}",
           "foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] { read_liberty $f }",
           "read_verilog /work/clock/ctree.v", "link_design ctree",
           f"initialize_floorplan -die_area {{0 0 {gen_phys._um(P.W)} {gen_phys._um(P.H)}}} -core_area {{0 0 {gen_phys._um(P.W)} {gen_phys._um(P.H)}}} -site asap7sc7p5t",
           "source /work/clock/make_tracks.tcl"]
    root = tree_root(nodes)
    tcl += clock_port_lines(P, (root["x"], root["y"]), tap_ports)
    require_written_ports(P, tap_ports, NO_VIEW_TAPS_WAIVER, {e["part"] for e in extra}, report_dir=out)      # the parts --extra-taps declared (START stage taps) are skipped, any other unknown part stops
    for inst, x, y in place:
        tcl.append(f"place_inst -name {inst} -location {{{max(0.0, x):.3f} {max(0.0, y):.3f}}} -status PLACED")
    tcl += [f"set_wire_rc -signal -resistance {wire_r:.6e} -capacitance {wire_c:.6e}",
            f"set_wire_rc -clock -resistance {wire_r:.6e} -capacitance {wire_c:.6e}",
            f"create_clock -name vclk -period {die_sta.PERIOD_PS}",
            f"set_driving_cell -lib_cell {BUF} -pin Y [get_ports root]",
            "set_input_delay 0 -clock vclk [get_ports root]",
            f"set_load {TAP_LOAD_FF} [all_outputs]",
            # Apply port loads before RC estimation so the last wire stays in the delay model.
            "estimate_parasitics -placement",
            "set_output_delay 0 -clock vclk [all_outputs]",
            # FLOW-ONEMODEL-2: both source edges at every tap and clock cell (polarity-resolved, clock_edge_readout)
            *clock_edge_readout(v, "/work/clock/arr_$::env(CORNER).txt", period=str(die_sta.PERIOD_PS),
                                cells="{b* r* p*}" if any(int(x) > 0 for x in (tap_pad or {}).values()) else "b*",
                                tap_slew=any(int(x) > 0 for x in (tap_pad or {}).values())),
            "report_checks -path_delay max -group_path_count 1 -format full -fields {cap slew fanout}",
            "puts OT_DONE"]
    (out / "ctree.tcl").write_text("\n".join(tcl) + "\n")
    meta = dict(leaf_um=leaf_um, rep_um=rep_um, **({"full_depth": True} if full_depth else {}),
                **({"tree_form": tree_form, "spine_dme": root.get("spine_dme"),
                    **({"link_feed": root["link_feed"]} if "link_feed" in root else {})}
                   if tree_form != "htree" else {}),
                **({"region_trees": len({n.get("region_root") for n in nodes.values()} - {None})} if regions else {}), buffer=BUF, clock_cell=clock_cell, **({"edge_alt": True} if EDGE_ALT else {}), wire_r_kohm_um=wire_r, wire_c_ff_um=wire_c,
                **({"clock_rc": clock_rc} if clock_rc != "ndr" else {}),
                tap_load_ff=TAP_LOAD_FF, nodes=len(nodes), leaves=sum(1 for n in nodes.values() if n["taps"]),
                repeaters=sum(1 for i, *_ in place if i.startswith("r")), taps=len(tap_ports),
                wire_um=round(sum(abs(a - c) + abs(b - d) for a, b, c, d, _ in segs) +
                              sum(abs(a - c) + abs(b - d) for a, b, c, d in leaf_legs), 1),
                levels=max(n["level"] for n in nodes.values()))
    if TAP_PORT_REPORT:
        meta["tap_port_pin"] = dict(TAP_PORT_REPORT)
    if pin_meta is not None:
        meta["trunk_pin_check"] = pin_meta
    if STAMPED_TREE_JSON:
        meta["build_skipped"] = True
    if tap_pad:
        meta["tap_pad"] = dict(taps=sum(1 for v in tap_pad.values() if v), cells=sum(int(v) for v in tap_pad.values()),
                               max_per_tap=max(int(v) for v in tap_pad.values()),
                               cell=CLK_INV if pad_cell == "inv" else BUF)
    if spine_info is not None:
        meta["slice_spine"] = spine_info
        meta["region_trees"] = len(spine_info["regions"])
    if site is not None:
        bad = {}
        for inst, x, y in place:
            w = site.why((x, y))
            if w:
                bad[w] = bad.get(w, 0) + 1
        meta["site_legal"] = dict(mode="slice_spine" if slice_spine else "slide" if site_slide else "nearest", slide_fallbacks=slid_fallback,
                                  cells=len(place), illegal=bad, forbidden_rects=len(site.forb),
                                  moved_nodes=sum(1 for n in nodes.values() if [n["x"], n["y"]] != n["req_xy"]),
                                  **({"balance": balanced} if balanced is not None else {}))
        # slid-root fix report (new file; kit.json changes only when a leg is detoured): legal-detour legs and every leg
        # whose longest unrepeated span still exceeds rep_um
        xy = {inst: (x, y) for inst, x, y in place}
        spans = defaultdict(float)
        for inst, drv in parent_of.items():
            leg = int(inst[1:].split("_")[0])
            a, b = xy[inst], xy[drv]
            spans[leg] = max(spans[leg], abs(a[0] - b[0]) + abs(a[1] - b[1]))
        det = {i: n["detour_um"] for i, n in nodes.items() if n.get("detour")}
        over = sorted(((round(v, 1), i) for i, v in spans.items() if v > rep_um + 1e-6), reverse=True)
        (out / "leg_spans.json").write_text(json.dumps(dict(rep_um=rep_um, detoured_legs=det, legs_over_rep=len(over),
                                                            worst=[dict(node=i, span_um=v) for v, i in over[:20]])) + "\n")
        if det:
            meta["site_legal"]["detoured_legs"] = len(det)
            meta["site_legal"]["detour_added_um"] = round(sum(det.values()), 1)
        rf = {i: n["reach_fix"] for i, n in nodes.items() if n.get("reach_fix")}
        if rf:                  # CLK-TOOL-4 --rep-reach-max: priced record of every re-placed leg (planner/CA inputs)
            meta["reach_fix"] = dict(
                reach_um=REP_REACH_MAX_UM, legs=len(rf), on_path=sum(v["kind"] == "on_path" for v in rf.values()),
                reach_detour=sum(v["kind"] == "reach_detour" for v in rf.values()),
                feed_legs=sum(1 for i in rf if nodes[i].get("feed")),
                added_stages=sum(v["added_stages"] for v in rf.values()),
                added_wire_um=round(sum(v["added_wire_um"] for v in rf.values()), 3),
                worst_span_before_um=max(v["span_before_um"] for v in rf.values()),
                worst_span_after_um=max(v["span_after_um"] for v in rf.values()),
                note="stages/wire added after the plan balance: re-run CA/related-pair STA on this tree (no plan "
                     "arrival in this tree.json includes them)",
                balance=next((n["reach_balance"] for n in nodes.values() if n.get("reach_balance")), None))
    owned = {e["port"]: dict(die_owned=True, flops=e["flops"]) for e in extra}
    if extra:
        missing = sorted(set(owned) - {t[0] for t in tap_ports})
        if missing:
            raise ValueError(f"--extra-taps: {len(missing)} die-owned taps are not in the built tree, e.g. {missing[:4]}")
        meta["extra_taps"] = dict(mode=EXTRA_TAPS_MODE, **({"late": late} if late else {}), file=str(EXTRA_TAPS), sha256=hashlib.sha256(Path(EXTRA_TAPS).read_bytes()).hexdigest(),
                                  taps=len(extra), flops=sum(e["flops"] for e in extra))
    tree = dict(meta=meta, nodes={i: {k: v for k, v in n.items() if k != "taps"} | dict(ntaps=len(n["taps"]))
                                  for i, n in nodes.items()},
                taps=[dict(port=tp, part=part, tap=port, xy=[x, y], node=i, **owned.get(tp, {}))
                      for tp, x, y, part, port, i in tap_ports],
                node_buf=node_buf, parent_of=parent_of, sites={inst: [round(x, 3), round(y, 3)] for inst, x, y in place})
    if bay_report is not None:
        meta["bay_legal"] = bay_report
        meta["site_origin"] = "lower-left"
    if DME_ACTUAL_MAX_UM is not None:
        from clock_reach import freeze_sites
        meta["physical_dme"] = freeze_sites(tree,DME_ACTUAL_MAX_UM)
        meta["physical_dme"]["packing_cost_delta_max_ps"] = max(
            (abs(n["physical_leg"].get("packing_delay_delta_ps",0.)) for n in nodes.values()
             if n.get("physical_leg")), default=0.)
    if cell_paths or any(int(v) > 0 for v in (tap_pad or {}).values()):
        # DIE-S81-15 --cell-paths (opt-in): the same physical paths without pads, so every leg repeater is a tree-path
        # node in trial_tap_arrivals (start-tree retime candidates at the EXISTING repeaters; netlist unchanged).
        # Physical paths include every repeater and final pad. The geometric
        # node id is retained for region membership, never substituted for the
        # actual padded tap driver during CPPR / depth accounting.
        def cell_path(cell):
            path = [cell]
            while cell in parent_of:
                cell = parent_of[cell]
                path.append(cell)
            return list(reversed(path))
        tree["node_stages"] = {cell: len(cell_path(cell)) for cell, *_ in place}
        for t in tree["taps"]:
            count = int((tap_pad or {}).get(t["port"], 0))
            t["driver"] = f"p{t['node']}_{t['port']}_{count - 1}" if count else node_buf[t["node"]]
            t["path"] = cell_path(t["driver"])
            t["stages_from_root"] = len(t["path"])
    if rep_actual_max is not None:
        from clock_reach import actual_reach
        reach = actual_reach(tree, rep_actual_max)
        # Keep the failed census even though no complete clock tree is published.
        with open(out / "actual_reach.json", "x") as fh:
            json.dump(reach, fh, indent=1)
        if reach["verdict"] != "PASS":
            raise ValueError(f"OT_CLOCK_ACTUAL_REACH {reach['over_count']} edges over {rep_actual_max} um; "
                             f"{len(reach['missing_sites'])} missing sites; see {out / 'actual_reach.json'}")
    (out / "tree.json").write_text(json.dumps(tree) + "\n")
    return nodes, segs, leaf_legs, meta


def reserve_rects(segs, leaf_legs, P):
    """M8 (H) / M9 (V) reservation rectangles of the clock tree wires (NDR_TRACKS tracks wide)."""
    out = []
    for x0, y0, x1, y1, *_ in segs:
        out += _leg_rects(x0, y0, x1, y1, P)
    for x0, y0, x1, y1 in leaf_legs:
        out += _leg_rects(x0, y0, x1, y1, P)
    return out


def _leg_rects(x0, y0, x1, y1, P):
    h = NDR_TRACKS * P.layers["M8"]["pitch_um"] / 2
    v = NDR_TRACKS * P.layers["M9"]["pitch_um"] / 2
    r = []
    if abs(x1 - x0) > 1e-6:          # horizontal run on M8 at y0
        a, b = sorted((x0, x1))
        r.append(("M8", a, y0 - h, b, y0 + h))
    if abs(y1 - y0) > 1e-6:          # vertical run on M9 at x1
        a, b = sorted((y0, y1))
        r.append(("M9", x1 - v, a, x1 + v, b))
    return r


# --------------------------------------------------------------------------------------------------------- GRT kit
def coarse_tracks(P, coarse):
    lines = []
    for n in ("M1", "M2", "M3"):
        lines.append(f"make_tracks {n} -x_offset {coarse / 2:g} -x_pitch {coarse:g} -y_offset {coarse / 2:g} "
                     f"-y_pitch {coarse:g}")
    for n in ("M4", "M5", "M6", "M7", "M8", "M9"):
        L = P.layers[n]
        lines.append(f"make_tracks {n} -x_offset {L['offset_um']:g} -x_pitch {L['pitch_um']:g} "
                     f"-y_offset {L['offset_um']:g} -y_pitch {L['pitch_um']:g}")
    return "\n".join(lines) + "\n"


def pg_stripes(P):
    """[(layer, x0, y0, x1, y1)] of the die PG stripes (die.pg.grid)."""
    import pg_regions
    out = []
    for g in pg_regions.stack13_rows(P.die, P.die.get("pg", {}).get("grid", [])):      # stack-13 die: no die M8/M9 straps
        L = P.layers.get(g["layer"])
        if not L:
            continue
        k = max(1, len(g.get("nets", ["VDD", "VSS"])))
        ext = P.H if L["dir"] == "V" else P.W
        span = P.W if L["dir"] == "V" else P.H
        pos = g["offset_um"]
        while pos < span:
            for j in range(k):
                c = pos + j * g["pitch_um"] / k
                if c + g["width_um"] / 2 > span:
                    continue
                a, b = c - g["width_um"] / 2, c + g["width_um"] / 2
                out.append((g["layer"],) + ((a, 0, b, ext) if L["dir"] == "V" else (0, a, ext, b)))
            pos += g["pitch_um"]
    return out


FT_LAYER_CLASS = {"M4": 0, "M5": 0, "M6": 1, "M7": 1}


def ft_layer_audit(P):
    """F1 (COORD 10-27 19:12, KV-PLAN-DELTA-8): one pin layer per FT bit end to end.  For every type ft slot, compare the
    layer class (M4/M5 lower, M6/M7 upper) of each bit's input-face pin with its output-face pin.  The die abstract
    writes the plan face pins unchanged (they are the hardened pins), so a class switch inside a partition is a plan
    property; this reports it (ft_station_probe derives station layers from the input face).  Returns
    dict(slot_bits, class_switch_bits, by_type{type: switches})."""
    tot = sw = 0
    by = {}
    for tn, t in sorted(P.types.items()):
        if not t.get("ft_slots"):
            continue
        if not any(p["type"] == tn for p in P.parts.values()):
            continue
        pins = defaultdict(dict)
        for bus, bit, ln, *_ in gen_phys.type_pins(P, tn):
            pins[bus][bit] = ln
        n = 0
        for sl in t["ft_slots"]:
            i, o = pins.get(sl["name"] + "_i", {}), pins.get(sl["name"] + "_o", {})
            for b in sorted(set(i) & set(o)):
                tot += 1
                if FT_LAYER_CLASS.get(i[b], -1) != FT_LAYER_CLASS.get(o[b], -2):
                    n += 1
        if n:
            by[tn] = n
        sw += n
    return dict(slot_bits=tot, class_switch_bits=sw, by_type=by)


def ft_nets(P):
    """[(inst, slot, nbits_connected, in_bits, out_bits)] and the die route netlist connections per instance."""
    rows = []
    for n, p in sorted(P.parts.items()):
        t = P.types[p["type"]]
        for s in t.get("ft_slots", []) or []:
            rows.append((n, s["name"], int(s["width"]), int(s.get("stations", 1))))
    return rows


def channel_ports(P):
    """INFRA-FIRST-QC-R21 (NUMBER-CHECK-QC-R20): partition<->partition ports that cross a planned die channel
    (P.channel_of(pid), die.channels[].ports).  Their two faces are NOT abutted (e.g. the 43.2-um QC centre clock
    channel), so they need die-top wires: [(pid, src part, src bus, dst part, dst bus, pin count)]."""
    out = []
    for pid, pr in sorted(P.ports.items()):
        if S.DIE_PART in (pr["src"]["part"], pr["dst"]["part"]) or not P.channel_of(pid):
            continue
        out.append((pid, pr["src"]["part"], pr["src"]["bus"], pr["dst"]["part"], pr["dst"]["bus"], S.port_pins_count(pr)))
    return out


def netlist_gate(P, type_bits, out, rv, bound_top=None, **infra):
    """abut_netlist.check of the written kit: every touching pin pair is one net of grt/route.v (and of the bound die
    top when given); writes grt/netlist_report.json (pairs joined, per-block loop nets removed, mismatches, die wire
    before / after) and refuses the kit on a mismatch."""
    import abut_netlist as AN
    route, inst, macros = AN.kit_geometry(out, rv)
    pairs = AN.touching_pairs(AN.die_shapes(inst, macros))
    bound = AN.Top(Path(bound_top).read_text()) if bound_top else None
    rep = AN.check(inst, macros, route, bound, pairs=pairs)
    import abstract_port_window_check as APW      # S81-DIEKIT 12-12: view pins must sit in the plan port windows
    wbad = APW.port_violations(AN, inst, macros, [dict(pr, id=pid) for pid, pr in sorted(P.ports.items())])
    if wbad:
        rep['verdict'] = 'FAIL'
        rep['mismatches']['port_end_outside_plan_window'] = len(wbad)
        rep['mismatch_examples']['port_end_outside_plan_window'] = [[str(x) for x in e[:4]] + [f'window {e[4]} pins {e[5]:.3f}..{e[6]:.3f}'] for e in wbad[:50]]
    abut = AN.Union()
    for a, b in pairs:
        abut.union(a, b)
    channel = dict(route_netlist.channel)
    old_v, _ = route_netlist(P, type_bits, form="ft_slots", **infra)
    old = AN.Top(old_v)
    loops = AN.intra_instance_nets(old, inst, macros)
    new_loops = AN.intra_instance_nets(route, inst, macros)
    route_netlist.channel = channel
    rep["before_ft_slots_form"] = dict(wire_demand=AN.wire_demand(AN._nets(old, inst, macros), abut, inst, macros),
                                       touching_pairs_on_two_nets=sum(old.bit(*a) != old.bit(*b) for a, b in pairs),
                                       block_in_to_out_die_nets=len(loops))
    rep["block_in_to_out_die_nets"] = len(new_loops)
    rep["block_in_to_out_die_nets_removed"] = len(loops) - len(new_loops)
    rep["bound_top"] = str(bound_top) if bound_top else None
    if new_loops:
        rep["verdict"] = "FAIL"
        rep["mismatches"]["block_in_to_out_die_net"] = len(new_loops)
        rep["mismatch_examples"]["block_in_to_out_die_net"] = [
            [f"{p[0]}.{p[1]}" for p in v[2][:2]] for v in list(new_loops.values())[:50]]
    (Path(out) / "grt" / "netlist_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    AN.require(rep)
    return {k: v for k, v in rep.items() if k != "mismatch_examples"}


def _bound_relay_d(bound):
    """{bound net of a registered die reset / START relay's q: bound net of its d} (u_rstw_rl_* / u_stw_rl_*)"""
    return {bound.bit(inst, "q"): bound.bit(inst, "d") for (inst, port) in list(bound.pins)
            if port == "q" and inst.startswith(("u_rstw_rl_", "u_stw_rl_"))}


KIT_PREFLIGHT = True         # die_kit_preflight before the clock tree (kit --no-kit-preflight turns it off)
BOUND_RENUMBER = None        # die_trial kit / route-netlist --reset-bound-renumber FILE (bound_renumber)
BOUND_RENUMBER_SCHEMA = "ot_reset_bound_renumber/1"
BOUND_RENUMBER_TOL_UM = 0.5
VIEW_DATABASE_SHA = "database.sha256"     # next to a closed view: sha256 of the counted database it was written from


def bound_renumber(P, path=None):
    """--reset-bound-renumber FILE -> {type: row}; no file: {}.  A counted block whose reset outputs are NUMBERED
    otherwise than the bound top numbers them (qwen_compute coll_ftc: the bind called the output at (8.16, 180) rst_o_1,
    the counted block calls it rst_o_2) cannot follow the bound top's numbers: the bound output would be the pin 822 um
    away.  All rst_o_<k> of one partition are the same registered reset at the same depth, so a row renames, it does not
    rewire.  FILE = {"schema": "ot_reset_bound_renumber/1", "rows": [{"type", "database_sha256" (the counted database),
    "view_sha256" (its view LEF), "mapping" {k in the bound top: k in the counted block}, "bound_sites_um" {k in the
    bound top: [x, y] of that output in the bind}, "reason"}]}.  Every row is checked against the view the kit reads
    (check_bound_renumber) and recorded in the kit; a regenerated bound top replaces the row."""
    path = BOUND_RENUMBER if path is None else path
    if not path:
        return {}
    raw = json.loads(Path(path).read_text())
    if raw.get("schema") != BOUND_RENUMBER_SCHEMA or not isinstance(raw.get("rows"), list):
        raise ValueError(f"reset bound renumber {path}: schema {BOUND_RENUMBER_SCHEMA} with rows expected")
    out = {}
    for row in raw["rows"]:
        tn = row.get("type")
        need = [k for k in ("type", "database_sha256", "view_sha256", "mapping", "bound_sites_um", "reason") if not row.get(k)]
        if need:
            raise ValueError(f"reset bound renumber {path}: row {tn!r} lacks {', '.join(need)}")
        try:
            m = {int(a): int(b) for a, b in row["mapping"].items()}
            sites = {int(a): [float(x) for x in xy] for a, xy in row["bound_sites_um"].items()}
        except (ValueError, TypeError):
            raise ValueError(f"reset bound renumber {path}: row {tn!r}: mapping / bound_sites_um are not numbers") from None
        if tn not in P.types or tn in out:
            raise ValueError(f"reset bound renumber {path}: {tn!r} is not one plan type, once")
        if sorted(m) != sorted(m.values()) or all(a == b for a, b in m.items()) or set(sites) != set(m):
            raise ValueError(f"reset bound renumber {path}: row {tn}: mapping must be a permutation that moves an output, "
                             "with the bind site of each of its outputs")
        out[tn] = dict(type=tn, database_sha256=row["database_sha256"], view_sha256=row["view_sha256"], mapping=m,
                       bound_sites_um=sites, reason=row["reason"], file=str(path),
                       file_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest())
    return out


def check_bound_renumber(tn, row, view, pins):
    """a renumber row against the view the kit reads (pins: reset_tree counted view pins of the type); ValueError when
    the view or database sha is another one or the block's own pin positions do not confirm the mapping: every bound
    output's bind site must hold the block output the row names, or no block output at all (a site the counted block
    gave up); a site that holds a DIFFERENT block output refuses the row, and at least one moved output must be confirmed
    by its site."""
    view = Path(view)
    got = hashlib.sha256(view.read_bytes()).hexdigest()
    if got != row["view_sha256"]:
        raise ValueError(f"reset bound renumber {tn}: row is for view sha256 {row['view_sha256'][:12]}, the kit reads "
                         f"{view} sha256 {got[:12]}")
    side = view.parent / VIEW_DATABASE_SHA
    db = side.read_text().split()[0] if side.is_file() and side.read_text().split() else None
    if db != row["database_sha256"]:
        raise ValueError(f"reset bound renumber {tn}: row is for counted database sha256 {row['database_sha256'][:12]}, "
                         f"{side} says {db[:12] if db else 'nothing (file missing)'}")
    outs = pins["rst_o"]
    at = lambda xy: [j for j, w in enumerate(outs) if math.hypot(xy[0] - w[0], xy[1] - w[1]) <= BOUND_RENUMBER_TOL_UM]
    if not set(row["mapping"]) <= set(range(len(outs))):
        raise ValueError(f"reset bound renumber {tn}: the counted view has reset outputs 0..{len(outs) - 1}, "
                         f"the row maps {sorted(row['mapping'])}")
    confirmed = []
    for kb, kr in sorted(row["mapping"].items()):
        here = at(row["bound_sites_um"][kb])
        if here and here != [kr]:
            raise ValueError(f"reset bound renumber {tn}: the bind site {row['bound_sites_um'][kb]} of bound rst_o_{kb} "
                             f"holds rst_o_{here[0]} of the counted block, the row says rst_o_{kr}")
        if here and kb != kr:
            confirmed.append(kb)
    if not confirmed:
        raise ValueError(f"reset bound renumber {tn}: no moved output is confirmed by a pin of the counted block at its "
                         "bind site")
    return dict(mapping={str(a): b for a, b in sorted(row["mapping"].items())}, confirmed_by_site=confirmed,
                site_gone=sorted(kb for kb in row["mapping"] if not at(row["bound_sites_um"][kb])),
                view=str(view), view_sha256=got, database_sha256=db, reason=row["reason"], file=row["file"],
                file_sha256=row["file_sha256"])


def bound_reset_sources(P, bound, renumber=None):
    """{consumer part: (source part, k)}: the rst_o_<k> that drives each part's arst_n in the bound die top (die relays
    walked back), k in the counted block's numbering (renumber: bound_renumber).  A consumer the bound top drives from
    anything else (the die reset, an open pin) is not listed."""
    name = {sv(n): n for n in P.parts}
    driver = {}
    for (inst, port) in list(bound.pins):
        m = re.fullmatch(r"rst_o_(\d+)", port)
        if m and inst in name and bound.bit(inst, port) is not None:
            k = int(m.group(1))
            driver[bound.bit(inst, port)] = (name[inst], ((renumber or {}).get(P.parts[name[inst]]["type"]) or {}).get(k, k))
    relay_d = _bound_relay_d(bound)
    out = {}
    for n in sorted(P.parts):
        a = bound.bit(sv(n), "arst_n")
        for _ in range(len(relay_d)):
            if a in driver or a not in relay_d:
                break
            a = relay_d[a]
        if a in driver and driver[a][0] != n:
            out[n] = driver[a]
    return out


def install_counted_db_shas(P, directory):
    """DIE-HEAD 12-22 (#756): P._counted_db_shas {type: sha256 of the counted database} read from the --block-metal maps, a source
    independent of the plan: landing_contract.counted_row_confirmed refuses a counted_db proof whose sha is not here or differs."""
    shas, types_ = {}, {}
    if directory:
        import block_metal as BM
        for tn in P.types:
            f = BM.find_map(directory, tn)
            if f:
                m_ = BM.load_map(f)
                shas[tn] = m_["odb_sha256"]
                types_[tn] = m_.get("type")
    P._counted_db_shas = shas
    P._counted_db_map_types = types_        # the map's own "type" field (None = absent): kvhalo_built refuses a map filed under another type
    return shas


def install_counted_views(P, view_ok, bound_top=None):
    """QC-RESET-PINS 12-22: tell the reset wavefront which types the kit takes as built (closed views), BEFORE the first
    solve, so it drives the die only from reset / START outputs those blocks really have, and wherever the bound die
    top (bound_top: path or abut_netlist.Top) connects a counted block's output, from exactly that output
    (reset_tree.install_counted_view_pins).  -> {type: {view, rst_o, start_o}} for kit.json."""
    import reset_tree as RT
    renumber = {}
    if bound_top is not None and view_ok and RT.wavefront(P):
        import abut_netlist
        if isinstance(bound_top, (str, Path)):
            bound_top = abut_netlist.Top(Path(bound_top).read_text())
        rows_in = bound_renumber(P)
        views_pins = RT.install_counted_view_pins(P, view_ok)        # the views alone first: the rows are checked on them
        for tn, row in sorted(rows_in.items()):
            if tn not in views_pins:
                raise ValueError(f"reset bound renumber {tn}: the kit takes no counted view of this type")
            renumber[tn] = check_bound_renumber(tn, row, view_ok[tn], views_pins[tn])
        maps = {tn: {int(a): b for a, b in r["mapping"].items()} for tn, r in renumber.items()}
        rows = RT.install_counted_view_pins(P, view_ok, bound_reset_sources(P, bound_top, maps))
        smod = standin_module_names(P)
        for tn, m in sorted(maps.items()):
            for kb, kr in m.items():         # the abutment check reads the bound top through the same renaming
                for kind in ("rst_o_", "start_o_"):
                    for tail in ("", "[0]"):
                        abut_netlist.BOUND_PIN_ALIAS[(smod[tn], f"{kind}{kr}{tail}")] = f"{kind}{kb}"
            print(f"RESET_BOUND_RENUMBER {tn} (counted database {renumber[tn]['database_sha256'][:12]}): bound top "
                  "output -> counted block output: " + ", ".join(f"rst_o_{a} -> rst_o_{b}" for a, b in sorted(m.items())),
                  flush=True)
        P._counted_bound_renumber = maps
    else:
        rows = RT.install_counted_view_pins(P, view_ok, None)
        P._counted_bound_renumber = {}
    P._counted_bound_renumber_rows = renumber
    return {tn: dict(view=r["source"], rst_o=len(r["rst_o"]), start_o=len(r["start_o"]),
                     **({"bound_renumber": renumber[tn]} if tn in renumber else {}))
            for tn, r in sorted(rows.items())}


def reset_bound_agreement(P, reset, bound):
    """Every reset / START edge of the route netlist against the bound die top: -> dict(edges, same, open_in_bound,
    differ [[consumer pin, route source, bound net of the consumer, bound net of the source]], counted_differ).  The
    bound top's registered die relays (reset.die_relays: u_rstw_rl_* / u_stw_rl_*, .d -> .q) are walked back from the
    consumer to the output that feeds the chain.  An edge whose consumer pin the bound top leaves open is counted, not
    judged.  The bound top is the truth for a BUILT block:
    a differing edge whose consumer or source is a counted view stops the kit by name (ValueError).  Between two plan
    abstracts a differing parent stays the latency advisory of abut_netlist.reset_parent_only (OWNER 12-06), listed here."""
    counted = getattr(P, "_counted_view_reset_pins", {})
    rows = [(e["dst"]["part"], "arst_n", e["src"]["part"], e["src"]["pin"]) for e in reset["edges"]]
    rows += [(c, "start_i", q, pin.replace("rst_o_", "start_o_")) for c, _a, q, pin in rows
             if "start_i" in reset["bindings"].get(c, {})]
    same = 0
    opened, differ = [], []
    relay_d = _bound_relay_d(bound)          # bound net of a die relay's q -> bound net of its d
    back = {tn: {b_: a_ for a_, b_ in m.items()} for tn, m in getattr(P, "_counted_bound_renumber", {}).items()}
    for child, cpin, parent, ppin in rows:
        kind, k = ppin.rsplit("_", 1)        # the bound top's name of this output of the counted block
        bpin = f"{kind}_{back.get(P.parts[parent]['type'], {}).get(int(k), int(k))}"
        a, b = bound.bit(sv(child), cpin), bound.bit(sv(parent), bpin)
        for _ in range(len(relay_d)):
            if a == b or a not in relay_d:
                break
            a = relay_d[a]
        if a is None:
            opened.append(f"{child}.{cpin}")
        elif a == b:
            same += 1
        else:
            differ.append([f"{child}.{cpin}", f"{parent}.{ppin}", repr(a), repr(b)])
    hit = [d for d in differ if P.parts[d[0].split(".")[0]]["type"] in counted
           or P.parts[d[1].split(".")[0]]["type"] in counted]
    left = [o for o in opened if P.parts[o.split(".")[0]]["type"] in counted]
    if left:                                 # a built block's reset / START input the bound die leaves unconnected
        raise ValueError(f"the bound top leaves {len(left)} reset / START inputs of counted blocks open that the route "
                         "netlist drives: " + ", ".join(left[:40]) + (f" and {len(left) - 40} more" if len(left) > 40 else ""))
    for d in differ:
        print(f"RESET_BOUND_DIFF {d[0]}: route source {d[1]} (bound net {d[3]}), bound top source net {d[2]}", flush=True)
    if hit:
        raise ValueError(f"reset / START wavefront differs from the bound top on {len(hit)} edges of counted blocks "
                         "(the bound top is the truth; the solve must follow it): " + "; ".join(
                             f"{d[0]} takes {d[1]} (bound net {d[3]}), bound top gives it net {d[2]}" for d in hit[:40])
                         + (f"; and {len(hit) - 40} more" if len(hit) > 40 else ""))
    over = list(getattr(P, "_counted_bound_overrides", []))
    if over:
        print(f"RESET_PLAN_PIN_OVERRIDDEN {len(over)} plan reset.parent_pins rows give way to the bound top's source of a "
              f"counted block, e.g. {over[0]['consumer']}: plan {over[0]['plan_parent']}, bound "
              f"{over[0]['bound_parent']}.{over[0]['bound_output']}", flush=True)
    return dict(edges=len(rows), same=same, open_in_bound=len(opened), open_in_bound_pins=opened, differ=differ,
                counted_differ=0,
                counted_types=len(counted), plan_parent_pins_overridden=over,
                **({"bound_renumber": P._counted_bound_renumber_rows}
                   if getattr(P, "_counted_bound_renumber_rows", None) else {}))


def provisional_reach(P, out, arm=None):
    """--report-reach FILE (QC-RESET-PINS 12-22, COORD): the explicit option of a PROVISIONAL kit.  arm=True (before the
    first solve): reset / START legs over the hop limit no longer stop the netlist step.  arm=None (after it): write
    FILE = the legs by name (reset_route.reach_report) and, when there are any, mark the kit: files PROVISIONAL-REACH
    and DO_NOT_COUNT in the kit directory, one PROVISIONAL-REACH line per leg, record for kit.json; the command then
    ends with exit code PROVISIONAL_REACH_EXIT.  Such a kit is private and can never count.  Default (no option): stop."""
    if not REPORT_REACH:
        return None
    if arm:
        P._reset_report_reach = True
        return None
    import reset_route
    rows = reset_route.reach_report(P)
    rec = dict(schema="ot_reset_reach_report/1", verdict="PROVISIONAL-REACH" if rows else "REACH-OK",
               plan=str(getattr(P, "path", "")), limit_um=RT_hop(P), legs_over_limit=sum(r["why"] == "over_hop" for r in rows),
               consumers_listed=len(rows), legs=rows,
               note="PROVISIONAL-REACH: private kit, DO NOT COUNT; reset / START legs over the hop limit are listed, "
                    "not closed (registered die relays owed)" if rows else "every reset / START leg is within the hop limit")
    Path(REPORT_REACH).write_text(json.dumps(rec, indent=1) + "\n")
    if rows:
        text = "".join(f"PROVISIONAL-REACH {r['consumer']} ({r['type']}) <- {r['source']}: {r['hop_um']} um, limit "
                       f"{r['limit_um']:g} ({r['why']})\n" for r in rows)
        for name in ("PROVISIONAL-REACH", "DO_NOT_COUNT"):
            with open(Path(out) / name, "a") as f:
                f.write(f"reset / START reach not closed (die_trial --report-reach {REPORT_REACH}): private kit, never counts\n" + text)
        print(text, end="", flush=True)
    return rec


def RT_hop(P):
    import reset_tree as RT
    return RT.hop_um(P)


def infra_default(P, form, landing_infra=None, reset_infra=None):
    """(landing_infra, reset_infra): None = the `abut` form exports every die-level infra connection the plan declares
    (landing network, registered reset wavefront); `ft_slots` keeps the old default (off).  True / False = as given."""
    import reset_tree as RT
    if landing_infra is None:
        landing_infra = form == "abut" and bool((getattr(P, "clock", None) or {}).get("landing_network"))
    if reset_infra is None:
        reset_infra = form == "abut" and RT.wavefront(P)
    return bool(landing_infra), bool(reset_infra)


def regen_route_netlist(plan_path, kit, out, bound_top=None, landing_infra=None, reset_infra=None, form=None,
                        views=None):
    """route netlist of an EXISTING kit regenerated from its plan (abstracts, placements, obstructions and tcl are the
    kit's own): OUT = copy of the kit (grt/ with the new route.v, abstracts, clock, sta) + grt/netlist_report.json.
    A netlist that needs pins or instances the kit does not have (infra left out, new route anchors) is refused:
    rebuild the kit with `kit`."""
    import shutil
    form = route_form(form)
    P = S.Plan(S.load(plan_path), Path(plan_path))
    kit_json = Path(kit) / "kit.json"
    if views:                                # the closed views the kit was (or is to be) built with
        view_ok, _refused = closed_view_candidates(P, views)
    elif kit_json.is_file():                 # as the kit recorded them
        view_ok = {tn: Path(r["path"]) for tn, r in (json.loads(kit_json.read_text()).get("abstracts") or {}).items()
                   if r.get("source") == "closed view" and tn in P.types}
        gone = sorted(tn for tn, v in view_ok.items() if not v.is_file())
        if gone:
            raise SystemExit(f"route-netlist: closed views of the kit are gone ({', '.join(gone[:8])}): pass --views")
    else:
        view_ok = {}
    counted = install_counted_views(P, view_ok, bound_top if form == "abut" else None)
    provisional_reach(P, out, arm=True)
    type_bits = {}
    for tn in P.types:
        bits = defaultdict(int)
        for bus, bit, *_ in gen_phys.type_pins(P, tn):
            bits[bus] = max(bits[bus], bit + 1)
        type_bits[tn] = dict(bits)
    kit, out = Path(kit).resolve(), Path(out)
    old = (kit / "grt" / "route.v").read_text()     # infra pins exist in this kit's abstracts only if it was built so
    lefs = "".join(f.read_text() for f in sorted((kit / "abstracts").glob("*.lef")))
    start_infra = bool(re.search(r"(?m)^\s*PIN start_o_\d", lefs))
    spine_infra = bool(re.search(r"(?m)^\s*PIN r[is]_", lefs))
    del lefs
    landing_infra = "landing_" in old if landing_infra is None else landing_infra
    reset_infra = "rstw_" in old if reset_infra is None else reset_infra
    (out / "grt").mkdir(parents=True, exist_ok=False)
    for f in sorted((kit / "grt").iterdir()):
        if f.is_file():
            shutil.copy2(f, out / "grt" / f.name)
    for d in ("abstracts", "clock", "sta"):       # copies: the die GRT / DRT containers mount only the kit directory
        if (kit / d).exists():
            shutil.copytree(kit / d, out / d)
    bound = None
    if bound_top and form == "abut":
        import abut_netlist
        bound = abut_netlist.Top(Path(bound_top).read_text())
    rv, nft = route_netlist(P, type_bits, landing_infra=landing_infra, reset_infra=reset_infra, form=form, bound=bound,
                            start_infra=start_infra, spine_infra=spine_infra)
    (out / "grt" / "route.v").write_text(rv)
    rec = dict(plan=str(plan_path), kit=str(kit), form=form, landing_infra=landing_infra, reset_infra=reset_infra,
               **({"reset_counted_views": counted} if counted else {}),
               start_broadcast_pins_in_kit=start_infra, reset_spine_pins_in_kit=spine_infra, ft_bits=nft, channel_nets=dict(route_netlist.channel))
    if reset_infra and bound is not None and counted:
        import reset_route
        rec["reset_bound_top"] = reset_bound_agreement(
            P, reset_route.network(P) if start_infra else reset_route.network(P, start=False), bound)
    reach = provisional_reach(P, out) if reset_infra else None
    if reach is not None:
        rec["provisional_reach"] = reach
    if form == "abut":
        rec["netlist_check"] = netlist_gate(P, type_bits, out, rv, bound_top, landing_infra=landing_infra,
                                            reset_infra=reset_infra)
    (out / "route_netlist.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def clear_start_anchors(P, abstracts, anchors):
    """imported START provider anchors that would touch a block pin (a short in the die route) are moved to the nearest
    clear spot: sets anchors[name]['origin_um'] for those.  -> number moved."""
    import abut_netlist as AN
    import landing_route
    smod = standin_module_names(P)
    macros = AN.lef_macros(landing_route.start_route_lef(anchors.values()))
    for m in set(smod.values()):
        f = Path(abstracts) / f"{m}.lef"
        if f.is_file():
            macros.update(AN.lef_macros(f.read_text()))
    blocks = {n: (smod[p["type"]], tuple(round(v * 1000) for v in p["origin_um"]), p.get("orient", "R0"))
              for n, p in P.parts.items() if smod[p["type"]] in macros}
    rows = {n: (landing_route.start_macro(a["rect_um"]), tuple(round(v * 1000) for v in a["rect_um"][:2]))
            for n, a in anchors.items()}
    moved = AN.clear_anchor_origins(rows, macros, blocks)
    for n, o in moved.items():
        anchors[n]["origin_um"] = [o[0] / 1000, o[1] / 1000]
    return len(moved)


def abutted_pin_check(P, type_pin_xy=None, tol=1e-3):
    """INFRA-FIRST-QC-R21: every bit of every ABUTTED partition<->partition port (no die channel) must land on the
    SAME die point and layer from both sides, using the TYPE pin tables (gen_phys.type_pins, taken from each type's
    first instance) transformed into each instance's die frame.  A miss = an abutted seam that only 'touches' in the
    plan arithmetic but not in the hardened pins.  Returns dict(ports, bits, bad_bits, bad_ports, examples)."""
    if type_pin_xy is None:
        type_pin_xy = {}
        for tn in P.types:
            if any(p["type"] == tn for p in P.parts.values()):
                type_pin_xy[tn] = {(bus, bit): (ln, x, y) for bus, bit, ln, x, y, _ in gen_phys.type_pins(P, tn)}
    ports = bits = 0
    bad, badp = [], set()
    for pid, pr in sorted(P.ports.items()):
        a, b = pr["src"]["part"], pr["dst"]["part"]
        if S.DIE_PART in (a, b) or P.channel_of(pid):
            continue
        ports += 1
        ta, tb = type_pin_xy[P.parts[a]["type"]], type_pin_xy[P.parts[b]["type"]]
        for bit in range(S.port_pins_count(pr)):
            bits += 1
            pa, pb = ta.get((pr["src"]["bus"], bit)), tb.get((pr["dst"]["bus"], bit))
            if pa is None or pb is None:
                bad.append((pid, bit, "missing pin", pa, pb))
                badp.add(pid)
                continue
            xa, ya = P.to_die(a, pa[1:])
            xb, yb = P.to_die(b, pb[1:])
            if pa[0] != pb[0] or abs(xa - xb) > tol or abs(ya - yb) > tol:
                bad.append((pid, bit, f"{pa[0]}@({xa:.4f},{ya:.4f}) vs {pb[0]}@({xb:.4f},{yb:.4f})", None, None))
                badp.add(pid)
    return dict(ports=ports, bits=bits, bad_bits=len(bad), bad_ports=len(badp), examples=[list(e[:3]) for e in bad[:20]],
                verdict="PASS" if not bad else "FAIL")


ROUTE_NETLIST_FORMS = ("abut", "ft_slots")


def _route_head(P, landing, reset):
    provisional = landing['provisional'] if landing else []
    ds = [reset['die_start']] if reset and reset.get('die_start') else []       # the die START input (reset_route.DIE_START)
    v = [f"module {sv(P.name)}_route ({', '.join(['rst_n']+ds+provisional)});", "  input rst_n;"] + [f"  input {x};" for x in ds]
    if landing:
        v += [f'  input {name};' for name in landing['boundary_inputs']]
        v += [f'  output {name};' for name in landing['boundary_outputs']]
        v += [f'  wire {name};' for name in landing['wires']]
        v += [f'  assign {name} = {wire};' for name,wire in sorted(landing['boundary_aliases'].items())]
    if reset:
        v += [f'  wire {name};' for name in reset['wires']]
    return v


def _route_monitors(landing, reset=None):
    out = []
    if reset and reset.get('die_relays'):
        import reset_route
        out = [f"  {reset_route.RELAY_MACRO} {inst} (.d({r['bindings']['d']}), .q({r['bindings']['q']}));"
               for inst, r in sorted(reset['die_relays'].items())]
    if not landing:
        return out
    import landing_route
    rows = [(landing_route.MONITOR_MACROS[relay["form"]], inst, relay)
            for inst, relay in sorted(landing.get('monitor_relays', {}).items())]
    rows += [(landing_route.start_macro(a['rect_um']), inst, a)          # imported START provider stages
             for inst, a in sorted(landing.get('start_anchors', {}).items())]
    return out + [f'  {macro} {inst} (' + ', '.join(f'.{pin}({wire})' for pin, wire in sorted(row['bindings'].items())) + ');'
            for macro, inst, row in rows]


def route_form(form=None):
    """the die route netlist form: argument, else OT_ROUTE_NETLIST, else `abut` (DIE-INTEG NETLIST 12-01)."""
    form = form or os.environ.get("OT_ROUTE_NETLIST") or "abut"
    if form not in ROUTE_NETLIST_FORMS:
        raise ValueError(f"route netlist form {form!r}: one of {ROUTE_NETLIST_FORMS}")
    return form


def port_nets(P, type_bits):
    """form `abut`: the die-level connectivity of the plan, exactly as gen_rtl.die_top wires it: one bus net w_<port>
    per partition<->partition port (abutted or across a channel), src bus bit k = dst bus bit k.  A source bus that
    feeds several ports is one net.  Nothing joins two buses of one instance: a feedthrough slot's S_i -> S_o path is
    inside the block (METHODOLOGY 12.1d).  -> ({(inst, bus): net}, {net: width}, channel stats)"""
    ends, width, chan = {}, {}, dict(ports=0, bits=0)
    parent = {}

    def find(w):
        while parent.get(w, w) != w:
            w = parent[w]
        return w
    for pid, pr in sorted(getattr(P, "ports", {}).items()):
        src, dst = pr["src"], pr["dst"]
        if S.DIE_PART in (src["part"], dst["part"]):
            continue
        k = S.port_pins_count(pr)
        w = f"w_{sv(pid)}"
        width[w] = k
        for part, bus in ((src["part"], src["bus"]), (dst["part"], dst["bus"])):
            have = type_bits[P.parts[part]["type"]].get(bus, 0)
            if have != k:
                raise ValueError(f"route_netlist: port {pid}: {part}.{bus} has {have} pins, port needs {k} "
                                 "(bus shared by several ports: needs bit-slice connections)")
            old = ends.get((part, bus))
            if old is None:
                ends[(part, bus)] = w
                continue
            if (part, bus) != (src["part"], src["bus"]):
                raise ValueError(f"route_netlist: {part}.{bus} is the destination of two ports (two drivers): {pid}")
            a, b = sorted((find(old), find(w)))
            if a != b:
                parent[b] = a
        if P.channel_of(pid):
            chan["ports"] += 1
            chan["bits"] += k
    ends = {e: find(w) for e, w in ends.items()}
    return ends, {w: width[w] for w in set(ends.values())}, chan


def reset_spine_nets(P, bound):
    """connectivity of the bound-only reset-spine pins (reset_spine_pins): the plan declares the pins, only the bound
    die top says what joins them.  -> ({inst: {port: [wire or None per bit]}}, [wire names], pins left unconnected)."""
    import abut_netlist as AN
    sites = {}
    rows = {}
    for n, p in sorted(P.parts.items()):
        tn = p["type"]
        if tn not in sites:
            sites[tn] = [(name, re.match(r"(.*)\[(\d+)\]$", name)) for name, *_ in gen_phys.reset_spine_pin_sites(P, tn)]
        for name, m in sites[tn]:
            rows[n, m.group(1), int(m.group(2))] = (bound.bit(sv(n), name) if bound is not None else None)
    import spine_relays
    taken = spine_relays.route_pins(P)       # pins on a declared reset.spine_relays tree (nets declared by reset_route)
    for key in list(rows):
        n, port, bit = key
        if bit == 0 and ((n, port) in taken):
            rows[key] = None
    nets = defaultdict(list)
    for key, b in rows.items():
        if b is not None and b[0] != "const":
            nets[b].append(key)
    conns, wires = defaultdict(dict), []
    for i, (b, keys) in enumerate(sorted((b, k) for b, k in nets.items() if len({q[0] for q in k}) > 1)):
        w = f"rsp_{i}_{re.sub(r'[^A-Za-z0-9_]', '_', b[0])}"
        wires.append(w)
        for n, port, bit in keys:
            conns[n].setdefault(port, {})[bit] = w
    for (n, port), w in taken.items():
        conns[n][port] = {0: w}
    used = sum(len(v) for ports in conns.values() for v in ports.values())
    out = {}
    for n, ports in conns.items():
        for port, bits in ports.items():
            width = 1 + max(k[2] for k in rows if k[0] == n and k[1] == port)
            seq = [bits.get(k) for k in range(width)]
            if any(q is None for q in seq):          # a bit with no die net keeps its own dangling wire
                for k, q in enumerate(seq):
                    if q is None:
                        seq[k] = f"rsp_open_{sv(n)}_{port}_{k}"
                        wires.append(seq[k])
            out.setdefault(n, {})[port] = seq
    return out, wires, len(rows) - used


def route_netlist(P, type_bits, channel_nets=True, landing_infra=False, reset_infra=False, form=None, bound=None,
                  start_infra=True, spine_infra=True):
    """die route netlist, arst_n on the reset spine.  form (route_form):
    `abut` (default): port_nets() -- the plan's die connectivity; touching pins are one net (die_trial checks the pin
    geometry of the written kit against it, abut_netlist), die wire only where pins do not touch (channels, infra);
    channel_nets=False drops the channel ports.  Returns (verilog, ft bits connected).
    `ft_slots` (the form before 12-01, kept selectable): every instance's ft slots S_i[b] -> S_o[b] joined (one net
    per bit) and only the planned channel ports join instances: a die wire across each block, neighbours' touching pins
    on separate nets -- NOT the bound netlist.  type_bits {type: {bus: nbits}} from the plan pins.
    INFRA-FIRST-QC-R21 (NUMBER-CHECK-QC-R20): every partition<->partition port that crosses a planned die channel
    (channel_ports) joins its src bus pin to its dst bus pin per bit, so the die GRT routes the hop across the channel
    (before R21 these were counted as abutted and left out of the GRT netlist).  When an end of the port is an ft slot
    bus of that instance (the hop continues a feedthrough), the hop JOINS that ft net (one electrical net: S_i -> S_o
    -> across the channel -> receiver), never a second driver on the same pin; otherwise it is a new ch_<port> net.
    channel_nets=False = the pre-R21 netlist.  Returns (verilog, ft bits); route_netlist.channel = dict(ports, bits,
    new_net_bits, ft_joined_bits) of the channel hops."""
    landing = None
    if landing_infra:
        import landing_route
        landing = landing_route.network(P)
    reset = None
    if reset_infra:
        import reset_route
        reset = reset_route.network(P) if start_infra else reset_route.network(P, start=False)
    if landing:
        # START stages fed from the die reset wavefront (S81 form) name nets of the reset network: refuse a netlist
        # that would leave them as undeclared (floating) wires
        known = set(landing['wires']) | set(landing['provisional']) | (set(reset['wires']) | {'rst_n'} if reset else set())
        loose = sorted((inst, w) for inst, a in landing.get('start_anchors', {}).items()
                       for w in a['bindings'].values() if w not in known)
        if loose:
            raise ValueError(f"route_netlist: {len(loose)} START stage pins name a net the netlist does not have "
                             f"(die reset wavefront feeds need --reset-infra): {loose[:3]}")
    if route_form(form) == "abut":
        ends, width, chan = port_nets(P, type_bits)
        if not channel_nets:
            drop = {f"w_{sv(c[0])}" for c in channel_ports(P)}
            ends = {e: w for e, w in ends.items() if w not in drop}
            width = {w: k for w, k in width.items() if w not in drop}
            chan = dict(ports=0, bits=0)
        route_netlist.channel = dict(ports=chan["ports"], bits=chan["bits"], new_net_bits=chan["bits"],
                                     ft_joined_bits=0)
        smod = standin_module_names(P)
        wired = defaultdict(dict)
        for (part, bus), w in ends.items():
            wired[part][bus] = w
        spine, spine_wires, spine_open = reset_spine_nets(P, bound) if reset_infra and spine_infra else ({}, [], 0)
        route_netlist.reset_spine = dict(connected_ports=sum(len(v) for v in spine.values()), pins_unconnected=spine_open,
                                         bound=bound is not None)
        v = _route_head(P, landing, reset)
        v += [f"  wire {w};" for w in spine_wires]
        v += [f"  wire [{k - 1}:0] {w};" for w, k in sorted(width.items())]
        insts, nft = [], 0
        for n, p in sorted(P.parts.items()):
            tn = p["type"]
            infra = dict(landing['bindings'].get(n, {})) if landing else {}
            rst = reset["bindings"][n] if reset else {"arst_n": "rst_n"}
            twice = sorted(set(wired[n]) & ({q.split("[")[0] for q in infra} | set(rst)))
            if twice:
                raise ValueError(f"route_netlist: {n}: pins bound by a plan port and by die infra: {twice[:4]}")
            nft += sum(min(type_bits[tn].get(s_["name"] + "_i", 0), type_bits[tn].get(s_["name"] + "_o", 0))
                       for s_ in P.types[tn].get("ft_slots", []) or []
                       if s_["name"] + "_i" in wired[n] or s_["name"] + "_o" in wired[n])
            conns = [f".{pin}({wire})" for pin, wire in sorted(rst.items())]
            conns += [f".{bus}({w})" for bus, w in sorted(wired[n].items())]
            conns += [f'.{pin}({wire})' for pin, wire in sorted(infra.items())]
            conns += [f".{port}({seq[0] if len(seq) == 1 else '{' + ', '.join(reversed(seq)) + '}'})"
                      for port, seq in sorted(spine.get(n, {}).items())]
            insts.append(f"  {smod[tn]} {sv(n)} ({', '.join(conns)});")
        return "\n".join(v + insts + _route_monitors(landing, reset) + ["endmodule"]) + "\n", nft
    v = _route_head(P, landing, reset)
    insts, nft = [], 0
    smod = standin_module_names(P)
    width, ftw, slots = {}, {}, {}
    for n, p in sorted(P.parts.items()):
        tn = p["type"]
        sl = []
        for s_ in P.types[tn].get("ft_slots", []) or []:
            bi, bo = type_bits[tn].get(s_["name"] + "_i", 0), type_bits[tn].get(s_["name"] + "_o", 0)
            k = min(bi, bo)
            if k <= 0:
                continue
            w = f"ft_{sv(n)}__{sv(s_['name'])}"
            width[w] = k
            ftw[(n, s_["name"] + "_i")] = ftw[(n, s_["name"] + "_o")] = w
            sl.append((s_["name"], w, k))
        slots[n] = sl
    parent = {}

    def find(w):
        while parent.get(w, w) != w:
            w = parent[w]
        return w

    def union(x, y):
        x, y = find(x), find(y)
        if x == y:
            return
        # root preference: an ft wire (keeps the pre-R21 ft names), then the smaller name
        kx, ky = (not x.startswith("ft_"), x), (not y.startswith("ft_"), y)
        if ky < kx:
            x, y = y, x
        parent[y] = x
    extra = {}            # (inst, bus) -> wire, channel-port ends that are not ft slot buses
    nch = nchb = newb = joinb = 0
    for pid, a, ba, b, bb, k in (channel_ports(P) if channel_nets and getattr(P, "ports", None) else []):
        for part, bus in ((a, ba), (b, bb)):
            have = type_bits[P.parts[part]["type"]].get(bus, 0)
            if have != k:
                raise ValueError(f"route_netlist: channel port {pid}: {part}.{bus} has {have} pins, port needs {k} "
                                 "(bus shared by several ports: needs bit-slice connections)")
            if (part, bus) in extra:
                raise ValueError(f"route_netlist: {part}.{bus} is an end of two channel ports")
        w = f"ch_{sv(pid)}"
        width[w] = k
        ends = [ftw.get((a, ba)), ftw.get((b, bb))]
        for e in ends:
            if e is not None:
                if width[e] != k:
                    raise ValueError(f"route_netlist: channel port {pid} ({k} bits) joins ft net {e} ({width[e]} bits)")
                union(w, e)
        if ends[0] is None:
            extra[(a, ba)] = w
        if ends[1] is None:
            extra[(b, bb)] = w
        nch += 1
        nchb += k
        joinb += k if any(e is not None for e in ends) else 0
        newb += 0 if any(e is not None for e in ends) else k
    route_netlist.channel = dict(ports=nch, bits=nchb, new_net_bits=newb, ft_joined_bits=joinb)
    for w in sorted({find(x) for x in extra.values()}):
        if not w.startswith("ft_"):
            v.append(f"  wire [{width[w] - 1}:0] {w};")
    for n, p in sorted(P.parts.items()):
        tn = p["type"]
        rconns = ([f".{pin}({wire})" for pin,wire in sorted(reset["bindings"][n].items())]
                  if reset else [".arst_n(rst_n)"])
        conns = rconns + [f".{bus}({find(w)})" for (pn, bus), w in sorted(extra.items()) if pn == n]
        if landing:
            conns += [f'.{pin}({wire})' for pin,wire in sorted(landing['bindings'].get(n,{}).items())]
        for sname, w, k in slots[n]:
            if find(w) == w:
                v.append(f"  wire [{k - 1}:0] {w};")
            conns.append(f".{sname}_i({find(w)})")
            conns.append(f".{sname}_o({find(w)})")
            nft += k
        insts.append(f"  {smod[tn]} {sv(n)} ({', '.join(conns)});")
    v += insts + _route_monitors(landing, reset) + ["endmodule"]
    return "\n".join(v) + "\n", nft


# ------------------------------------------------------------------------------ die_ft_bands GRT capacity model
# (DIE-FT-HBM 10-25 band stripes, DIE-FT 10-25 20:40 transition-layer fix; read against OpenROAD GlobalRouter.cpp
# 26Q3: applyObstructionAdjustment / extendObstructions / adjustTransitionLayers)
GCELL_PITCHES = 15       # OpenROAD GRT tile = 15 x the M1-M3 (coarse) track pitch
GCELL_UM = 10.8          # OpenROAD die gcell here (15 x M3 pitch 0.72; congestion.rpt bboxes, origin 0; floor(W/g) tiles)


def set_gcell_from_coarse(coarse):
    """DIE-PROTO-1 coarse-gcell form: the die GRT gcell follows --coarse-um (gcell = 15 x coarse M1-M3 pitch), and every
    gcell-snapped kit artefact (band_share strips, transition intervals, tile counts) uses the same GCELL_UM.
    COORD 11-12: HBM triage die GRT at 32.4 um (--coarse-um 2.16), 10 iterations; 10.8 um stays the default."""
    global GCELL_UM
    if not (coarse > 0 and math.isfinite(coarse)):
        raise ValueError(f"--coarse-um must be finite positive, got {coarse}")
    GCELL_UM = round(GCELL_PITCHES * coarse, 6)
    return GCELL_UM
OBS_EXT_UM = 0.072       # macro OBS extension = largest SPACINGTABLE value of M4-M6 (asap7 1x tech LEF; findLayerExtensions)
# OpenROAD halves ("fat via" transition, adjustTransitionLayers) the capacity of these layers in every gcell above a
# macro OBS on the layer below, from the capacity BEFORE the die obstructions: measured 10-25 on a 216x216 test die
# (block with OBS M4-M5: M6 -10.7 % of the die, layer adjustment 0.75 keeps 0.5 x 0.25 there).
TRANSITION_LAYERS = ("M5", "M6")
TRANSITION_KEEP = 0.5


def ft_band_rects(P, with_core_share=False):
    """die-frame rects of every type's die_ft_bands (DIE-FT-HBM 10-25): [(layer, x0, y0, x1, y1, die_share)].
    A band is a type-frame span (EW: y, NS: x) over the full type width/height where the listed layers belong to the
    die (die_share of their tracks, default 1.0) instead of the ft_track_frac share.  with_core_share appends the
    band's core_share (its die share over the type's hard-core footprints, FTRES-FIX 11-10; None = die_share)."""
    out = []
    for n, p in sorted(P.parts.items()):
        t = P.types[p["type"]]
        bands = t.get("die_ft_bands") or []
        if not bands:
            continue
        o = p.get("orient", "R0")
        if o not in ("R0", "MX", "MY", "R180"):
            raise ValueError(f"die_ft_bands on {n}: orient {o} not supported")
        w, h = t["outline_um"]
        ox, oy = p["origin_um"]
        for b in bands:
            lo, hi = b["span_um"]
            if b["dir"] == "EW":
                if o in ("MX", "R180"):
                    lo, hi = h - hi, h - lo
                r = (ox, oy + lo, ox + w, oy + hi)
            else:
                if o in ("MY", "R180"):
                    lo, hi = w - hi, w - lo
                r = (ox + lo, oy, ox + hi, oy + h)
            for L in b["layers"]:
                row = (L, *r, float(b.get("die_share", 1.0)))
                if with_core_share:
                    cs = b.get("core_share")
                    row += (None if cs is None else float(cs),)
                out.append(row)
    return out


def die_core_footprints(P):
    """die-frame rects of every planned hard core of every placed partition, on every layer (FTRES-FIX 11-10, 12.10c:
    no die leg crosses a hard core, so outside an explicit band the die keeps no share over a core footprint)."""
    out = []
    for n, p in sorted(P.parts.items()):
        t = P.types[p["type"]]
        w, h = t["outline_um"]
        ox, oy = p["origin_um"]
        o = p.get("orient", "R0")
        for x0, y0, x1, y1, *_ in core_obs(t):
            if o in ("MY", "R180"):
                x0, x1 = w - x1, w - x0
            if o in ("MX", "R180"):
                y0, y1 = h - y1, h - y0
            out.append((ox + x0, oy + y0, ox + x1, oy + y1))
    return out


def _rect_minus(r, holes):
    """rect r minus the union of holes -> disjoint rects covering exactly the rest (die frame)."""
    x0, y0, x1, y1 = r[:4]
    loc = [(max(q[0], x0) - x0, max(q[1], y0) - y0, min(q[2], x1) - x0, min(q[3], y1) - y0) for q in holes
           if q[0] < x1 - 1e-6 and q[2] > x0 + 1e-6 and q[1] < y1 - 1e-6 and q[3] > y0 + 1e-6]
    if not loc:
        return [tuple(r[:4])]
    return [(round(a + x0, 3), round(b + y0, 3), round(c + x0, 3), round(d + y0, 3))
            for a, b, c, d in _uncovered(x1 - x0, y1 - y0, loc)]


def _rect_and(r, q):
    a = (max(r[0], q[0]), max(r[1], q[1]), min(r[2], q[2]), min(r[3], q[3]))
    return a if a[2] > a[0] + 1e-6 and a[3] > a[1] + 1e-6 else None


def die_core_rects(P, L, grow=0.0):
    """die-frame rects (grown by `grow` um) of every planned hard core whose abstract OBS covers layer L
    (abstract_lef: OBS on M4 .. min(core top, partition_signal_max))."""
    li = int(L[1:])
    top = int(P.layer_budget["partition_signal_max"][1:])
    out = []
    for n, p in P.parts.items():
        t = P.types[p["type"]]
        w, h = t["outline_um"]
        ox, oy = p["origin_um"]
        o = p.get("orient", "R0")
        for x0, y0, x1, y1, tl, _, _ in core_obs(t):
            if li < 4 or li > min(int(tl[1:]), top):
                continue
            if o in ("MY", "R180"):
                x0, x1 = w - x1, w - x0
            if o in ("MX", "R180"):
                y0, y1 = h - y1, h - y0
            out.append((ox + x0 - grow, oy + y0 - grow, ox + x1 + grow, oy + y1 + grow))
    return out


def _uncovered(W, H, rects):
    """rectangles covering [0,W]x[0,H] minus the union of rects (slab sweep, vertically merged)."""
    ys = sorted({0.0, H} | {min(max(r[1], 0.0), H) for r in rects} | {min(max(r[3], 0.0), H) for r in rects})
    open_ = {}
    out = []
    for ya, yb in zip(ys, ys[1:]):
        if yb - ya < 1e-6:
            continue
        cov = sorted((max(r[0], 0.0), min(r[2], W)) for r in rects if r[1] <= ya + 1e-6 and r[3] >= yb - 1e-6)
        free, x = [], 0.0
        for a, b in cov + [(W, W)]:
            if a > x + 1e-6:
                free.append((round(x, 3), round(a, 3)))
            x = max(x, b)
        nxt = {}
        for iv in free:
            nxt[iv] = open_.pop(iv, ya)
        for (a, b), y0 in open_.items():
            out.append((a, y0, b, ya))
        open_ = nxt
    for (a, b), y0 in open_.items():
        out.append((a, y0, b, H))
    return out


def _ngrid(L, g=None):
    """OpenROAD tile count along a die side: integer DBU floor (float 216 // 10.8 is 19.0, OpenROAD has 20)."""
    g = GCELL_UM if g is None else g
    return max(1, int(round(L * 1000)) // int(round(g * 1000)))


def _gstrips(rects, vertical, W, H, g=None, eps=0.01):
    """region rects -> strips one gcell thick across the layer direction (rows for an H layer, columns for a V layer),
    snapped to the gcell grid with upper edges pulled in by eps, so every gcell has exactly one owner.  H strips stop
    before the last tile column and V strips before the last tile row (capacity 0 there, no routing edge).
    -> [(x0, y0, x1, y1, *extra)]"""
    g = GCELL_UM if g is None else g
    nx, ny = _ngrid(W, g), _ngrid(H, g)
    imax = nx - (0 if vertical else 1)
    jmax = ny - (1 if vertical else 0)
    out = []
    for r in rects:
        i0, j0, i1, j1 = (int(round(v / g)) for v in r[:4])
        i1, j1 = min(i1, imax), min(j1, jmax)
        if i1 <= i0 or j1 <= j0:
            continue
        if vertical:
            out += [(round(i * g, 3), round(j0 * g, 3), round((i + 1) * g - eps, 3), round(j1 * g - eps, 3))
                    + tuple(r[4:]) for i in range(i0, i1)]
        else:
            out += [(round(i0 * g, 3), round(j * g, 3), round(i1 * g - eps, 3), round((j + 1) * g - eps, 3))
                    + tuple(r[4:]) for j in range(j0, j1)]
    return out


# FTRES-FIX 11-10 (owner-approved, COORD ftres-why-hbm-only): outside its explicit bands the die keeps NO share over a
# planned hard-core footprint (12.10c: no die leg crosses a hard core); the old model kept 1 - share_adj (0.25) there,
# which the partition then reserved over every core (HBM M6 ~0.61 / M7 0.25 over cores on every banded M5-core type).
# OT_FT_CORE_ZERO=0 restores the old model (diagnosis only).
FT_CORE_ZERO = os.environ.get("OT_FT_CORE_ZERO", "1") != "0"


def band_region_adjust(P, share_adj, core_zero=None):
    """the die_ft_bands share model as one-gcell strips: band layers get global layer adjustment 0; every die area
    outside a band of that layer keeps 1 - share_adj of its tracks (share_adj = the usual 1 - ft_track_frac) and a
    band with die_share < 1 keeps die_share.  The 12-um core halo of cebbd80b8 is gone: it existed only for region
    adjustments (GRT-0114 underflow) and gave the die 100 % of M4/M5 in a ring around every core (HBM edge+band M4 +31 %).

    Hard cores (FTRES-FIX 11-10, core_zero, default FT_CORE_ZERO): outside a band of the layer the die keeps 0 over a
    planned hard-core footprint (12.10c); inside a band it keeps the band's core_share when declared (the type's own
    measured need over its cores), else die_share.  On the OBS layers of a core the capacity is 0 anyway (obstruction
    strips over macro OBS do not underflow, measured 10-25).  The region pieces (default / core / band / band-over-core)
    partition the die exactly, so every gcell keeps exactly one owner after the gcell snap.
    -> (band layers, [(layer, x0, y0, x1, y1, kept fraction)])"""
    if core_zero is None:
        core_zero = FT_CORE_ZERO
    rects = ft_band_rects(P, with_core_share=True)
    by = defaultdict(list)
    for L, x0, y0, x1, y1, ds, cs in rects:
        by[L].append((x0, y0, x1, y1, ds, cs))
    cores = die_core_footprints(P) if (core_zero and by) else []
    regs = []
    for L, rs in sorted(by.items()):
        vert = P.layers[L]["dir"] == "V"
        band_boxes = [r[:4] for r in rs]
        for x0, y0, x1, y1 in _gstrips(_uncovered(P.W, P.H, band_boxes + cores), vert, P.W, P.H):
            regs.append((L, x0, y0, x1, y1, round(1 - share_adj, 3)))
        done = []
        for c in cores:     # core footprint outside every band of L: the die keeps nothing (disjoint pieces)
            for piece in _rect_minus(c, band_boxes + done):
                for a in _gstrips([piece], vert, P.W, P.H):
                    regs.append((L, *a, 0.0))
            done.append(c)
        for x0, y0, x1, y1, ds, cs in rs:
            pieces = [((x0, y0, x1, y1), ds)]
            if cores:
                pieces = [(q, ds) for q in _rect_minus((x0, y0, x1, y1), cores)]
                for c in cores:
                    q = _rect_and((x0, y0, x1, y1), c)
                    if q:
                        pieces.append((q, ds if cs is None else cs))
            for q, share in pieces:
                if share < 1.0:
                    for a in _gstrips([q], vert, P.W, P.H):
                        regs.append((L, *a, round(share, 3)))
    return sorted(by), regs


def transition_intervals(P, L, g=None, ext=OBS_EXT_UM):
    """{strip index: [(lo, hi)]} gcell intervals where OpenROAD halves transition layer L (adjustTransitionLayers):
    every gcell from the first to the last-but-one tile of each macro OBS rect on the layer below (extended by the
    spacing in that layer's cross direction).  Strip index = gcell row for an H layer, column for a V layer; the
    interval runs along the layer direction.  Empty for non-transition layers."""
    g = GCELL_UM if g is None else g
    if L not in TRANSITION_LAYERS:
        return {}
    below = f"M{int(L[1:]) - 1}"
    vb = P.layers[below]["dir"] == "V"
    nx, ny = _ngrid(P.W, g), _ngrid(P.H, g)
    by = defaultdict(list)
    for x0, y0, x1, y1 in die_core_rects(P, below, 0.0):
        if vb:
            x0, x1 = x0 - ext, x1 + ext
        else:
            y0, y1 = y0 - ext, y1 + ext
        fx, fy = int(max(x0, 0.0) // g), int(max(y0, 0.0) // g)
        lx, ly = min(int(x1 // g), nx - 1), min(int(y1 // g), ny - 1)
        if (fx, fy) == (lx, ly):
            continue
        if P.layers[L]["dir"] == "V":
            for i in range(fx, lx):
                by[i].append((fy, ly))
        else:
            for j in range(fy, ly):
                by[j].append((fx, lx))
    out = {}
    for k, ivs in by.items():
        m = []
        for lo, hi in sorted(ivs):
            if hi <= lo:
                continue
            if m and lo <= m[-1][1]:
                m[-1][1] = max(m[-1][1], hi)
            else:
                m.append([lo, hi])
        out[k] = [tuple(v) for v in m]
    return out


def band_phase_flip(P, layers):
    """band layers whose die-kept slice sits at the top / right of the gcell (band_share_obs row phase): per direction,
    the layers sorted by level alternate keep-bottom, keep-top, ...  M4..M7 bands give M6 and M7."""
    out = set()
    for d in ("H", "V"):
        same = sorted((L for L in layers if P.layers[L]["dir"] == d), key=lambda L: int(L[1:]))
        out |= set(same[1::2])
    return out


def band_share_obs(P, regs, g=None, owner=False):
    """die_ft_bands share as OBSTRUCTION stripes: in every one-gcell strip from band_region_adjust (kept fraction a)
    obstruct the top f of each gcell row (H layer) or the right f of each gcell column (V layer), f = 1 - a.

    Transition layers (TRANSITION_LAYERS) over a macro OBS on the layer below: OpenROAD halves those gcells from the
    capacity before obstructions, so the two reductions ADD (strip 0.75 + halving 0.5 -> 0 tracks: the 10-25 HBM
    edge+band root interior, 8,806 zero-capacity gcells, 21 tracks in the layer-adjustment run of the same LEF).
    There f = (1 - TRANSITION_KEEP) * (1 - a), which keeps TRANSITION_KEEP * a: the same capacity a global layer
    adjustment gives (measured 10-25 on a 216x216 test die: M6 14,110 strips vs 14,259 layer adjustment 0.75; the
    uncompensated strips 12,490), so band and non-band kits share one capacity model.

    Row phase (DIE-HBM-97 11-09, q_su30__physical_v1 GRT-0116): the die keeps a fraction a of each gcell row, and the
    partition reserves exactly that part (partition_ft_reserve complement).  With every H layer kept at the SAME
    phase, the reserved M4 and M6 slices sit in the same rows, so those rows have no horizontal track above M2 in the
    partition, and none at all over a macro (OBS M1-M5).  Station and pin gcells at macro edges then have nowhere to
    step (GRT probe on the q_su30 pv1 4_cts.odb: M4 overflow 3182 aligned, 775 staggered, same shares).  So the band
    layers of one direction alternate by level: the 1st (M4 / M5) obstructs the top / right f of the gcell (as
    before) and keeps the bottom / left a, the 2nd (M6 / M7) obstructs the bottom / left f and keeps the top / right
    a.  The die-kept slices are disjoint whenever a1 + a2 <= 1.  The obstructed length per gcell is unchanged, so
    the die capacity is unchanged; only the row phase moves.

    owner=True (FTRES-FIX 11-10): the die's OWNERSHIP map, which the partition reserves (partition_ft_reserve).  It is
    the same map except over a halved transition gcell, where the die really has only TRANSITION_KEEP * a of the
    tracks (OpenROAD halves them first): the owner map obstructs 1 - TRANSITION_KEEP * a (also when a = 1), so the
    die-owned slice is the die's real capacity, at the same edge and inside the GRT map's free slice.  The old
    complement reserved 1 - fh = 0.5 + 0.5 a there (0.625 at a = 0.25, 0.75 in a 0.5 band) for 0.5 a of die use.
    -> [(layer, x0, y0, x1, y1)]"""
    g = GCELL_UM if g is None else g
    trans = {L: transition_intervals(P, L, g) for L in sorted({r[0] for r in regs})}
    flip = band_phase_flip(P, {r[0] for r in regs})
    out = []
    for L, x0, y0, x1, y1, a in regs:
        if a >= 1.0 and not (owner and trans[L]):
            continue
        vert = P.layers[L]["dir"] == "V"
        k = int(round((x0 if vert else y0) / g))
        lo, hi = (int(round(v / g)) for v in ((y0, y1 + 0.01) if vert else (x0, x1 + 0.01)))
        f, fh = max(0.0, 1.0 - a), (1.0 - TRANSITION_KEEP) * max(0.0, 1.0 - a)
        if owner:
            fh = 1.0 - TRANSITION_KEEP * min(1.0, a)
        segs, pos = [], lo
        for a0, a1 in trans[L].get(k, []):
            a0, a1 = max(a0, lo), min(a1, hi)
            if a1 <= a0:
                continue
            if a0 > pos:
                segs.append((pos, a0, f))
            segs.append((a0, a1, fh))
            pos = a1
        if pos < hi:
            segs.append((pos, hi, f))
        for s0, s1, ff in segs:
            if ff <= 1e-9:
                continue
            if L in flip:
                c0, c1 = round(k * g, 3), round(k * g + ff * g, 3)
            else:
                c0, c1 = round((k + 1) * g - ff * g, 3), round((k + 1) * g, 3)
            if vert:
                out.append((L, c0, round(s0 * g, 3), c1, round(s1 * g, 3)))
            else:
                out.append((L, round(s0 * g, 3), c0, round(s1 * g, 3), c1))
    return out


BAND_SHARE_FORMS = ("stripe", "merge", "region")   # region: NOT capacity-equivalent in OpenROAD 26Q3 (see below); test only
REPORT_REACH = None      # die_trial kit / route-netlist --report-reach FILE (provisional_reach): list, do not stop
PROVISIONAL_REACH_EXIT = 4
BAND_SHARE_FORM = "stripe"   # die_trial kit --band-share-form (DIE-PROTO-1 11-12, opt-in); stripe = the 10-25 form, unchanged


def band_share_compact(stripes, form, layer_dir, g=None):
    """DIE-PROTO-1 11-12 (HBM d55a: 1.03M band_share_obs stripes of 1.06M die obstructions): the same band share in fewer
    GRT objects.  stripes = band_share_obs output [(L, x0, y0, x1, y1)]; layer_dir = {L: 'H' | 'V'}.
      'stripe' -> (stripes, [])                 unchanged.
      'merge'  -> (merged, [])                  collinear stripes of one layer with the same cross-direction extent that
                                                touch or overlap along the layer direction become one rectangle: the
                                                obstructed area is IDENTICAL (exact union, row phase kept), only the
                                                object count drops.
      'region' -> ([], [(L, x0, y0, x1, y1, f)]) every stripe is a gcell slice of fraction f = width / g inside ONE gcell
                                                row (H) / column (V); stripes of one layer with the same f and the same
                                                along-extent in consecutive gcells merge into one rectangle, emitted as
                                                set_global_routing_region_adjustment f.  Capacity model, not geometry:
                                                the row phase (which slice is kept) is not represented; die GRT capacity
                                                is per gcell, so the die GRT sees the same reduction iff OpenROAD applies a
                                                region adjustment like an obstruction of that fraction.
    MEASURED 11-12 (HBM d55a combo TT, GRT-0053): merge = stripe capacity on every layer to the track (624,957 vs
    1,032,762 objects), same runtime (initial route 163 vs 168 s); region is NOT equivalent: 52,170 region adjustments
    gave M4 -145 % / M5 +378 % reduction (OpenROAD region adjustments do not compose like obstructions), so region must
    not be used for capacity.  The die GRT time is congestion iterations, not obstruction count."""
    g = GCELL_UM if g is None else g
    if form == "stripe":
        return list(stripes), []
    if form not in BAND_SHARE_FORMS:
        raise ValueError(f"band share form {form!r} not in {BAND_SHARE_FORMS}")
    groups = {}
    for L, x0, y0, x1, y1 in stripes:
        h = layer_dir[L] == "H"
        cross, along = ((y0, y1), (x0, x1)) if h else ((x0, x1), (y0, y1))
        groups.setdefault((L, cross), []).append(along)
    merged = []
    for (L, (c0, c1)), iv in groups.items():
        iv.sort()
        cur = None
        for a0, a1 in iv:
            if cur is not None and a0 <= cur[1] + 1e-6:
                cur[1] = max(cur[1], a1)
                continue
            if cur is not None:
                merged.append((L, c0, c1, cur[0], cur[1]))
            cur = [a0, a1]
        if cur is not None:
            merged.append((L, c0, c1, cur[0], cur[1]))

    def rect(L, c0, c1, a0, a1):
        return (L, a0, c0, a1, c1) if layer_dir[L] == "H" else (L, c0, a0, c1, a1)
    if form == "merge":
        return sorted(rect(*m) for m in merged), []
    cols = {}
    for L, c0, c1, a0, a1 in merged:
        k = math.floor(c0 / g + 1e-6)
        if math.floor(c1 / g - 1e-6) != k:
            raise ValueError(f"band share stripe {L} {c0}-{c1} spans two gcells (g {g})")
        f = round((c1 - c0) / g, 4)
        cols.setdefault((L, f, round(a0, 3), round(a1, 3)), set()).add(k)
    regions = []
    for (L, f, a0, a1), ks in cols.items():
        ks = sorted(ks)
        k0 = prev = ks[0]
        for k in ks[1:] + [None]:
            if k is not None and k == prev + 1:
                prev = k
                continue
            c0, c1 = round(k0 * g, 3), round((prev + 1) * g, 3)
            regions.append(rect(L, c0, c1, a0, a1) + (f,))
            if k is not None:
                k0 = prev = k
    return [], sorted(regions)


PLACE_PROC = ("proc ot_place {n x y o} { set b [ord::get_db_block]; set i [$b findInst $n]; $i setOrient $o; "
              "set d [[$b getTech] getDbUnitsPerMicron]; set X [expr {round($x*$d)}]; set Y [expr {round($y*$d)}]; "
              "$i setLocation $X $Y; set bb [$i getBBox]; "
              "$i setLocation [expr {2*$X - [$bb xMin]}] [expr {2*$Y - [$bb yMin]}]; set bb [$i getBBox]; "
              "if {[$bb xMin] != $X || [$bb yMin] != $Y} { puts \"OT_PLACE_MISMATCH $n [$bb xMin] [$bb yMin]\" }; "
              "$i setPlacementStatus FIRM }")


def place_lines(P):
    """ot_place line per partition at its EXACT plan origin.  FLOW-7 10-30 (DIE-QC-45): the old '{ox:g}' text kept 6
    significant digits, so every origin >= 1000 um with 3+ (>= 10000 um with 2+) decimals was rounded to 0.1/0.01 um
    (16390.08 -> 16390.1): 221/377 QC partitions sat 20-40 nm off their plan origin and 438,159 port bits did not
    abut.  gen_phys._um prints 4 decimals (0.1 nm), the same text gen_phys uses for die placement (ba99259d8)."""
    return [f"ot_place {sv(n)} {gen_phys._um(p['origin_um'][0])} {gen_phys._um(p['origin_um'][1])} {p.get('orient', 'R0')}"
            for n, p in sorted(P.parts.items())]


PROV_PIN_STEP_UM = 8.64         # one PG stripe pitch between neighbouring provisional boundary pins
PROV_PIN_ROW_UM = 4.0           # row pitch of the provisional pin block
PROV_PIN_EDGE_UM = 20.0         # distance of the block from the die edge


def provisional_pin_lines(P, names):
    """GRT-0042 fix (HEAD-DECKFIX2 12-06): the START boundary nets of a plan without an emitted START provider ('pst_*',
    'wr_*__rst_start_raw_*', landing_route 'provisional') are module ports of grt/route.v.  With no place_pin they are BTerms without
    geometry and `global_route` stops with GRT-0042 'Pin <n> does not have geometries'.  One place_pin per name, in a block along the
    die top edge on the first die layer, off the die PG stripes, every site distinct.  They stay provisional (no wire, no timing):
    the pin only gives the port a legal site.  -> [place_pin line]"""
    if not names:
        return []
    L = P.layer_budget["die_layers"][0]
    horiz = P.layers[L]["dir"] != "V"
    ncol = max(1, int((P.W - 2 * PROV_PIN_EDGE_UM) // PROV_PIN_STEP_UM))
    used, out = set(), []
    for i, name in enumerate(names):
        c, r = i % ncol, i // ncol
        x = PROV_PIN_EDGE_UM + c * PROV_PIN_STEP_UM
        y = P.H - PROV_PIN_EDGE_UM - r * PROV_PIN_ROW_UM
        if y < PROV_PIN_EDGE_UM:
            raise SystemExit(f"die_trial kit: {len(names)} provisional START ports do not fit the pin block on a {P.W} x {P.H} die")
        if horiz:
            y = gen_phys.pg_free(P, L, y)
        else:
            x = gen_phys.pg_free(P, L, x)
        while (round(x, 3), round(y, 3)) in used:        # pg_free may fold two neighbours onto one track
            x += 0.04 if horiz else 0.0
            y += 0.0 if horiz else 0.04
        used.add((round(x, 3), round(y, 3)))
        out.append(f"place_pin -pin_name {{{name}}} -layer {L} -location {{{x:.4f} {y:.4f}}} -pin_size {{0.32 0.04}}")
    return out


def _lef_pin_rects_multi(path, wants):
    return _lef_scan(path, wants)[0]


def _lef_scan(path, wants):
    """-> (results, macros seen) of _lef_pin_rects_multi.  LEF-ONEPASS 12-24 (COORD, HEAD die kit: 3 h of one 1 GB abstract read per boundary port): wants = {macro: {pin, ...}} -> {(macro, pin): ((layer, x0, y0, x1, y1), (w, h)) | None}
    in ONE streamed pass of the file.  Per (macro, pin) exactly the semantics of the former _lef_pin_rect: the first PORT rectangle of PIN `pin` / `pin[0]` of the MACRO and the
    macro SIZE seen so far; None when the macro or the pin is absent or the macro's OBS comes first.  The pass stops when every wanted pin is settled."""
    res = {}
    state = {m: {"size": None, "cur": (), "layer": {}, "open": set(pins)} for m, pins in wants.items()}
    names = {m: {} for m in wants}
    for m, pins in wants.items():
        for p in pins:
            names[m].setdefault(p, []).append(p)
            names[m].setdefault(p + "[0]", []).append(p)
    live = set(wants)
    inm = None
    seen = set()
    with open(path) as fh:
        for ln in fh:
            t = ln.split()
            if not t:
                continue
            if t[0] == "MACRO":
                inm = t[1] if t[1] in state else None
                if inm:
                    seen.add(inm)
                continue
            if inm is None or inm not in live:
                continue
            st = state[inm]
            if t[0] == "SIZE":
                st["size"] = (float(t[1]), float(t[3]))
            elif t[0] == "OBS":
                for p in st["open"]:
                    res[(inm, p)] = None
                st["open"] = set()
                live.discard(inm)
            elif t[0] == "PIN":
                st["cur"] = tuple(p for p in names[inm].get(t[1], ()) if p in st["open"])
            elif st["cur"] and t[0] == "LAYER":
                for p in st["cur"]:
                    st["layer"][p] = t[1]
            elif st["cur"] and t[0] == "RECT":
                for p in st["cur"]:
                    res[(inm, p)] = ((st["layer"].get(p), *map(float, t[1:5])), st["size"])
                    st["open"].discard(p)
                st["cur"] = ()
                if not st["open"]:
                    live.discard(inm)
            if not live:
                break
    for m, pins in wants.items():
        for p in pins:
            res.setdefault((m, p), None)
    return res, seen


def _lef_pin_rect(path, macro, pin):
    """first PORT rectangle (layer, x0, y0, x1, y1 um) of PIN `pin` of MACRO `macro` and the macro SIZE, streamed: the pins of an exact-wire
    abstract come before its OBS, so the (GB-size) file is read only up to there.  None when the macro or the pin is absent."""
    return _lef_pin_rects_multi(path, {macro: {pin}})[(macro, pin)]


def ports_at_block_pins(P, out, names, lefs):
    """DIE-KV 12-22 (COORD): a provisional boundary port whose net has exactly ONE instance pin is placed ON that pin (same layer, centre of
    the pin shape) instead of the die-edge pin block: GRT then routes ~0 wire for it.  The trial's 334 such ports sat 20 um below the die top
    edge, 20-43 mm from their block pins, and made 70 % of the c6 global-route length (invented wire).  The nets stay in route.v (complete
    netlist; the port is the place a START provider / reset feed will take over).  A net with two or more instance pins, a port that is not a
    scalar connection, or a pin the abstracts do not show keeps the provisional block site (the old behaviour).
    -> (place_pin lines, names left for provisional_pin_lines, record rows [(port, inst, pin, layer, x, y)])"""
    import abut_netlist as _AN
    out = Path(out)
    top = _AN.Top((out / "route.v").read_text())          # concatenations, bit-selects and assign chains resolved (union-find)
    wanted = set(names or [])
    net_pins = {}                                           # canonical net -> [(inst, port, bit)] of ALL instances (monitors, relays, anchors too)
    for (inst, port), bits in top.pins.items():
        for k, b in enumerate(bits):
            if b is not None and b[0] != "const":
                net_pins.setdefault(top.uf.find(b), []).append((inst, port, k, len(bits)))
    use = {}                                                # port -> [(inst, pin lef name, master)]
    multi = {}                                              # port -> every instance pin on its net (kept provisional)
    for name in wanted:
        if name not in top.width:
            continue
        pl = []
        for k in range(top.width[name]):
            pl += net_pins.get(top.uf.find((name, top.base[name] + k)), [])
        pl = sorted(set(pl))
        if len(pl) == 1 and pl[0][0] in P.parts:
            inst, port, k, w = pl[0]
            use[name] = [(inst, port if w == 1 else f"{port}[{k}]", top.inst[inst])]
        else:
            multi[name] = pl
    ports_at_block_pins.not_single = {n: [f"{i}.{p}[{k}]" for i, p, k, _w in pl] for n, pl in multi.items() if len(pl) > 1}
    wants = {}                                              # LEF-ONEPASS 12-24: macro -> the pins wanted of it, then ONE pass per abstract file (a pass per port streamed a 1 GB file 3 h)
    for name in names or []:
        u = use.get(name, [])
        if len(u) == 1:
            wants.setdefault(u[0][2], set()).add(u[0][1])
    macro_file, found = {}, {}
    for leaf in lefs:
        p = out.parent / "abstracts" / leaf
        todo = {m: pins for m, pins in wants.items() if m not in macro_file}
        if not todo:
            break
        if p.exists():
            res, seen = _lef_scan(p, todo)
            for m in seen:
                macro_file[m] = p                           # the first file that holds the macro, as before
            for (m, pn), r in res.items():
                if m in seen:
                    found[(m, pn)] = r
    lines, rest, rows = [], [], []
    for name in names or []:
        u = use.get(name, [])
        if len(u) != 1 or u[0][2] not in macro_file:
            rest.append(name)
            continue
        inst, pin, mod = u[0]
        got = found[(mod, pin)]
        if got is None:
            rest.append(name)
            continue
        (layer, x0, y0, x1, y1), (w, h) = got
        part = P.parts[inst]
        ox, oy = part["origin_um"]
        o = part.get("orient", "R0")
        pts = [_orient_pt(o, w, h, x, y) for x, y in ((x0, y0), (x1, y1))]
        dx0, dx1 = sorted((pts[0][0], pts[1][0]))
        dy0, dy1 = sorted((pts[0][1], pts[1][1]))
        cx, cy = ox + (dx0 + dx1) / 2, oy + (dy0 + dy1) / 2
        lines.append(f"place_pin -pin_name {{{name}}} -layer {layer} -location {{{cx:.4f} {cy:.4f}}} "
                     f"-pin_size {{{dx1 - dx0:.4f} {dy1 - dy0:.4f}}} ;# on pin {inst}/{pin}")
        rows.append((name, inst, pin, layer, round(cx, 4), round(cy, 4)))
    return lines, rest, rows


def _orient_pt(o, w, h, x, y):
    """a macro-frame point -> die offset from the instance origin (the placement proc mirrors/rotates about the box)."""
    return {"R0": (x, y), "MY": (w - x, y), "MX": (x, h - y), "R180": (w - x, h - y), "R90": (h - y, x), "R270": (y, w - x),
            "MXR90": (y, x), "MYR90": (h - y, w - x)}[o]


def write_pg_model(P, out):
    """COORD 12-23: the kit states which PG grid it used (pg_model.json: model, $OT_DIE_PG_MODEL, grid layers, pad-stack file + sha256) and stops when the
    switch contradicts the grid drawn (die_infra.pg_model_check)"""
    import die_infra as DI
    rec = DI.pg_model_record(P, {L for L, *_ in pg_stripes(P)})        # the layers obs.tcl just drew
    bad = DI.pg_model_check(rec)
    if bad:
        raise SystemExit("die_trial: PG model contradicts the grid: " + "; ".join(bad))
    (Path(out) / "pg_model.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def die_start_port(reset_net, route_v):
    """the die START input port name for grt.tcl: only when the reset network has one AND route.v declares it (the netlist is
    written first; a route.v without `input start;` must not get a place_pin for a pin that does not exist), else None."""
    name = (reset_net or {}).get("die_start")
    return name if name and f"  input {name};" in route_v else None


def grt_tcl(P, out, coarse, lefs, reserve, adjust, monitor_relays=None, start_anchors=None, reset_relays=None, boundary_ports=None, reset_start_pin=None):
    W, H = P.W, P.H
    t = [f"# GENERATED by tools/die_plan/die_trial.py: die global route on abstracts, die {P.name}.",
         "set t0 [clock seconds]",
         f"read_lef {TECH_LEF}", f"read_lef {SC_LEF}"]
    t += [f"read_lef /work/abstracts/{x}" for x in lefs]
    t += [f"read_verilog /work/grt/route.v", f"link_design {sv(P.name)}_route",
          f"initialize_floorplan -die_area {{0 0 {gen_phys._um(W)} {gen_phys._um(H)}}} -core_area {{0 0 {gen_phys._um(W)} {gen_phys._um(H)}}} -site asap7sc7p5t",
          "source /work/grt/tracks.tcl", PLACE_PROC,
          "puts \"OT_T floorplan [expr {[clock seconds]-$t0}]\""]
    rp = {n: (x, y, L) for n, L, x, y in gen_phys.die_root_pins(P)}
    x, y, L = rp["rst_n"]
    t.append(f"place_pin -pin_name rst_n -layer {L} -location {{{x:.4f} {y:.4f}}} -pin_size {{0.32 0.04}}")
    if reset_start_pin:
        sx, sy, sL = gen_phys.die_start_pin(P)
        t.append(f"place_pin -pin_name {reset_start_pin} -layer {sL} -location {{{sx:.4f} {sy:.4f}}} -pin_size {{0.32 0.04}}")
    at_pin, boundary_ports, at_rows = ports_at_block_pins(P, out, boundary_ports, lefs)     # ports with ONE instance pin sit on it
    t += at_pin
    grt_tcl.ports_at_pin = at_rows                                                  # kit record: list of the ports placed this way
    t += provisional_pin_lines(P, boundary_ports)           # START boundary ports of route.v: a legal pin site each (GRT-0042)
    t += place_lines(P)
    if monitor_relays:
        from landing_route import monitor_route_origin

        for inst, relay in sorted(monitor_relays.items()):
            x, y = monitor_route_origin(relay)
            t.append(f'ot_place {inst} {gen_phys._um(x)} {gen_phys._um(y)} R0')
    for inst, a in sorted((start_anchors or {}).items()):
        x, y = a.get('origin_um') or a['rect_um'][:2]
        t.append(f"ot_place {inst} {gen_phys._um(x)} {gen_phys._um(y)} R0")
    if reset_relays:
        from reset_route import relay_origin
        for inst, relay in sorted(reset_relays.items()):
            x, y = relay_origin(relay)
            t.append(f'ot_place {inst} {gen_phys._um(x)} {gen_phys._um(y)} R0')
    t.append("puts \"OT_T placed [expr {[clock seconds]-$t0}]\"")
    t.append("source /work/grt/obs.tcl")
    t.append("puts \"OT_T obs [expr {[clock seconds]-$t0}]\"")
    # METHODOLOGY 12.1c (owner 10-26): die-top signals on M4-M7 + leftover M8/M9 (PG stripes + clock NDR
    # reservations are obstructions); OT_DIE_SIGNAL_M47=1 = the 9.3-era legacy diagnostic only
    t.append("set_routing_layers -signal M4-M7" if os.environ.get("OT_DIE_SIGNAL_M47") == "1"
             else "set_routing_layers -signal M4-M9")
    band_layers, band_regs = band_region_adjust(P, dict(adjust).get("M4", 0.75))
    for L, a in adjust:
        t.append(f"set_global_routing_layer_adjustment {L} {0 if L in band_layers else a:g}")
    # KV-GRT-STALL 10-27: congestion-only die GRT, no timing-driven critical-net slack pass (see die_clock_mesh combo)
    t += ["global_route -congestion_iterations 50 -critical_nets_percentage 0 -allow_congestion -verbose "
          "-congestion_report_file /work/grt/congestion.rpt",
          "puts \"OT_T grt [expr {[clock seconds]-$t0}]\"",
          "if {[catch {grt::report_layer_wire_lengths} e]} { puts \"OT_NO_LAYER_WL $e\" }",
          "write_guides /work/grt/route.guide",
          "puts \"OT_T guides [expr {[clock seconds]-$t0}]\"",
          "puts OT_DONE"]
    obs = []
    for L, a, b, c, d in pg_stripes(P):
        obs.append(f"create_obstruction -region {{{a:.3f} {b:.3f} {c:.3f} {d:.3f}}} -layer {L}")
    for L, a, b, c, d in reserve:
        obs.append(f"create_obstruction -region {{{a:.3f} {b:.3f} {c:.3f} {d:.3f}}} -layer {L}")
    sobs, sreg = band_share_compact(band_share_obs(P, band_regs), BAND_SHARE_FORM,
                                    {L: P.layers[L]["dir"] for L in P.layers})
    for L, a, b, c, d in sobs:   # die_ft_bands share stripes (band_share_obs; --band-share-form merge = exact union)
        obs.append(f"create_obstruction -region {{{a:.3f} {b:.3f} {c:.3f} {d:.3f}}} -layer {L}")
    for L, a, b, c, d, f in sreg:   # --band-share-form region: the same share as per-region capacity adjustments
        obs.append(f"set_global_routing_region_adjustment {{{a:.3f} {b:.3f} {c:.3f} {d:.3f}}} -layer {L} -adjustment {f:g}")
    (Path(out) / "obs.tcl").write_text("\n".join(obs) + "\n")
    write_pg_model(P, out)
    return "\n".join(t) + "\n"


# --------------------------------------------------------------------------------------------------------- PSM kit
def part_power(P, plan_dir, density_w_mm2):
    """{part: W}: uniform areal density (technology.json clock energy 8.5e-11 J/mm2/cycle at 1.2 GHz = 0.102 W/mm2
    ungated clock, + logic / leakage; the density is a parameter of the run: IR scales linearly)."""
    return {n: round(density_w_mm2 * P.types[p["type"]]["outline_um"][0] * P.types[p["type"]]["outline_um"][1] * 1e-6, 6)
            for n, p in P.parts.items()}


def io_windows(P, plan_dir):
    io = P.die.get("io")
    if not io:
        f = Path(plan_dir) / "die_io.json"
        io = json.loads(f.read_text()) if f.is_file() else []
    return io


def psm_tcl(P, lefs, power, bumps):
    W, H = P.W, P.H
    t = [f"# GENERATED by tools/die_plan/die_trial.py: die PDN + PDNSim on abstracts, die {P.name}.",
         "set t0 [clock seconds]", f"read_lef {TECH_LEF}", f"read_lef {SC_LEF}"]
    t += [f"read_lef /work/abstracts/{x}" for x in lefs]
    t += [f"foreach f [glob {PLAT}/lib/NLDM/*RVT_TT_nldm*.lib*] {{ read_liberty $f }}",
          "read_verilog /work/psm/psm.v", f"link_design {sv(P.name)}_psm",
          f"initialize_floorplan -die_area {{0 0 {gen_phys._um(W)} {gen_phys._um(H)}}} -core_area {{0 0 {gen_phys._um(W)} {gen_phys._um(H)}}} -site asap7sc7p5t",
          "source /work/grt/tracks.tcl", PLACE_PROC]
    t += place_lines(P)
    t += ["puts \"OT_T placed [expr {[clock seconds]-$t0}]\"", "source /work/psm/pdn.tcl", "pdngen",
          "puts \"OT_T pdngen [expr {[clock seconds]-$t0}]\"",
          "write_db /work/psm/pdn_grid.odb",
          "source /work/psm/bumps.tcl",
          "puts \"OT_T bumps [expr {[clock seconds]-$t0}]\"",
          "write_db /work/psm/pdn_bumps.odb",
          "source /work/psm/power.tcl",
          f"source {PLAT}/setRC.tcl",
          "set pg_failed 0",
          "foreach n {VDD VSS} { if {[catch {check_power_grid -net $n} e]} { incr pg_failed; puts \"OT_PG_CHECK_FAIL $n $e\" } "
          "else { puts \"OT_PG_CHECK_OK $n\" } }",
          "puts \"OT_T check [expr {[clock seconds]-$t0}]\"",
          "if {$pg_failed} { error \"power-grid connectivity failed\" }",
          "if {[catch {analyze_power_grid -net VDD -error_file /work/psm/psm_VDD.rpt "
          "-voltage_file /work/psm/ir_VDD.csv} e]} { puts \"OT_PSM_FAIL $e\"; error $e } else { puts OT_PSM_OK }",
          "puts \"OT_T psm [expr {[clock seconds]-$t0}]\"",
          "puts OT_DONE"]
    return "\n".join(t) + "\n"


PARTS_BY_REGION_TCL = r"""# macro (instance) grids per PG region domain: instances whose centre lies in the region box
set ot_assigned {}; set ot_blocks 0
foreach ot_i [$b getInsts] { if {[[$ot_i getMaster] getType] eq "BLOCK"} { incr ot_blocks } }
foreach ot_r [$b getRegions] {
  set ot_n [$ot_r getName]; if {![string match ot_pg_* $ot_n]} continue
  set ot_l {}
  foreach ot_bd [$ot_r getBoundaries] {
    foreach ot_i [$b getInsts] {
      if {[[$ot_i getMaster] getType] ne "BLOCK"} continue
      set ot_bb [$ot_i getBBox]
      set ot_cx [expr {([$ot_bb xMin]+[$ot_bb xMax])/2}]; set ot_cy [expr {([$ot_bb yMin]+[$ot_bb yMax])/2}]
      if {$ot_cx >= [$ot_bd xMin] && $ot_cx < [$ot_bd xMax] && $ot_cy >= [$ot_bd yMin] && $ot_cy < [$ot_bd yMax]} {
        lappend ot_l [$ot_i getName]
      }
    }
  }
  set ot_l [lsort -unique $ot_l]
  puts "OT_PG_PARTS $ot_n [llength $ot_l]"
  if {[llength $ot_l] == 0} continue
  lappend ot_assigned {*}$ot_l
  define_pdn_grid -name parts_$ot_n -voltage_domains $ot_n -macro -instances $ot_l -orient {R0 R180 MX MY} -halo {0 0 0 0}
  add_pdn_connect -grid parts_$ot_n -layers {M7 @L0@}
}
set ot_assigned [lsort -unique $ot_assigned]
puts "OT_HOOK_COVERAGE hook=die_pg_parts touched=[llength $ot_assigned] expected=$ot_blocks"
if {[llength $ot_assigned] != $ot_blocks} {
  if {[info exists ::env(OT_HOOK_COVERAGE)] && $::env(OT_HOOK_COVERAGE) eq "warn"} {
    puts "OT_HOOK_COVERAGE WARN die_pg_parts: [expr {$ot_blocks - [llength $ot_assigned]}] hard instances in no PG region"
  } else {
    error "OT_HOOK_COVERAGE die_pg_parts: [llength $ot_assigned] of $ot_blocks hard instances have a PG region grid"
  }
}"""


def psm_pdn_tcl(P):
    """die-trial PDN from the plan's PG rows (ONE PDN RULE, COORD 10-26 13:13): explicit offset + parity from the die
    lattice (pg_regions.row_spec); a plan with die.pg.domains (PHY windows) builds its VDDPHY regions exactly as
    pg_regions.pdn_tcl (PG first = real view), so the die-trial kit, the assembly and the die_infra model agree."""
    import pg_regions
    die = dict(P.die, outline_um=[P.W, P.H])
    g = pg_regions.stack13_rows(die, die.get("pg", {}).get("grid") or [])
    lines = ["add_global_connection -net {VDD} -inst_pattern {.*} -pin_pattern {^VDD$} -power",
             "add_global_connection -net {VSS} -inst_pattern {.*} -pin_pattern {^VSS$} -ground"]
    if die.get("pg", {}).get("domains"):
        phy = sorted({d["nets"][0] for d in die["pg"]["domains"]} - {"VDD"})
        lines += [f"add_global_connection -net {{{n}}} -inst_pattern {{.*}} -pin_pattern {{^{n}$}} -power" for n in phy]
        _pr = [P.rect(n) for n in P.parts] if getattr(P, "parts", None) else None
        lines += [pg_regions.pdn_tcl(die, parts=_pr).rstrip("\n")] if _pr is not None else [pg_regions.pdn_tcl(die).rstrip("\n")]
        # GENBUG-3 11-15 (COORD; proven by DIE-KV-ROUTE-1 pdn2.py, KV kvgeom5 160/160 partitions, pdngen clean): with
        # PG region domains the stripes live in the ot_pg_* domains, the default Core domain has none, so ONE {parts}
        # macro grid in Core came out empty for every partition (PDN-0233).  One macro grid per region domain, a
        # partition belongs to the region that holds its centre; every hard instance must be assigned (fail closed).
        if g:       # a stack-13 die has no M8/M9 rows: no core grid to give the macro grids a first layer
            lines += [PARTS_BY_REGION_TCL.replace("@L0@", g[0]['layer'])]
        return "\n".join(lines) + "\n"
    else:
        lines += ["global_connect", "set_voltage_domain -name {CORE} -power {VDD} -ground {VSS}",
                  "define_pdn_grid -name {top} -voltage_domains {CORE}"]
        lines += pg_regions.core_stripes_tcl(die, "{top}")
        ls = [s["layer"] for s in g]
        for a, b in zip(ls, ls[1:]):
            lines.append(f"add_pdn_connect -grid {{top}} -layers {{{a} {b}}}")
        dom = "CORE"
    lines += [f"define_pdn_grid -name {{parts}} -voltage_domains {{{dom}}} -macro -orient {{R0 R180 MX MY}} "
              "-halo {0 0 0 0} -default"]
    if g:
        lines.append(f"add_pdn_connect -grid {{parts}} -layers {{M7 {g[0]['layer']}}}")
    return "\n".join(lines) + "\n"


def bump_contract(P):
    """One optional plan-owned source geometry for die and cropped PG emitters."""
    pg = P.die.get("pg", {}) if P is not None else {}
    c = dict(pg.get("bumps", {}))
    c.setdefault("pitch_um", 150.0)
    c.setdefault("pad_um", 0.0)
    for k in ("pitch_um", "pad_um", "edge_margin_um"):
        if k not in c:
            continue
        if isinstance(c[k], bool) or not isinstance(c[k], (int, float)) or not math.isfinite(c[k]) or c[k] < 0:
            raise ValueError("invalid PG bump " + k)
    if c["pitch_um"] <= 0 or c["pad_um"] >= c["pitch_um"]:
        raise ValueError("PG bump pitch must exceed its nonnegative pad width")
    if "edge_margin_um" in c and c["edge_margin_um"] < c["pad_um"] / 2:
        raise ValueError("PG edge margin must keep the complete pad inside the die")
    for fd in c.get("fields", []):
        _check_bump_field(fd, c)
    return c


def _check_bump_field(fd, base):
    """QC-PG-5 (OWNER 10-28 option c): an opt-in fine-pitch power-bump FIELD over a die region (e.g. the QC A0 array,
    75-um bumps / 37.5-um pads). rects_um = the field (union of rects); the field lattice is die-centred like the base
    lattice; every base bump closer than keep_um (Chebyshev) to a field bump is dropped."""
    for k in ("pitch_um", "pad_um", "keep_um"):
        v = fd.get(k)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
            raise ValueError("invalid PG bump field " + k)
    if fd["pitch_um"] <= 0 or fd["pad_um"] >= fd["pitch_um"]:
        raise ValueError("PG bump field pitch must exceed its nonnegative pad width")
    if fd["keep_um"] < (fd["pad_um"] + base["pad_um"]) / 2:
        raise ValueError("PG bump field keep_um must separate a field pad from a base pad")
    rs = fd.get("rects_um")
    if not isinstance(rs, list) or not rs or any(not isinstance(r, list) or len(r) != 4 or not (r[0] < r[2] and r[1] < r[3])
                                                 for r in rs):
        raise ValueError("PG bump field needs nonempty rects_um [x0,y0,x1,y1]")


def bump_grid(P, io, pitch=None, size=60.0, pads=False):
    """C4 power bumps: a regular grid at `pitch` (alternating VDD / VSS by row+col parity) inside the die, minus the
    seal ring / corner keep-out channels and the die IO windows (signal bumps).  -> [(net, x, y)]
    Opt-in die.pg.bumps.fields (QC-PG-5): fine-pitch fields replace the base bumps near them; pads=True returns
    (net, x, y, pad_um) so bumps_tcl applies each bump's own pad.  No fields -> output byte-identical."""
    # between-only crossing channels (R16 delta: seam ports declared by partition pair) carry no rect of their own
    # clock_channel true = free area reserved for die clock cells (islands): M12 / M13 supply runs over it, its power bumps stay
    keep = [c["rect_um"] for c in P.die.get("channels", []) if "rect_um" in c and c.get("clock_channel") is not True] + [w["rect_um"] for w in io]
    out = []
    cfg = bump_contract(P)
    pitch = cfg["pitch_um"] if pitch is None else pitch
    if isinstance(pitch, bool) or not math.isfinite(pitch) or pitch <= cfg["pad_um"]:
        raise ValueError("PG bump pitch must exceed the pad width")
    if "edge_margin_um" in cfg:
        m = cfg["edge_margin_um"]
        nx, ny = int((P.W - 2*m) / pitch + 1e-9) + 1, int((P.H - 2*m) / pitch + 1e-9) + 1
        if min(nx, ny) < 1:
            raise ValueError("PG edge margin leaves no bump sites")
    else:
        nx, ny = int(P.W / pitch + 1e-9), int(P.H / pitch + 1e-9)
    x0 = (P.W - (nx - 1) * pitch) / 2
    y0 = (P.H - (ny - 1) * pitch) / 2
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + i * pitch, y0 + j * pitch
            half = cfg["pad_um"] / 2
            if any((r[0] <= x <= r[2] and r[1] <= y <= r[3]) if half == 0 else
                   (x+half > r[0] and x-half < r[2] and y+half > r[1] and y-half < r[3]) for r in keep):
                continue
            out.append(("VDD" if (i + j) % 2 == 0 else "VSS", round(x, 3), round(y, 3)))
    out = out + band_core_bumps(P)   # S81-LINKCLK: core bumps reassigned from a fitted VDDPHY domain's freed band
    if cfg.get("fields"):
        out = _field_bumps(P, cfg, out, keep, (x0, y0))
        return out if pads else [b[:3] for b in out]
    return [b + (cfg["pad_um"],) for b in out] if pads else out


def band_core_bumps(P):
    """Core VDD/VSS bumps of die.pg.domains[].core_band_bumps (S81-LINKCLK 12-02).  A VDDPHY domain fitted to its PHY body
    frees a band of the serdes partition that holds core logic and SRAMs; the domain's old bump rows inside that band keep
    their sites but power the core.  core_band_bumps = {origin_um, counts, pitch_um, first_net (net of site 0,0; parity
    alternates as phy_bumps.sites), rects_um (band, die frame), exclude_um (optional)}.  Sites sit inside the die IO
    window on purpose (the lattice is the domain's own, signal sites keep their own pitch).  -> [(net, x, y)]."""
    out = []
    for d in (P.die.get("pg", {}) or {}).get("domains", []) or []:
        c = d.get("core_band_bumps")
        if not c:
            continue
        (ox, oy), (nx, ny), p = c["origin_um"], c["counts"], c["pitch_um"]
        first = c.get("first_net", "VDD")
        other = "VSS" if first == "VDD" else "VDD"
        for i in range(nx):
            for j in range(ny):
                x, y = ox + i * p, oy + j * p
                if not any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in c["rects_um"]):
                    continue
                if any(r[0] <= x <= r[2] and r[1] <= y <= r[3] for r in c.get("exclude_um", [])):
                    continue
                out.append((first if (i + j) % 2 == 0 else other, round(x, 3), round(y, 3)))
    return out


def _field_bumps(P, cfg, base, keep, origin):
    """Base bumps (pad cfg pad_um) minus those within keep_um (Chebyshev) of a field bump, plus every field's bumps
    (lattice at the field pitch anchored on the base lattice origin, so a 75-um field lands on every 150-um base site;
    centre inside a field rect; complete pad inside the die and outside channels / IO windows)."""
    fine = []
    for fd in cfg["fields"]:
        p, half = fd["pitch_um"], fd["pad_um"] / 2
        x0, y0 = origin[0] % p, origin[1] % p
        x0, y0 = (x0 + p if x0 < half else x0), (y0 + p if y0 < half else y0)
        nx, ny = int((P.W - half - x0) // p) + 1, int((P.H - half - y0) // p) + 1
        for r in fd["rects_um"]:
            i0, i1 = max(0, math.ceil((r[0] - x0) / p - 1e-9)), min(nx - 1, math.floor((r[2] - x0) / p + 1e-9))
            j0, j1 = max(0, math.ceil((r[1] - y0) / p - 1e-9)), min(ny - 1, math.floor((r[3] - y0) / p + 1e-9))
            for i in range(i0, i1 + 1):
                for j in range(j0, j1 + 1):
                    x, y = x0 + i * p, y0 + j * p
                    if any(x+half > k[0] and x-half < k[2] and y+half > k[1] and y-half < k[3] for k in keep):
                        continue
                    fine.append(("VDD" if (i + j) % 2 == 0 else "VSS", round(x, 3), round(y, 3), fd["pad_um"], fd["keep_um"]))
    fine = sorted(set(fine), key=lambda b: (b[1], b[2]))
    cell = max(b[4] for b in fine) if fine else 1.0
    hsh = {}
    for b in fine:
        hsh.setdefault((int(b[1] // cell), int(b[2] // cell)), []).append(b)
    def near(x, y):
        ci, cj = int(x // cell), int(y // cell)
        return any(max(abs(x - b[1]), abs(y - b[2])) < b[4] for di in (-1, 0, 1) for dj in (-1, 0, 1)
                   for b in hsh.get((ci + di, cj + dj), ()))
    return [(n, x, y, cfg["pad_um"]) for n, x, y in base if not near(x, y)] + [b[:4] for b in fine]


def bumps_tcl(P, bumps, size=4.0, pad_um=None):
    """Attach each source to actual M9 metal of its own net after pdngen.

    Stripe origins depend on the floorplan core origin and pdngen net phase.
    Computing them from the plan offset produced isolated voltage-source pins.
    Optional die.pg.bumps.pad_um uses the qualified finite ideal pad overlap model
    from HEAD-5 (33ac225c10); a pad missing same-net metal fails, never substitutes a point source.
    """
    pad_um = bump_contract(P)["pad_um"] if pad_um is None else pad_um
    if isinstance(pad_um, bool) or not math.isfinite(pad_um) or pad_um < 0:
        raise ValueError("PG pad width must be finite and nonnegative")
    if any(len(b) > 3 for b in bumps):        # per-bump pads (die.pg.bumps.fields, bump_grid(pads=True))
        bp = [(b[0], b[1], b[2], b[3] if len(b) > 3 else pad_um) for b in bumps]
        if any(isinstance(b[3], bool) or not math.isfinite(b[3]) or b[3] <= 0 for b in bp):
            raise ValueError("per-bump PG pads must be finite and positive")
        return _pad_bumps_tcl([b[:3] for b in bp], pad_um, pads=[b[3] for b in bp])
    if pad_um > 0:
        return _pad_bumps_tcl(bumps, pad_um)
    t = ["set block [ord::get_db_block]",
         # pdngen makes boundary PG ports; they are not the specified C4 sources.
         "foreach ot_auto_name {VDD VSS} { set ot_auto_bt [$block findBTerm $ot_auto_name]; "
         "if {$ot_auto_bt ne \"NULL\"} { if {[$ot_auto_bt getSigType] ni {POWER GROUND}} "
         "{ error \"refusing to remove non-PG boundary port $ot_auto_name\" }; "
         "odb::dbBTerm_destroy $ot_auto_bt } }",
         "set m9 [[ord::get_db_tech] findLayer M9]",
         "set bump_dbu [[ord::get_db_tech] getDbUnitsPerMicron]",
         "set bump_shapes {}", "set bump_x_cache {}",
         "foreach net_name {VDD VSS} {",
         "  set shapes {}",
         "  foreach wire [[$block findNet $net_name] getSWires] {",
         "    foreach shape [$wire getWires] {",
         "      if {[$shape isVia] || [$shape getTechLayer] ne $m9} continue",
         "      lappend shapes [list [$shape xMin] [$shape yMin] [$shape xMax] [$shape yMax]]",
         "    }",
         "  }",
         "  if {![llength $shapes]} { error \"no actual M9 metal for $net_name voltage sources\" }",
         "  dict set bump_shapes $net_name $shapes",
         "}"]
    for k, (net, x, y) in enumerate(bumps):
        t += [f"set bx [expr {{{gen_phys._um(x)}*$bump_dbu}}]; set by [expr {{{gen_phys._um(y)}*$bump_dbu}}]",
              f"set cache_key [list {net} $bx]",
              "if {![dict exists $bump_x_cache $cache_key]} {",
              "  set nearest {}; set x_distance 1e30",
              f"  foreach rect [dict get $bump_shapes {net}] {{",
              "    lassign $rect x0 y0 x1 y1",
              "    set dx [expr {abs(($x0+$x1)/2.0-$bx)}]",
              "    if {$dx < $x_distance} { set x_distance $dx; set nearest [list $rect] } elseif {$dx == $x_distance} { lappend nearest $rect }",
              "  }",
              "  dict set bump_x_cache $cache_key $nearest",
              "}",
              "set best {}; set best_distance 1e30",
              "foreach rect [dict get $bump_x_cache $cache_key] {",
              "  lassign $rect x0 y0 x1 y1",
              "  set cx [expr {($x0+$x1)/2.0}]",
              f"  set half [expr {{min({size:g}*$bump_dbu/2.0,($y1-$y0)/2.0)}}]",
              "  set cy [expr {max($y0+$half,min($y1-$half,$by))}]",
              "  set distance [expr {abs($cx-$bx)+abs($cy-$by)}]",
              "  if {$distance < $best_distance} {",
              "    set best_distance $distance",
              "    set best [list $x0 [expr {int($cy-$half)}] $x1 [expr {int($cy+$half)}]]",
              "  }",
              "}",
              f"set bt [odb::dbBTerm_create [$block findNet {net}] {net}_b{k}]; $bt setIoType INOUT; "
              f"$bt setSigType {'POWER' if net == 'VDD' else 'GROUND'}; set bp [odb::dbBPin_create $bt]",
              "odb::dbBox_create $bp $m9 {*}$best; $bp setPlacementStatus FIRM"]
    t.append(f'puts "OT_BUMPS actual_m9_sources {len(bumps)} cached_columns [dict size $bump_x_cache]"')
    return "\n".join(t) + "\n"


def _pad_bumps_tcl(bumps, pad_um, pads=None):
    """bumps_tcl with real bump pads (see bumps_tcl): one dbBTerm per bump, one dbBPin per pad x same-net M9 overlap."""
    t = ["set block [ord::get_db_block]",
         "foreach ot_auto_name {VDD VSS} { set ot_auto_bt [$block findBTerm $ot_auto_name]; "
         "if {$ot_auto_bt ne \"NULL\"} { if {[$ot_auto_bt getSigType] ni {POWER GROUND}} "
         "{ error \"refusing to remove non-PG boundary port $ot_auto_name\" }; "
         "odb::dbBTerm_destroy $ot_auto_bt } }",
         "set m9 [[ord::get_db_tech] findLayer M9]",
         "set bump_dbu [[ord::get_db_tech] getDbUnitsPerMicron]",
         "set bump_shapes {}",
         "foreach net_name {VDD VSS} {",
         "  set shapes {}",
         "  foreach wire [[$block findNet $net_name] getSWires] {",
         "    foreach shape [$wire getWires] {",
         "      if {[$shape isVia] || [$shape getTechLayer] ne $m9} continue",
         "      lappend shapes [list [$shape xMin] [$shape yMin] [$shape xMax] [$shape yMax]]",
         "    }",
         "  }",
         "  if {![llength $shapes]} { error \"no actual M9 metal for $net_name voltage sources\" }",
         "  dict set bump_shapes $net_name $shapes",
         "}",
         "set pad_pins 0; set pad_fallback 0; set pad_area 0.0",
         f"set pad_half [expr {{round({pad_um:g}*$bump_dbu/2.0)}}]",
         "proc ot_pad {net k bx by {pum {}}} {",
         "  global block m9 bump_dbu bump_shapes pad_pins pad_fallback pad_area pad_half",
         "  if {$pum ne {}} { set pad_half [expr {round($pum*$bump_dbu/2.0)}] }",
         "  set bx [expr {round($bx*$bump_dbu)}]; set by [expr {round($by*$bump_dbu)}]",
         "  set px0 [expr {$bx-$pad_half}]; set px1 [expr {$bx+$pad_half}]; set py0 [expr {$by-$pad_half}]; set py1 [expr {$by+$pad_half}]",
         "  set hits {}; set best {}; set bd 1e30",
         "  foreach rect [dict get $bump_shapes $net] {",
         "    lassign $rect x0 y0 x1 y1",
         "    set ix0 [expr {max($x0,$px0)}]; set ix1 [expr {min($x1,$px1)}]; set iy0 [expr {max($y0,$py0)}]; set iy1 [expr {min($y1,$py1)}]",
         "    if {$ix1 > $ix0 && $iy1 > $iy0} { lappend hits [list $ix0 $iy0 $ix1 $iy1] }",
         "    set d [expr {abs(($x0+$x1)/2.0-$bx)}]; if {$d < $bd && $y0 <= $by && $by <= $y1} { set bd $d; set best $rect }",
         "  }",
         "  if {![llength $hits]} {",
         "    error \"OT_BUMPS pad misses actual same-net M9 metal: $net $k\"",
         "  }",
         "  set bt [odb::dbBTerm_create [$block findNet $net] ${net}_b$k]; $bt setIoType INOUT",
         "  $bt setSigType [expr {$net eq {VDD} ? {POWER} : {GROUND}}]",
         "  foreach h $hits { set bp [odb::dbBPin_create $bt]; odb::dbBox_create $bp $m9 {*}$h; $bp setPlacementStatus FIRM; incr pad_pins",
         "    lassign $h a b c d; set pad_area [expr {$pad_area + ($c-$a)*($d-$b)/double($bump_dbu*$bump_dbu)}] }",
         "}"]
    if pads is None:
        t += [f"ot_pad {net} {k} {gen_phys._um(x)} {gen_phys._um(y)}" for k, (net, x, y) in enumerate(bumps)]
    else:
        t += [f"ot_pad {net} {k} {gen_phys._um(x)} {gen_phys._um(y)} {p:g}" for k, ((net, x, y), p) in enumerate(zip(bumps, pads))]
    t.append(f'puts "OT_BUMPS pad_um {pad_um:g} bumps {len(bumps)} pad_pins $pad_pins pad_fallback $pad_fallback '
             f'm9_contact_um2 [format %.1f $pad_area]"' if pads is None else
             f'puts "OT_BUMPS mixed pads {" ".join(f"{p:g}:{pads.count(p)}" for p in sorted(set(pads)))} bumps {len(bumps)} '
             f'pad_pins $pad_pins pad_fallback $pad_fallback m9_contact_um2 [format %.1f $pad_area]"')
    return "\n".join(t) + "\n"


# --------------------------------------------------------------------------------------------------------- STA kit
def standin_netlist(P, tn, hold_contract=True, clock_contract=True):
    """budget stand-in of a partition type for die_sta.py: one face flop per pin bit next to its pin, clocked from the
    nearest plan clock tap (no internal logic: the partition's internal paths are its own G3 closure).  hold_contract:
    every input bit reaches its face flop through the boundary-hold contract cell (die_sta.bhold_cell(tol)): the port
    -> D minimum a signed kit guarantees under the signoff.py hold_ff overlay (input min -insertion_tol).
    clock_contract: every clock tap port drives ONE clock-latency contract cell (die_sta.clat_cell: input cap = the
    kit CTS root load the die tree is balanced against, constant delay = the type's bound TT / FF pin-register
    insertion, gen_phys.insertion_binding) and the face flops hang on its output, never on the port; face flops take
    the nearest TYPE tap (pin registers sit on the type grid taps), early core taps (clk_c<k>) drive only their
    contract cell at the core's insertion (the hard core's own tree).  Without it (legacy) every face flop's CLK
    loads the port directly and core taps clock face flops too."""
    t = P.types[tn]
    pins = gen_phys.type_pins(P, tn)
    bits = defaultdict(int)
    for bus, bit, *_ in pins:
        bits[bus] = max(bits[bus], bit + 1)
    _feed = gen_phys.htree_feed_pin(P, tn)      # arm D: the stand-in has the one feed pin (clock_htree.tcl removes the taps)
    ctaps = [_feed[:3]] if _feed else gen_phys.clock_pins(P, tn)
    cores = [] if _feed else gen_phys.core_tap_pins(P, tn)
    taps = ctaps + cores
    tapn = [n for n, _, _ in taps]
    dirs = {b["name"]: b["dir"] for b in t.get("buses", [])}
    for sl in t.get("ft_slots", []) or []:
        dirs[sl["name"] + "_i"], dirs[sl["name"] + "_o"] = "in", "out"
    flop_taps = ctaps if clock_contract and ctaps else taps

    def near(x, y):
        return min(flop_taps, key=lambda q: abs(q[1] - x) + abs(q[2] - y))[0]
    # reset wavefront + START broadcast (OWNER DECISIONS 13/13c; reset_tree.py): the registered entries arst_n (u_rst_in)
    # and start_i, and the registered outs rst_o_<k> / start_o_<k>, are partition pins the die top wires parent ->
    # child.  Each gets ONE pin register at its own plan site on the nearest type tap, exactly like a data face flop,
    # so die STA times every wavefront / START hop (PATH-QC 10-25: without these ports die STA dropped 373 START nets
    # as 'port not found' and timed data seams only).  The partition-internal equal-depth relay tree is its own closure.
    tp = {n: (x, y) for n, x, y in gen_phys.die_tap_pins(P, tn)}
    rin = [(n,) + tuple(tp[n]) for n in ("arst_n", "start_i") if n in tp]
    rout = [tuple(r[:3]) for r in gen_phys.reset_out_pins(P, tn)]
    ports = [f"  input {n};" for n in tapn] + [f"  input {n};" for n, _, _ in rin] + \
        [f"  output {n};" for n, _, _ in rout]
    for b in sorted(bits):
        ports.append(f"  {'input' if dirs.get(b) == 'in' else 'output'} [{bits[b] - 1}:0] {b};")
    ckn, ckcells, ckwires = {n: n for n in tapn}, [], []
    if clock_contract:
        ib = gen_phys.insertion_binding(P, tn)
        cins = {r[0]: r[4] for r in gen_phys.core_tap_rows(P, tn)} if cores else {}
        for j, n in enumerate(tapn):
            if n in cins:
                tt = cins[n]
                lat = die_sta.clat_cell(tt, round(gen_phys.FF_TT_INSERTION_RATIO * tt, 1))
            else:
                lat = die_sta.clat_cell(ib["tt"], ib["ff"])
            ckn[n] = f"ck_{n}"
            ckwires.append(f"  wire ck_{n};")
            ckcells.append(f"  {lat} c{j} (.A({n}), .Y(ck_{n}));")
    cells = []
    k = 0
    bh = die_sta.bhold_cell(gen_phys.seam_hold(P)["seam_ps"])
    # A sender-min/plan-demand input has no legacy receiver padding guarantee.
    # Leave its face flop bare: this is a pessimistic diagnostic, never a parent
    # hold proof. Fallback inputs and reset retain the legacy contract.
    parent_inputs = gen_phys.input_hold_min(P, tn)
    for bus, bit, ln, x, y, f in sorted(pins, key=lambda p: (p[0], p[1])):
        ck = ckn[near(x, y)]
        if dirs.get(bus) == "in" and hold_contract and bus not in parent_inputs:
            cells.append(f"  {bh} h{k} (.A({bus}[{bit}]), .Y(d{k}));\n  {FLOP} f{k} (.CLK({ck}), .D(d{k}), .QN(q{k}));")
        elif dirs.get(bus) == "in":
            cells.append(f"  {FLOP} f{k} (.CLK({ck}), .D({bus}[{bit}]), .QN(q{k}));")
        else:
            cells.append(f"  {FLOP} f{k} (.CLK({ck}), .D(1'b0), .QN({bus}[{bit}]));")
        k += 1
    for n, x, y in rin:
        ck = ckn[near(x, y)]
        if hold_contract:
            cells.append(f"  {bh} h{k} (.A({n}), .Y(d{k}));\n  {FLOP} f{k} (.CLK({ck}), .D(d{k}), .QN(q{k}));")
        else:
            cells.append(f"  {FLOP} f{k} (.CLK({ck}), .D({n}), .QN(q{k}));")
        k += 1
    for n, x, y in rout:
        cells.append(f"  {FLOP} f{k} (.CLK({ckn[near(x, y)]}), .D(1'b0), .QN({n}));")
        k += 1
    # Pin-register-free partition ports (STANDIN-PADPORT 10-27), carried like the KV hard-IP line side (bind.py
    # bump_pins: a die port with no timing arc of ours): off-die PHY pads (plan types[].pads, e.g. ot_s81hd_serdes
    # pma_*: PHY-side timing, die.io phy_macro bumps) and per-instance ID straps (types[].id_straps: tied at the die
    # top, kit SDC set_false_path -from).  Declared ports only: no face flop, no contract cell, so die STA sees the
    # connection (no 'port not found') and times nothing through it.  Never tied off or dropped here.
    free = [(gen_rtl.sv_id(pd["name"]), pd["dir"], pd["width"]) for pd in t.get("pads", []) or []] + \
        [(sp["name"], "in", sp["width"]) for sp in (t.get("id_straps", []) or []) + (t.get("count_straps", []) or [])]
    for n, d, w in free:
        ports.append(f"  {'input' if d == 'in' else 'output'} [{w - 1}:0] {n};")
    names = tapn + [n for n, _, _ in rin] + [n for n, _, _ in rout] + sorted(bits) + [n for n, _, _ in free]
    v = [f"module {t['module']} ({', '.join(names)});"] + ports + ckwires
    v += [f"  wire q{i};" for i in range(k) if f".QN(q{i})" in cells[i]]
    v += [f"  wire d{i};" for i in range(k) if f".Y(d{i})" in cells[i]]
    v += ckcells + cells + ["endmodule"]
    if parent_inputs:
        v.insert(0, "// OT_IO_HOLD NEEDS_PARENT: bare diagnostic inputs " + ",".join(sorted(parent_inputs)))
    return "\n".join(v) + "\n", k


def standin_module_names(P):
    """{type: stand-in module name}.  Plan types that share one RTL module (slice variants, e.g. QC slw_fw_v1/v2/v3)
    have different pins (buses, ft slots, rst_o / start_o sets), so ONE PARTS/<module> stand-in (last type written)
    left the other variants' die-top connections dangling ('port not found': 308 on QC plan 441d).  Each such type
    gets its own stand-in module <module>__<type>; types with a unique module keep the module name (closed views)."""
    from collections import Counter
    n = Counter(t["module"] for t in P.types.values())
    return {tn: (t["module"] if n[t["module"]] == 1 else f"{t['module']}__{tn}") for tn, t in P.types.items()}


def retarget_lef_macro(text, old, new):
    """Alias one closed LEF macro without changing pins, OBS or its plan RTL name."""
    if old == new:
        return text
    for keyword in ('MACRO', 'END'):
        pat = re.compile(r'^(\s*' + keyword + r'\s+)' + re.escape(old) + r'(\s*)$', re.M)
        text, count = pat.subn(lambda m: m.group(1) + new + m.group(2), text)
        if count != 1:
            raise ValueError(f'closed LEF: expected one {keyword} {old}, found {count}')
    return text


def retarget_shared_modules(P, top, smod):
    """die top text with every instance of a shared-module type re-pointed at its per-type stand-in module."""
    for name, p in P.parts.items():
        m, tn = P.types[p["type"]]["module"], p["type"]
        if smod[tn] == m:
            continue
        pat = re.compile(r"^(\s*)" + re.escape(m) + r"(\s+" + re.escape(gen_rtl.sv_id(name)) + r"\s*\()", re.M)
        top, k = pat.subn(lambda mm: mm.group(1) + smod[tn] + mm.group(2), top, count=1)
        if k != 1:
            raise ValueError(f"die top: instance {name} of {m} not found for stand-in retarget")
    return top


_STANDIN_IN = re.compile(r"^(\s*)(" + re.escape(FLOP) + r") f(\d+) \(\.CLK\(([^)]*)\), \.D\(([^)']+)\), \.QN\(q\3\)\);\s*$")


def standin_add_contract(text, tol_ps):
    """an existing bare stand-in netlist (standin_netlist without hold_contract) -> the contract form: every
    `FLOP fK (.CLK(c), .D(<port bit>), .QN(qK));` gets the OT_BHOLD cell between the port bit and D.  Returns
    (text, bits).  Refuses a netlist that is not a pure stand-in (any other cell type) or already has the cell."""
    bh = die_sta.bhold_cell(tol_ps)
    out, n, wires = [], 0, []
    for ln in text.splitlines():
        if "OT_BHOLD_" in ln:
            raise ValueError("stand-in already carries the boundary-hold contract")
        m = _STANDIN_IN.match(ln)
        if m:
            ind, cell, k, ck, d = m.groups()
            out += [f"{ind}{bh} h{k} (.A({d}), .Y(d{k}));", f"{ind}{cell} f{k} (.CLK({ck}), .D(d{k}), .QN(q{k}));"]
            wires.append(f"  wire d{k};")
            n += 1
            continue
        s = ln.strip()
        if s and not re.match(r"(module|input|output|wire|endmodule|\)|//)", s) and not s.startswith(FLOP):
            raise ValueError(f"not a budget stand-in netlist line: {s[:120]}")
        out.append(ln)
    if wires:
        i = next(j for j, ln in enumerate(out) if ln.strip().startswith(FLOP) or ln.strip().startswith(bh))
        out[i:i] = wires
    return "\n".join(out) + "\n", n


# ------------------------------------------------------------------------------------------------------------- kit
def logged_stages(stages):
    """Run all diagnostic stages, log each tool status, return the first failure.

    Dollar signs are escaped for run_sh's enclosing double-quoted Docker command.
    Logging and a later successful corner must never erase an earlier tool error.
    """
    parts = ["ot_stages_rc=0"]
    for command, log in stages:
        parts += [f"{command} > {log} 2>&1", "ot_stage_rc=\\$?",
                  f"echo EXIT \\$ot_stage_rc >> {log}",
                  "if [ \\$ot_stage_rc != 0 ] && [ \\$ot_stages_rc = 0 ]; then ot_stages_rc=\\$ot_stage_rc; fi"]
    parts.append("(exit \\$ot_stages_rc)")
    return "; ".join(parts)


def run_sh(step, mem, cpus, cmd):
    return f"""#!/bin/bash
# GENERATED by tools/die_plan/die_trial.py: {step} (heavy: launch through ot-run --mem {mem} --threads {cpus})
D=$(cd $(dirname $0) && pwd)
IMAGE=${{OT_ORFS_IMAGE:-{IMAGE}}}
DK=docker; docker info >/dev/null 2>&1 || DK="sudo docker"
echo "image $IMAGE $($DK image inspect --format '{{{{.Id}}}}' $IMAGE) host $(hostname) start $(date -Is)" > $D/{step}.image.txt
$DK run --rm --name dtrial-{step}-$$ --cpus=${{CPUS:-{cpus}}} --memory=${{MEM:-{mem}}}g --memory-swap=${{MEM:-{mem}}}g -v $D:/work -w /work \\
  -e HUID=$(id -u) -e HGID=$(id -g) $IMAGE bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; {cmd}; rc=\\$?; chown -R \\$HUID:\\$HGID /work; exit \\$rc"
rc=$?
echo "end $(date -Is) exit $rc" >> $D/{step}.image.txt
exit $rc
"""


VIEW_SIZE_TOL_UM = 1e-3


def phy_supply_pins(P, tn, text, rec):
    """HEAD-PDN 12-05: a plan abstract of a type holding a declared PHY supply window (die.pg.domains[].io) publishes
    VDDPHY as its own pin (pg_regions.split_phy_pins); a split that cannot be made is printed and recorded, and the die
    PG pass (diecomp/pdn.py) then fails the domain for having no macro terminal."""
    if not P.die.get("pg", {}).get("domains") or not P.die.get("io"):
        return text
    import pg_regions
    try:
        out, boxes = pg_regions.split_phy_pins(P, tn, text, P.die["io"])
    except ValueError as e:
        print(f"PG_PHY_PIN_NOT_SPLIT {tn}: {e}", flush=True)
        rec["phy_pin_not_split"] = str(e)
        return text
    if boxes:
        rec["phy_pin_boxes_um"] = boxes
    return out


def scalar_view_pins(text, names):
    """DIE-ASSEMBLY 12-07: a block abstract writes a 1-bit port as x[0]; the die netlist and the plan abstracts use x.
    Rename PIN/END x[0] -> x for the die's scalar names when the view has neither x nor x[1].  Names only, no geometry."""
    have = set(re.findall(r"^[ \t]*PIN[ \t]+(\S+)", text, re.M))
    ren = {n + "[0]": n for n in names if n not in have and n + "[0]" in have and n + "[1]" not in have}
    if not ren:
        return text
    return re.sub(r"^([ \t]*(?:PIN|END)[ \t]+)(\S+\[0\])([ \t]*)$",
                  lambda m: m.group(1) + ren.get(m.group(2), m.group(2)) + m.group(3), text, flags=re.M)


def closed_view_candidates(P, views):
    """({type: view LEF path}, {type: refusal record}) for the closed views under `views`.  HEAD-MYTILE-1115 (COORD r206):
    a closed view whose LEF SIZE differs from the plan outline is REFUSED and the kit falls back to the plan abstract.
    ot_place puts a master lower-left at the plan origin, so a view narrower/wider than the outline mirrors (MY/MX/R180)
    about its own size while every plan-frame tool mirrors about the outline: HEAD hd_tile view 708.48 vs outline 717.12
    (stale pre-11-13 tile) left 132 MY tiles 8.64 um off (13 clock cells per tile over real cores, u042 u046 u065 u068
    u131 u134 u156 = 218-262 DRC each).  Re-sign the type at the outline size to use its view again."""
    ok, refused = {}, {}
    for tn, t in P.types.items():
        v = Path(views) / tn / f"{t['module']}.lef" if views else None
        if not (v and v.is_file()):
            continue
        m = re.search(r"\bSIZE\s+(\S+)\s+BY\s+(\S+)\s*;", v.read_text())
        W, H = t["outline_um"]
        if m and (abs(float(m.group(1)) - W) > VIEW_SIZE_TOL_UM or abs(float(m.group(2)) - H) > VIEW_SIZE_TOL_UM):
            refused[tn] = dict(view=str(v), view_size_um=[float(m.group(1)), float(m.group(2))], outline_um=[W, H],
                               why="closed view SIZE differs from the plan outline: plan abstract used")
        else:
            ok[tn] = v
    return ok, refused


def plan_closed_types(P):
    """`--require-views all`: the types the PLAN marks as built / closed.  The plan has no per-type "built" flag; the marker a counted view leaves
    in it is clock.view_taps (the view's own clock pins, view_taps.py) or a signed_parent_source.views entry.  Sorted type names."""
    return sorted(tn for tn, t in P.types.items()
                  if (t.get("clock", {}) or {}).get("view_taps") or (t.get("signed_parent_source") or {}).get("views"))


def parse_require_views(spec, P):
    """--require-views LIST: comma list of type names, @FILE (one type per line, blank lines and # comments skipped), or `all`
    (plan_closed_types).  A name that is not a type of the plan stops the kit.  -> sorted unique type names."""
    spec = (spec or "").strip()
    if spec == "all":
        names = plan_closed_types(P)
    elif spec.startswith("@"):
        f = Path(spec[1:])
        if not f.is_file():
            raise SystemExit(f"--require-views: list file {f} not found")
        names = [ln.split("#", 1)[0].strip() for ln in f.read_text().splitlines()]
    else:
        names = [x.strip() for x in spec.split(",")]
    names = sorted({n for n in names if n})
    if not names:
        raise SystemExit(f"--require-views {spec!r}: no type named")
    bad = [n for n in names if n not in P.types]
    if bad:
        raise SystemExit("--require-views: not a type of the plan: " + ", ".join(bad))
    return names


def check_required_views(P, views, ok, refused, spec):
    """--require-views: every listed type must be in `ok` (its closed view is used) AND carry database.sha256 next to the view; else
    SystemExit naming each type and the reason (no view file / SIZE refused vs the plan outline / no database.sha256).  Without it a
    missing or refused view silently falls back to the plan abstract (db pin x 731.344 vs plan 653.584 on slice_station__t51).
    -> record for kit.json meta: option, list, per type view path, source_lef_sha256, database.sha256 content."""
    names = parse_require_views(spec, P)
    why, rows = {}, {}
    for tn in names:
        if tn in refused:
            r = refused[tn]
            why[tn] = f"SIZE refused: view SIZE {r['view_size_um']} != plan outline {r['outline_um']} ({r['view']})"
        elif tn not in ok:
            exp = (Path(views) / tn / f"{P.types[tn]['module']}.lef") if views else None
            why[tn] = (f"no file {exp}" if exp else "no --views directory given, so no file views/<type>/<module>.lef")
        else:
            side = Path(ok[tn]).parent / VIEW_DATABASE_SHA
            txt = side.read_text().strip() if side.is_file() else ""
            if not txt:
                why[tn] = f"no {VIEW_DATABASE_SHA} next to the view {ok[tn]}" if not side.is_file() else f"{side} is empty"
            else:
                rows[tn] = dict(view=str(ok[tn]), source_lef_sha256=hashlib.sha256(Path(ok[tn]).read_bytes()).hexdigest(),
                                database_sha256=txt)
    if why:
        raise SystemExit(f"--require-views: {len(why)} of {len(names)} required type(s) have no usable closed view (the kit would use the plan abstract): "
                         + "; ".join(f"{tn}: {w}" for tn, w in sorted(why.items())))
    return dict(option=spec, types=names, views=rows)


def ensure_view_taps(P, view_ok, views, waiver=()):
    """a closed type (view in use) without clock.view_taps STOPS the kit, unless it is named in `waiver` (trial waiver, recorded by the
    caller in kit.json meta).  The plan ON DISK must already carry the view taps: report, render, clock, regen_route_netlist and bind read
    the plan file again, so an in-memory repair would give two truths in one kit.  Bare single-tap hard macros are exempt
    (closed_types_without_view_taps).  -> (types the reader ran on = always [], waived types)."""
    no_vt = closed_types_without_view_taps(P, view_ok)
    waived = sorted(set(no_vt) & set(waiver))
    stop = [tn for tn in no_vt if tn not in waived]
    if stop:
        raise SystemExit("closed type without clock.view_taps: " + ", ".join(stop) + "; the plan file must carry the counted views' clock pins: "
                         f"python3 tools/die_plan/view_taps.py PLAN.json {views} PLAN_with_view_taps.json  (or plan_pins_from_views.py), then use that plan; "
                         "trial waiver: --allow-no-view-taps TYPE")
    return [], waived


def _lef_pin_rects(path, want):
    """({pin: [(layer, x0, y0, x1, y1)]}, (W, H)) of the pins named in `want` (name[0] matches name) of the first MACRO of a LEF,
    streamed up to its OBS (pins come first in an abstract)."""
    out, size, cur, layer = {}, None, None, None
    names = {}
    for n in want:
        names[n] = n
        names[n + "[0]"] = n
    with open(path) as fh:
        for ln in fh:
            t = ln.split()
            if not t:
                continue
            if t[0] == "SIZE" and size is None:
                size = (float(t[1]), float(t[3]))
            elif t[0] == "OBS":
                break
            elif t[0] == "PIN":
                cur = names.get(t[1])
            elif cur and t[0] == "LAYER":
                layer = t[1]
            elif cur and t[0] == "RECT":
                x0, y0, x1, y1 = map(float, t[-5:-1])
                out.setdefault(cur, []).append((layer, x0, y0, x1, y1))
    return out, size


TAP_PIN_TOL_UM = 0.5


def check_taps_on_pins(P, view_ok, waiver=(), tol=TAP_PIN_TOL_UM):
    """HARD GATE (all dies, DIE-KV 12-22: four counted blocks with a tap layout of another plan, joined by name to pins up to 2.1 mm
    away): for EVERY instance of a closed type (view in use, clock.view_taps) every plan tap sits within `tol` um of a rectangle of the
    view pin of the SAME NAME, in the DIE frame (instance origin + orientation, _orient_pt on both).  A tap whose pin is missing in
    the view is a finding too.  -> list of (type, instance, tap, nearest_um | None)."""
    bad, n = [], 0
    for tn, lef in sorted(view_ok.items()):
        t = P.types[tn]
        if tn in waiver or not (t.get("clock") or {}).get("view_taps"):
            continue
        taps = [(str(nm), float(x), float(y)) for nm, x, y in t["clock"]["view_taps"]]
        rects, size = _lef_pin_rects(lef, {nm for nm, _x, _y in taps})
        w, h = size if size else t["outline_um"]
        for inst, part in [(i, p) for i, p in P.parts.items() if p["type"] == tn]:
            o = part.get("orient", "R0")
            for nm, x, y in taps:
                n += 1
                best = None
                tx, ty = _orient_pt(o, t["outline_um"][0], t["outline_um"][1], x, y)
                for _l, x0, y0, x1, y1 in rects.get(nm, ()):
                    a = _orient_pt(o, w, h, x0, y0)
                    b = _orient_pt(o, w, h, x1, y1)
                    lx, hx = sorted((a[0], b[0]))
                    ly, hy = sorted((a[1], b[1]))
                    d = max(lx - tx, 0.0, tx - hx) + max(ly - ty, 0.0, ty - hy)
                    best = d if best is None or d < best else best
                if best is None or best > tol:
                    bad.append((tn, inst, nm, None if best is None else round(best, 3)))
    check_taps_on_pins.checked = n
    return bad


check_taps_on_pins.checked = 0


# TAP_PORT_PIN (DIE-HEAD / COORD 12-23): the check above judges the PLAN tap point; the place_pin line writes it after snap_track / snap_track_y, with a real box
# (M9 0.04 x 0.32 centred on the written point; M8 mode TAP_PIN_LEN_UM x TAP_PIN_W_UM).  Every tap port of a closed type is classed against the counted view pin
# rectangles of its name: OVERLAP (boxes intersect) passes; NEAR (x gap <= half the port-layer pitch, port y range inside the pin's y range) passes and is LISTED
# (the landing test must prove it); anything else stops the kit.  A pin centre exactly between two M9 tracks (1,701 cases) is NEAR by construction, never zero.
TAP_PORT_NEAR_X_UM = 0.04
TAP_PORT_REPORT = {}


def classify_port_box(box, rects, near_x=TAP_PORT_NEAR_X_UM, eps=1e-9, strict=False):
    """-> ('OVERLAP' | 'NEAR' | None, gap_um): box = (x0, y0, x1, y1) of the written port, rects = [(x0, y0, x1, y1)] of the view pin, same frame"""
    best = (None, None)
    for x0, y0, x1, y1 in rects:
        gx = max(x0 - box[2], box[0] - x1, 0.0)
        gy = max(y0 - box[3], box[1] - y1, 0.0)
        if gx <= eps and gy <= eps and not (strict and not (box[0] < x1 - eps and box[2] > x0 + eps and box[1] < y1 - eps and box[3] > y0 + eps)):
            return "OVERLAP", 0.0          # strict (M9 port, TAP_M9_PORT_FIX): positive-area overlap, an edge touch is not enough
        if not strict and gx <= near_x + eps and box[1] >= y0 - eps and box[3] <= y1 + eps and (best[0] is None or gx < best[1]):
            best = ("NEAR", gx)
        elif best[0] is None and (best[1] is None or gx + gy < best[1]):
            best = (None, gx + gy)
    return best


def check_written_ports(P, view_ok, tap_ports, written, waiver=(), skipped=None, declared=()):
    """-> (counts per type {type: {'OVERLAP': n, 'NEAR': n}}, near [(type, instance, tap, gap)], bad [(type, instance, tap, why)]).
    DIE-HEAD 12-23 (kit4m died after 9846 s, KeyError 'st_b1312'): a tap whose `part` is not a plan part (a START stage tap of --extra-taps, kind "stage") has no
    type and no view pin to check: it is skipped BEFORE the P.parts lookup and its tap name is appended to `skipped` (counted in TAP_PORT_REPORT) -- but ONLY when
    its part is one `declared` by die_owned.load_extra_taps (COORD 12-23); any other part that is not a plan part (a misspelt real one) is a `bad` entry."""
    boxes = {w[0]: w for w in written}
    cache, near, bad = {}, [], []
    counts = {tn: {"OVERLAP": 0, "NEAR": 0} for tn in sorted(view_ok)          # every closed type with view taps shows up, a silently skipped one with 0 / 0
              if tn not in waiver and (P.types[tn].get("clock") or {}).get("view_taps")}
    for tp, _x, _y, part, port, _i in tap_ports:
        if part not in P.parts:
            if part in declared:
                if skipped is not None:
                    skipped.append(tp)
                if TAP_STAGE_PIN_FIX and tp in boxes:        # TAPFIX2: a stage tap is judged on its anchor M7 pin, strict overlap
                    w = boxes[tp]
                    cls, gap = classify_port_box((w[4], w[5], w[6], w[7]), [stage_anchor_rect(_x, _y)], near_x=0.0, strict=True)
                    c = counts.setdefault("stage_anchor", {"OVERLAP": 0, "NEAR": 0})
                    if cls == "OVERLAP":
                        c["OVERLAP"] += 1
                    else:
                        bad.append(("stage_anchor", part, tp, f"{round(gap, 3)} um from its anchor pin"))
            else:
                bad.append(("-", part, tp, "its part is neither a plan part nor declared by --extra-taps (a misspelt part name?)"))
            continue
        tn = P.parts[part]["type"]
        lef = view_ok.get(tn)
        if lef is None or tn in waiver or not (P.types[tn].get("clock") or {}).get("view_taps"):
            continue
        if tn not in cache:
            # HEAD-START-SOLVE 12-24: a view_core_taps pin (clk_c0/clk_c1, the core branch tap) is a real M7 pin of the view that is not in view_taps:
            # without its name here the check reported "no pin in view" for a tap that overlaps it (t_host_e__clk_c0, t_lep0N_w__clk_c0/c1)
            cache[tn] = _lef_pin_rects(lef, {nm for nm, *_ in P.types[tn]["clock"]["view_taps"]} | {c[0] for c in (P.types[tn]["clock"].get("view_core_taps") or [])})
        rects, size = cache[tn]
        pr = [(x0, y0, x1, y1) for _l, x0, y0, x1, y1 in rects.get(port, ())]
        w = boxes.get(tp)
        if w is None:
            bad.append((tn, part, tp, "no written port"))
            continue
        a, b = P.to_type(part, (w[4], w[5])), P.to_type(part, (w[6], w[7]))
        box = (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
        if not pr:
            bad.append((tn, part, tp, "no pin in view"))
            continue
        m9 = TAP_M9_PORT_FIX and w[1] == "M9"      # TAPFIX: an M9 port gets no NEAR tolerance (the 4 nm gap snapped to the neighbouring track), only positive overlap
        cls, gap = classify_port_box(box, pr, near_x=0.0 if m9 else TAP_PORT_NEAR_X_UM, strict=m9)
        c = counts[tn]
        if cls == "OVERLAP":
            c["OVERLAP"] += 1
        elif cls == "NEAR":
            c["NEAR"] += 1
            near.append((tn, part, tp, round(gap, 4)))
        else:
            bad.append((tn, part, tp, f"{round(gap, 3)} um from the pin"))
    return counts, near, bad


def require_written_ports(P, tap_ports, waiver=(), declared=(), report_dir=None):
    """stop (SystemExit) when a written tap port of a closed type is neither on its view pin (OVERLAP) nor NEAR it; print the NEAR counts per type (listed in TAP_PORT_REPORT)"""
    if not PORT_CHECK_VIEWS:
        return
    skipped = []
    counts, near, bad = check_written_ports(P, PORT_CHECK_VIEWS, tap_ports, WRITTEN_PORTS, waiver, skipped, declared)
    TAP_PORT_REPORT.clear()
    TAP_PORT_REPORT.update(skipped_not_plan_part=len(skipped), skipped_not_plan_part_first=skipped[:10], counts={t: dict(c) for t, c in counts.items()}, near=[list(x) for x in near], rule="OVERLAP passes; NEAR (x gap <= %g um, y inside the pin) passes, listed; else stops" % TAP_PORT_NEAR_X_UM)
    if bad and report_dir is not None:      # LOG ONLY (v2b): every failing port, written BEFORE the stop; no gate logic changes
        _wp = {w[0]: w for w in WRITTEN_PORTS}
        _lines = ["type\tpart\ttap\tlayer\twritten_box_die_um\tgap_or_reason"]
        for _t, _i, _n, _why in bad:
            _w = _wp.get(_n)
            _lines.append("\t".join([str(_t), str(_i), str(_n), _w[1] if _w else "-", ",".join(str(round(v, 4)) for v in _w[4:8]) if _w else "-", str(_why)]))
        (Path(report_dir) / "tap_port_pin_bad.tsv").write_text("\n".join(_lines) + "\n")
    if bad:
        raise SystemExit(f"TAP_PORT_PIN: {len(bad)} written tap ports are neither on nor near (x gap <= {TAP_PORT_NEAR_X_UM} um, y inside) the counted view pin of their name; first: "
                         + "; ".join(f"{t}/{i}.{n} {why}" for t, i, n, why in bad[:10]))
    print("TAP_PORT_PIN ok: " + ", ".join(f"{t} checked {c['OVERLAP'] + c['NEAR']} (OVERLAP {c['OVERLAP']} NEAR {c['NEAR']})" for t, c in sorted(counts.items()))
          + (f" -- {len(near)} NEAR ports need the landing test (listed in kit.json tap_port_pin)" if near else ""), flush=True)


def check_region_feed(plan, regions_map, feed, dme_only=None):
    """DIE-HEAD 12-23 (kit 2f died after 72 min in build_link_fishbone: "regions not in the feed tree: ['host_e']"): the region inputs of
    --tree-form link_fishbone / link_htree checked up front.  (1) every region of a plan part is a key of feed["parent"] (the feed root is one: its
    parent is null) -- the SAME condition as build_link_fishbone (set(box) - set(par)), neither stricter nor looser; (2) every plan part has a region
    in regions_map["part_region"]; (3) every --region-dme-only name is a region of the map.  SystemExit with all problems (5 names shown, all counted).
    plan = the plan json (["partitions"]); regions_map = the --region-trees json; feed = the --feed json; dme_only = list of names or None."""
    pr = regions_map["part_region"]
    parts = [p["name"] for p in plan["partitions"]]
    par = feed["parent"]
    no_region = sorted(n for n in parts if n not in pr)
    miss = sorted(set(pr[n] for n in parts if n in pr) - set(par))     # as build_link_fishbone: regions of plan parts, not the whole map
    bad_dme = sorted(set(dme_only or ()) - set(pr.values()))
    msg = []
    for what, names in (("regions not in the feed tree", miss), ("plan parts without a region", no_region),
                        ("--region-dme-only names that are not regions", bad_dme)):
        if names:
            msg.append(f"{what}: {names[:5]}" + (f" (+{len(names) - 5} more, {len(names)} in all)" if len(names) > 5 else f" ({len(names)})"))
    if msg:
        raise SystemExit("region/feed check: " + "; ".join(msg))


def require_taps_on_pins(P, view_ok, waiver=()):
    """check_taps_on_pins as a stop: SystemExit naming the first findings, else one OK line"""
    bad = check_taps_on_pins(P, view_ok, waiver)
    if bad:
        raise SystemExit(f"TAP_ON_PIN: {len(bad)} plan taps are not on the counted view pin of the same name (> {TAP_PIN_TOL_UM} um, die frame); first: "
                         + "; ".join(f"{t}/{i}.{n} {'no pin in view' if d is None else str(d) + ' um'}" for t, i, n, d in bad[:10]))
    print(f"TAP_ON_PIN ok: {check_taps_on_pins.checked} taps of closed types on their view pins (<= {TAP_PIN_TOL_UM} um)", flush=True)


NO_VIEW_TAPS_WAIVER = ()   # --allow-no-view-taps TYPE (repeatable, trials only): named in kit.json meta


def closed_types_without_view_taps(P, view_ok):
    """Types whose counted view is used (closed_view_candidates) but whose clock taps are not the view's pins
    (no clock.view_taps).  DIE-HEAD 12-22: hd_tile's 43 plan-generated taps sat up to 540 um from its 75 counted clock
    pins, the plan-generated abstract agreed with them by construction and nothing flagged it.  A bare single-tap hard
    macro keeps its one tap_um and is exempt.  -> sorted type names."""
    return sorted(tn for tn in view_ok
                  if not (P.types[tn].get("clock", {}) or {}).get("view_taps") and not S.bare_hard_single_tap(P.types[tn]))


# ------------------------------------------------------------------------------------------- real block metal (ABSOBS)
def BM_find_map_safe(directory, tn):
    if not directory:
        return None
    import block_metal as BM
    return BM.find_map(directory, tn)


def block_metal_obs(directory, tn, text, rec, merge_nm=None):
    """--block-metal DIR: `text` plus OBS for the type's real routed metal (block_metal.py map DIR/<type>.bm.json.gz);
    no directory or no map for the type: `text` unchanged (the gate records the type as unverified)."""
    if not directory:
        return text
    import block_metal as BM
    f = BM.find_map(directory, tn)
    if f is None:
        return text
    m = BM.load_map(f)
    text, st = BM.add_obs(text, m, merge_nm, residue=BM_M3_RESIDUE)
    rec.setdefault(tn, {})["block_metal_obs"] = dict(map=f, odb=m["odb"], odb_sha256=m["odb_sha256"], rects=st)
    return text


def block_metal_check(P, out, smod, directory, require=False):
    """the abstract-truth gate: for every placed type with a map, the written abstract must cover (OBS or pin, outside
    the min-spacing window of its own pins) all real block metal on M4..M9.  status PASS / FAIL / UNVERIFIED (no maps,
    or maps for only some types and not required)."""
    placed = sorted({p["type"] for p in P.parts.values()})
    if not directory:
        return dict(status="FAIL" if require else "UNVERIFIED", types=len(placed), checked=0,
                    why="no --block-metal maps: the abstracts do not describe the blocks' real routing metal")
    import block_metal as BM
    res, missing, bad = {}, [], []
    for tn in placed:
        f = BM.find_map(directory, tn)
        if f is None:
            missing.append(tn)
            continue
        r = BM.gate((Path(out) / "abstracts" / f"{smod[tn]}.lef").read_text(), BM.load_map(f))
        res[tn] = r
        if not r["ok"]:
            bad.append(tn)
    status = "FAIL" if bad or (require and missing) else "UNVERIFIED" if missing else "PASS"
    why = (f"{len(bad)} type(s) leave real block metal uncovered (e.g. {bad[:3]}); " if bad else "") + \
          (f"{len(missing)} of {len(placed)} placed types have no map (e.g. {missing[:3]})" if missing else "")
    return dict(status=status, why=why or "all placed types covered", maps=str(directory), types=len(placed),
                checked=len(res), failed=bad, missing=missing, per_type=res)


def bay_columns(block_metal):
    """{type: Columns} for every mapped type that has a block-metal map"""
    import clock_bay_openings as BO
    import block_metal as BM
    res = {}
    for tn, m in (BAY_MAPS or {}).items():
        f = BM.find_map(block_metal, tn)
        if f is not None:
            d = BM.load_map(f)
            res[tn] = BO.Columns(m, {L: BM.layer_rects(d, L) for L in BM.map_layers(d)})
    return res


def clock_bay_body():
    import clock_bay_legal
    return clock_bay_legal.BODY


def clock_bay_body_nm():
    import clock_free_bays as FB
    return FB.BODY_W, FB.ROW


def halo_for_type(halo, block_metal, tn):
    """the halo table for one type: only when its block-metal map exists (else None: exact columns, nothing unchecked), and only
    on the layers that map carries (DIE-S81 12-23: a map without M3 keeps an exact M3 column; the halo never opens a layer the
    map cannot check)"""
    import block_metal as BM
    if not (halo and block_metal):
        return None
    f = BM.find_map(block_metal, tn)
    if not f:
        return None
    have = set(BM.map_layers(BM.load_map(f)))
    got = {L: v for L, v in halo.items() if L in have}
    return got or None


def _bay_key(raw_txt, mod, bays, cell_at, map_path, cellmap_path, bm_path, merge_nm, columns, halo):
    """cache key of one type's bay stage: every input by CONTENT.  `columns` (clock_bay_openings.Columns or None) enters as the
    columns it gives at each bay (its repr carries an object address and would never hit), `halo` is the halo table the stage
    runs with (None = off): kits with and without --bay-halo never share an entry"""
    import clock_bay_openings as BO
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest() if p else None
    cols = None if columns is None else [[list(c) for c in columns(x, y)] for x, y in sorted(bays)]
    # BO.OPEN_MARGIN_NM (env OT_BAY_OPEN_MARGIN_NM, read at import) shapes the openings: a margin of 0 and of 500 must never share an entry
    return _abs_key("bay", hashlib.sha256(raw_txt.encode()).hexdigest(), mod, sorted(bays), sorted(cell_at),
                    sha(map_path), sha(cellmap_path), sha(bm_path), merge_nm, cols, None if halo is None else sorted(halo.items()),
                    BO.OPEN_MARGIN_NM, BM_M3_RESIDUE)


def _bay_one(tn, bays, k2, raw_txt, m, fm, cell_at, out_lef, block_metal, merge_nm, columns, halo):
    """one type of --bay-openings (pure in its inputs; writes its abstract and its cache entry, returns the report entry)"""
    import block_metal as BM
    import clock_bay_openings as BO
    BO.HALO_NM = halo                     # this type's halo table (a worker is a fork: set here, not inherited)
    opens = BO.openings(m, bays, columns=columns) if bays else {}
    if fm is not None:                    # flop-sized bays of die-owned cells: their own map, columns (3) and openings
        blk = None
        if block_metal and BM.find_map(block_metal, tn):
            d_ = BM.load_map(BM.find_map(block_metal, tn))
            have = (fm.d.get("source") or {}).get("sha256")
            if d_["odb_sha256"] != have:
                raise ValueError(f"--bay-openings: {tn}: the die-cell bay map ({str(have)[:12]}) and the block-metal map "
                                 f"({d_['odb_sha256'][:12]}) describe different databases")
            blk = {L: BM.layer_rects(d_, L) for L in BM.map_layers(d_)}
        fcols = BO.Columns(fm, blk, n=fm.d["criterion"]["columns"])
        for L, v in BO.openings(fm, cell_at, columns=fcols).items():
            opens[L] = opens.get(L, []) + v
    txt, st = BO.open_lef(raw_txt, opens)
    bm = {}
    txt = block_metal_obs(block_metal, tn, txt, bm, merge_nm)
    Path(out_lef).write_text(txt)
    obs = BM.lef_parts(txt)[2]
    rp = dict(bays=len(bays), obs_rects={L: v for L, v in sorted(st.items())},
              obs_rects_final=sum(len(v) for v in obs.values()), access=BO.access(m, bays, obs),
              **({} if fm is None else dict(die_cells=BO.access(fm, cell_at, obs, fm.d["criterion"]["columns"]),
                 die_cell_map_sha256=hashlib.sha256(Path(fm.path).read_bytes()).hexdigest())),
              map_sha256=hashlib.sha256(Path(m.path).read_bytes()).hexdigest(), **bm.get(tn, {}))
    if k2:
        _abs_cache_put("bay", k2, {"final.lef": txt, "rep.json": json.dumps(rp, default=str)})
    return rp


def bay_openings_apply(P, out, smod, raw, block_metal, merge_nm, rec):
    """--bay-openings (CLKBAY): open each mapped type's stand-in abstract at the bays its die clock cells use, and only
    there (clock_bay_openings: what the bay map proves free); the real block metal is added after the cut.  raw {type:
    abstract text before block metal}.  -> report with per-type rectangle counts and bay access in the final abstract"""
    import clock_bay_legal as BL
    import clock_bay_openings as BO
    import block_metal as BM
    tree = json.loads((Path(out) / "clock" / "tree.json").read_text())
    parts = BL.Parts(P)
    used = defaultdict(set)
    for cell, (x, y) in tree["sites"].items():
        n = parts.at(x, y)
        if n is None or P.parts[n]["type"] not in BAY_MAPS:
            continue
        u, v = parts.to_type_ll(n, x, y)
        used[P.parts[n]["type"]].add((round(u * 1000), round(v * 1000)))
    rep = dict(schema="ot_clock_bay_openings/1", types={}, unmapped_types=sorted({p["type"] for p in P.parts.values()} - set(BAY_MAPS)))
    cells, off = defaultdict(set), []          # die-owned cells (--die-cells) in types with a flop-sized map
    outside = defaultdict(int)
    for name, x0, y0, x1, y1 in DIE_CELLS:
        n = parts.at((x0 + x1 - clock_bay_body()[0]) / 2, (y0 + y1 - clock_bay_body()[1]) / 2)
        tn = None if n is None else P.parts[n]["type"]
        if tn is None or not DIE_CELL_MAPS or tn not in DIE_CELL_MAPS:
            outside[tn or "(channel)"] += 1
            continue
        a, b = P.to_type(n, (x0, y0)), P.to_type(n, (x1, y1))
        at = (round(min(a[0], b[0]) * 1000), round(min(a[1], b[1]) * 1000))
        if DIE_CELL_MAPS[tn].free(*at):
            cells[tn].add(at)
        else:
            off.append(dict(cell=name, part=n, type=tn, die_um=[x0, y0], type_nm=list(at)))
    for tn in sorted(cells):
        used.setdefault(tn, set())
    halo_all, halo_skipped = BO.HALO_NM, []
    todo = []
    _n_done = 0
    for tn, bays in sorted(used.items()):
        _n_done += 1
        m = BAY_MAPS[tn]
        # DIE-S81 12-22: a type without a block-metal map gets no halo (nothing would check it): exact columns, named in the report
        BO.HALO_NM = halo_for_type(halo_all, block_metal, tn)
        if halo_all and BO.HALO_NM is None:
            halo_skipped.append(tn)
        bad = [b for b in bays if not m.free(*b)]
        if bad:
            raise ValueError(f"--bay-openings: {tn}: {len(bad)} die clock cells are not on a bay of its map, e.g. {bad[:4]}")
        if block_metal and BM.find_map(block_metal, tn):
            want = BM.load_map(BM.find_map(block_metal, tn))["odb_sha256"]
            have = (m.d.get("source") or {}).get("sha256")
            if want != have:
                raise ValueError(f"--bay-openings: {tn}: the bay map ({str(have)[:12]}) and the block-metal map ({want[:12]}) "
                                 "describe different databases")
        _k2 = None
        if ABS_CACHE:
            _bmf = BM_find_map_safe(block_metal, tn)
            _k2 = _bay_key(raw[tn], smod[tn], bays, cells.get(tn, ()), m.path, DIE_CELL_MAPS[tn].path if tn in cells else None,
                           _bmf, merge_nm, BAY_COLUMNS.get(tn), BO.HALO_NM)
            _hit = _abs_cache_get("bay", _k2)
            if _hit:
                (Path(out) / "abstracts" / f"{smod[tn]}.lef").write_bytes(_hit["final.lef"])
                rep["types"][tn] = json.loads(_hit["rep.json"])
                rec.setdefault(tn, {})["bay_openings"] = dict(bays=len(bays), abstract_cache="hit")
                print(f"BAY-OPENINGS {tn}: bays {len(bays)} die_cells {len(cells.get(tn, ()))} abstract {len(_hit['final.lef']) / 1e6:.0f} MB "
                      f"cache hit ({_n_done}/{len(used)} types)", flush=True)
                continue
        todo.append((tn, bays, _k2))
    _t_pool = time.time()
    # the per-type work is independent: run it in the kit fork pool (KIT_WORKERS) -- identical bytes to the serial loop
    _res = kit_map([(_bay_one, (tn, bays, k2, raw[tn], BAY_MAPS[tn], DIE_CELL_MAPS.get(tn) if tn in cells else None, cells.get(tn, set()),
                               str(Path(out) / "abstracts" / f"{smod[tn]}.lef"), block_metal, merge_nm, BAY_COLUMNS.get(tn), halo_for_type(halo_all, block_metal, tn)), {})
                    for tn, bays, k2 in todo])
    for _i, ((tn, bays, k2), r_) in enumerate(zip(todo, _res), 1):
        rep["types"][tn] = r_
        rec.setdefault(tn, {})["bay_openings"] = dict(bays=len(bays))
        print(f"BAY-OPENINGS {tn}: bays {len(bays)} die_cells {len(cells.get(tn, ()))} abstract "
              f"{(Path(out) / 'abstracts' / f'{smod[tn]}.lef').stat().st_size / 1e6:.0f} MB {time.time() - _t_pool:.0f} s since the pool start "
              f"(computed {_i}/{len(todo)}, {len(used)} types)", flush=True)
    rep["types"] = dict(sorted(rep["types"].items()))     # hits came first, misses after: the report is in type order either way (warm == cold)
    BO.HALO_NM = halo_all
    if halo_all:
        rep["halo_skipped_types_no_block_metal_map"] = sorted(halo_skipped)
    # R22: a type with no routed database (stand-in abstract, no map) holds no real metal: open it at its die cells
    stand = defaultdict(set)
    for cell, (x, y) in tree["sites"].items():
        n = parts.at(x, y)
        tn = None if n is None else P.parts[n]["type"]
        if tn is not None and tn not in BAY_MAPS and rec.get(tn, {}).get("source") == "plan abstract" and tn in raw:
            u, v = parts.to_type_ll(n, x, y)
            stand[tn].add((round(u * 1000), round(v * 1000)))
    W_, H_ = clock_bay_body_nm()
    for tn, at in sorted(stand.items()):
        boxes = [(a, b, a + W_, b + H_) for a, b in sorted(at)]
        txt, _st = BO.open_lef(raw[tn], {L: boxes for L in BO.BODY_LAYERS + BO.COLUMN_LAYERS})
        (Path(out) / "abstracts" / f"{smod[tn]}.lef").write_text(block_metal_obs(block_metal, tn, txt, {}, merge_nm))
    rep["standin_openings"] = {tn: len(v) for tn, v in sorted(stand.items())}
    tot = defaultdict(int)
    for r in rep["types"].values():
        for k in ("bays", "two", "one", "none", "body_blocked"):
            tot[k] += r["access"][k]
    rep["access_total"] = dict(tot)
    if halo_all:
        rep["halo_nm"] = dict(halo_all)
    if DIE_CELLS:
        ft = defaultdict(int)
        for r in rep["types"].values():
            for k in ("bays", "two", "one", "none", "body_blocked"):
                ft[k] += r.get("die_cells", {}).get(k, 0)
        rep["die_cell_total"] = dict(cells=len(DIE_CELLS), in_mapped_types=sum(len(v) for v in cells.values()) + len(off),
                                     off_bay=len(off), outside_mapped=dict(outside), bay_access=dict(ft))
        rep["die_cells_off_bay"] = off
    (Path(out) / "bay_openings.json").write_text(json.dumps(rep, indent=1) + "\n")
    return dict(types=len(rep["types"]), access_total=rep["access_total"], report="bay_openings.json",
                **({"die_cell_total": rep["die_cell_total"]} if DIE_CELLS else {}))


TAP_STUB_CUTS_FILE = os.environ.get("OT_TAP_STUB_CUTS", "")   # v2d: json list of {type, box_nm [x0,y0,x1,y1] nm, type frame} M8 cuts for tap stubs (HEAD-START-SOLVE)
_TAP_STUB_CUTS_MEM = {}
TAP_STUB_CUTS_REC = [None]


def tap_stub_cut_windows(tn):
    """[(x0, y0, x1, y1) um, type frame] of the tap-stub M8 cuts of type `tn` (OT_TAP_STUB_CUTS file); [] without the file.
    v2d: the closed-view abstract's M8 OBS strips come from the VIEW lef, not from the block-metal map, so cutting the map (bm_k5f) changes nothing in the
    abstract; the cut has to be made on the LEF text (abstract_cutout.cut_lef_text, layer M8) and it goes into the abstract cache key through low_tn."""
    if not TAP_STUB_CUTS_FILE:
        return []
    return list(load_tap_stub_cuts().get(tn, []))


def load_tap_stub_cuts():
    """{type: [(x0, y0, x1, y1) um]} of the --tap-stub-cuts FILE (read once).  v2e: a missing / unreadable / malformed file, a cut without type or
    with a box that is not 4 finite numbers with x0<x1, y0<y1, or an empty list is a hard stop (SystemExit), never a silent no-op"""
    if "d" in _TAP_STUB_CUTS_MEM:
        return _TAP_STUB_CUTS_MEM["d"]
    p = Path(TAP_STUB_CUTS_FILE)
    if not p.is_file():
        raise SystemExit(f"--tap-stub-cuts: file not found: {p}")
    try:
        raw = p.read_bytes()
        cuts = json.loads(raw)
    except (OSError, ValueError) as e:
        raise SystemExit(f"--tap-stub-cuts: {p} is not readable JSON: {e}")
    if not isinstance(cuts, list) or not cuts:
        raise SystemExit(f"--tap-stub-cuts: {p} must be a non-empty JSON list of cuts")
    d, per = {}, {}
    for i, c in enumerate(cuts):
        try:
            tn, b = c["type"], [float(v) for v in c["box_nm"]]
            ok = isinstance(tn, str) and len(b) == 4 and all(v == v and abs(v) < 1e12 for v in b) and b[0] < b[2] and b[1] < b[3]
        except (KeyError, TypeError, ValueError):
            ok = False
        if not ok:
            raise SystemExit(f"--tap-stub-cuts: cut #{i} of {p} has no valid type / box_nm [x0,y0,x1,y1] nm: {str(c)[:120]}")
        d.setdefault(tn, set()).add(tuple(round(v / 1000.0, 6) for v in b))
        per[tn] = per.get(tn, 0) + 1
    _TAP_STUB_CUTS_MEM["d"] = {k: sorted(v) for k, v in d.items()}
    _TAP_STUB_CUTS_MEM["rec"] = dict(file=str(p), sha256=hashlib.sha256(raw).hexdigest(), cuts=len(cuts),
                                     boxes_unique=sum(len(v) for v in d.values()), per_type=dict(sorted(per.items())), layer="M8")
    return _TAP_STUB_CUTS_MEM["d"]


def check_tap_stub_cuts_types(P):
    """--tap-stub-cuts: every cut type must be a type of the plan (stop otherwise); -> provenance record or None"""
    if not TAP_STUB_CUTS_FILE:
        return None
    d = load_tap_stub_cuts()
    unknown = sorted(set(d) - set(P.types))
    if unknown:
        raise SystemExit(f"--tap-stub-cuts: unknown type(s) not in the plan: {', '.join(unknown)}")
    return dict(_TAP_STUB_CUTS_MEM["rec"])


def _closed_view_key(view_bytes, module, smod_tn, sc, iw_tn, low_tn, landing_infra, merge_nm, bmf, clock_pins):
    """cache key of one type's closed-view abstract: every input by CONTENT, and the --block-metal-m3-residue switch (an abstract made with it must never be served
    to a run without it: it would pass the gate's M3 check with no sign in the record; COORD / PR-REVIEW on #988)"""
    return _abs_key("closed_view", hashlib.sha256(view_bytes).hexdigest(), module, smod_tn, sorted(sc), iw_tn, low_tn,
                    landing_infra, merge_nm, hashlib.sha256(Path(bmf).read_bytes()).hexdigest() if bmf else None, clock_pins,
                    BM_M3_RESIDUE)


def _closed_view_abstract(P, tn, t, v, smod_tn, out, iw_tn, low_tn, landing_infra, block_metal, merge_nm, ab):
    """the closed-view abstract of one type (--abstract-cache: by content of the view, windows, landing pins, block-metal map).
    Writes out/abstracts/<smod>.lef, fills ab[tn]; -> (raw text before block metal, cache hit)"""
    out = Path(out)
    view_bytes = v.read_bytes()
    _w = {}
    for bus, bit, *_r in gen_phys.type_pins(P, tn):
        _w[bus] = max(_w.get(bus, 0), bit + 1)
    _sc = {b for b, n in _w.items() if n == 1} | {p['name'] for p in t.get('clock', {}).get('landing_contract', {}).get('pins', [])}
    _tsc = tap_stub_cut_windows(tn)
    if _tsc:      # v2d: the M8 cuts join the type's low windows (cut_reserved_lef cuts them on M8 only) and so the abstract cache key
        low_tn = dict(low_tn or {})
        low_tn["M8"] = sorted(set(map(tuple, low_tn.get("M8", []))) | set(_tsc))
    _bmf = BM_find_map_safe(block_metal, tn)
    _k1 = _closed_view_key(view_bytes, t["module"], smod_tn, _sc, iw_tn, low_tn, landing_infra, merge_nm, _bmf,
                           sorted(p['name'] for p in t.get('clock', {}).get('landing_contract', {}).get('pins', [])))
    _hit = _abs_cache_get("view", _k1)
    if _hit:
        (out / "abstracts" / f"{smod_tn}.lef").write_bytes(_hit["final.lef"])
        ab[tn] = json.loads(_hit["rec.json"])
        ab[tn].update(path=str(v), abstract_cache="hit", abstract_key=_k1)
        return _hit["raw.lef"].decode(), True
    txt = retarget_lef_macro(view_bytes.decode(), t["module"], smod_tn)
    txt = scalar_view_pins(txt, _sc)
    if iw_tn or low_tn:      # CLKSITE-RESERVE-1115: closed view gets the same windows (M1-M7 OBS, implants, M7 PG)
        txt, cst = cut_reserved_lef(txt, iw_tn or [], low_tn)
        ab[tn] = dict(closed_view_cut=cst)
    if landing_infra:
        expected = {p['name'] for p in t.get('clock',{}).get('landing_contract',{}).get('pins',[])}
        found = set(re.findall(r'^\s*PIN\s+(\S+)',txt,re.M))
        if expected-found:
            raise ValueError(f'{tn}: closed view omits landing pins: {sorted(expected-found)[:8]}')
    raw_txt = txt          # --bay-openings opens a real view too, only where its map proves it free
    txt = block_metal_obs(block_metal, tn, txt, ab, merge_nm)
    (out / "abstracts" / f"{smod_tn}.lef").write_text(txt)
    ab.setdefault(tn, {}).update(source="closed view", path=str(v),
                                 source_lef_sha256=hashlib.sha256(view_bytes).hexdigest())
    _abs_cache_put("view", _k1, {"raw.lef": raw_txt, "final.lef": txt, "rec.json": json.dumps(ab[tn], default=str)})
    ab[tn].update(abstract_cache="miss", abstract_key=_k1)
    return raw_txt, False


def record_die_cells_file(out, meta, rec, cells):
    """the BUILD records the --die-cells file it read (the START stages: count_align_plan --start-solved-kit believes a solved leg list only against
    this record).  rec = die_owned.read_die_cells_file result, read once in main; the copy written is exactly those bytes and the sha is of them.
    meta['die_cells_file'] = {name, sha256, source (absolute)}; without --die-cells it is {"status": "NONE"} (a kit with no such key predates
    this record).  Files of an earlier build in a reused die_cells/ are removed (a sub-directory there refuses the build)."""
    d = Path(out) / "die_cells"
    if d.is_dir():
        old = sorted(d.iterdir())
        for f in old:
            if f.is_dir():
                raise SystemExit(f"die_trial kit: {f} is a directory in a reused out dir: refuse (use a fresh --out)")
        for f in old:
            f.unlink()
    if rec is None:
        if cells:
            raise SystemExit("die_trial kit: die cells are set without their --die-cells file: the kit cannot record what they came from")
        meta["die_cells_file"] = dict(status="NONE")
        return meta["die_cells_file"]
    if hashlib.sha256(rec["data"]).hexdigest() != rec["sha256"]:
        raise SystemExit("die_trial kit: the --die-cells bytes do not match the sha taken at read time")
    name = Path(rec["path"]).name
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_bytes(rec["data"])
    meta["die_cells_file"] = dict(name=f"die_cells/{name}", sha256=rec["sha256"], source=str(rec["path"]))
    return meta["die_cells_file"]


def kvhalo_built(P, view_ok):
    """KVHALO-WIRE (COORD 12-24): {type: sha256 of the db being placed} from the kit's OWN inputs, never from the plan or a tally:
    (a) the closed view LEF's line-1 header '# ... unit <type> db_sha256 <64 hex>' (abstract_sha_gate.HDR_RE; unit must be the type),
    (b) the --block-metal map's odb_sha256 (P._counted_db_shas).  Both present and different = conflict; none = no provenance.
    A type without usable provenance is left out (-> the 4.0 um rule applies, kvhalo_gate names it).  -> (built, {type: why})"""
    from abstract_sha_gate import HDR_RE
    built, why = {}, {}
    maps = getattr(P, "_counted_db_shas", None) or {}
    for tn in sorted(P.types):
        shas = {}
        v = (view_ok or {}).get(tn)
        if v is not None:
            try:
                with open(v) as f:
                    first = f.readline()
            except OSError:
                first = ""
            h = HDR_RE.search(first) if first.startswith("#") else None
            if h and h.group("unit") == tn:
                shas["view LEF header"] = h.group("sha")
        mt = (getattr(P, "_counted_db_map_types", None) or {}).get(tn)
        if maps.get(tn) and mt not in (None, tn):
            why[tn] = f"block-metal map for this type names type {mt}"
            continue
        if maps.get(tn):
            shas["block-metal map odb_sha256"] = str(maps[tn])
        if not shas:
            why[tn] = "no view LEF header db_sha256 and no block-metal map"
        elif len(set(shas.values())) > 1:
            why[tn] = "provenance conflict " + ", ".join(f"{k} {x[:12]}" for k, x in sorted(shas.items()))
        else:
            built[tn] = next(iter(shas.values()))
    return built, why


def kvhalo_gate(P, raw, plan_path, out, view_ok):
    """KVHALO-WIRE: write <out>/kvhalo_built.json and run plan_gate_pre.check_kvhalo with it; -> finding lines (FAIL = a type below 4.0 um
    without exact type + db sha + measured value; an exemptable type with no provenance is NAMED and is not exempt)"""
    import plan_gate_pre                      # the copy next to this die_trial (this tool's own: a stale tree copy earlier on sys.path must not win)
    halo_check = plan_gate_pre._halo_check_module()
    built, why = kvhalo_built(P, view_ok)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    bf = out / "kvhalo_built.json"
    bf.write_text(json.dumps(built, indent=1, sort_keys=True))
    res = plan_gate_pre.check_kvhalo(str(plan_path), raw=raw, built_path=str(bf))
    if res:
        for tn in sorted(halo_check.EXEMPT):
            v = (((raw.get("partition_types") or {}).get(tn) or {}).get("clock") or {}).get(halo_check.KEY)
            if tn in (raw.get("partition_types") or {}) and tn not in built and v is not None and abs(float(v) - halo_check.HALO_UM) > 1e-9:
                res.append(f"FAIL KVHALO {tn}: no db provenance in the kit ({why.get(tn, 'not a placed type')}): not exempt, 4.0 um rule")
    return res


def write_kit(plan_path, out, views=None, leaf_um=600.0, rep_um=450.0, coarse=0.72, density=0.15, island_sites=None,
              island_margin=ISLAND_MARGIN_UM, full_depth=False, site_legal=False, site_slide=False, regions=None,
              tree_form="htree", tree_opts=None, slice_spine=False, spine_top_leaf_um=50.0, slice_rows=None, tap_pad=None,
              clock_rc="ndr", slice_balance=False, region_dme=False, region_dme_only=None, region_dme_early=None,
              region_dme_early_ff=None, region_dme_snake=None, clock_cell="buf", region_dme_early_mode="hang",
              cell_paths=False, region_dme_early_merge_only=None, rep_actual_max=None, landing_infra=None, reset_infra=None,
              cut_abstracts=None, cut_max_boxes=None, route_netlist_form=None, bound_top=None, block_metal=None,
              block_metal_gate="fail", block_metal_require=False, block_metal_merge_nm=None, bay_openings=False,
              view_pins=None, view_pins_require=False, view_pin_waiver=(), require_views=None):
    _kit_stage("plan load")
    netlist_form = route_form(route_netlist_form)
    raw = S.load(plan_path)
    P = S.Plan(raw, Path(plan_path))   # plan-relative sidecars (core pins_file of the reset wavefront; as claude/die-proto-1025@bd51e6310)
    if regions and tree_form in ("link_fishbone", "link_htree") and (tree_opts or {}).get("feed"):   # DIE-HEAD 12-23: stop in the first second, not after 72 min
        check_region_feed(raw, json.loads(Path(regions).read_text()), json.loads(Path(tree_opts["feed"]).read_text()), region_dme_only)
    TAP_STUB_CUTS_REC[0] = check_tap_stub_cuts_types(P)      # v2e: --tap-stub-cuts types / file checked up front
    import plan_inputs
    plan_inputs.check(P)   # HEAD-CROSSING-1119: every relative plan input (core pins_file, native census) named up front
    import ft_leg_gate
    try:
        ft_leg_gate.check(raw)   # die kit: all types abstract -> ft legs > OT_FT_LEG_MAX_UM (405 um) are REPORTED only (S81-OUTLINE-FIT 12-24)
    except Exception as exc:   # noqa: BLE001 - report only: the gate never aborts a die kit
        print('ft_leg_gate: WARNING cannot judge the plan (%s: %s); die kit continues' % (type(exc).__name__, str(exc)[:200]), flush=True)
    view_ok, view_refused = closed_view_candidates(P, views)
    req_rec = check_required_views(P, views, view_ok, view_refused, require_views) if require_views is not None else None
    _vt_run, _vt_waived = ensure_view_taps(P, view_ok, views, NO_VIEW_TAPS_WAIVER)
    require_taps_on_pins(P, view_ok, NO_VIEW_TAPS_WAIVER)
    globals()["PORT_CHECK_VIEWS"] = dict(view_ok)       # the written ports are checked against the same counted views (require_written_ports, in clock_kit)
    install_counted_db_shas(P, block_metal)
    counted_views = install_counted_views(                 # before the first reset solve (landing network, abstracts)
        P, view_ok, bound_top if netlist_form == "abut" else None)
    provisional_reach(P, out, arm=True)
    landing_infra, reset_infra = infra_default(P, netlist_form, landing_infra, reset_infra)
    kh = kvhalo_gate(P, raw, plan_path, out, view_ok)      # KVHALO-WIRE: the exemption reads the dbs this kit places
    if kh:
        print("\n".join(kh), flush=True)
        if KIT_PREFLIGHT:
            raise SystemExit(f"KVHALO: {sum(x.startswith('FAIL') for x in kh)} failures (nothing built; --no-kit-preflight skips this check, TRIAL only)")
    if KIT_PREFLIGHT:       # DIE-QC2 12-22: the checks that stopped kits AFTER the clock tree run first; ALL failures at once (--no-kit-preflight)
        _kit_stage("preflight")
        import die_kit_preflight
        pf = die_kit_preflight.run(P, reset=bool(reset_infra), landing=bool(landing_infra))
        if pf:
            raise SystemExit(f"KIT_PREFLIGHT: {len(pf)} failures (nothing built; --no-kit-preflight skips this check, TRIAL only): "
                             + "; ".join(f"{c} {t}: {m}" for c, t, m in pf))
    landing = None
    if landing_infra:
        import landing_route
        landing = landing_route.network(P)
    set_gcell_from_coarse(coarse)    # DIE-PROTO-1: kit gcell artefacts follow the GRT tile (15 x coarse)
    _kit_stage("abstracts")
    plan_dir = Path(plan_path).parent
    out = Path(out)
    for d in ("abstracts", "grt", "clock", "psm", "sta/parts"):
        (out / d).mkdir(parents=True, exist_ok=True)
    meta = dict(plan=str(plan_path), plan_sha256=S.sha256_file(plan_path) if hasattr(S, "sha256_file") else None,
                die=P.name, outline_um=[P.W, P.H], area_mm2=round(P.W * P.H * 1e-6, 2), parts=len(P.parts),
                types=len(P.types), ports=len(P.ports), lanes=len(raw.get("lanes", [])), image=IMAGE)
    import hashlib
    meta["plan_sha256"] = hashlib.sha256(Path(plan_path).read_bytes()).hexdigest()
    # Abstracts need one physical master per type, like the STA stand-ins.
    # Shared RTL names can have different outlines, pins and internal core OBS.
    smod = standin_module_names(P)
    lefs, ab = [], {}
    type_bits = {}
    iw = {}
    if island_sites:     # CLOCK-128-R7 opt-in: plan-computed island windows (absent -> kit unchanged)
        sites = load_island_sites(island_sites)
        iw, irec = island_windows(P, sites, margin=island_margin)
        own = defaultdict(lambda: defaultdict(set))     # type -> instance -> windows holding one of ITS sites
        for r in irec:
            for h in r["parts"]:
                if not h["in_core"]:
                    own[h["type"]][h["part"]].add(tuple(h["rect"]))
        inst_n = defaultdict(int)
        for p_ in P.parts.values():
            inst_n[p_["type"]] += 1
        in_core = [dict(source=r["source"], xy_um=r["xy_um"], part=h["part"], cores=h["in_core"])
                   for r in irec for h in r["parts"] if h["in_core"]]
        meta_iw = dict(sources=[str(x) for x in island_sites], sites=len(sites), margin_um=island_margin,
                       cell_um=list(ISLAND_CELL_UM), snap_um=ISLAND_SNAP_UM, grid_um=list(ISLAND_GRID_UM),
                       pg_cut=list(ISLAND_PG_CUT), types=len(iw), windows=sum(len(v) for v in iw.values()),
                       instance_windows=sum(len(v) * inst_n[k] for k, v in iw.items()),
                       instance_windows_used=sum(len(x) for v in own.values() for x in v.values()),
                       island_in_core=len(in_core), island_in_core_list=in_core[:50],
                       sites_outside_partitions=sum(1 for r in irec if not r["parts"]))
        (out / "island_windows.json").write_text(json.dumps(dict(schema="ot_island_windows/1", meta=meta_iw,
                                                                 windows=iw, sites=irec), indent=1) + "\n")
    rsv = {tn: reserved_windows(P, tn) for tn in P.types}
    rsv = {k: v for k, v in rsv.items() if v}
    iw = {tn: sorted(set(list(iw.get(tn, [])) + rsv.get(tn, []))) for tn in set(iw) | set(rsv)}
    low = {tn: reserved_low_windows(P, tn) for tn in P.types}          # CLKSITE-SPLIT-1120
    low = {k: v for k, v in low.items() if v}
    for tn_, r_ in sorted(view_refused.items()):
        print(f"CLOSED_VIEW_REFUSED {tn_}: view SIZE {r_['view_size_um']} != outline {r_['outline_um']}: plan abstract used", flush=True)
    meta["closed_views_refused"] = view_refused
    meta["view_taps_reader_run"] = _vt_run
    meta["view_taps_waived"] = _vt_waived
    _abs_calls = [(tn, (abstract_lef, (P, tn), dict(islands=iw.get(tn), module_name=smod[tn], landing_infra=landing_infra,
                                                   reset_infra=reset_infra, low_islands=low.get(tn))))
                  for tn, t in sorted(P.types.items())
                  if tn not in view_ok]
    _abs = dict(zip([tn for tn, _ in _abs_calls], kit_map([c for _, c in _abs_calls])))
    raw_abs = {}                    # stand-in text before block metal (bay openings cut it, then add the metal again)
    for tn, t in sorted(P.types.items()):
        v = view_ok.get(tn)
        if v:
            raw_abs[tn], _view_hit = _closed_view_abstract(P, tn, t, v, smod[tn], out, iw.get(tn), low.get(tn), landing_infra,
                                                           block_metal, block_metal_merge_nm, ab)
        else:
            txt, st = _abs[tn]
            txt = phy_supply_pins(P, tn, txt, st)
            raw_abs[tn] = txt
            bm = {}
            txt = block_metal_obs(block_metal, tn, txt, bm, block_metal_merge_nm)
            st.update(bm.get(tn, {}))
            (out / "abstracts" / f"{smod[tn]}.lef").write_text(txt)
            ab[tn] = dict(source="plan abstract", **st)
        ab[tn]["physical_module"] = smod[tn]
        lefs.append(f"{smod[tn]}.lef")
        bits = defaultdict(int)
        for bus, bit, *_ in gen_phys.type_pins(P, tn):
            bits[bus] = max(bits[bus], bit + 1)
        type_bits[tn] = dict(bits)
    meta["abstracts"] = ab
    if req_rec:
        meta["require_views"] = req_rec
    _cv_used = sorted(tn for tn, a_ in ab.items() if a_["source"] == "closed view")
    _cv_plan = sorted(tn for tn, a_ in ab.items() if a_["source"] != "closed view")
    print(f"closed views: {len(_cv_used)} used, {len(_cv_plan)} plan abstract ({', '.join(_cv_plan) if _cv_plan else 'none'})", flush=True)
    import view_pin_gate        # closed views' pin boxes vs the database they claim (kit4n: 5 stale M7 boxes went unnoticed)
    meta["view_pins"] = view_pin_gate.gate(ab, view_pins, view_pin_waiver, view_pins_require)
    if meta["view_pins"]["status"] != "PASS":
        print(f"VIEW_PIN_GATE {meta['view_pins']['status']}: " + (meta['view_pins'].get('why') or
              f"{sum(1 for r in meta['view_pins'].get('types', {}).values() if r['status'] != 'PASS')} type(s) not PASS"), flush=True)
    if island_sites:
        meta["island_windows"] = meta_iw
    meta["closed_views"] = sum(1 for a in ab.values() if a["source"] == "closed view")
    meta["hard_cores"] = sum(len(P.types[p["type"]].get("hard_cores", []) or []) for p in P.parts.values())
    meta["hard_cores_with_view"] = sum(ab[p["type"]].get("cores_with_view", 0) for p in P.parts.values())
    # die IO
    io = io_windows(P, plan_dir)
    meta["die_io"] = [dict(name=w["name"], part=w.get("part"), iface=w.get("iface"), rect_um=w["rect_um"],
                           sites=w.get("sites"), signals=w.get("signals"), host=w.get("host", False)) for w in io]
    # clock
    if TAP_STUB_ON_TERMINAL:         # DIE-S81 12-22: stubs reach the block's own terminal (read from the written abstracts)
        globals()["TAP_TERMINAL_LEF"] = tap_terminal_resolver(P, out / "abstracts", smod)
        globals()["TAP_STUB_OBS"] = tap_stub_obs_resolver(P, out / "abstracts", smod)
    _kit_stage("clock tree")
    if bay_openings and block_metal and BAY_MAPS:
        globals()["BAY_COLUMNS"] = bay_columns(block_metal)
    nodes, segs, leaf_legs, cm = clock_kit(P, out / "clock", leaf_um, rep_um, full_depth, site_legal, site_slide,
                                           json.loads(Path(regions).read_text())["part_region"] if regions else None,
                                           tree_form=tree_form, tree_opts=tree_opts, slice_spine=slice_spine,
                                           spine_top_leaf_um=spine_top_leaf_um, slice_rows=slice_rows, tap_pad=tap_pad,
                                           clock_rc=clock_rc, slice_balance=slice_balance, region_dme=region_dme,
                                           region_dme_only=region_dme_only, region_dme_early=region_dme_early,
                                           region_dme_early_ff=region_dme_early_ff, region_dme_snake=region_dme_snake,
                                           **({"rep_actual_max": rep_actual_max} if rep_actual_max is not None else {}),
                                           **({"clock_cell": clock_cell} if clock_cell != "buf" else {}),
                                           **({"region_dme_early_mode": region_dme_early_mode}
                                              if region_dme_early_mode != "hang" else {}),
                                           **({"cell_paths": True} if cell_paths else {}),
                                           **({"region_dme_early_merge_only": region_dme_early_merge_only}
                                              if region_dme_early_merge_only else {}))
    (out / "clock" / "make_tracks.tcl").write_text(gen_phys.make_tracks_tcl(P))
    meta["clock_tree"] = cm
    if BAY_MAP_GATE_REC is not None:
        meta["bay_map_gate"] = dict(BAY_MAP_GATE_REC)
    if TAP_STUB_ON_TERMINAL:
        meta["tap_stub_moved"] = tap_stub_record()
    if TAP_STUB_CUTS_REC[0] is not None:      # v2e: what --tap-stub-cuts cut (file, sha, counts); the per-type abstract record is in meta["abstracts"] via low windows
        meta["tap_stub_cuts"] = dict(TAP_STUB_CUTS_REC[0])
    if TAP_OVERRIDES_REC[0] is not None:      # v2g: --tap-overrides (file, sha, applied rows, kit-end check)
        meta["tap_overrides"] = dict(TAP_OVERRIDES_REC[0])
    if cut_abstracts is not None:     # DIE-ROUTE-ABS-1 opt-in: open the abstract OBS over placed die clock cells
        import abstract_cutout
        rep = abstract_cutout.run(plan_path, out, cut_abstracts, max_boxes=cut_max_boxes)
        meta["abstract_cutout"] = {k: v for k, v in rep.items() if k != "per_type"}
    if bay_openings:                 # CLKBAY opt-in: openings at the used bays only
        if BAY_MAPS is None or cut_abstracts is not None:
            raise ValueError("--bay-openings needs --bay-maps and excludes --cut-abstracts-under-clock")
        _kit_stage("bay openings")
        meta["bay_openings"] = bay_openings_apply(P, out, smod, raw_abs, block_metal, block_metal_merge_nm, ab)
    reserve = reserve_rects(segs, leaf_legs, P)
    # grt
    _kit_stage("grt netlist")
    bound = None
    if bound_top and netlist_form == "abut":
        import abut_netlist
        bound = abut_netlist.Top(Path(bound_top).read_text())
    rv, nft = route_netlist(P, type_bits, landing_infra=landing_infra, reset_infra=reset_infra, form=netlist_form,
                            bound=bound)
    if netlist_form == "abut" and reset_infra:
        meta["reset_spine"] = dict(route_netlist.reset_spine)
    if reset_infra:
        import reset_route
        reset_net = reset_route.network(P)
        (out / 'grt/reset_network.json').write_text(json.dumps(reset_net, indent=1))
        if reset_net.get('die_relays'):
            (out / 'abstracts' / 'reset_die_relays.lef').write_text(reset_route.relay_lef())
        meta['reset_infra'] = {key: reset_net[key] for key in
                               ('root','max_release_cycles','max_hop_um','raw_loads','scope')}
        reach = provisional_reach(P, out)
        if reach is not None:
            meta['provisional_reach'] = reach
        if counted_views:
            meta['reset_infra']['counted_views'] = counted_views
            if bound is not None:
                meta['reset_infra']['bound_top'] = reset_bound_agreement(P, reset_net, bound)
    if landing_infra:
        meta['landing_infra'] = dict(edges=landing['edges'], wires=len(landing['wires']),
            provisional_start_inputs=len(landing['boundary_inputs']),
            provisional_start_outputs=len(landing['boundary_outputs']),
            qualification='actual START provider and physical infra import required')
        (out/'grt'/'landing_boundary_ports.txt').write_text(''.join(name+'\n' for name in landing['provisional']))
        (out/'grt'/'landing_boundary_aliases.json').write_text(json.dumps(landing['boundary_aliases'],indent=1)+'\n')
    monitors = landing.get('monitor_relays', {}) if landing else {}
    if monitors:
        leaf = 'landing_monitor_relays.lef'
        forms = {relay['form'] for relay in monitors.values()}
        (out / 'abstracts' / leaf).write_text(landing_route.monitor_route_lef(forms))
        (out / 'grt' / 'landing_monitor_relays.json').write_text(json.dumps(monitors, indent=1) + '\n')
        meta['landing_infra']['monitor_route_anchors'] = len(monitors)
        meta['landing_infra']['monitor_scope'] = 'route-only access anchors; actual timed relay cells and PDN required'
    anchors = landing.get('start_anchors', {}) if landing else {}
    if anchors:
        meta['landing_infra']['start_anchors_moved_off_block_pins'] = clear_start_anchors(P, out / 'abstracts', anchors)
        (out / 'abstracts' / 'landing_start_anchors.lef').write_text(landing_route.start_route_lef(anchors.values()))
        (out / 'grt' / 'landing_start_anchors.json').write_text(json.dumps(anchors, indent=1) + '\n')
        meta['landing_infra'].update(start_route_anchors=len(anchors), start_edges=landing['start_edges'],
            qualification='START provider imported as route-only anchors; stage cells, their clock taps (t_st_*), PDN and '
                          'block site reservations are separate gates')
    (out / "grt" / "route.v").write_text(rv)
    (out / "grt" / "tracks.tcl").write_text(coarse_tracks(P, coarse))
    ftf = sorted({t.get("ft_track_frac", 0.25) for t in P.types.values()})
    ca = P.layer_budget.get("cut_avail", {"M8": 0.6, "M9": 0.6})
    adjust = [(L, round(1 - ftf[0], 3)) for L in ("M4", "M5", "M6", "M7")] + \
             [(L, round(1 - ca.get(L, 0.6), 3)) for L in ("M8", "M9")]
    reset_relays = reset_net.get('die_relays') if reset_infra else None
    extra_lefs = (([leaf] if monitors else []) + (['landing_start_anchors.lef'] if anchors else [])
                  + (['reset_die_relays.lef'] if reset_relays else []))
    (out / "grt" / "grt.tcl").write_text(grt_tcl(P, out / "grt", coarse, [*lefs, *extra_lefs], reserve, adjust,
                                                 monitor_relays=monitors, start_anchors=anchors,
                                                 reset_relays=reset_relays,
                                                 boundary_ports=landing['provisional'] if landing else None,
                                                 reset_start_pin=die_start_port(reset_net if reset_infra else None, rv)))
    _apin = getattr(grt_tcl, "ports_at_pin", [])
    (out / "grt" / "ports_at_pin.tsv").write_text("port\tinstance\tpin\tlayer\tx_um\ty_um\n" + "".join("\t".join(map(str, r)) + "\n" for r in _apin))
    meta["grt"] = dict(ports_at_block_pin=len(_apin), ft_bits=nft, ft_slot_instances=len(ft_nets(P)), reset_taps=len(P.parts),
                       adjust=dict(adjust), coarse_m123_um=coarse, gcell_um=GCELL_UM, clock_reserve_rects=len(reserve),
                       pg_stripes=len(pg_stripes(P)))
    meta["grt"]["ft_layer_f1"] = ft_layer_audit(P)
    bl, br = band_region_adjust(P, dict(adjust).get("M4", 0.75))
    meta["grt"]["die_ft_bands"] = dict(layers=bl, band_rects=len(ft_band_rects(P)), share_strips=len(br),
                                       share_obstructions=len(band_share_obs(P, br)),
                                       transition_layers=list(TRANSITION_LAYERS), transition_keep=TRANSITION_KEEP)
    # INFRA-FIRST-QC-R21 (NUMBER-CHECK-QC-R20 kit bug): a port crossing a planned die channel is NOT abutted; it is a
    # die-top net in grt/route.v (route_netlist).  abutted_seam_bits now counts only the truly abutted ports.
    seam_bits = chan_bits = 0
    chan = 0
    for pid, pr in P.ports.items():
        if S.DIE_PART in (pr["src"]["part"], pr["dst"]["part"]):
            continue
        if P.channel_of(pid):
            chan += 1
            chan_bits += S.port_pins_count(pr)
        else:
            seam_bits += S.port_pins_count(pr)
    meta["grt"]["abutted_seam_bits"] = seam_bits
    meta["grt"]["channel_ports"] = chan
    meta["grt"]["channel_seam_bits"] = chan_bits
    meta["grt"]["channel_nets"] = dict(route_netlist.channel)
    meta["grt"]["abutted_pin_check"] = abutted_pin_check(P)
    meta["grt"]["route_netlist"] = netlist_form
    if netlist_form == "abut":      # DIE-INTEG NETLIST: pin geometry of the written kit = the netlist (and the bound top)
        _kit_stage("abutment netlist check")
        meta["grt"]["netlist_check"] = netlist_gate(P, type_bits, out, rv, bound_top,
                                                    landing_infra=landing_infra, reset_infra=reset_infra)
    if meta["grt"]["channel_nets"]["bits"] != chan_bits:
        raise SystemExit(f"die_trial kit: route.v channel nets {meta['grt']['channel_nets']} != {chan_bits} channel bits")
    grt = logged_stages([("/usr/bin/time -v openroad -no_init -threads 16 -exit /work/grt/grt.tcl",
                          "/work/grt/grt.log")])
    (out / "run_grt.sh").write_text(run_sh("grt", 256, 16, grt))
    # Run both sign-off corners even if one fails, preserving the first failure.
    ck = logged_stages([(f"CORNER={c} LIBDIR={PLAT}/lib/NLDM /usr/bin/time -v openroad -no_init -exit /work/clock/ctree.tcl",
                         f"/work/clock/ctree_{c}.log") for c in ("TT", "FF")])
    (out / "run_clock.sh").write_text(run_sh("clock", 32, 4, ck).replace("-v $D:/work", "-v $D:/work"))
    # psm
    _kit_stage("psm")
    power = part_power(P, plan_dir, density)
    pv = [f"module {sv(P.name)}_psm ();"] + [f"  {smod[p['type']]} {sv(n)} ();" for n, p in sorted(P.parts.items())] + ["endmodule"]
    (out / "psm" / "psm.v").write_text("\n".join(pv) + "\n")
    (out / "psm" / "pdn.tcl").write_text(psm_pdn_tcl(P))
    bumps = bump_grid(P, io, pads=bool(bump_contract(P).get("fields")))
    (out / "psm" / "bumps.tcl").write_text(bumps_tcl(P, bumps))
    (out / "psm" / "power.tcl").write_text("\n".join(f"set_pdnsim_inst_power -inst {sv(n)} -power {w:.6f}"
                                                     for n, w in sorted(power.items())) + "\n")
    (out / "psm" / "psm.tcl").write_text(psm_tcl(P, lefs, power, bumps))
    (out / "psm" / "power.json").write_text(json.dumps(dict(density_w_mm2=density, total_w=round(sum(power.values()), 3),
                                                            parts=power), indent=0) + "\n")
    meta["psm"] = dict(density_w_mm2=density, total_w=round(sum(power.values()), 2), bumps=len(bumps),
                       bumps_vdd=sum(1 for b in bumps if b[0] == "VDD"), bump_pitch_um=bump_contract(P)["pitch_um"],
                       **({"bump_contract": bump_contract(P)} if P.die.get("pg", {}).get("bumps") else {}),
                       io_windows=len(io), pg=P.die.get("pg", {}).get("grid"))
    (out / "run_psm.sh").write_text(run_sh("psm", 256, 16, "/usr/bin/time -v openroad -no_init -threads 16 -exit "
                                                         "/work/psm/psm.tcl > /work/psm/psm.log 2>&1"))
    # sta stand-ins
    _kit_stage("sta stand-ins")
    nff = 0
    _sin = dict(zip(sorted(P.types), kit_map([(standin_netlist, (P, tn), {}) for tn in sorted(P.types)])))
    for tn, t in sorted(P.types.items()):
        d = out / "sta" / "parts" / smod[tn]
        d.mkdir(parents=True, exist_ok=True)
        v, k = _sin[tn]
        if smod[tn] != t["module"]:
            v = v.replace(f"module {t['module']} (", f"module {smod[tn]} (", 1)
        (d / "6_final.v").write_text(v)
        nff += k * sum(1 for p in P.parts.values() if p["type"] == tn)
    v = retarget_shared_modules(P, gen_rtl.die_top(P, gen_rtl.bus_epochs(P), {}), smod)
    plain = "\n".join(re.sub(r"^endmodule\s*:.*$", "endmodule", ln) for ln in v.splitlines() if not ln.startswith("`"))
    (out / "sta" / "die_top.v").write_text(plain + "\n")
    meta["sta"] = dict(standin_flops=nff, seam_bits=seam_bits,
                       per_type_modules=sorted(tn for tn, m in smod.items() if m != P.types[tn]["module"]))
    if gen_phys.io_hold_mode(P) != "legacy":
        meta["sta"]["io_hold"] = dict(mode=gen_phys.io_hold_mode(P), status="NEEDS_PARENT",
            basis="bare diagnostic input flops; real-view parent FF hold/CPPR required")
    for x in ("run_grt.sh", "run_clock.sh", "run_psm.sh"):
        os.chmod(out / x, 0o755)
    # ABSOBS 12-01 gate on the FINAL abstract files (after any cut): real block metal must be OBS or pin
    _kit_stage("block metal gate")
    meta["block_metal"] = block_metal_check(P, out, smod, block_metal, block_metal_require)
    meta.update(bay_count_policy(bay_openings, meta["block_metal"]["status"]))
    if meta.get("count_policy"):
        (out / "DO_NOT_COUNT").write_text(meta["count_policy"]["why"] + "\n")
    record_die_cells_file(out, meta, DIE_CELLS_FILE, DIE_CELLS)
    if START_GL:
        import start_gl
        rep = start_gl.build(START_GL["dir"], out / "start_gl", start_gl.read_root_rects(START_GL["root_rects"]) if START_GL["root_rects"] else None)
        meta["start_gl"] = dict(rep, dir=str(START_GL["dir"]), root_rects=START_GL["root_rects"], out="start_gl")
    (out / "kit.json").write_text(json.dumps(meta, indent=1) + "\n")
    bm = meta["block_metal"]
    if bm["status"] != "PASS":
        print(f"BLOCK_METAL_GATE {bm['status']}: {bm['why']}" + (" -- " + meta["count_policy"]["why"] if meta.get("count_policy") else ""),
              flush=True)
        if bm["status"] == "FAIL" and block_metal_gate == "fail":
            raise SystemExit(f"die_trial kit: block metal gate FAIL ({bm['why']}); see kit.json block_metal "
                             "(--block-metal-gate report keeps the kit as a diagnostic)")
    _kit_stage("done")
    return meta


def bay_count_policy(bay_openings, block_metal_status):
    """DIE-S81 12-22: bay openings cut the view's obstruction shapes; only --block-metal puts the real metal back.  A kit with
    openings and a block-metal status other than PASS must not count (kit.json count_policy, DO_NOT_COUNT, every gate line)"""
    if bay_openings and block_metal_status != "PASS":
        return dict(count_policy=dict(counts=False, why=f"bay openings with block_metal {block_metal_status}: the openings may sit "
                                      "on real metal, no die result from this kit may count"))
    return {}


_KIT_T0 = []


def _kit_stage(name):
    """DIE-QC-63/CLK: one flushed stderr line per write_kit stage (log only; OT_CLK_DME_LOG=0 turns it off)"""
    if not dme_log_on():
        return
    now = time.time()
    if not _KIT_T0:
        _KIT_T0.append(now)
    print(f"[kit] {time.strftime('%F %T')} +{now - _KIT_T0[0]:.0f}s stage {name}", file=sys.stderr, flush=True)


# ---------------------------------------------------------------------------------------------------------- reports
def parse_time_v(text):
    r = {}
    m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", text)
    if m:
        r["peak_rss_gb"] = round(int(m.group(1)) / 1048576.0, 2)
    m = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): ([\d:.]+)", text)
    if m:
        s = 0.0
        for part in m.group(1).split(":"):
            s = s * 60 + float(part)
        r["wall_s"] = round(s, 1)
    return r


def grt_report(d, P):
    import g2
    log = (d / "grt" / "grt.log").read_text(errors="replace") if (d / "grt" / "grt.log").is_file() else ""
    r = g2.parse_grt(log)
    r.update(parse_time_v(log))
    r["marks_s"] = {k: int(v) for k, v in re.findall(r"OT_T (\w+) (\d+)", log)}
    m = re.findall(r"GRT-0\d+\]\s*.*?(\d+)\s*x\s*(\d+)", log)
    gc = re.findall(r"\[INFO GRT-0\d+\] (?:Number of )?(?:gcells|GCells)[^\n]*", log)
    r["grid_lines"] = gc[:4]
    # worst windows from the congestion report (KLayout marker DB): boxes + overflow text
    rpt = d / "grt" / "congestion.rpt"
    wins = []
    if rpt.is_file():
        txt = rpt.read_text(errors="replace")
        for m in re.finditer(r"box: \(([-\d.]+),([-\d.]+);([-\d.]+),([-\d.]+)\)(.*?)</", txt, re.S):
            wins.append((float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4)), m.group(5)[:200]))
        r["congestion_items"] = len(wins)
        cnt = defaultdict(int)
        for x0, y0, x1, y1, _ in wins:
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            for n in P.parts:
                a, b, c, e = P.rect(n)
                if a <= cx < c and b <= cy < e:
                    cnt[n] += 1
                    break
        r["congestion_by_part"] = dict(sorted(cnt.items(), key=lambda kv: -kv[1])[:30])
        r["congestion_sample"] = [dict(box=w[:4], text=re.sub(r"\s+", " ", w[4]).strip()) for w in wins[:20]]
    r["exit"] = (re.findall(r"EXIT (\d+)", log) or [None])[-1]
    return r


def clock_report(d, P):
    tree = json.loads((d / "clock" / "tree.json").read_text())
    nodes = {int(k): v for k, v in tree["nodes"].items()}
    node_buf = {int(k): v for k, v in tree["node_buf"].items()}
    buf_node = {v: k for k, v in node_buf.items()}
    res = dict(meta=tree["meta"], corners={})
    taps = tree["taps"]
    tap_by = {(t["part"], t["tap"]): t for t in taps}
    part_taps = defaultdict(list)
    for t in taps:
        part_taps[t["part"]].append(t)

    def anc(i):
        out = []
        while i is not None:
            out.append(i)
            i = nodes[i]["parent"]
        return out
    # seam pairs: every abutted port -> the launch tap (src part) and capture tap (dst part) nearest the window centre
    pairs = []
    for pid, pr in P.ports.items():
        a, b = pr["src"]["part"], pr["dst"]["part"]
        if S.DIE_PART in (a, b):
            continue
        pins = P.port_pins(pid)
        cs = [c for _, _, c in pins]
        cmid = (min(cs) + max(cs)) / 2
        ra = P.rect(a)
        f = pr["face"]
        if f in "EW":
            pt = ((ra[2] if f == "E" else ra[0]), cmid)
        else:
            pt = (cmid, (ra[3] if f == "N" else ra[1]))
        ta = min(part_taps[a], key=lambda t: abs(t["xy"][0] - pt[0]) + abs(t["xy"][1] - pt[1]))
        tb = min(part_taps[b], key=lambda t: abs(t["xy"][0] - pt[0]) + abs(t["xy"][1] - pt[1]))
        pairs.append((pid, ta, tb))
    for corner in ("SS", "TT", "FF"):
        f = d / "clock" / f"arr_{corner}.txt"
        if not f.is_file():
            continue
        tarr, narr = {}, {}
        for ln in f.read_text().splitlines():
            x = ln.split()
            if len(x) < 4:
                continue
            try:
                vmax, vmin = float(x[2]), float(x[3])
            except ValueError:
                continue
            if x[0] == "T":
                tarr[x[1]] = vmax          # max arrival (= period - slack_max)
            elif x[0] == "N":
                narr[buf_node.get(x[1])] = vmax
        if not tarr:
            continue
        ins = sorted(tarr.values())
        cr = dict(insertion_max_ps=round(ins[-1], 1), insertion_min_ps=round(ins[0], 1),
                  global_skew_ps=round(ins[-1] - ins[0], 1), taps=len(ins))
        # per-partition tap spread
        sp = []
        for n, tl in part_taps.items():
            v = [tarr[t["port"]] for t in tl if t["port"] in tarr]
            if v:
                sp.append(max(v) - min(v))
        cr["part_tap_spread_ps_max"] = round(max(sp), 1) if sp else None
        rows = []
        for pid, ta, tb in pairs:
            if ta["port"] not in tarr or tb["port"] not in tarr:
                continue
            A, B = anc(ta["node"]), anc(tb["node"])
            sb = set(B)
            lca = next(i for i in A if i in sb)
            la = narr.get(lca, 0.0)
            # node arrival is at the node buffer OUTPUT; taps below it
            ua, ub = tarr[ta["port"]] - la, tarr[tb["port"]] - la
            nom = tarr[tb["port"]] - tarr[ta["port"]]
            row = dict(port=pid, launch=f"{ta['part']}/{ta['tap']}", capture=f"{tb['part']}/{tb['tap']}",
                       nominal_ps=round(nom, 1), uncommon_launch_ps=round(ua, 1), uncommon_capture_ps=round(ub, 1),
                       lca_level=nodes[lca]["level"])
            for k in OCV:
                row[f"ocv{int(k * 100)}_ps"] = round(max(abs(ub * (1 - k) - ua * (1 + k)), abs(ub * (1 + k) - ua * (1 - k))), 1)
            rows.append(row)
        if rows:
            cr["seam_pairs"] = len(rows)
            cr["seam_nominal_abs_max_ps"] = max(abs(r["nominal_ps"]) for r in rows)
            for k in OCV:
                key = f"ocv{int(k * 100)}_ps"
                v = sorted(r[key] for r in rows)
                cr[f"seam_{key}_max"] = v[-1]
                cr[f"seam_{key}_p90"] = v[int(0.9 * (len(v) - 1))]
                cr[f"seam_{key}_over80"] = sum(1 for x in v if x > 80.0)
            cr["all_seams"] = rows
            cr["worst_seams"] = sorted(rows, key=lambda r: -r[f"ocv{int(OCV[-1] * 100)}_ps"])[:15]
            cr["worst_nominal"] = sorted(rows, key=lambda r: -abs(r["nominal_ps"]))[:10]
        log = d / "clock" / f"ctree_{corner}.log"
        if log.is_file():
            cr.update(parse_time_v(log.read_text(errors="replace")))
        res["corners"][corner] = cr
        # die_sta spine file: per tap offset = arrival - min arrival
        mn = ins[0]
        br = dict(model="trial-htree", corner=corner, parts={})
        for t in taps:
            if t["port"] in tarr:
                br["parts"].setdefault(t["part"], dict(taps={}))["taps"][t["tap"]] = dict(
                    offset_ps=round(tarr[t["port"]] - mn, 2), arrival_ps=round(tarr[t["port"]], 2))
        (d / "sta" / f"spine_{corner}.json").write_text(json.dumps(br) + "\n")
    return res


def psm_report(d):
    log = d / "psm" / "psm.log"
    r = {}
    if not log.is_file():
        return r
    txt = log.read_text(errors="replace")
    r.update(parse_time_v(txt))
    r["marks_s"] = {k: int(v) for k, v in re.findall(r"OT_T (\w+) (\d+)", txt)}
    for k, pat in (("worst_ir_drop_mv", r"Worstcase IR drop\s*:\s*([\d.e+-]+)\s*(\w*V)"),
                   ("avg_ir_drop_mv", r"Average IR drop\s*:\s*([\d.e+-]+)\s*(\w*V)"),
                   ("worst_voltage", r"Worstcase voltage\s*:\s*([\d.e+-]+)\s*(\w*V)"),
                   ("avg_voltage", r"Average voltage\s*:\s*([\d.e+-]+)\s*(\w*V)")):
        m = re.findall(pat, txt)
        if m:
            v, u = m[-1]
            f = dict(V=1.0, mV=1e-3, uV=1e-6).get(u, 1.0)
            r[k] = round(float(v) * f * (1e3 if k.endswith("_mv") else 1.0), 3)
    r["status"] = "OK" if "OT_PSM_OK" in txt else ("FAIL" if "OT_PSM_FAIL" in txt else "NOT RUN")
    r["pg_check"] = re.findall(r"OT_PG_CHECK_(OK|FAIL) (\w+)", txt)
    r["errors"] = sorted(set(re.findall(r"\[ERROR ([A-Z]+-\d+)\]", txt)))
    return r


def cmd_report(a):
    d = Path(a.dir)
    kit = json.loads((d / "kit.json").read_text())
    plan_path = Path(kit["plan"] if Path(kit["plan"]).is_file() else a.plan)
    P = S.Plan(S.load(plan_path), plan_path)
    res = dict(kit=kit)
    if (d / "grt" / "grt.log").is_file():
        res["grt"] = grt_report(d, P)
    if (d / "clock" / "tree.json").is_file():
        res["clock"] = clock_report(d, P)
    res["psm"] = psm_report(d)
    for c in ("SS", "FF", "TT"):
        f = d / "sta" / f"run_{c}" / "die_sta.json"
        if f.is_file():
            res.setdefault("sta", {})[c] = json.loads(f.read_text())
    (d / "trial.json").write_text(json.dumps(res, indent=1) + "\n")
    return res


# ---------------------------------------------------------------------------------------------------------- renders
def _part_patches(ax, P, alpha=0.25, edge="0.6", label=False):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    types = sorted(P.types)
    cmap = plt.get_cmap("tab20")
    col = {t: cmap(i % 20) for i, t in enumerate(types)}
    for n, p in P.parts.items():
        x0, y0, x1, y1 = P.rect(n)
        ax.add_patch(Rectangle((x0 / 1000, y0 / 1000), (x1 - x0) / 1000, (y1 - y0) / 1000, facecolor=col[p["type"]],
                               alpha=alpha, edgecolor=edge, lw=0.3))
        if label:
            ax.text((x0 + x1) / 2000, (y0 + y1) / 2000, n, fontsize=2.5, ha="center", va="center")


def core_rects_die(P):
    """[(layer_top, x0, y0, x1, y1)] every planned hard core in die coordinates."""
    out = []
    for n, p in P.parts.items():
        for x0, y0, x1, y1, tl, _, _ in core_obs(P.types[p["type"]]):
            a = P.to_die(n, (x0, y0))
            b = P.to_die(n, (x1, y1))
            out.append((tl, min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))
    return out


def guide_maps(P, guide, win_um=27.0, adjust=None):
    """per-window routing utilisation from the GRT guides: demand (track x gcell) / capacity (tracks across a gcell
    x (1 - layer adjustment) minus planned hard-core OBS on M4.. and die PG on M8/M9).  -> {layer: 2D array}, meta"""
    import numpy as np
    dbu = 1000.0
    nx, ny = int(math.ceil(P.W / win_um)), int(math.ceil(P.H / win_um))
    dem = {L: np.zeros((ny, nx)) for L in ("M4", "M5", "M6", "M7", "M8", "M9")}
    gc = None
    nets = 0
    with open(guide) as f:
        for ln in f:
            x = ln.split()
            if len(x) == 5:
                L = x[4]
                if L not in dem:
                    continue
                x0, y0, x1, y1 = (int(v) / dbu for v in x[:4])
                if gc is None:
                    gc = min(x1 - x0, y1 - y0)
                hdir = P.layers[L]["dir"] == "H"
                if hdir:
                    a, b, c = x0, x1, (y0 + y1) / 2
                    if b - a <= gc * 1.01:
                        continue        # via-only box (pin access)
                    r = min(int(c / win_um), ny - 1)
                    i0, i1 = int(a / win_um), min(int((b - 1e-6) / win_um), nx - 1)
                    for i in range(i0, i1 + 1):
                        ov = min(b, (i + 1) * win_um) - max(a, i * win_um)
                        dem[L][r, i] += ov / gc
                else:
                    a, b, c = y0, y1, (x0 + x1) / 2
                    if b - a <= gc * 1.01:
                        continue
                    col = min(int(c / win_um), nx - 1)
                    i0, i1 = int(a / win_um), min(int((b - 1e-6) / win_um), ny - 1)
                    for i in range(i0, i1 + 1):
                        ov = min(b, (i + 1) * win_um) - max(a, i * win_um)
                        dem[L][i, col] += ov / gc
            elif len(x) == 1 and x[0] not in "()":
                nets += 1
    gc = gc or 2.7
    gpw = (win_um / gc) ** 2                       # gcells per window
    block = {L: np.zeros((ny, nx)) for L in dem}
    for tl, x0, y0, x1, y1 in core_rects_die(P):
        for L in dem:
            if int(L[1:]) > int(tl[1:]):
                continue
            i0, i1 = int(x0 / win_um), min(int(x1 / win_um), nx - 1)
            j0, j1 = int(y0 / win_um), min(int(y1 / win_um), ny - 1)
            for j in range(j0, j1 + 1):
                for i in range(i0, i1 + 1):
                    ov = max(0.0, min(x1, (i + 1) * win_um) - max(x0, i * win_um)) * \
                         max(0.0, min(y1, (j + 1) * win_um) - max(y0, j * win_um))
                    block[L][j, i] += ov / win_um ** 2
    util = {}
    pgf = 2 * 0.48 / 8.64
    for L in dem:
        tr = gc / P.layers[L]["pitch_um"] * (1 - (adjust or {}).get(L, 0.0))
        free = np.clip(1 - block[L], 0, 1) * (1 - (pgf if L in ("M8", "M9") else 0.0))
        cap = tr * gpw * free
        with np.errstate(divide="ignore", invalid="ignore"):
            # windows mostly covered by hard-core OBS (< 25 % free) are left out: their gcell-edge demand vs a
            # sliver of capacity is a window-quantisation artefact (GRT itself routes per gcell)
            u = np.where(free >= 0.25, dem[L] / np.maximum(cap, 1e-9), 0.0)
        util[L] = u
    return util, dict(win_um=win_um, gcell_um=gc, nets=nets, nx=nx, ny=ny)


def render_all(d, P, plan_path):
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from matplotlib.collections import LineCollection
    d = Path(d)
    rd = d / "render"
    rd.mkdir(exist_ok=True)
    kit = json.loads((d / "kit.json").read_text())
    W, H = P.W / 1000, P.H / 1000
    figw = 16
    figh = figw * H / W + 1.2
    out = {}
    # (1) floorplan: types, hard cores, die IO windows, ft lane bundles (in-window -> out-window, width ~ bits)
    fig, ax = plt.subplots(figsize=(figw, figh), dpi=150)
    _part_patches(ax, P, label=True)
    for tl, x0, y0, x1, y1 in core_rects_die(P):
        ax.add_patch(Rectangle((x0 / 1000, y0 / 1000), (x1 - x0) / 1000, (y1 - y0) / 1000, facecolor="0.35",
                               edgecolor="none", alpha=0.6))
    for w in kit.get("die_io", []):
        x0, y0, x1, y1 = w["rect_um"]
        ax.add_patch(Rectangle((x0 / 1000, y0 / 1000), (x1 - x0) / 1000, (y1 - y0) / 1000, fill=False,
                               edgecolor="red" if w.get("host") else "magenta", lw=1.2, ls="--"))
        ax.text(x0 / 1000, y1 / 1000, w["name"].replace("io_", "").replace("_u_phy", ""), fontsize=4, color="m")
    segs, lw = [], []
    # Pin expansion is per type, not per instance or feedthrough slot.  QC
    # repeats a type's wide pin table many times; expanding it inside this
    # loop made the required visual review take minutes before its first PNG.
    ft_pins_by_type = {}
    for n, p in P.parts.items():
        tn = p["type"]
        if tn not in ft_pins_by_type:
            wanted = {s["name"] + suffix
                      for s in P.types[tn].get("ft_slots", []) or []
                      for suffix in ("_i", "_o")}
            by_name = collections.defaultdict(list)
            if wanted:
                for q in gen_phys.type_pins(P, tn):
                    if q[0] in wanted:
                        by_name[q[0]].append(q)
            ft_pins_by_type[tn] = by_name
        for s in P.types[p["type"]].get("ft_slots", []) or []:
            pins = (ft_pins_by_type[tn][s["name"] + "_i"]
                    + ft_pins_by_type[tn][s["name"] + "_o"])
            if not pins:
                continue
            ins = [P.to_die(n, (q[3], q[4])) for q in pins if q[0].endswith("_i")]
            ous = [P.to_die(n, (q[3], q[4])) for q in pins if q[0].endswith("_o")]
            if ins and ous:
                a = (sum(v[0] for v in ins) / len(ins) / 1000, sum(v[1] for v in ins) / len(ins) / 1000)
                b = (sum(v[0] for v in ous) / len(ous) / 1000, sum(v[1] for v in ous) / len(ous) / 1000)
                segs.append([a, b])
                lw.append(0.3 + 2.5 * min(1.0, s["width"] / 2000))
    ax.add_collection(LineCollection(segs, linewidths=lw, colors="tab:blue", alpha=0.7))
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect("equal")
    ax.set_title(f"{P.name} trial die: {len(P.parts)} partitions / {len(P.types)} types, hard cores (grey), "
                 f"die IO windows (magenta, red = host), ft slot bundles (blue, width ~ bits)  [mm]", fontsize=9)
    fig.tight_layout(); fig.savefig(rd / "floorplan_ft.png"); plt.close(fig)
    out["floorplan_ft"] = str(rd / "floorplan_ft.png")
    # (2) clock tree: legs by level, taps by SS arrival, seam pairs over 80 ps (3% OCV) in red
    tf = d / "clock" / "tree.json"
    if tf.is_file():
        tree = json.loads(tf.read_text())
        nodes = {int(k): v for k, v in tree["nodes"].items()}
        fig, ax = plt.subplots(figsize=(figw, figh), dpi=150)
        _part_patches(ax, P, alpha=0.12)
        segs, cols = [], []
        cm = plt.get_cmap("viridis")
        mx = max(n["level"] for n in nodes.values()) or 1
        for i, n in nodes.items():
            if n["parent"] is not None:
                p = nodes[n["parent"]]
                segs.append([(p["x"] / 1000, p["y"] / 1000), (n["x"] / 1000, n["y"] / 1000)])
                cols.append(cm(n["level"] / mx))
        ax.add_collection(LineCollection(segs, colors=cols, linewidths=0.8))
        arr = {}
        af = d / "clock" / "arr_SS.txt"
        if af.is_file():
            for ln in af.read_text().splitlines():
                x = ln.split()
                if x and x[0] == "T":
                    arr[x[1]] = float(x[2])
        xs = [t["xy"][0] / 1000 for t in tree["taps"]]
        ys = [t["xy"][1] / 1000 for t in tree["taps"]]
        cs = [arr.get(t["port"], float("nan")) for t in tree["taps"]]
        sc = ax.scatter(xs, ys, c=cs, s=3, cmap="plasma")
        fig.colorbar(sc, ax=ax, fraction=0.025, label="SS tap arrival (ps)")
        cr = None
        tj = d / "trial.json"
        if tj.is_file():
            cr = json.loads(tj.read_text()).get("clock", {}).get("corners", {}).get("SS")
        if cr is None:
            try:
                cr = clock_report(d, P)["corners"].get("SS")
            except Exception:
                cr = None
        tap_xy = {f"{t['part']}/{t['tap']}": t["xy"] for t in tree["taps"]}
        if cr:
            bad = [r for r in cr.get("all_seams", cr.get("worst_seams", [])) if r.get("ocv3_ps", 0) > 80]
            for r in bad:
                a, b = tap_xy[r["launch"]], tap_xy[r["capture"]]
                ax.plot([a[0] / 1000, b[0] / 1000], [a[1] / 1000, b[1] / 1000], color="red", lw=1.5)
        ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect("equal")
        ax.set_title(f"{P.name} die clock H-tree ({tree['meta']['taps']} taps, {tree['meta']['repeaters']} repeaters, "
                     f"leaf {tree['meta']['leaf_um']:g} um); red = seam tap pairs > 80 ps skew at 3% OCV  [mm]", fontsize=9)
        fig.tight_layout(); fig.savefig(rd / "clock_tree.png"); plt.close(fig)
        out["clock_tree"] = str(rd / "clock_tree.png")
    # (3) congestion from the GRT guides
    gf = d / "grt" / "route.guide"
    if gf.is_file():
        adj = kit["grt"]["adjust"]
        util, gm = guide_maps(P, gf, adjust=adj)
        np.savez_compressed(rd / "congestion.npz", **util)
        fig, axs = plt.subplots(1, 2, figsize=(figw, figh / 2 + 0.6), dpi=150)
        for ax, Ls, name in ((axs[0], ("M4", "M5", "M6", "M7"), "M4-M7 (ft share 25%)"),
                             (axs[1], ("M8", "M9"), "M8/M9 (60% of PG-free)")):
            m = np.max(np.stack([util[L] for L in Ls]), axis=0)
            im = ax.imshow(m, origin="lower", extent=(0, W, 0, H), cmap="inferno", vmin=0, vmax=1.2)
            _part_patches(ax, P, alpha=0.0, edge="0.5")
            ax.set_title(f"{name}: max window utilisation (win {gm['win_um']:g} um), peak {m.max():.2f}", fontsize=8)
            fig.colorbar(im, ax=ax, fraction=0.03)
        fig.tight_layout(); fig.savefig(rd / "congestion.png"); plt.close(fig)
        out["congestion"] = str(rd / "congestion.png")
        stats = {}
        for L, u in util.items():
            flat = u[u > 0]
            j, i = np.unravel_index(np.argmax(u), u.shape)
            stats[L] = dict(peak=round(float(u.max()), 3), p99=round(float(np.percentile(flat, 99)), 3) if flat.size else 0,
                            windows_over_1=int((u > 1.0).sum()), windows_over_0p8=int((u > 0.8).sum()),
                            peak_xy_um=[round((i + 0.5) * gm["win_um"], 1), round((j + 0.5) * gm["win_um"], 1)],
                            peak_part=next((n for n in P.parts if P.rect(n)[0] <= (i + .5) * gm["win_um"] < P.rect(n)[2]
                                            and P.rect(n)[1] <= (j + .5) * gm["win_um"] < P.rect(n)[3]), None))
        # worst windows overall (any layer)
        allw = []
        for L, u in util.items():
            idx = np.argsort(u, axis=None)[-12:]
            for k in idx:
                j, i = np.unravel_index(k, u.shape)
                x, y = (i + 0.5) * gm["win_um"], (j + 0.5) * gm["win_um"]
                allw.append(dict(layer=L, util=round(float(u[j, i]), 3), xy_um=[round(x, 1), round(y, 1)],
                                 part=next((n for n in P.parts if P.rect(n)[0] <= x < P.rect(n)[2] and P.rect(n)[1] <= y < P.rect(n)[3]), None)))
        allw.sort(key=lambda r: -r["util"])
        (rd / "congestion.json").write_text(json.dumps(dict(meta=gm, layers=stats, worst=allw[:30]), indent=1) + "\n")
    # (4) IR map
    vf = d / "psm" / "ir_VDD.csv"
    if vf.is_file():
        xs, ys, vs = [], [], []
        for ln in vf.read_text().splitlines()[1:]:
            x = ln.replace(",", " ").split()
            try:
                xs.append(float(x[0])); ys.append(float(x[1])); vs.append(float(x[-1]))
            except (ValueError, IndexError):
                continue
        if vs:
            xs, ys, vs = np.array(xs), np.array(ys), np.array(vs)
            if xs.max() > P.W * 2:        # dbu
                xs, ys = xs / 1000.0, ys / 1000.0
            vdd = float(vs.max()) if vs.max() < 1.5 else 0.7
            nb = 400
            gx = np.clip((xs / P.W * nb).astype(int), 0, nb - 1)
            gy = np.clip((ys / P.H * int(nb * H / W)).astype(int), 0, int(nb * H / W) - 1)
            m = np.full((int(nb * H / W), nb), np.nan)
            drop = (0.7 - vs) * 1000.0
            for a, b, v in zip(gy, gx, drop):
                if np.isnan(m[a, b]) or v > m[a, b]:
                    m[a, b] = v
            fig, ax = plt.subplots(figsize=(figw, figh), dpi=150)
            im = ax.imshow(m, origin="lower", extent=(0, W, 0, H), cmap="magma_r")
            _part_patches(ax, P, alpha=0.0, edge="0.6")
            for w in kit.get("die_io", []):
                x0, y0, x1, y1 = w["rect_um"]
                ax.add_patch(Rectangle((x0 / 1000, y0 / 1000), (x1 - x0) / 1000, (y1 - y0) / 1000, fill=False,
                                       edgecolor="cyan", lw=1.0, ls="--"))
            fig.colorbar(im, ax=ax, fraction=0.025, label="VDD IR drop (mV)")
            ax.set_title(f"{P.name} VDD IR drop (PDNSim, {kit['psm']['density_w_mm2']} W/mm2 uniform = "
                         f"{kit['psm']['total_w']} W, C4 150 um bumps outside IO windows), worst {np.nanmax(m):.1f} mV",
                         fontsize=9)
            fig.tight_layout(); fig.savefig(rd / "ir_vdd.png"); plt.close(fig)
            out["ir"] = str(rd / "ir_vdd.png")
    return out


def load_tap_pad(path):
    """Retain explicit sibling sites from the existing {pad: counts} CLI file."""
    raw = json.loads(Path(path).read_text())
    if "pad" in raw:
        return dict(raw["pad"], **({"sites": raw["sites"]} if "sites" in raw else {}),
                    **({"cell": raw["cell"]} if raw.get("cell", "buf") != "buf" else {}))
    return raw


def strap_sidecar_gate(a):
    """STRAP-AGREE (COORD 12-22, 'solve and netlist from different sources' must not pass silently): a kit that takes
    die-owned START cells (--die-cells) of a count-aligned plan needs --solve-sidecar and --top-straps, and
    strap_sidecar_agree must find every instance and cycle equal; rc 1 of the check = the kit stops.  --strap-check-waive
    REASON is the only way around and is recorded in kit.json."""
    if not a.die_cells:
        return {}
    plan = json.loads(Path(a.plan).read_text())
    if plan.get("clock", {}).get("landing_network", {}).get("data_cycles_per_crossing") != "count_aligned":
        return {}
    if a.strap_check_waive:
        return {"record": dict(status="WAIVED", reason=a.strap_check_waive)}
    if not (a.solve_sidecar and a.top_straps):
        return {"stop": "--die-cells on a count-aligned plan needs --solve-sidecar and --top-straps (or --strap-check-waive REASON)"}
    import strap_sidecar_agree
    import hashlib
    r = strap_sidecar_agree.check(json.loads(Path(a.solve_sidecar).read_text()), plan, json.loads(Path(a.top_straps).read_text()),
                                  hashlib.sha256(Path(a.solve_sidecar).read_bytes()).hexdigest())
    rec = dict(status="PASS" if not (r["instance_diffs"] or r["cycle_diffs"] or r["sidecar_record"] == "MISMATCH") else "FAIL",
               sidecar=str(a.solve_sidecar), sidecar_record=r["sidecar_record"], recorded_sidecar=r["recorded_sidecar"],
               top=str(a.top_straps), instances=r["instances"], ports=r["ports"],
               instance_diffs=len(r["instance_diffs"]), cycle_diffs=len(r["cycle_diffs"]))
    if rec["status"] != "PASS":
        return {"stop": (f"{rec['instance_diffs']} strap instances and {rec['cycle_diffs']} cycle rows differ between the solve "
                         f"sidecar and the bound top (first: {(r['instance_diffs'] or r['cycle_diffs'])[0]})") if (r['instance_diffs'] or r['cycle_diffs'])
                else f"the bound top records sidecar {r['recorded_sidecar']} but the solve sidecar {a.solve_sidecar} has another sha256", "record": rec}
    return {"record": rec}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("kit")
    k.add_argument("plan")
    k.add_argument("--out", required=True)
    k.add_argument("--views")
    k.add_argument("--require-views", metavar="LIST", help="comma list of types, @FILE (one type per line) or `all` (every type the plan marks closed: "
                   "clock.view_taps / signed_parent_source): each must use its closed view (file views/<type>/<module>.lef, SIZE equal to the plan "
                   "outline, database.sha256 next to it) or the kit STOPS naming the type and reason; recorded in kit.json meta.require_views")
    k.add_argument("--abstract-tally", metavar="TSV", default=os.environ.get("OT_ABSTRACT_TALLY"),
                   help="STAGE1-TALLY.tsv: every abstract under --views must name its counted db sha256 (header line 1) equal to col 9 "
                        "(abstract_sha_gate.py); default env OT_ABSTRACT_TALLY")
    k.add_argument("--abstract-die", metavar="DIE", help="tally die column (QC, HEAD, S81, KV) for --abstract-tally")
    k.add_argument("--do-not-count", action="store_true",
                   help="TRIAL ONLY: the abstract-sha gate reports but does not stop; the kit is private, DO NOT COUNT")
    k.add_argument("--allow-no-view-taps", action="append", default=[], metavar="TYPE", help="trial waiver: this closed type keeps plan-generated taps; recorded in kit.json meta")
    k.add_argument("--block-metal", metavar="DIR",
                   help="ABSOBS: block_metal.py maps <type>.bm.json.gz of the blocks' routed views; every mapped type's "
                        "abstract gets OBS for its real M4-M9 metal, and the abstract-truth gate checks the final LEFs")
    k.add_argument("--block-metal-gate", choices=("fail", "report"), default="fail",
                   help="what a gate FAIL (uncovered real metal) does when maps are given or required (default: fail)")
    k.add_argument("--block-metal-m3-residue", action="store_true",
                   help="also write the real M3 (check-only layer) that the abstract's own OBS leaves uncovered, so the gate's M3 check passes by construction")
    k.add_argument("--block-metal-require", action="store_true", help="a placed type without a map fails the gate")
    k.add_argument("--view-pins", help="view_pin_gate.py dumps DIR/<type>.pins.json of the databases the closed views claim: the view's M4-M9 signal pin "
                                       "rectangles must equal the db's (else the kit stops); without it the gate is UNVERIFIED in kit.json")
    k.add_argument("--view-pins-require", action="store_true", help="a closed view without a pin dump stops the kit")
    k.add_argument("--allow-view-pin-mismatch", action="append", default=[], metavar="TYPE",
                   help="waiver: this closed type's view may differ from its database; named in kit.json view_pins")
    k.add_argument("--block-metal-merge-nm", type=int, help="coarser OBS: close along-track gaps up to this length")
    k.add_argument("--plan-root", action="append", default=[],
                   help="extra folder (repeatable) for plan-relative inputs (core pins_file, native_domains census files): "
                        "looked up after the plan's own folder, before the tree root (plan_inputs.py; HEAD-CROSSING-1119)")
    k.add_argument("--leaf-um", type=float, default=600.0)
    k.add_argument("--rep-um", type=float, default=450.0)
    k.add_argument("--band-share-form", choices=BAND_SHARE_FORMS, default=BAND_SHARE_FORM,
                   help="die_ft_bands share in the die GRT: stripe (one obstruction per gcell strip, default), merge "
                        "(exact union of collinear stripes), region (per-region capacity adjustment); DIE-PROTO-1 11-12")
    k.add_argument("--htree-full-depth", action="store_true",
                   help="opt-in: bisect single-tap regions to --leaf-um (equal-depth leaves; FALLBACK-HEAD one-entry plans)")
    k.add_argument("--tree-site-legal", action="store_true",
                   help="opt-in: site every tree buffer/repeater in a partition, off hard cores and PHY domains (12.2a1)")
    k.add_argument("--tree-site-slide", action="store_true",
                   help="opt-in: like --tree-site-legal, but each buffer slides back along its own incoming leg "
                        "(root->entry Manhattan lengths unchanged = equal length kept by construction)")
    k.add_argument("--feed", help="link_fishbone: region feed tree JSON (tools/die_plan/locality.py score()['feed'])")
    k.add_argument("--tree-form", choices=("htree", "spine_fishbone", "link_fishbone", "link_htree"), default="htree",
                   help="die clock topology: htree (default) or spine_fishbone (LAND-HEAD-3 opt-in: 1-D DME spine + per-row "
                        "fishbone ribs, low insertion so landed pairs split late); link_fishbone / link_htree (DIE-KV-2/3 opt-in: "
                        "region clocks fed along the locality feed tree --feed; fishbone or balanced H-tree (--leaf-um) inside "
                        "each --region-trees region)")
    k.add_argument("--tree-opt", action="append", default=[], metavar="K=V",
                   help="spine_fishbone options: matched=1 (phase-matched rib heads, station rows as 1-D DME; LAND-HEAD-3 model: worse), col_um, merge_um")
    k.add_argument("--region-trees", help="fallback regions.json (part_region): die reference tree to one root per "
                   "region + equal-depth local tree per region (FALLBACK-S81-2, opt-in)")
    k.add_argument("--slice-spine", action="store_true",
                   help="QC-SLICECLK-3 opt-in (needs --region-trees): one shared horizontal top spine + per-region "
                        "trees whose y levels sit on the region's full-height legal column, an equal leg per strip, "
                        "local bisection; illegal nodes move to the legal site that changes root->kid lengths least "
                        "(never a blind slide along a split axis)")
    k.add_argument("--spine-top-leaf-um", type=float, default=50.0,
                   help="top-spine 1-D bisection leaf (um): nominal top imbalance <= half of it")
    k.add_argument("--slice-rows", help="with --slice-spine: qc_slice_clock_rows/1 reservation (INFRA-FIRST-QC-R35): "
                   "column x and top spine row come from the plan reservation")
    k.add_argument("--rep-reach-max", type=float, default=None, metavar="UM",
                   help="CLK-TOOL-4 opt-in: a leg without a plan-given snake (global FEED and plain region legs) whose "
                        "snapped repeater chain leaves a span > UM is re-placed on its own path, else on a reach "
                        "detour, with the fewest repeaters keeping every span <= UM (inv2 parity kept); the kit FAILS "
                        "if neither exists; nodes[].reach_fix + meta.reach_fix record added stages/wire. Default off")
    k.add_argument("--rep-reach-no-balance", action="store_true",
                   help="with --rep-reach-max: do NOT pad the other branches for the added reach-fix delay "
                        "(geometry diagnosis only; the default balances so relative arrivals stay as built)")
    k.add_argument("--rep-reach-report", default=None, metavar="FILE",
                   help="with --rep-reach-max: do not stop at the first leg without a legal placement within reach; "
                        "append each one to FILE (JSON lines) and keep its default chain. Default off = fail closed")
    k.add_argument("--bay-map-waiver", default=None, metavar="FILE",
                   help="with --bay-maps: placed types (one per line or a JSON list) allowed to run without a bay map although the tally counts a db for them")
    k.add_argument("--bay-maps", default=None, metavar="DIR",
                   help="CLKBAY opt-in: ot_clock_bay_map/1 files (clock_free_bays.py): in a mapped partition type a die clock "
                        "cell sits only on a free bay of that routed view, one per bay per instance, reach evaluated on the "
                        "chosen site; types without a map unchanged")
    k.add_argument("--bay-openings", action="store_true",
                   help="CLKBAY opt-in (with --bay-maps): open each mapped type's abstract at the bays its die clock cells use, "
                        "only what the map proves free (M1/M2 body, two via columns above), then add --block-metal; writes "
                        "bay_openings.json (rectangle counts, bay access in the final abstract)")
    k.add_argument("--bay-halo", action="store_true",
                   help="with --bay-openings: grow the via-column openings M3..M14 by the layer spacing (clock_bay_openings."
                        "SPACING_HALO_NM, wide-metal values) and choose only columns whose halo holds no real block metal "
                        "(--block-metal); bay_openings.json records halo_nm.  Off: openings byte-identical to before")
    k.add_argument("--extra-taps", metavar="TSV",
                   help="CLKBAY: die-owned clock taps (tap_port t_<id>__<pin>, x_um, y_um, flops) as ordinary tree taps of the "
                        "region of the nearest block tap; tree.json marks them die_owned")
    k.add_argument("--extra-taps-mode", choices=("late", "solve"), default="late",
                   help="CLKBAY: late (default) = die-owned taps never take part in the region tree solve; they hang afterwards "
                        "from the nearest leaf node of their region within the reach guard.  solve = ordinary sinks (old)")
    k.add_argument("--die-cells", metavar="JSON",
                   help="CLKBAY: die-owned flop rectangles (START stage manifest): no die clock cell overlaps them")
    k.add_argument("--start-gl", metavar="DIR",
                   help="REAL START cells (tools/die_plan/start_gl.py): DIR = the e3b real_start directory (MANIFEST.sha256 verified; its start_stages.json must be the --die-cells file); the kit gets "
                        "start_gl/ (netlist + place_inst for mk_combo_kv OT_START_GL).  Refused when a cell has no room or the root cells have no rectangle.  Without it nothing changes")
    k.add_argument("--start-root-rects", metavar="JSON", help="--start-gl: rectangles of the root counter's cells ([[name,x0,y0,x1,y1],...] um); without it a root cell has no place and the build is refused")
    k.add_argument("--solve-sidecar", metavar="JSON",
                   help="STRAP-AGREE (kit with --die-cells of a count-aligned plan, required): the sidecar the START solve read; "
                        "its per-instance count straps and cycles must equal --top-straps and the plan, else the kit stops")
    k.add_argument("--top-straps", metavar="JSON", help="STRAP-AGREE: the bound top's gen_clock_landings.json (count_straps.instances)")
    k.add_argument("--strap-check-waive", metavar="REASON",
                   help="STRAP-AGREE: skip the check; the REASON is written to kit.json strap_sidecar_check (no silent skip)")
    k.add_argument("--die-cell-bays", metavar="DIR",
                   help="CLKBAY (with --die-cells and --bay-openings): flop-sized bay maps; the abstracts open at those cells "
                        "too (cells off a bay are listed in bay_openings.json)")
    k.add_argument("--bay-dme", action="store_true",
                   help="CLKBAY opt-in (with --bay-maps): the tree builder treats a mapped block point as a clock site only "
                        "when a bay is by it, so merge points / repeaters are balanced where they will be placed")
    k.add_argument("--bay-cell-secs", type=float, default=None, metavar="SECS",
                   help="CLKBAY opt-in (DIE-QC2 12-23, PR-REVIEW-4 on #828): per-cell time budget of the bay legaliser; a cell that spends it "
                        "is listed with reason 'time' and the build fails with the whole list.  Default off (no budget, as before)")
    k.add_argument("--bay-level-skew-um", type=float, default=None, metavar="UM",
                   help="CLKBAY opt-in: after the bay legaliser, the root-to-node wire length of each node is compared with the length "
                        "before it; nodes of one level that changed by more than UM relative to each other fail the kit.  The per-level "
                        "spread is always reported (BAY_CTX report level_skew); default only reports")
    k.add_argument("--bay-reuse-um", type=float, default=0.0, metavar="UM",
                   help="CLKBAY: a cell first takes a bay another instance of its type already uses within UM (bounds the "
                        "union of bays, hence abstract rectangles and the view update)")
    k.add_argument("--clock-row-sites", action=argparse.BooleanOptionalAction, default=None,
                   help="every die clock cell inside an unmapped partition sits on the block's site / row grid (matching rail "
                        "polarity), so clock.reserved_sites_um windows hold it.  Default ON for a built tree (a HEAD kit is "
                        "cell-for-cell identical with and without it; KV / QC trees are off the block grid without it), off "
                        "for a stamped tree (--tree-json); --no-clock-row-sites replays an older tree")
    k.add_argument("--rep-actual-max", type=float, default=None, metavar="UM",
                   help="opt-in: reject actual cell-to-cell and final-tap Manhattan hops over UM after legal snapping; "
                        "write actual_reach.json, default off; re-run clock_reach.py after any later clock overlay")
    k.add_argument("--clock-rc", default="ndr", choices=["ndr", "1x"],
                   help="die clock model wire RC: ndr = 2W2S assumption (R/2, Cx1.1; legacy default); 1x = ASAP7 M8/M9 "
                        "setRC as the die clock is routed (no NDR) (DIE-QC-3 opt-in)")
    k.add_argument("--slice-balance", action="store_true",
                   help="DIE-QC-3 opt-in (with --slice-spine): after the site pass, re-place the region-tree nodes as "
                        "zero-skew (Manhattan) merge points on legal sites (balance_legalize), column nodes along their column")
    k.add_argument("--region-dme", nargs="?", const=True, default=False, choices=[True, "priced", "delay"],
                   type=lambda v: v if v in ("priced", "delay") else v,
                   help="DIE-QC-3 opt-in (with --slice-spine): each region tree is a legal-site DME tree (per partition: "
                        "binary cuts of its taps; above: cuts of the partition roots), fed from the region's spine "
                        "entry; every merge point is chosen legal and zero-skew, so the site pass moves nothing; '--region-dme "
                        "priced' also prices the netlist's legal detours of legs over cores (merge_point_routed); '--region-dme delay' balances "
                        "stage-priced leg delay (leg_ps: a short leg still costs a stage) instead of length")
    k.add_argument("--region-dme-only", help="DIE-QC-4 opt-in (with --tree-form link_htree --tree-site-slide --region-dme): "
                   "comma list of regions that get the legal-site DME tree; every other region keeps the balanced "
                   "link_htree (balance_legalize).  Per-region fallback: DME only where the H-tree is worse")
    k.add_argument("--region-dme-early", type=float, default=None, metavar="RATIO",
                   help="DIE-QC-8 opt-in (with --region-dme delay; 12.3 v5.0 macro insertion-delay balancing): every early "
                        "core tap (clk_c<k>, early = core insertion - common latency, TT) in a DME region hangs from the "
                        "upper DME node whose subtree delay matches early/RATIO + its leg (RATIO = measured/model ps of "
                        "the routed clock, e.g. 1.548 from QC trial4), so it arrives early by construction; no pads. "
                        "Default: core taps are ordinary DME sinks")
    k.add_argument("--region-dme-early-ff", type=float, default=None, metavar="RATIO_FF",
                   help="DIE-QC-9 opt-in (with --region-dme-early): corner-averaged early hang target = mean of "
                        "early_TT/RATIO and early_FF/RATIO_FF (model ps), e.g. 1.293 from QC trial6 FF")
    k.add_argument("--cell-paths", action="store_true",
                   help="DIE-S81-15 opt-in: tree.json taps carry physical cell paths (driver/path/stages, as with "
                        "--tap-pad) so trial_tap_arrivals exports every leg repeater as a tree-path node; the start "
                        "tree (count_align_plan --start-retime-up) can then retime at the existing repeaters. "
                        "Netlist, placement and timing unchanged; default off = byte-identical tree.json")
    k.add_argument("--region-dme-early-mode", choices=("hang", "merge"), default="hang",
                   help="DIE-S81-14 opt-in (with --region-dme-early): 'merge' = the declared early (model ps) is a DME "
                        "sink delay, so bottom-up zero-skew merges deliver the core tap early (binary, no upper-node hang "
                        "legs / star nodes); default 'hang' = DIE-QC-8 hang from an upper node")
    k.add_argument("--region-dme-stage-cal", default=None, metavar="FILE",
                   help="DIE-QC-21 opt-in (with --region-dme delay): JSON {leg: [d0, k1, k2, kf], tap: [k1, k2]} stage model "
                        "fitted on routed legs of the clock cell (TT ps); replaces the BUFx24 1x-ladder STAGE_1X_TT in the "
                        "DME delay model and adds kf at every binary merge node (two-leg load). --region-dme-early RATIOs "
                        "are then measured/calibrated-model (about 1.0 TT). Default: uncalibrated model")
    k.add_argument("--abstract-cache", default=None, metavar="DIR",
                   help="take over finished per-type abstracts and bay-opening results by input hash (view bytes, maps, windows, "
                        "used bays, tool sha); a miss computes and stores them; same output bytes as without")
    k.add_argument("--kit-workers", type=int, default=1, metavar="N",
                   help="DIE-PROTO-1: per-type abstracts + STA stand-ins in N fork workers (identical output)")
    k.add_argument("--region-dme-workers", type=int, default=1, metavar="N",
                   help="DIE-QC-20 opt-in: compute the region DME trees in N fork workers (same trees, attached in the "
                        "same order; default 1 = serial)")
    k.add_argument("--region-dme-sink-offsets", default=None, metavar="FILE",
                   help="DIE-CORETAP-1119 opt-in (with --region-dme delay --region-dme-early-mode merge): JSON per-port core "
                        "tap offsets {t_<part>__<port> | <part>/<port>: ps TT (+ early, - late)} as DME sink delays, in "
                        "place of the plan-derived early of every core tap (divided by --region-dme-early RATIO, default 1)")
    k.add_argument("--region-dme-early-merge-only", default=None, metavar="REGIONS",
                   help="DIE-QC-19 opt-in (with --region-dme-early): comma list of regions that use early mode 'merge' "
                        "(core sink delay = declared early, so the region tree is rooted at the core entry and the glue "
                        "joins there); other regions keep --region-dme-early-mode. Default: none")
    k.add_argument("--region-dme-physical-topk", type=int, default=None, metavar="K",
                   help="HBM-CLKLOC-1 opt-in (with --region-dme-actual-max): A*-priced physical legs only for the K best "
                        "Manhattan-priced merge-point / snake candidates (search pruning; the kept leg is priced and "
                        "emitted on its physical chain as before). Default: every candidate")
    k.add_argument("--region-dme-modes", default=None, metavar="M[,M]",
                   help="HBM-CLKLOC-1 opt-in: region DME topology modes tried per partition (subset of gap,median,greedy; "
                        "default all three). With --region-dme-actual-max each mode prices every merge on physical legs, "
                        "so one mode cuts the region DME time ~3x on large hard-core regions")
    k.add_argument("--region-dme-street", default=None, metavar="REGIONS",
                   help="HBM-CLKLOC-4 opt-in street-region (fishbone) DME form for the listed regions (comma list or all): "
                        "taps grouped by street (x clusters, gap > --region-dme-street-gap-um), partitions ignored; one "
                        "balanced rib per street (y cuts, legs inside the street) and a spine of x cuts between streets. "
                        "Default: off (trees unchanged)")
    k.add_argument("--region-dme-street-column", action="store_true",
                   help="CLKLOC-4 opt-in (with --region-dme-street): one rib column per street (all tap drivers of a "
                        "street at one x, straight vertical rib legs)")
    k.add_argument("--region-dme-street-vlayer", default=None, metavar="LAYER",
                   help="CLKLOC-4 opt-in (with --region-dme-street-column): put each street column on the centre of the "
                        "nearest gap between the vertical die PG stripes of LAYER (a clock track free of PG)")
    k.add_argument("--region-dme-physical-fallback", type=int, default=None, metavar="K",
                   help="HBM-CLKLOC-5 opt-in (with --region-dme-physical-topk): when every top-K merge candidate is "
                        "unreachable, price the rest of the pool K at a time in fast order and stop at the first chunk "
                        "with a reachable one (default: the whole rest pool, unchanged)")
    k.add_argument("--region-dme-street-col-snake", choices=("gap", "same", "off"), default="gap",
                   help="HBM-CLKLOC-5 (with --region-dme-street-vlayer): a snake on a gap-column rib leg keeps every "
                        "buffer in some PG-free gap (gap, default), in its own gap (same), or is not made (off)")
    k.add_argument("--region-dme-street-pair", default=None, metavar="REGIONS",
                   help="HBM-CLKLOC-6 opt-in (with --region-dme-street-column): in the listed street regions adjacent "
                        "streets are paired and each pair shares one rib column between them. Default: off")
    k.add_argument("--region-dme-split", default=None, metavar="REG:K[,REG:K]",
                   help="HBM-CLKLOC-6 opt-in (with --region-dme): cut each partition of a listed region into K equal-count "
                        "sub-regions along its long axis, one DME tree each, joined at the region merge; HBM-CLKLOC-7: "
                        "K = KXxKY cuts a KX x KY grid (KX equal-count x columns, KY y rows each). Default: off")
    k.add_argument("--region-dme-vgap-avoid", default=None, metavar="REG:X[:X][,REG:X]",
                   help="HBM-CLKLOC-7 opt-in (with --region-dme-vgap): DME points of REG skip the PG-free gap at x X um "
                        "(e.g. a die feed-through column) and take the nearest other gap. Default: off")
    k.add_argument("--region-dme-vgap", default=None, metavar="REGIONS",
                   help="HBM-CLKLOC-6 opt-in (with --region-dme-street-vlayer L): DME driver and merge points of the "
                        "listed regions (comma list or all) on the nearest PG-free vertical gap of L. Default: off")
    k.add_argument("--region-dme-street-gap-um", type=float, default=200.0, metavar="UM",
                   help="HBM-CLKLOC-4: x gap that separates two streets in --region-dme-street (default 200)")
    k.add_argument("--region-dme-actual-max", type=float, default=None, metavar="UM",
                   help="opt-in coherent physical DME legs: price and emit one snapped reachable repeater chain; "
                        "geometry-derived paired detours before merge balancing, default unchanged")
    k.add_argument("--region-dme-seam-groups", default=None, metavar="FILE.json",
                   help="HEAD-94 opt-in (with --region-dme): JSON {region: [[\"part/port\", ...], ...]}; each group's taps "
                        "(a seam launch tap and its capture tap in a sibling partition) form their own DME subtree; "
                        "unlisted regions and taps unchanged")
    k.add_argument("--region-dme-merge-parts", default=None, metavar="REGIONS",
                   help="HEAD-94 opt-in (with --region-dme): comma list of DME regions whose partitions are embedded as ONE "
                        "tree (seam launch and capture taps of sibling partitions share the lowest merge node); unlisted "
                        "regions unchanged")
    k.add_argument("--region-dme-actual-max-region", default=None, metavar="REG:UM[,REG:UM]",
                   help="HEAD-LEP0N-BAL opt-in (with --region-dme-actual-max): per-region physical stage bound for the "
                        "listed regions (stages kept inside the fitted stage-model range); other regions unchanged")
    k.add_argument("--region-dme-snake", default=None, metavar="REGIONS",
                   help="DIE-QC-9 opt-in (with --region-dme delay, link_htree; COORD 10-28: standard zero-skew DME wire "
                        "elongation, plan-computed, part of the tree, not a residual ECO): comma list of DME regions "
                        "(or 'all') where a merge with no zero-skew legal point elongates the fast kid's leg as a "
                        "hairpin of legal buffer sites, and an over-early hung core tap gets its hang leg elongated. "
                        "Default: no elongation")
    k.add_argument("--region-dme-snake-cap", type=float, default=None, metavar="UM",
                   help="DIE-QC-23 opt-in (with --region-dme-snake and early mode 'merge'; COORD 10-28 structural long-snake "
                        "fix): per partition the glue taps are built into one DME tree first and each early core sink is "
                        "joined at its root (the merge point moves up, so one elongation on the shared glue root leg "
                        "replaces a snake on every low glue subtree); stats report snake legs longer than UM. "
                        "Default: off (byte-identical trees)")
    k.add_argument("--rep-on-leg", action="store_true",
                   help="DIE-QC-24 opt-in (COORD 10-28 21:00): a leg repeater whose evenly spaced point on a routed/detour "
                        "leg is not a legal site slides ALONG that leg to the nearest legal point (no sideways spur; trial15 "
                        "slid 28 repeaters 146.8 um off-leg to a core edge). Default off: site.nearest (byte-identical)")
    k.add_argument("--rep-off-leg-max", type=float, default=None, metavar="UM",
                   help="DIE-QC-24 opt-in guard (COORD 10-28 21:00): the kit FAILS if any leg repeater is placed more than "
                        "UM off its planned leg (e.g. 50). Default: no check")
    k.add_argument("--detour-seam-pass", action="store_true",
                   help="HBM-CLKLOC-3 opt-in: legal_detour routes may cross partition seam slivers (cell sites unchanged). "
                        "Default off (byte-identical)")
    k.add_argument("--clock-body-sites", action="store_true",
                   help="CLK-TOOL-7 opt-in: clock cell sites keep the whole native cell body (ISLAND_CELL_UM) legal, "
                        "not only its origin (HBM street_body body_sites). Default off (byte-identical)")
    k.add_argument("--clock-type-keepouts", action="store_true",
                   help="DIE-QC-47 opt-in: die clock cell sites also avoid every partition type clock.keepouts_um "
                        "rectangle (+2.16 um halo), e.g. bare PHY bodies. Default off (byte-identical)")
    k.add_argument("--clock-point-keepouts", type=float, default=None, metavar="UM",
                   help="FABLE-DIE-KV opt-in: die clock cell sites also avoid every planned register point of the types "
                        "(fixed FT bit cells + 0.54 um, START reader / writer stages and station centres +- UM, e.g. 3). "
                        "Default off (byte-identical)")
    k.add_argument("--chain-hop-max", type=float, default=None, metavar="UM",
                   help="CLK-TOOL-7 opt-in: the DME chain model rejects (prices as infinite) any candidate chain with a "
                        "repeater hop > UM (HBM street_body: 450). Default: no limit")
    k.add_argument("--detour-adaptive", action="store_true",
                   help="CLK-TOOL-7 opt-in: a legal_detour A* that fails in its 600-um box is retried with the box "
                        "widened to the connected blocking macro wall (HBM adaptive_detour_v2); retries listed in "
                        "clock/detour_adaptive.json. Default off (byte-identical)")
    k.add_argument("--clock-edge-alt", action="store_true",
                   help="CLK-TOOL-8 opt-in (needs --clock-cell inv2 and the delay region DME): per-stage edge balance -- "
                        "region DME branch nodes alternate polarity by height (legs rounded to the parity of their two "
                        "ends instead of to even, priced in the DME), so the heavy branch-driver rise/fall asymmetry "
                        "cancels level by level instead of adding up (duty on deep taps); taps and the tree above the "
                        "regions stay true polarity. Default off (byte-identical)")
    k.add_argument("--clock-cell", choices=("buf", "inv", "inv2"), default="buf",
                   help="DIE-QC-11 opt-in: 'inv' builds the die clock tree from CKINVDCx16 (BUFx24 footprint) so rise/fall "
                        "asymmetry cancels stage by stage (duty), with one parity inverter at odd-parity taps; 'inv2' = even inverter "
                        "stages per leg (priced in the DME delay model) + 2-stage root: true polarity everywhere by "
                        "construction, no tap parity inverters. Default buf")
    k.add_argument("--coarse-um", type=float, default=0.72)
    k.add_argument("--density", type=float, default=0.15, help="die power density W/mm2 for PDNSim")
    k.add_argument("--no-kit-preflight", action="store_true",
                   help="skip die_kit_preflight (clock_entry / landing contract / reset trees checked before the clock tree); TRIAL kits only")
    k.add_argument("--tree-json", help="CLKSITE-RESERVE-1115 opt-in: use this stamped tree.json (clksite_stamp_native.py) as the die "
                   "clock tree instead of the built one; the clock kit netlist, placement and tree.json follow it")
    k.add_argument("--island-sites", nargs="+", help="CLOCK-128-R7 opt-in: die_tree_plan.json / ot_clock_sites/1 / "
                   "mesh.json (derived trunk sites): open plan-computed island windows (no M1-M3 OBS, M7 PG cut) in "
                   "every partition abstract, identical per type; island_windows.json lists them")
    k.add_argument("--cut-abstracts-under-clock", type=float, nargs="?", const=0.25, default=None, metavar="MARGIN_UM",
                   help="DIE-ROUTE-ABS-1 opt-in: after the clock tree is placed, cut the partition abstract OBS (M1-M7) and "
                        "the M7 PG pin over every die clock cell inside a partition (margin um, default 0.25); "
                        "writes abstract_cutout.json; originals kept as .lef.precut")
    k.add_argument("--cut-max-boxes", type=int, default=None, metavar="N",
                   help="with --cut-abstracts-under-clock: merge the cut windows per type to at most N boxes "
                        "(abstract_cutout.coarsen_windows); fewer OBS rectangles = less detail-route memory")
    k.add_argument("--snap-tap-pins", action="store_true",
                   help="DIE-ROUTE-ABS-1: place the die clock tap terminals on the M9 x / M8 y track grid (removes the "
                        "off-track 7 nm M8 min-step stubs at every tap)")
    k.add_argument("--tap-pins-pg-clear", action="store_true",
                   help="DIE-INTEG-1201: die clock root / tap ports on M8 (2W), each on the track nearest its point that "
                        "clears the die M8 PG stripes by the 5-track clock footprint (legacy: M9 0.04 pins at the pin x, "
                        "which may lie under a die M9 PG stripe)")
    k.add_argument("--tap-pin-pg-gap-um", type=float, default=None, metavar="UM",
                   help="needs --tap-pins-pg-clear: clearance of a tap stub to the die M8 PG stripes, in um, instead of the 0.16 um "
                        "5-track clock footprint (default: unchanged).  Hard rule is the M8 spacing 0.04 um; below 0.16 the stub's "
                        "clock NDR footprint overlaps the PG rail's keep-out (clock quality, not a DRC rule)")
    k.add_argument("--tap-overrides", metavar="FILE",
                   help="DIE-HEAD 12-24 (default off): TSV type<TAB>tap<TAB>dx_um<TAB>dy_um (type frame, |d| <= 0.5): a per-tap move of a written tap port (place_pin location + "
                        "WRITTEN_PORTS box).  A missing / malformed file, an unknown tap or a tap of another type stops the kit; the kit-end check proves the placed pins equal "
                        "base + table; recorded in kit.json tap_overrides (file, sha256, applied, check)")
    k.add_argument("--tap-m9-port-fix", action="store_true",
                   help="TAPFIX (DIE-HEAD private patch, default OFF): an M9 tap port of a plan part that misses its block clock pin after the track snap becomes a legal M8 stub on the "
                        "terminal (same registry / obstruction checks as --tap-stub-on-terminal); with no legal stub the port stays and the TAP_PORT_PIN gate stops the kit.  The "
                        "written-port check of M9 ports is then strict (positive-area overlap, no NEAR tolerance).  Needs --snap-tap-pins and --tap-stub-on-terminal's terminal LEF; "
                        "OT_TAP_STUB_IGNORE_MODEL_PG=1 skips the die M8 strap model check of those stubs")
    k.add_argument("--tap-stage-pin-fix", action="store_true",
                   help="TAPFIX2 (DIE-HEAD private patch, default OFF): a START-stage anchor tap (--extra-taps part that is no plan part) must overlap its assumed anchor M7 pin "
                        "(0.4 x 0.27 um macro centred on the tap point): an M9 port that misses moves to an M8 track y that overlaps, else to a legal M8 stub; the written-port "
                        "check then judges stage taps on that pin (strict overlap).  ASSUMES the start_clk_anchor.py stand-in pin, not real START cells")
    k.add_argument("--tap-stub-cuts", metavar="FILE",
                   help="HEAD-START-SOLVE 12-24 (default off): JSON list of {type, box_nm [x0,y0,x1,y1] nm in the type frame, ...} M8 cuts; they are cut out of the M8 OBS of "
                        "each closed-view abstract (OBS only, pins untouched; part of the abstract cache key) so a tap stub can stand on a pin the view's blanket "
                        "reservation strips cover.  A missing / malformed file or a type not in the plan stops the kit; recorded in kit.json tap_stub_cuts "
                        "(file, sha256, counts).  Only licensed where the counted database holds no real M8 there (proof table tapstub_cuts/metal_proof.tsv)")
    k.add_argument("--tap-m8-ports", metavar="FILE",
                   help="DIE-HEAD 12-23 (needs --tap-pins-pg-clear): JSON list of tap port names (as the kit names them, the tp of tap_ports); only these "
                        "take the M8 stub (--tap-stub-on-terminal applies to them), every other tap port the M9 snap form; a name that is not a tap port stops the kit; "
                        "an empty list = all ports M9.  Off: every port takes the M8 stub as before")
    k.add_argument("--tap-stub-on-terminal", action="store_true",
                   help="DIE-S81 12-22 (needs --tap-pins-pg-clear): move each tap stub onto the block's own clock terminal (LEF pin of "
                        "the written abstract, M7/M8 rectangles) on a PG-clear M8 track inside it; stubs that already touch stay; "
                        "kit.json tap_stub_moved lists the moved ones.  Off: stubs exactly as before")
    k.add_argument("--island-margin-um", type=float, default=ISLAND_MARGIN_UM)
    k.add_argument("--reset-infra", action=argparse.BooleanOptionalAction, default=None,
                   help="Export native registered reset output pins and real neighbor wavefront nets; raw reset "
                        "connects only to the one existing root partition. No physical timing qualification.")
    k.add_argument("--route-netlist", choices=ROUTE_NETLIST_FORMS, default=None,
                   help="die route netlist form (default OT_ROUTE_NETLIST or abut: touching pins one net, checked "
                        "against the pin geometry; ft_slots = the form before 12-01)")
    k.add_argument("--bound-top", help="abut form: the bound die top (<die>_bound_top.sv) the route netlist must match")
    k.add_argument("--landing-infra", action=argparse.BooleanOptionalAction, default=None,
                   help="Opt-in scalar landing clock/control pins and real edge connectivity in the route target. "
                        "START boundary inputs remain explicitly provisional until actual infrastructure import.")
    k.add_argument("--tap-pad", help="DIE-KV-5 opt-in (12.8 plan-computed per-tap sizing): JSON {\"pad\": {tap port: n}} -> n "
                   "BUF cells in series on that tap's last leg (insertion-delay balancing of a light pruned branch)")
    r = sub.add_parser("report")
    r.add_argument("dir")
    r.add_argument("--plan")
    g = sub.add_parser("render")
    g.add_argument("dir")
    g.add_argument("--plan")
    c = sub.add_parser("clock")
    c.add_argument("dir")
    c.add_argument("--plan")
    h = sub.add_parser("standin-contract", help="copy a die_sta PARTS dir of bare stand-ins with the boundary-hold "
                                                "contract cell added (re-time an existing trial without a new kit)")
    h.add_argument("parts")
    h.add_argument("--out", required=True)
    h.add_argument("--tol-ps", type=float, default=float(S.DEFAULT_CLOCK["insertion_tol_ps"]))
    j = sub.add_parser("standins", help="write the die_sta PARTS stand-ins of every plan type (contract form: "
                                         "boundary-hold + clock-latency cells) without a full kit")
    j.add_argument("plan")
    j.add_argument("--out", required=True)
    j.add_argument("--no-clock-contract", action="store_true", help="legacy: face flops load the tap port directly")
    j.add_argument("--top", help="also write the matching die_top.v (shared-module types re-pointed to their stand-ins)")
    e = sub.add_parser("readout", help="FLOW-ONEMODEL-2: print the both-edge clock arrival readout Tcl (T/F per tap, "
                                         "N/M per clock cell, polarity-resolved) for a ctree.v, to source in any clock-only "
                                         "or combo GRT script (writes the shared arr_<C>.txt format)")
    e.add_argument("ctree_v")
    e.add_argument("--path", default="/out/arr_$::env(CORNER).txt")
    e.add_argument("--period", default=str(die_sta.PERIOD_PS))
    e.add_argument("--cells", default="b*", help="get_cells glob, e.g. 'ck_*' or '{b* r* p*}'")
    e.add_argument("--prefix", default="", help="instance prefix in the routed design (e.g. ck_)")
    e.add_argument("--tap-slew", action="store_true")
    n = sub.add_parser("route-netlist", help="regenerate grt/route.v of an existing kit from its plan into a new dir "
                                             "(+ abutment netlist check)")
    n.add_argument("plan")
    n.add_argument("--kit", required=True)
    n.add_argument("--out", required=True)
    n.add_argument("--bound-top")
    n.add_argument("--route-netlist", choices=ROUTE_NETLIST_FORMS, default=None)
    n.add_argument("--landing-infra", action=argparse.BooleanOptionalAction, default=None,
                   help="default: as the kit was built")
    n.add_argument("--reset-infra", action=argparse.BooleanOptionalAction, default=None)
    for q in (k, n):
        q.add_argument("--reset-bound-renumber", metavar="FILE",
                       help="checked rows for counted blocks that number their reset outputs otherwise than the bound top "
                            f"(schema {BOUND_RENUMBER_SCHEMA}: type, database_sha256, view_sha256, mapping, bound_sites_um, "
                            "reason); a row the view's sha or pin positions do not confirm is refused")
        q.add_argument("--report-reach", metavar="FILE",
                       help="PROVISIONAL kit only: list the reset / START legs over the hop limit in FILE instead of "
                            "stopping; with any such leg the kit is marked PROVISIONAL-REACH + DO_NOT_COUNT and the "
                            f"command ends with exit code {PROVISIONAL_REACH_EXIT}.  Default: stop")
    n.add_argument("--views", help="the closed views of the kit (default: those kit.json records): their real reset / "
                                   "START pins drive the reset wavefront")
    a = ap.parse_args(argv)
    globals()["BM_M3_RESIDUE"] = bool(getattr(a, "block_metal_m3_residue", False))
    if a.cmd == "kit" and a.tap_pin_pg_gap_um is not None and not a.tap_pins_pg_clear:
        ap.error("--tap-pin-pg-gap-um needs --tap-pins-pg-clear")
    if a.cmd == "kit" and a.tap_pin_pg_gap_um is not None and not 0.04 <= a.tap_pin_pg_gap_um <= TAP_PIN_PG_GAP_UM:
        ap.error(f"--tap-pin-pg-gap-um must lie in [0.04 (M8 spacing), {TAP_PIN_PG_GAP_UM:g} (clock footprint)]")
    if a.cmd == "kit" and a.tap_m8_ports and not a.tap_pins_pg_clear:
        ap.error("--tap-m8-ports needs --tap-pins-pg-clear")
    if a.cmd == "kit" and getattr(a, "tap_m9_port_fix", False) and not (a.tap_stub_on_terminal and a.snap_tap_pins):
        ap.error("--tap-m9-port-fix needs --tap-stub-on-terminal (the terminal LEF of every part) and --snap-tap-pins: without them it would change nothing and say nothing")
    if a.cmd == "kit" and getattr(a, "tap_stage_pin_fix", False) and os.environ.get("OT_START_GL"):
        ap.error("--tap-stage-pin-fix judges stage taps on an ASSUMED stand-in anchor pin (0.4 x 0.27 um); OT_START_GL names real START cells whose pins differ: refused")
    if a.cmd == "kit" and a.tap_stub_on_terminal and not a.tap_pins_pg_clear:
        ap.error("--tap-stub-on-terminal needs --tap-pins-pg-clear")
    if a.cmd == "kit" and a.bay_halo and not (a.bay_openings and a.block_metal):
        ap.error("--bay-halo needs --bay-openings and --block-metal: the halo opening cuts view obstruction and only the "
                 "block-metal maps put the real metal back")
    global DME_ACTUAL_MAX_UM, DME_ACTUAL_MAX_REGION
    DME_ACTUAL_MAX_UM = getattr(a, "region_dme_actual_max", None)
    DME_ACTUAL_MAX_REGION = parse_region_um(getattr(a, "region_dme_actual_max_region", None)) or None
    if DME_ACTUAL_MAX_REGION and DME_ACTUAL_MAX_UM is None:
        raise SystemExit("--region-dme-actual-max-region needs --region-dme-actual-max")
    global DME_MODES_SEL, DME_PHYS_TOPK
    DME_PHYS_TOPK = getattr(a, "region_dme_physical_topk", None)
    if DME_PHYS_TOPK is not None and DME_PHYS_TOPK < 1:
        raise SystemExit("--region-dme-physical-topk must be >= 1")
    _m = getattr(a, "region_dme_modes", None)
    DME_MODES_SEL = tuple(x.strip() for x in _m.split(",") if x.strip()) if _m else None
    if DME_MODES_SEL and (set(DME_MODES_SEL) - set(DME_MODES)):
        raise SystemExit(f"--region-dme-modes {_m!r}: subset of {','.join(DME_MODES)}")
    global DME_STREET, DME_STREET_GAP_UM
    _s = getattr(a, "region_dme_street", None)
    DME_STREET = None if not _s else ("all" if _s == "all" else {x.strip() for x in _s.split(",") if x.strip()})
    DME_STREET_GAP_UM = float(getattr(a, "region_dme_street_gap_um", 200.0) or 200.0)
    if DME_STREET is not None and DME_STREET_GAP_UM <= 0:
        raise SystemExit("--region-dme-street-gap-um must be > 0")
    global DME_STREET_PAIR, DME_SPLIT, DME_VGAP, DME_VGAP_AVOID
    _va = getattr(a, "region_dme_vgap_avoid", None)
    DME_VGAP_AVOID = None
    if _va:
        DME_VGAP_AVOID = {}
        for x in _va.split(","):
            if x.strip():
                r_, *xs_ = x.strip().split(":")
                if not xs_:
                    raise SystemExit("--region-dme-vgap-avoid REG:X[:X]")
                DME_VGAP_AVOID.setdefault(r_, []).extend(float(v) for v in xs_)
        DME_VGAP_AVOID = {k: tuple(v) for k, v in DME_VGAP_AVOID.items()}
    _vg = getattr(a, "region_dme_vgap", None)
    DME_VGAP = None if not _vg else ("all" if _vg == "all" else {x.strip() for x in _vg.split(",") if x.strip()})
    global DME_SEAM_GROUPS
    _sg = getattr(a, "region_dme_seam_groups", None)
    DME_SEAM_GROUPS = {k: [list(g) for g in v] for k, v in json.load(open(_sg)).items()} if _sg else None
    global DME_MERGE_PARTS
    _mp = getattr(a, "region_dme_merge_parts", None)
    DME_MERGE_PARTS = {x.strip() for x in _mp.split(",") if x.strip()} if _mp else None
    _sp = getattr(a, "region_dme_street_pair", None)
    DME_STREET_PAIR = {x.strip() for x in _sp.split(",") if x.strip()} if _sp else None
    _sl = getattr(a, "region_dme_split", None)
    DME_SPLIT = None
    if _sl:
        DME_SPLIT = {}
        for x in _sl.split(","):
            if x.strip():
                r_, k_ = x.strip().rsplit(":", 1)
                if "x" in k_:       # HBM-CLKLOC-7 grid KXxKY
                    kx_, ky_ = (int(v) for v in k_.split("x", 1))
                    if kx_ < 1 or ky_ < 1:
                        raise SystemExit("--region-dme-split KXxKY must be >= 1")
                    DME_SPLIT[r_] = (kx_, ky_)
                    continue
                if int(k_) < 1:
                    raise SystemExit("--region-dme-split K must be >= 1")
                DME_SPLIT[r_] = int(k_)
    global DME_STREET_COLUMN, DME_STREET_VLAYER
    DME_STREET_COLUMN = bool(getattr(a, "region_dme_street_column", False))
    DME_STREET_VLAYER = getattr(a, "region_dme_street_vlayer", None)
    global DME_SINK_OFFSETS
    DME_SINK_OFFSETS = getattr(a, "region_dme_sink_offsets", None)
    global DME_STREET_COL_SNAKE, DME_PHYS_FALLBACK_CHUNK
    DME_PHYS_FALLBACK_CHUNK = getattr(a, "region_dme_physical_fallback", None)
    if DME_PHYS_FALLBACK_CHUNK is not None and DME_PHYS_FALLBACK_CHUNK < 1:
        raise SystemExit("--region-dme-physical-fallback must be >= 1")
    DME_STREET_COL_SNAKE = getattr(a, "region_dme_street_col_snake", "gap") or "gap"
    if DME_VGAP_AVOID and not DME_VGAP:
        raise SystemExit("--region-dme-vgap-avoid needs --region-dme-vgap")
    if DME_VGAP and not getattr(a, "region_dme_street_vlayer", None):
        raise SystemExit("--region-dme-vgap needs --region-dme-street-vlayer (the PG gap layer)")
    if DME_STREET_PAIR and not DME_STREET_COLUMN:
        raise SystemExit("--region-dme-street-pair needs --region-dme-street-column")
    if (DME_STREET_COLUMN or DME_STREET_VLAYER) and DME_STREET is None:
        raise SystemExit("--region-dme-street-column / -vlayer need --region-dme-street")
    if DME_STREET_VLAYER and not DME_STREET_COLUMN:
        raise SystemExit("--region-dme-street-vlayer needs --region-dme-street-column")
    if DME_ACTUAL_MAX_UM is not None and (not math.isfinite(DME_ACTUAL_MAX_UM) or DME_ACTUAL_MAX_UM <= 0):
        raise ValueError("--region-dme-actual-max needs finite positive reach")
    global DME_WORKERS, KIT_WORKERS, ABS_CACHE
    ABS_CACHE = getattr(a, "abstract_cache", None)
    if ABS_CACHE:
        Path(ABS_CACHE).mkdir(parents=True, exist_ok=True)
    DME_WORKERS = max(1, int(getattr(a, "region_dme_workers", 1) or 1))
    KIT_WORKERS = max(1, int(getattr(a, "kit_workers", 1) or 1))
    if getattr(a, "region_dme_stage_cal", None):
        load_stage_cal(a.region_dme_stage_cal)
    global DME_SNAKE_CAP_UM
    if getattr(a, "region_dme_snake_cap", None) is not None:
        if not getattr(a, "region_dme_snake", None):
            raise SystemExit("--region-dme-snake-cap needs --region-dme-snake")
        DME_SNAKE_CAP_UM = float(a.region_dme_snake_cap)
    global REP_ON_LEG, REP_OFF_LEG_MAX_UM, REP_REACH_MAX_UM
    REP_ON_LEG = bool(getattr(a, "rep_on_leg", False))
    REP_OFF_LEG_MAX_UM = getattr(a, "rep_off_leg_max", None)
    REP_REACH_MAX_UM = getattr(a, "rep_reach_max", None)
    global REP_REACH_REPORT
    REP_REACH_REPORT = getattr(a, "rep_reach_report", None)
    global REP_REACH_BALANCE
    REP_REACH_BALANCE = not getattr(a, "rep_reach_no_balance", False)
    global CLOCK_BODY_SITES, CHAIN_HOP_MAX_UM, DETOUR_ADAPTIVE, CLOCK_TYPE_KEEPOUTS, DETOUR_SEAM_PASS, CLOCK_POINT_KEEPOUT_UM
    DETOUR_SEAM_PASS = bool(getattr(a, "detour_seam_pass", False))
    CLOCK_BODY_SITES = bool(getattr(a, "clock_body_sites", False))
    CLOCK_TYPE_KEEPOUTS = bool(getattr(a, "clock_type_keepouts", False))
    CLOCK_POINT_KEEPOUT_UM = getattr(a, "clock_point_keepouts", None)
    CHAIN_HOP_MAX_UM = getattr(a, "chain_hop_max", None)
    if CHAIN_HOP_MAX_UM is not None and not (math.isfinite(CHAIN_HOP_MAX_UM) and CHAIN_HOP_MAX_UM > 0):
        raise SystemExit("--chain-hop-max must be finite and positive")
    DETOUR_ADAPTIVE = bool(getattr(a, "detour_adaptive", False))
    global EDGE_ALT
    EDGE_ALT = bool(getattr(a, "clock_edge_alt", False))
    if EDGE_ALT and getattr(a, "clock_cell", "buf") != "inv2":
        raise SystemExit("--clock-edge-alt needs --clock-cell inv2")
    if REP_REACH_MAX_UM is not None and not (math.isfinite(REP_REACH_MAX_UM) and REP_REACH_MAX_UM > 0):
        raise SystemExit("--rep-reach-max must be finite and positive")
    if a.cmd == "readout":
        print("\n".join(clock_edge_readout(Path(a.ctree_v).read_text(), a.path, a.period, a.cells, a.tap_slew,
                                           a.prefix)))
        return 0
    if a.cmd == "standins":
        P = S.Plan(S.load(a.plan), Path(a.plan))
        smod = standin_module_names(P)
        tot = {}
        for tn, t in sorted(P.types.items()):
            d = Path(a.out) / smod[tn]
            d.mkdir(parents=True, exist_ok=True)
            v, k = standin_netlist(P, tn, clock_contract=not a.no_clock_contract)
            if smod[tn] != t["module"]:
                v = v.replace(f"module {t['module']} (", f"module {smod[tn]} (", 1)
            (d / "6_final.v").write_text(v)
            tot[smod[tn]] = k
        shared = sorted(tn for tn, m in smod.items() if m != P.types[tn]["module"])
        if a.top:   # per-type stand-in modules need the matching die top (instances re-pointed)
            v = retarget_shared_modules(P, gen_rtl.die_top(P, gen_rtl.bus_epochs(P), {}), smod)
            Path(a.top).write_text("\n".join(re.sub(r"^endmodule\s*:.*$", "endmodule", ln)
                                             for ln in v.splitlines() if not ln.startswith("`")) + "\n")
        elif shared:
            print(f"WARNING: {len(shared)} shared-module types got per-type stand-in modules; pass --top to write "
                  "the matching die_top.v (an old die top would instantiate the bare module name)", file=sys.stderr)
        summary = dict(types=len(tot), face_flops=sum(tot.values()), per_type_modules=shared,
                       clock_contract=not a.no_clock_contract)
        if gen_phys.io_hold_mode(P) != "legacy":
            summary["io_hold"] = dict(mode=gen_phys.io_hold_mode(P), status="NEEDS_PARENT",
                basis="bare diagnostic input flops; real-view parent FF hold/CPPR required")
            (Path(a.out) / "io_hold_standin.json").write_text(json.dumps(summary["io_hold"], indent=1) + "\n")
        print(json.dumps(summary, indent=1))
        return 0
    if a.cmd == "standin-contract":
        tot = {}
        for v in sorted(Path(a.parts).glob("*/6_final.v")):
            t, n = standin_add_contract(v.read_text(), a.tol_ps)
            d = Path(a.out) / v.parent.name
            d.mkdir(parents=True, exist_ok=True)
            (d / "6_final.v").write_text(t)
            tot[v.parent.name] = n
        print(json.dumps(dict(cell=die_sta.bhold_cell(a.tol_ps), types=len(tot), input_bits=sum(tot.values())), indent=1))
        return 0
    if a.cmd == "route-netlist":
        globals()["REPORT_REACH"] = a.report_reach
        globals()["BOUND_RENUMBER"] = a.reset_bound_renumber
        rec = regen_route_netlist(a.plan, a.kit, a.out, a.bound_top, a.landing_infra, a.reset_infra, a.route_netlist,
                                  views=a.views)
        print(json.dumps(rec, indent=1))
        if (rec.get("provisional_reach") or {}).get("verdict") == "PROVISIONAL-REACH":
            print(f"PROVISIONAL-REACH: {rec['provisional_reach']['consumers_listed']} reset / START consumers listed in "
                  f"{a.report_reach}; private kit, DO NOT COUNT", flush=True)
            return PROVISIONAL_REACH_EXIT
        return 0
    if a.cmd == "kit":
        if a.views:
            import abstract_sha_gate
            abstract_sha_gate.gate(a.views, a.abstract_tally, a.abstract_die, a.do_not_count)
        globals()["BAND_SHARE_FORM"] = a.band_share_form
        globals()["REPORT_REACH"] = a.report_reach
        globals()["BOUND_RENUMBER"] = a.reset_bound_renumber
        globals()["TAP_PIN_SNAP"] = a.snap_tap_pins
        globals()["TAP_PIN_PG_CLEAR"] = a.tap_pins_pg_clear
        globals()["TAP_PIN_PG_GAP_OVERRIDE"] = a.tap_pin_pg_gap_um
        globals()["TAP_STUB_ON_TERMINAL"] = a.tap_stub_on_terminal
        if getattr(a, "tap_stage_pin_fix", False):
            globals()["TAP_STAGE_PIN_FIX"] = True
        if getattr(a, "tap_m9_port_fix", False):
            globals()["TAP_M9_PORT_FIX"] = True
        if getattr(a, "tap_stub_cuts", None):
            if not Path(a.tap_stub_cuts).is_file():
                ap.error(f"--tap-stub-cuts: file not found: {a.tap_stub_cuts}")
            globals()["TAP_STUB_CUTS_FILE"] = str(Path(a.tap_stub_cuts).resolve())
        if getattr(a, "tap_overrides", None):
            if not Path(a.tap_overrides).is_file():
                ap.error(f"--tap-overrides: file not found: {a.tap_overrides}")
            globals()["TAP_OVERRIDES_FILE"] = str(Path(a.tap_overrides).resolve())
        if a.tap_m8_ports:
            _m8 = json.loads(Path(a.tap_m8_ports).read_text())
            if not isinstance(_m8, list) or not all(isinstance(n, str) for n in _m8):
                ap.error("--tap-m8-ports: the file must be a JSON list of tap port names")
            globals()["TAP_M8_PORTS"] = set(_m8)
        globals()["KIT_PREFLIGHT"] = not a.no_kit_preflight
        globals()["STAMPED_TREE_JSON"] = a.tree_json
        if a.bay_maps:
            import clock_free_bays
            globals()["BAY_MAPS"] = clock_free_bays.load_maps(a.bay_maps)
            import bay_map_gate
            globals()["BAY_MAP_GATE_REC"] = bay_map_gate.gate(BAY_MAPS, a.plan, a.abstract_tally, a.abstract_die, a.bay_map_waiver, a.do_not_count)
        globals()["ROW_SITES"] = row_sites_default(a.clock_row_sites, a.tree_json)
        globals()["BAY_REUSE_UM"] = a.bay_reuse_um
        globals()["BAY_CELL_SECS"], globals()["BAY_LEVEL_SKEW_UM"] = a.bay_cell_secs, a.bay_level_skew_um
        globals()["NO_VIEW_TAPS_WAIVER"] = tuple(a.allow_no_view_taps)
        globals()["BAY_DME"] = a.bay_dme
        if a.extra_taps:
            globals()["EXTRA_TAPS"] = a.extra_taps
            globals()["EXTRA_TAPS_MODE"] = a.extra_taps_mode
        if a.die_cells:
            import die_owned
            _dcf = die_owned.read_die_cells_file(a.die_cells)       # read once: parse, hash and (in write_kit) copy these bytes
            globals()["DIE_CELLS"] = die_owned.parse_die_cells(_dcf["data"], _dcf["path"])
            globals()["DIE_CELLS_FILE"] = _dcf
        if a.start_gl:
            import start_gl
            if not a.die_cells:
                raise SystemExit("die_trial: --start-gl needs --die-cells (the flop rectangles of the same start_stages.json)")
            try:
                _h = start_gl.verify_dir(a.start_gl)
                if _dcf["sha256"] != _h["start_stages.json"]:
                    raise start_gl.StartGlError("--die-cells is not the start_stages.json of the --start-gl directory (sha256 differs)")
                import tempfile
                with tempfile.TemporaryDirectory() as _tmp:          # an early refusal, before the long build; write_kit builds the real output
                    start_gl.build(a.start_gl, _tmp, start_gl.read_root_rects(a.start_root_rects) if a.start_root_rects else None)
            except (start_gl.StartGlError, OSError, ValueError, KeyError) as e:
                raise SystemExit(f"die_trial: --start-gl refused: {e}")
            globals()["START_GL"] = dict(dir=str(Path(a.start_gl).resolve()), root_rects=str(Path(a.start_root_rects).resolve()) if a.start_root_rects else None)
        elif a.start_root_rects:
            raise SystemExit("die_trial: --start-root-rects goes with --start-gl")
        if a.die_cell_bays:
            import clock_free_bays
            globals()["DIE_CELL_MAPS"] = clock_free_bays.load_maps(a.die_cell_bays)
        import plan_inputs
        plan_inputs.set_roots(a.plan_root)
        strap_gate = strap_sidecar_gate(a)
        if strap_gate.get("stop"):
            print("STRAP-AGREE: kit stopped: " + strap_gate["stop"], flush=True)
            return 2
        if a.bay_halo:
            import clock_bay_openings as _BO
            _BO.set_halo(True)
        try:
            m = write_kit(a.plan, a.out, a.views, a.leaf_um, a.rep_um, a.coarse_um, a.density, a.island_sites,
                          a.island_margin_um, full_depth=a.htree_full_depth, site_legal=a.tree_site_legal,
                          site_slide=a.tree_site_slide, regions=a.region_trees, landing_infra=a.landing_infra,
                          reset_infra=a.reset_infra, cut_abstracts=a.cut_abstracts_under_clock, cut_max_boxes=a.cut_max_boxes,
                          block_metal=a.block_metal, block_metal_gate=a.block_metal_gate, bay_openings=a.bay_openings,
                          block_metal_require=a.block_metal_require, block_metal_merge_nm=a.block_metal_merge_nm,
                          view_pins=a.view_pins, view_pins_require=a.view_pins_require, view_pin_waiver=tuple(a.allow_view_pin_mismatch),
                          **({"require_views": a.require_views} if a.require_views is not None else {}),
                          route_netlist_form=a.route_netlist, bound_top=a.bound_top,
                          tree_form=a.tree_form,
                          tree_opts={**{k: float(v) for k, v in (o.split("=") for o in a.tree_opt)},
                                     **({"feed": a.feed} if a.tree_form in ("link_fishbone", "link_htree") else {})},
                          slice_spine=a.slice_spine, spine_top_leaf_um=a.spine_top_leaf_um, slice_rows=a.slice_rows,
                          tap_pad=load_tap_pad(a.tap_pad) if a.tap_pad else None,
                          clock_rc=a.clock_rc, slice_balance=a.slice_balance, region_dme=a.region_dme,
                          region_dme_only=[r for r in a.region_dme_only.split(",") if r] if a.region_dme_only else None,
                          region_dme_early=a.region_dme_early, region_dme_early_ff=a.region_dme_early_ff,
                          **({"rep_actual_max": a.rep_actual_max} if a.rep_actual_max is not None else {}),
                          **({"clock_cell": a.clock_cell} if a.clock_cell != "buf" else {}),
                          **({"region_dme_early_mode": a.region_dme_early_mode} if a.region_dme_early_mode != "hang" else {}),
                          **({"cell_paths": True} if a.cell_paths else {}),
                          **({"region_dme_early_merge_only": [r for r in a.region_dme_early_merge_only.split(",") if r]}
                             if a.region_dme_early_merge_only else {}),
                          region_dme_snake=(a.region_dme_snake if a.region_dme_snake == "all" else
                                            set(r for r in a.region_dme_snake.split(",") if r)) if a.region_dme_snake else None)
        finally:                        # one kit per call: a second caller of this process starts from the module defaults
            globals()["BAY_MAPS"], globals()["ROW_SITES"], globals()["BAY_REUSE_UM"] = None, False, 0.0
            globals()["BAY_MAP_GATE_REC"] = None
            globals()["BAY_CELL_SECS"], globals()["BAY_LEVEL_SKEW_UM"] = None, None
            globals()["BAY_COLUMNS"], globals()["BAY_DME"] = {}, False
            globals()["EXTRA_TAPS"], globals()["DIE_CELLS"], globals()["DIE_CELL_MAPS"] = None, [], None
            globals()["DIE_CELLS_FILE"] = None
            globals()["EXTRA_TAPS_MODE"], globals()["EXTRA_PART_REGION"] = "late", None
        if strap_gate.get("record"):       # STRAP-AGREE evidence travels with the kit
            m["strap_sidecar_check"] = strap_gate["record"]
            (Path(a.out) / "kit.json").write_text(json.dumps(m, indent=1) + "\n")
        print(json.dumps({k: m[k] for k in ("die", "parts", "types", "closed_views", "hard_cores", "clock_tree", "grt",
                                             "psm", "sta")}, indent=1))
        if (m.get("provisional_reach") or {}).get("verdict") == "PROVISIONAL-REACH":
            print(f"PROVISIONAL-REACH: {m['provisional_reach']['consumers_listed']} reset / START consumers listed in "
                  f"{a.report_reach}; private kit, DO NOT COUNT", flush=True)
            return PROVISIONAL_REACH_EXIT
    elif a.cmd == "report":
        res = cmd_report(a)
        print(json.dumps({k: v for k, v in res.items() if k != "kit"}, indent=1)[:6000])
    elif a.cmd == "render":
        d = Path(a.dir)
        kit = json.loads((d / "kit.json").read_text())
        plan_path = Path(a.plan or kit["plan"])
        P = S.Plan(S.load(plan_path), plan_path)
        print(json.dumps(render_all(d, P, a.plan or kit["plan"]), indent=1))
    elif a.cmd == "clock":
        d = Path(a.dir)
        kit = json.loads((d / "kit.json").read_text())
        plan_path = Path(a.plan or kit["plan"])
        P = S.Plan(S.load(plan_path), plan_path)
        print(json.dumps(clock_report(d, P), indent=1)[:6000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
