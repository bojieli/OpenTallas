#!/usr/bin/env python3
"""kit_regcap.py -- register capacity of a GENERATED kit, before synth / place (CHECK-REGCAP, owner OK 11-29).

For every group of flops the generator pins to a place, flops assigned vs legal sites and pin access, from the kit's own
files (no netlist, no OpenDB); seconds per kit:

  RING  each soft clock-landing ring band (landing_placement.tcl cland_groups ring:*), face-strip form: the row law of
        landing_placement.tcl cland_place_pinslot_col replayed exactly (columns, flops per column, rows the band
        density target needs, rows the band depth holds).  Ring flops from the BOUND RTL's own W and DEPTH
        (ring_width = W up to a multiple of 64: (ring_width + 24) x (DEPTH + 1); logs 5426 / 2993 for DEPTH 8 / 4).
  BANK  each feed-through station bank (ft_bit_sites.tcl): body fill of its bounding box, pin wires per row, and the
        foreign slot buses whose route legs (ft_stations.txt) cross it.
  PAD   each landing pad delay of per-bit chains (u_pd<D>_<bus>_<bit>): flops vs the pin window of its bus, and
        whether anything sites them (plan relay_sites, or OT_PAD_CHAIN_SITE with a tool that reads _sg segments).

A finding names the type, the group and the fix; a band / station fix is checked clear of cores and sibling groups and
replayed through the same law.  REPORT ONLY: exit 0 and WARN lines.  `--stop` (or OT_REGCAP=stop) makes a RING or PAD
finding an early stop of THIS type's kit only (exit 1); it never touches a die plan.  BANK findings are advisory and
never stop (below).  `--fix-rows OUT.json` writes the proposed plan rows (never applied).

Calibration (11-29, 7,095 retained kits on 8 hosts; 463 reached DRC 0 with TT setup >= -42):
  RING  8 types flagged, none of them routed DRC 0 (cbn_q11 x2; ot_s81sl_leaf__t29 measured GRT overflow 387,712);
        rows short alone is NOT a finding (slice_station__t25, sle_hc* route with it), the pins must also miss the band.
  PAD   cbf_q00_s2 (GRT 53,618..97,184), cbn_q00 (6,854); none routed DRC 0.  Only _sg-segmented pads: unsegmented
        unsited pads of the same size are in signed types.
  BANK  flags the x_fe_stm_p1 hot spot (sle_sc_v1 r002g: 9,874 markers at iteration 10) but ALSO two builds that reached
        DRC 0 (sle_sc_v1__cl7479a5ec 11-20 with the same station, sle_sc_v2): a slow-route warning, not a refusal.
Not covered here (PRECHECK has it): clock-tap group sinks vs cap (precheck.py TAP-CAP, adv_sinkbin_pile).

Why the older checks missed these: kit_gen_lint had no capacity check; G0 band_capacity is silent without a measured
netlist sidecar; ADV-LAND-CAP assumes ring DEPTH 4 (3,041 flops for cbn_q11 bc_i22, kit has 5,426) and clips the rows to
what fits before judging; ADV-UNSEATED-CHAIN judges each delay instance, and per-bit segmented pads hold 6 flops each.

  kit_regcap.py KITDIR [KITDIR ...] [--json OUT] [--fix-rows OUT.json] [--stop]
"""
import argparse
import json
import math
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

CHECK = "REGCAP"
SITE, ROW = 0.054, 0.27
CELL_W = 1.188                  # widest DFF drive-family width (cland_family_w): 22 sites
STRIP_K = 1.15                  # cland_place_pinslot_col slack rows
DFF_UM2 = 0.2916                # ASAP7 DFF body 1.08 x 0.27
FF_BUCKET = 64                  # ot_dp_clk_landing* storage width granularity
CTL_PER_SLOT = 24               # control / read registers per storage slot (2993 @ D4, 5426 @ D8)
TRACKS_PER_UM = 15 / ROW         # usable pin-escape tracks (M2 + M4 + M6: 15 per 0.27 um row)
NEAR_UM = 0.5
RING_MIN_FLOPS = 1000
PAD_MIN_FLOPS = 4000


# ---------------------------------------------------------------- kit readers
def config_env(kd):
    out = {}
    p = kd / "config.mk"
    if p.is_file():
        for m in re.finditer(r"^\s*(?:export\s+)?(\w+)\s*[:?]?=\s*(.*?)\s*$", p.read_text(errors="replace"), re.M):
            out[m[1]] = m[2]
    return out


def core_area(env, kd):
    for k in ("CORE_AREA", "DIE_AREA"):
        v = env.get(k, "").split()
        if len(v) == 4:
            return tuple(float(x) for x in v)
    return (4.32, 4.32, 1e9, 1e9)


def ring_groups(kd):
    """[(prefix, bus, tag, (x0,y0,x1,y1))] and the buses with 2+ rects (multi-rect: no face strip)"""
    p = kd / "landing_placement.tcl"
    if not p.is_file():
        return [], set()
    out, on = [], False
    g = re.compile(r"^\s*\{(\S+) \{([-0-9.eE+ ]+)\} (\S+)\}\s*$")
    for ln in p.read_text(errors="replace").splitlines():
        if ln.startswith("set cland_groups {") or ln.startswith("set cland_optional_groups {"):
            on = True
            continue
        if on and ln.strip() == "}":
            on = False
        if not on:
            continue
        m = g.match(ln)
        if not m or not m[3].startswith("ring:"):
            continue
        bus = re.match(r"ring:([^@+]+)", m[3])[1]
        out.append((m[1], bus, m[3], tuple(float(v) for v in m[2].split())))
    n = defaultdict(int)
    for e in out:
        n[e[2]] += 1
    return out, {e[1] for e in out if n[e[2]] > 1}


def bound_text(kd):
    d = kd / "rtl"
    fs = sorted(d.glob("*_bound.sv")) if d.is_dir() else []
    return "\n".join(f.read_text(errors="replace") for f in fs)


INST_RE = re.compile(r"\b(ot_dp_clk_landing\w*)\s*#\s*\(((?:[^()]|\([^()]*\))*)\)\s*(u_cland_\w+)\s*\(")


def ring_params(text):
    """{u_cland_<bus>: (W, DEPTH, module)}"""
    out = {}
    for m in INST_RE.finditer(text):
        w = re.search(r"\.W\(\s*(\d+)", m[2])
        d = re.search(r"\.DEPTH\(\s*(\d+)", m[2])
        if w and d:
            out[m[3]] = (int(w[1]), int(d[1]), m[1])
    return out


def bus_pins(kd):
    """{bus: [(x, y)]}"""
    p = kd / "pins.json"
    out = defaultdict(list)
    if p.is_file():
        try:
            for r in json.loads(p.read_text()):
                out[r["bus"]].append((float(r["x"]), float(r["y"])))
        except (ValueError, KeyError, TypeError):
            pass
    return out


def plan_type(kd, name):
    p = kd / "kit_plan.json"
    if not p.is_file():
        return {}
    try:
        return (json.loads(p.read_text()).get("partition_types") or {}).get(name) or {}
    except ValueError:
        return {}


# ---------------------------------------------------------------- RING
def ring_flops(w, depth):
    return (int(math.ceil(w / FF_BUCKET)) * FF_BUCKET + CTL_PER_SLOT) * (depth + 1)


def strip_face(pins, rect):
    """'N' / 'S' when the face-strip column form applies (pins along x beyond the band's N/S edge), else None"""
    if not pins:
        return None
    xs, ys = [p[0] for p in pins], [p[1] for p in pins]
    if max(xs) - min(xs) < max(ys) - min(ys):
        return None
    if min(ys) >= rect[3] - 1e-3:
        return "N"
    if max(ys) <= rect[1] + 1e-3:
        return "S"
    return None


def strip_law(n, rect, core_x0, target, asked):
    """the row law of cland_place_pinslot_col -> dict(nc, d1, dens, need, fit, rows, final)"""
    x0 = core_x0 + math.ceil((rect[0] - core_x0) / SITE - 1e-6) * SITE
    nc = max(1, int((rect[2] - x0) / CELL_W + 1e-6))
    depth = rect[3] - rect[1]
    d1 = (math.ceil(STRIP_K * n / nc - 1e-9) + 1) * ROW
    dens = n / (nc * CELL_W * d1)
    fit = int(depth / d1 + 1e-9)
    rows = 1
    if asked > rows:
        rows = max(rows, min(asked, fit))
    need = 1
    if target:
        need = int(math.ceil(dens / target - 1e-9))
        rows = max(rows, min(need, max(1, fit)))
    return dict(nc=nc, d1=round(d1, 3), dens=round(dens, 3), need=need, fit=fit, rows=rows,
                final=round(dens / rows, 3), overflow=round(d1 / depth, 3))


def rings(kd, env, text):
    groups, multi = ring_groups(kd)
    if not groups:
        return []
    params, pins = ring_params(text), bus_pins(kd)
    ca = core_area(env, kd)
    target = float(env.get("OT_CLAND_STRIP_DENS") or 0)
    asked = int(float(env.get("OT_CLAND_STRIP_ROWS") or 0))
    pinslot = env.get("OT_CLAND_PINSLOT") == "1"
    out, seen = [], set()
    for prefix, bus, tag, rect in groups:
        if bus in seen or "+ff" not in tag:
            continue
        seen.add(bus)
        p = params.get(prefix)
        if not p:
            continue
        n = ring_flops(p[0], p[1])
        rects = [r for pf, b, t, r in groups if b == bus]
        area = sum((r[2] - r[0]) * (r[3] - r[1]) for r in rects)
        e = dict(bus=bus, w=p[0], depth=p[1], flops=n, rect=list(rect), nrects=len(rects), area=round(area, 1),
                 area_fill=round(n * DFF_UM2 / area, 3), face=None)
        face = strip_face(pins.get(bus), rect) if pinslot and bus not in multi else None
        if face:
            e["face"] = face
            xs = [q[0] for q in pins[bus]]
            lo, hi = min(xs), max(xs)
            e["pin_x"] = [round(lo, 2), round(hi, 2)]
            e["pin_cover"] = round(max(0.0, min(hi, rect[2]) - max(lo, rect[0])) / max(1e-9, hi - lo), 3)
            e.update(strip_law(n, rect, ca[0], target, asked))
        out.append(e)
    return out


# ---------------------------------------------------------------- BANK
BS_RE = re.compile(r"^dict set ff_bit_sites \{([^,}]+),(\d+),(\d+)\} \{([-0-9.eE+]+) ([-0-9.eE+]+)\}")
BC_RE = re.compile(r"^dict set ff_bit_site_cells \{([^}]+)\} \{([0-9.]+) ([0-9.]+)\}")


def ft_banks(kd):
    p = kd / "ft_bit_sites.tcl"
    sites, cells = defaultdict(list), {}
    if not p.is_file():
        return {}, {}
    for ln in p.read_text(errors="replace").splitlines():
        m = BS_RE.match(ln)
        if m:
            sites[(m[1], int(m[2]))].append((float(m[4]), float(m[5])))
            continue
        m = BC_RE.match(ln)
        if m:
            cells[m[1]] = (float(m[2]), float(m[3]))
    return sites, cells


def ft_paths(kd):
    """{slot: [(x, y), ...]} the slot route polyline of ft_stations.txt (pin centroid, stations, pin centroid)"""
    p = kd / "ft_stations.txt"
    out = {}
    if p.is_file():
        for ln in p.read_text(errors="replace").splitlines():
            f = ln.split()
            if ln.startswith("#") or len(f) < 8:
                continue
            xy = [float(v) for v in f[4:]]
            out[f[0]] = list(zip(xy[0::2], xy[1::2]))
    return out


def _seg_hits(p, q, r):
    """axis-parallel segment p-q crosses the open rect r"""
    x0, x1 = sorted((p[0], q[0]))
    y0, y1 = sorted((p[1], q[1]))
    return x0 < r[2] and x1 > r[0] and y0 < r[3] and y1 > r[1]


def _leg_hits(p, q, r):
    """either L route of the leg crosses r"""
    return any(_seg_hits(p, c, r) or _seg_hits(c, q, r) for c in ((q[0], p[1]), (p[0], q[1])))


def banks(kd):
    sites, cells = ft_banks(kd)
    if not sites:
        return []
    paths = ft_paths(kd)
    pins = bus_pins(kd)
    width = {}
    for (s, j), v in sites.items():
        width[s] = max(width.get(s, 0), len(v))
    full = {}                                 # slot route: in pin, stations, out pin
    for t, pts in paths.items():
        o = pins.get(f"{t}_o") or []
        full[t] = pts + ([(sum(p[0] for p in o) / len(o), sum(p[1] for p in o) / len(o))] if o else [])
    out = []
    for (s, j), v in sorted(sites.items()):
        cw, ch = cells.get(s, (1.404, ROW))
        xs, ys = [a[0] for a in v], [a[1] for a in v]
        bb = (min(xs), min(ys), max(xs) + cw, max(ys) + ch)
        w, h = bb[2] - bb[0], bb[3] - bb[1]
        pts = full.get(s) or []
        horiz = None
        if len(pts) > j:
            a, b = pts[j - 1], pts[min(j + 1, len(pts) - 1)]
            horiz = abs(b[0] - a[0]) >= abs(b[1] - a[1])
        if horiz is None:
            horiz = w >= h
        cut = h if horiz else w
        out.append(dict(slot=s, stage=j, bits=len(v), bbox=[round(a, 2) for a in bb], w=round(w, 2), h=round(h, 2),
                        horiz=horiz, fill=round(len(v) * DFF_UM2 / (w * h), 3), env_fill=round(len(v) * cw * ch / (w * h), 3),
                        wires_per_row=round(2 * len(v) * ROW / h, 2), escape=round(2 * len(v) / (cut * TRACKS_PER_UM), 3),
                        cross=[], cross_bits=0))
    # a bus that TURNS inside this bank: a foreign station bank overlapping it whose own travel is at right angles and
    # whose leg out of it passes across this bank's span
    for e in out:
        bb = e["bbox"]
        for f in out:
            if f["slot"] == e["slot"] or f["horiz"] == e["horiz"]:
                continue
            fb = f["bbox"]
            if not (bb[0] < fb[2] + NEAR_UM and bb[2] > fb[0] - NEAR_UM and bb[1] < fb[3] + NEAR_UM and bb[3] > fb[1] - NEAR_UM):
                continue
            if f["slot"] not in e["cross"]:
                e["cross"].append(f["slot"])
                e["cross_bits"] += f["bits"]
    return out


# ---------------------------------------------------------------- PAD
PD_RE = re.compile(r"\bot_dp_dly\s*#\s*\(\s*\.W\(\s*1\s*\)\s*,\s*\.D\(\s*(\d+)\s*\)\s*\)\s*u_pd(\d+)_(\w+?)_(\d+)(_sg\d+)?\s*\(")


def pads(kd, env, text, ptype):
    g = {}
    for m in PD_RE.finditer(text):
        e = g.setdefault((int(m[2]), m[3]), dict(bits=set(), flops=0, seg=False))
        e["bits"].add(int(m[4]))
        e["flops"] += int(m[1])
        e["seg"] = e["seg"] or bool(m[5])
    if not g:
        return []
    pins = bus_pins(kd)
    relay = ptype.get("relay_sites") or {}
    seated = defaultdict(set)
    for k in relay:
        m = re.match(r"u_pd(\d+)_(\w+?)_(\d+)(?:_sg\d+)?[./]", k)
        if m:
            seated[(int(m[1]), m[2])].add(int(m[3]))
    mode = (env.get("OT_PAD_CHAIN_SITE") or "").strip()
    tool = kd / "pad_chain_site.tcl"
    tool_sg = tool.is_file() and "_sg[0-9]" in tool.read_text(errors="replace")
    out = []
    for (d, bus), e in sorted(g.items()):
        pts = pins.get(bus) or []
        win = 0.0
        if pts:
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            win = max(max(xs) - min(xs), max(ys) - min(ys))
        nb = len(e["bits"])
        unsited_bits = nb - len(seated.get((d, bus), set()) & e["bits"])
        hooked = mode in ("unsited", "auto", "all") and tool.is_file() and (tool_sg or not e["seg"])
        out.append(dict(bus=bus, pad=d, bits=nb, flops=e["flops"], segmented=e["seg"], window_um=round(win, 2),
                        unsited_flops=int(e["flops"] * unsited_bits / max(1, nb)), mode=mode or "off",
                        tool_sg=tool_sg, hooked=hooked))
    return out


def analyze(kd):
    kd = Path(kd)
    env = config_env(kd)
    text = bound_text(kd)
    name = env.get("DESIGN_NICKNAME") or kd.name
    pd = pads(kd, env, text, {})
    if any(judge_pad(p) for p in pd):         # the plan (large) is read only to look up the seats of a suspect pad
        pd = pads(kd, env, text, plan_type(kd, kd.name))
    return dict(kit=str(kd), type=kd.name, name=name, rings=rings(kd, env, text), banks=banks(kd), pads=pd)


# ---------------------------------------------------------------- judgement and fix
RING_FINAL_MAX = 1.2            # FIRM ring flops per um2 of face strip after the rows the band depth allows
RING_PIN_COVER_MIN = 0.5        # share of the bus pin span lying over the band
BANK_FILL_MAX = 0.25
BANK_WPR_MAX = 15.0             # usable horizontal tracks per row (M2 + M4 + M6) vs bus in + bus out per row
BANK_MIN_BITS = 256
PAD_STRIP_UM = 17.0
PAD_FILL_MAX = 1.0


def judge_ring(r):
    # rows short alone is not enough: signed types route with the identical strip (slice_station__t25 ft2_i, sle_hc0 rsf_i:
    # 1.33 flops/um2, GRT 0) when the band sits under its own pins.  It fails when the bus also leaves the band sideways.
    return (bool(r["face"]) and r["flops"] >= RING_MIN_FLOPS and r["need"] > r["fit"] and r["final"] > RING_FINAL_MAX
            and r.get("pin_cover", 0.0) < RING_PIN_COVER_MIN)


def judge_bank(b):
    return (b["horiz"] and b["bits"] >= BANK_MIN_BITS and b["env_fill"] > BANK_FILL_MAX
            and b["wires_per_row"] > BANK_WPR_MAX and b["cross_bits"] >= BANK_MIN_BITS)


def pad_fill(p):
    return p["unsited_flops"] * DFF_UM2 / max(1.0, p["window_um"] * PAD_STRIP_UM)


def judge_pad(p):
    # segmented only: signed types route with unsegmented unsited pads of the same size (sle_hc* b_hw_i, sle_stm* x_su_*)
    return (p["segmented"] and not p["hooked"] and p["unsited_flops"] >= PAD_MIN_FLOPS and p["window_um"] > 0
            and pad_fill(p) > PAD_FILL_MAX)


def fix_ring(r, core_x0, target):
    """the smallest change of the band that holds the rows it needs, verified by the same law.
    -> dict(deeper=..., wider=...).  findings() takes the first that is clear of cores and sibling bands."""
    n, rect = r["flops"], r["rect"]
    ny = int(math.ceil((r["need"] * r["d1"]) / ROW - 1e-9)) * ROW
    if r["face"] == "N":                      # the strip hangs from the N (pin) edge: grow away from it (south)
        deeper = [rect[0], round(rect[3] - ny, 3), rect[2], rect[3]]
    else:
        deeper = [rect[0], rect[1], rect[2], round(rect[1] + ny, 3)]
    depth = rect[3] - rect[1]
    wider = None
    for k in range(1, 4000):
        w = rect[2] - rect[0] + k * CELL_W
        t = [rect[0], rect[1], round(rect[0] + w, 3), rect[3]]
        law = strip_law(n, t, core_x0, target, 0)
        if law["fit"] >= law["need"] or law["final"] <= RING_FINAL_MAX:
            wider = (t, law)
            break
    out = dict(deeper=dict(rect=deeper, law=strip_law(n, deeper, core_x0, target, 0), depth_um=round(ny, 2),
                           from_um=round(depth, 2)))
    if wider:
        out["wider"] = dict(rect=wider[0], law=wider[1], width_um=round(wider[0][2] - wider[0][0], 2))
    return out


def _clear(rect, boxes, bound):
    if rect[0] < bound[0] - 1e-6 or rect[1] < bound[1] - 1e-6 or rect[2] > bound[2] + 1e-6 or rect[3] > bound[3] + 1e-6:
        return False
    return not any(rect[0] < b[2] and rect[2] > b[0] and rect[1] < b[3] and rect[3] > b[1] for b in boxes)


def type_boxes(ptype):
    out = []
    for h in list(ptype.get("hard_cores") or []) + [c for c in (ptype.get("contents") or []) if isinstance(c, dict) and c.get("lef")]:
        try:
            (x, y), (w, hh) = h["origin_um"], h["outline_um"]
        except (KeyError, TypeError, ValueError):
            continue
        if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
            w, hh = hh, w
        out.append((x - 2.16, y - 2.16, x + w + 2.16, y + hh + 2.16))
    return out


BANK_MOVE_UM = 60.0             # a station moved farther than this changes its hops: plan change
BANK_FILL_FIX = 0.20            # the fill that routes at the same spot in the sibling type (slw_sc_v1: 0.18)


def bank_stretch(b):
    """x-width factor that brings the bank's site-envelope fill down to BANK_FILL_FIX"""
    return b["env_fill"] / BANK_FILL_FIX


def findings(kd, res=None, fix_rows=None):
    """-> list of WARN lines (one per finding, with the fix)"""
    kd = Path(kd)
    res = res or analyze(kd)
    tn = res["type"]
    env = config_env(kd)
    ca = core_area(env, kd)
    target = float(env.get("OT_CLAND_STRIP_DENS") or 0)
    lines = []
    bad_r = [r for r in res["rings"] if judge_ring(r)]
    bad_b = [b for b in res["banks"] if judge_bank(b)]
    bad_p = [p for p in res["pads"] if judge_pad(p)]
    pt = plan_type(kd, tn) if (bad_r or bad_b) else {}
    cores = type_boxes(pt)
    others = {r["bus"]: tuple(r["rect"]) for r in res["rings"]}
    for r in bad_r:
        fx = fix_ring(r, ca[0], target)
        boxes = cores + [v for k, v in others.items() if k != r["bus"]]
        pick = None
        for k in ("deeper", "wider"):
            c = fx.get(k)
            if c and _clear(c["rect"], boxes, ca) and c["law"]["final"] <= RING_FINAL_MAX:
                pick = (k, c)
                break
        if pick:
            how = (f"fix: {pick[0]} band to {[round(v, 3) for v in pick[1]['rect']]} (rows {pick[1]['law']['rows']} of need "
                   f"{pick[1]['law']['need']}, {pick[1]['law']['final']} flops/um2; clear of cores and sibling bands)")
            if fix_rows is not None:
                fix_rows.append(dict(type=tn, kind="ring", path=f"partition_types.{tn}.clock.landing_contract.bands.{r['bus']}.rect_um",
                                     old=r["rect"], new=pick[1]["rect"]))
        else:
            d, w = fx["deeper"], fx.get("wider")
            how = (f"NEEDS PLAN CHANGE: no clear space at the band (needs depth {d['depth_um']} um, has {d['from_um']}"
                   + (f", or width {w['width_um']} um, has {r['rect'][2] - r['rect'][0]:.2f}" if w else "")
                   + f"); move or split the band, or cut ring DEPTH {r['depth']} (lane latency)")
        lines.append(f"WARN {CHECK} RING {tn} {r['bus']}: {r['flops']} flops (W {r['w']} DEPTH {r['depth']}) in a "
                     f"{r['rect'][2] - r['rect'][0]:.1f} x {r['rect'][3] - r['rect'][1]:.1f} um {r['face']}-face band: "
                     f"{r['nc']} columns need rows {r['need']}, band holds {r['fit']}, strip {r['final']} flops/um2, and only "
                     f"{r['pin_cover']:.0%} of its pins (x {r['pin_x'][0]:.0f}..{r['pin_x'][1]:.0f}) lie over the band; {how} "
                     f"[also move the band under its pins if the plan can]")
    for b in bad_b:
        f = bank_stretch(b)
        x0, y0, x1, y1 = b["bbox"]
        nw = (x1 - x0) * f
        part = [o["bbox"] for o in res["banks"] if o["slot"] in b["cross"]
                and o["bbox"][1] < y1 + NEAR_UM and o["bbox"][3] > y0 - NEAR_UM and o["bbox"][0] < x1 + nw and o["bbox"][2] > x0 - nw]
        # wider, and off the turning bus: just east of it, just west of it, else wider in place
        cand = []
        if part:
            ex, wx = max(p[2] for p in part) + NEAR_UM + 0.5, min(p[0] for p in part) - NEAR_UM - 0.5
            cand = [(ex, y0, ex + nw, y1), (wx - nw, y0, wx, y1)]
        cand += [(x0, y0, x0 + nw, y1), (x1 - nw, y0, x1, y1), ((x0 + x1 - nw) / 2, y0, (x0 + x1 + nw) / 2, y1)]
        cand = [c for c in cand if abs((c[0] + c[2]) / 2 - (x0 + x1) / 2) <= BANK_MOVE_UM]
        boxes = cores + [tuple(o["bbox"]) for o in res["banks"] if (o["slot"], o["stage"]) != (b["slot"], b["stage"])]
        pick = next((c for c in cand if _clear(c, boxes, ca)), None)
        if pick:
            how = (f"fix: re-seat stage {b['stage']} over x {pick[0]:.1f}..{pick[2]:.1f} ({nw:.1f} um wide, fill "
                   f"{b['env_fill'] / f:.2f}), same station count")
            if fix_rows is not None:
                fix_rows.append(dict(type=tn, kind="bank", slot=b["slot"], stage=b["stage"], old_bbox=b["bbox"],
                                     new_x=[round(pick[0], 3), round(pick[2], 3)]))
        else:
            how = (f"NEEDS PLAN CHANGE: no clear {nw:.1f} um wide spot at this station; move the station 30-40 um out of the "
                   f"crossing bus column, or add a station")
        lines.append(f"WARN {CHECK} BANK (advisory) {tn} {b['slot']} st{b['stage']}: {b['bits']} flops fill {b['env_fill']:.2f} in "
                     f"{b['w']:.1f} x {b['h']:.1f} um, {b['wires_per_row']} pin wires per row (> {BANK_WPR_MAX:g} tracks), with the bus of "
                     f" {','.join(b['cross'])} ({b['cross_bits']} bits); {how}")
    for p in bad_p:
        old = p["mode"] in ("unsited", "auto", "all")
        why = ("the kit's pad_chain_site.tcl does not read _sg segments" if old else f"OT_PAD_CHAIN_SITE={p['mode']}")
        fx = ("OT_PAD_CHAIN_SITE=auto with pad_chain_site.tcl >= e41514cf89b4 (no plan change); the place log must read "
              "'chains N of N sited', else plan relay_sites rows for these pads")
        lines.append(f"WARN {CHECK} PAD {tn} u_pd{p['pad']}_{p['bus']}: {p['bits']} bits x {p['pad']} = {p['unsited_flops']} flops "
                     f"nothing sites ({why}), pin window {p['window_um']} um: fill {pad_fill(p):.1f} of a {PAD_STRIP_UM:g} um "
                     f"strip, GPL collapses them onto the window; fix: {fx}")
        if fix_rows is not None:
            fix_rows.append(dict(type=tn, kind="pad", bus=p["bus"], env={"OT_PAD_CHAIN_SITE": "auto"}))
    return lines


def stoppers(lines):
    """the findings that may stop a kit (zero false positives on signed kits): RING and PAD, never BANK"""
    return [x for x in lines if x.startswith((f"WARN {CHECK} RING ", f"WARN {CHECK} PAD "))]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kits", nargs="+")
    ap.add_argument("--json")
    ap.add_argument("--fix-rows")
    ap.add_argument("--stop", action="store_true", default=os.environ.get("OT_REGCAP") == "stop")
    a = ap.parse_args(argv)
    rows, out, stop_nf = [], [], 0
    for k in a.kits:
        res = analyze(k)
        ln = findings(k, res, rows)
        stop_nf += len(stoppers(ln))
        for x in ln:
            print(x)
        print(f"{CHECK} {res['type']}: {len(res['rings'])} ring bands, {len(res['banks'])} station banks, "
              f"{len(res['pads'])} pad groups, {len(ln)} finding(s)")
        out.append(dict(res, findings=ln))
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n")
    if a.fix_rows:
        Path(a.fix_rows).write_text(json.dumps(rows, indent=1) + "\n")
    return 1 if a.stop and stop_nf else 0


if __name__ == "__main__":
    sys.exit(main())
