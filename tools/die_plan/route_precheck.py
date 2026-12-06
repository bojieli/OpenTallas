#!/usr/bin/env python3
"""ROUTE-PRECHECK (ROUTE-ROOT R1-R4, 12-06): static routing-demand precheck of a die plan.  Plan + core LEF / pin files only, minutes, no kit, no netlist.

ADVISORY by default: it prints findings and exits 0.  `--block` (a later owner decision, not wired anywhere) makes any FLAG exit 1.

    route_precheck.py PLAN [--types RE] [--repo ROOT] [--rules R1,R2,R3,R4] [--json OUT] [--tsv OUT] [--signed-pairs JSON] [--kit KIT_DIR ...] [--block]

R1 FACE     every facing hard-core pair (abut_g0 pair table, gap 0 INCLUDED, scan to SCAN_UM): need_um = max(10.8, unrouted facing pins x 0.048 / (3 x 0.6)),
            snapped up to 4.32.  FLAG when gap < need_um.  Pin pairs that sit pin on pin do not count as unrouted, so an abutted pair is flagged on the
            10.8 um floor: gap 0 passes only for a pair with a merged-DRC-clean signed tile record (--signed-pairs, a JSON list of {"a": module, "b": module}
            or ["modA", "modB"]; default <die dir>/signed_tile_pairs.json when present).
R2 CHANNEL  every channel between two facing cores (run >= 20 um, gap <= 60 um): bits of the planned legs (internal_stations / ft_slots, straight line) that run
            along it vs its tracks (gap x 60 tracks/um, fitted, see CH_TRACKS_PER_UM; R1 keeps the 37.5 of the pin-escape formula).  use = bits / tracks; FLAG > 0.7; the width that gives 0.7 is printed.
            Over-core band: adv_route_demand.grid() on the ft bundles (RUDY over M6/M7 above the core OBS) is printed as information only: it reads
            the same on the failing and the routed t60 plan (84-85 hot gcells), so it cannot flag.  The core-to-outline strip counts as a channel.
R3 PILE     10 um bins of FIRM sites (relay_sites, station regs x bits, ft bit sites, landing-band flops spread over the band): cell area (0.2916 um2 per flop,
            or bit_site_cell_um) / free bin area; FLAG > 0.5, or track use > 1.0 (adv grid util of the ft bundles) in a bin whose utilisation is above 0.25
            (t60 control NW corner: 0.46 and 2.06; ft_track_use read 1.94 before the DRT divergence).
R4 VIEW     (a) core LEF edge lint: an M4 / M5 pin or OBS rectangle whose line END stops 0 < d < EOL_UM short of the macro boundary (the BFTILE / ETILE
            marker class: M4.S.5, M5.S.5, V4 cuts across the seam; the LEF carries no V4 cuts, so the lint sees line ends only), counted for cores that face
            another core under 10.8 um; (b) no relay / pad site inside a facing channel (< 10.8 um); (c) --kit: edge-obstruction hooks (kit_contract).

Calibration (ROUTE-ROOT.md, measured results of other lanes; this tool did not reproduce them): t60 GRT overflow 45,514 control / 13,798 court strip / 3,502
macros +34.56 um + 40 um band / 152 shift +60.48 um / 1 with a 60 um band; HEAD colfix channel 8.16 um failed, 14.88 um routed; t74 one SRAM moved into the gap
37 -> 0; t60 DRT divergence corner at 40-63 % local utilisation with ft_track_use 1.94.  The threshold constants below are the only tuning knobs.
"""
import argparse
import collections
import gzip
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import abut_g0 as AG  # noqa: E402
import adv_route_demand as RD  # noqa: E402
import route_supply as RS  # noqa: E402
import kit_contract as KC  # noqa: E402

SCHEMA = "opentallas.route_precheck.v1"
RULES = ("R1", "R2", "R3", "R4")
FLOOR_UM = KC.MIN_CHANNEL_UM           # 10.8
SCAN_UM = 80.0                         # pairs wider than any plausible need are not listed
PIN_PITCH, LAYERS, FILL = 0.048, 3.0, 0.6
CH_RUN_UM, CH_MAX_UM = 20.0, 90.0
STATION_USE_FLAG = 6.0               # station legs (straight line) in a channel: flag only far above the A2 plan that routed (3.06); UNCALIBRATED
CH_USE_FLAG = 0.7
TRACKS_PER_UM = LAYERS * FILL / PIN_PITCH          # 37.5, R1 pin escape (ROUTE-ROOT)
CH_TRACKS_PER_UM = 60.0   # R2: M3 + M5 + M7 raw pitches give 64.3 tracks/um; fitted x0.93 on ONE routed point (t60 A2 band plan, 3,036 ft bits along a 77.76 um strip, GRT overflow 1) and one failed (control 17.28 um, 1,932 bits)
BAND_HOT_UTIL, BAND_MIN_CELLS = 0.7, 4
BIN_UM = 10.0
FLOP_UM2 = 0.2916                      # DFF 20 CPP x 0.054 x 0.27
PILE_UTIL, PILE_TRACK = 0.5, 1.0
PILE_TRACK_MIN_UTIL = 0.25            # a bus rail through a nearly empty bin (4.4 track use, 0.03 utilisation on the routed t60 band) is R2's business, not a pile
EOL_UM = 0.1
EPS = 1e-3
MAX_EX = 3


def _cache_json():
    """pin tables are read once per path across all types (a column type holds 75-102 cores)"""
    orig = RS.read_json
    memo = {}

    def cached(p):
        k = str(p)
        if k not in memo:
            memo[k] = orig(p)
        return memo[k]
    RS.read_json = cached
    return orig


def need_um(unrouted):
    return round(max(FLOOR_UM, (unrouted or 0) * PIN_PITCH / (LAYERS * FILL)), 2)


def load_signed_pairs(path):
    """-> set of frozenset({module_a, module_b}) with a merged-DRC-clean signed tile record"""
    out = set()
    if path and Path(path).is_file():
        for e in json.loads(Path(path).read_text()):
            a, b = (e["a"], e["b"]) if isinstance(e, dict) else e
            out.add(frozenset((a, b)))
    return out


# ------------------------------------------------------------------------------------------------ R1
def r1_face(tn, t, die_dir, repo, signed):
    cfg = dict(AG.DEFAULTS, channel_um=SCAN_UM)
    out = []
    for r in AG.type_pairs(tn, t, die_dir, repo, cfg):
        gap, k = r["gap_um"], r["kind"]
        if k == "overlap":
            out.append(dict(r, need=FLOOR_UM, why="overlap"))
            continue
        un = r.get("unrouted")
        nd = need_um(un) if un is not None else FLOOR_UM
        if gap >= nd - EPS:
            continue
        if gap <= EPS and frozenset((r.get("a_module"), r.get("b_module"))) in signed:
            continue
        out.append(dict(r, need=nd, why="abutted" if gap <= EPS else ("no_pins" if k == "no_pins" else "narrow")))
    return out


# ------------------------------------------------------------------------------------------------ R2
def channel_rects(cores):
    """[(gap, axis, run, rect (x0, y0, x1, y1), a, b)] facing core pairs, run >= CH_RUN_UM, 0 <= gap <= CH_MAX_UM; axis = direction of the channel's length"""
    out = []
    for i in range(len(cores)):
        for j in range(i + 1, len(cores)):
            a, b = cores[i], cores[j]
            ox = min(a[2], b[2]) - max(a[0], b[0])
            oy = min(a[3], b[3]) - max(a[1], b[1])
            if ox >= CH_RUN_UM and oy <= EPS:
                gap = -oy
                y0, y1 = (a[3], b[1]) if a[3] <= b[1] else (b[3], a[1])
                out.append((gap, "x", ox, (max(a[0], b[0]), y0, min(a[2], b[2]), y1), a[5], b[5]))
            elif oy >= CH_RUN_UM and ox <= EPS:
                gap = -ox
                x0, x1 = (a[2], b[0]) if a[2] <= b[0] else (b[2], a[0])
                out.append((gap, "y", oy, (x0, max(a[1], b[1]), x1, min(a[3], b[3])), a[5], b[5]))
    return [c for c in out if c[0] <= CH_MAX_UM + EPS]


def _clip_len(x0, y0, x1, y1, rect):
    """(dx, dy) extent of segment (x0, y0)-(x1, y1) inside rect (Liang-Barsky); (0, 0) when it misses"""
    rx0, ry0, rx1, ry1 = rect
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - rx0), (dx, rx1 - x0), (-dy, y0 - ry0), (dy, ry1 - y0)):
        if abs(p) < 1e-12:
            if q < 0:
                return 0.0, 0.0
            continue
        r = q / p
        if p < 0:
            t0 = max(t0, r)
        else:
            t1 = min(t1, r)
        if t0 > t1:
            return 0.0, 0.0
    return abs(dx) * (t1 - t0), abs(dy) * (t1 - t0)


def _outline_cores(t):
    """pseudo cores for the strip between a core and the type outline (the t60 17 um W strip beside ve_m)"""
    W, H = map(float, t["outline_um"])
    big = 1e4
    return [(-big, -big, 0.0, big, 5, "OUTLINE_W"), (W, -big, W + big, big, 5, "OUTLINE_E"),
            (-big, -big, big, 0.0, 5, "OUTLINE_S"), (-big, H, big, H + big, 5, "OUTLINE_N")]


def _along_bits(legs, axis, gap, rect):
    bits = 0
    labs = collections.Counter()
    for (x0, y0, x1, y1, n, lab) in legs:
        if n <= 0:
            continue
        dx, dy = _clip_len(x0, y0, x1, y1, rect)
        along, across = (dx, dy) if axis == "x" else (dy, dx)
        if along >= CH_RUN_UM and along >= across:
            bits += n
            labs[lab] += n
    return bits, labs


def r2_channels(tn, t):
    """channels between facing cores and between a core and the outline.  ft bundles use it at full weight (calibrated on the t60 dose-response: strip 17.28 um
    1,932 ft bits = 1.86 failed GRT (45,514 overflow), the 77.76 um band plan with 3,036 ft bits = 0.65 routed (GRT overflow 1)); station legs are reported apart (they hop over cores on M6 / M7)"""
    cores = RD.core_boxes(t)
    allc = cores + _outline_cores(t)
    ft = [l for l in RD.legs(t) if l[5].startswith("ft ")]
    st = [l for l in RD.legs(t) if not l[5].startswith("ft ")]
    rows = []
    for gap, axis, run, rect, a, b in channel_rects(allc):
        fb, labs = _along_bits(ft, axis, gap, rect)
        sb, _ = _along_bits(st, axis, gap, rect)
        if not fb and not sb:
            continue
        tr = CH_TRACKS_PER_UM * max(gap, 0.5)
        rows.append(dict(a=a, b=b, gap_um=round(gap, 3), axis=axis, run_um=round(min(run, 1e4), 1), ft_bits=fb, ft_use=round(fb / tr, 2), station_bits=sb,
                         station_use=round(sb / tr, 2), use=round(fb / tr, 2), need_um=round(fb / (CH_TRACKS_PER_UM * CH_USE_FLAG), 2), top=[k for k, _ in labs.most_common(2)],
                         flag=(fb / tr > CH_USE_FLAG) or ((fb + sb) / tr > STATION_USE_FLAG)))
    return rows


def r2_band(tn, t):
    """-> (hot gcells over cores, largest connected hot region over cores, peak util) from the adv_route_demand grid"""
    if not t.get("ft_slots") or not t.get("outline_um"):
        return None
    gr = RD.grid(dict(t, internal_stations=[]))        # ft bundles only: the stations hop over cores and were never the failing load (t60 A2 routed with them)
    regs = RD._regions(gr, BAND_HOT_UTIL)
    best, hot = 0, 0
    peak = 0.0
    for r in regs:
        n = sum(1 for a, b in r if gr["owner"][a][b])
        hot += n
        best = max(best, n)
        peak = max(peak, max(gr["util"][a][b] for a, b in r))
    return dict(hot_core_gcells=hot, worst_region_core_gcells=best, peak_util=round(peak, 2), gcell_um=gr["G"])


# ------------------------------------------------------------------------------------------------ R3
def _cell_um2(t):
    for f in t.get("ft_slots") or []:
        c = f.get("bit_site_cell_um")
        if c:
            return float(c[0]) * float(c[1])
    return FLOP_UM2


def pile_sites(t):
    """[(x, y, area_um2)] FIRM sites of a type (relay sites, ft bit sites / regs; landing bands are added in r3_pile)"""
    a1 = _cell_um2(t)
    out = []
    for name, xy in (t.get("relay_sites") or {}).items():
        try:
            out.append((float(xy[0]), float(xy[1]), a1))
        except (TypeError, ValueError, IndexError):
            continue
    # internal_stations regs_um are bank anchors the placer spreads (a 668-bit station is 195 um2 at one point), not fixed sites: left out; ft bit sites,
    # relay sites and landing bands are the FIRM ones (the t60 NW corner of the DRT divergence: ft + band sites 0.46 utilisation, ft track use 2.06)
    for f in t.get("ft_slots") or []:
        bs = f.get("bit_sites_um")
        if bs:
            for grp in bs:
                for p in grp if grp and isinstance(grp[0], (list, tuple)) else [grp]:
                    out.append((float(p[0]), float(p[1]), a1))
        else:
            n = int(f.get("width") or 0)
            for p in f.get("regs_um") or []:
                out.append((float(p[0]), float(p[1]), a1 * n))
    return out


def _spread(area, x, y, a, W, H):
    """put cell area `a` around (x, y): the cells need a / PILE_UTIL um2 to sit at the pile limit, so they are laid over that square (not on one point)"""
    s = max(math.sqrt(a / PILE_UTIL), 1.0)
    x0, x1, y0, y1 = max(0.0, x - s / 2), min(W, x + s / 2), max(0.0, y - s / 2), min(H, y + s / 2)
    if x1 <= x0 or y1 <= y0:
        return
    tot = (x1 - x0) * (y1 - y0)
    for i in range(int(x0 // BIN_UM), int(x1 // BIN_UM) + 1):
        for j in range(int(y0 // BIN_UM), int(y1 // BIN_UM) + 1):
            ov = max(0.0, min(x1, (i + 1) * BIN_UM) - max(x0, i * BIN_UM)) * max(0.0, min(y1, (j + 1) * BIN_UM) - max(y0, j * BIN_UM))
            if ov > 0:
                area[(i, j)] += a * ov / tot


def r3_pile(tn, t, grid=None):
    W, H = map(float, t["outline_um"])
    area = collections.defaultdict(float)
    for x, y, a in pile_sites(t):
        _spread(area, x, y, a, W, H)
    bands = ((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or []
    for b in (bands.values() if isinstance(bands, dict) else bands):
        if not isinstance(b, dict):
            continue
        r, nf = b.get("rect_um"), b.get("padded_data_storage_flops")
        if r and nf:
            x0, y0, x1, y1 = map(float, r)
            cells = [(i, j) for i in range(int(x0 // BIN_UM), int(x1 // BIN_UM) + 1) for j in range(int(y0 // BIN_UM), int(y1 // BIN_UM) + 1)]
            for c in cells:
                area[c] += int(nf) * FLOP_UM2 / len(cells)
    cores = RD.core_boxes(t)
    rows = []
    for (i, j), a in area.items():
        bx0, by0, bx1, by1 = i * BIN_UM, j * BIN_UM, min((i + 1) * BIN_UM, W), min((j + 1) * BIN_UM, H)
        free = (bx1 - bx0) * (by1 - by0)
        for c in cores:
            free -= max(0.0, min(bx1, c[2]) - max(bx0, c[0])) * max(0.0, min(by1, c[3]) - max(by0, c[1]))
        if free < 10.0:
            continue
        u = a / free
        tr = grid["util"][i][j] if grid and i < grid["nx"] and j < grid["ny"] else 0.0
        if u > PILE_UTIL or (tr > PILE_TRACK and u > PILE_TRACK_MIN_UTIL):
            rows.append(dict(x=round(bx0), y=round(by0), site_util=round(u, 2), track_use=round(tr, 2)))
    rows.sort(key=lambda r: -(max(r["site_util"] / PILE_UTIL, r["track_use"] / PILE_TRACK)))
    return rows


# ------------------------------------------------------------------------------------------------ R4
_LEF = {}


def lef_line_ends(path, macro):
    """{face: n} M4 / M5 rectangles of the LEF (pins + OBS) whose line end stops 0 < d < EOL_UM short of the macro boundary; {} when unreadable"""
    key = (str(path), macro)
    if key in _LEF:
        return _LEF[key]
    out = {}
    try:
        sh = RS.lef_shapes(Path(path).read_text(errors="replace"), macro)
    except OSError:
        sh = None
    if sh:
        W, H, obs, pins = sh
        rects = [r for L in ("M4", "M5") for r in obs.get(L, [])] + [(r) for L in ("M4", "M5") for r, _pg in pins.get(L, [])]
        lay = [L for L in ("M4", "M5") for _ in obs.get(L, [])] + [L for L in ("M4", "M5") for _ in pins.get(L, [])]
        for (x0, y0, x1, y1), L in zip(rects, lay):
            w, h = x1 - x0, y1 - y0
            if L == "M4" and w > h:           # horizontal line: its ends are the W / E edges
                for f, d in (("W", x0), ("E", W - x1)):
                    if EPS * 0 < d < EOL_UM:
                        out[f] = out.get(f, 0) + 1
            elif L == "M5" and h > w:
                for f, d in (("S", y0), ("N", H - y1)):
                    if 0 < d < EOL_UM:
                        out[f] = out.get(f, 0) + 1
    _LEF[key] = out
    return out


def r4_view(tn, t, repo, die_dir, pairs):
    rows = []
    hc = {h.get("inst"): h for h in t.get("hard_cores") or []}
    for r in pairs:
        if r["gap_um"] >= FLOOR_UM - EPS:
            continue
        for end in ("a", "b"):
            h = hc.get(r[end])
            if not h or not h.get("lef"):
                continue
            n = lef_line_ends(RS.find_ref(h["lef"], repo), h.get("module"))
            if n:
                rows.append(dict(kind="line_end", core=h.get("inst"), pair="%s|%s" % (r["a"], r["b"]), gap_um=r["gap_um"], ends=n))
    cores = RD.core_boxes(t)
    ch = [c for c in channel_rects(cores) if c[0] < FLOOR_UM - EPS]
    for name, xy in (t.get("relay_sites") or {}).items():
        try:
            x, y = float(xy[0]), float(xy[1])
        except (TypeError, ValueError, IndexError):
            continue
        for gap, axis, run, rect, a, b in ch:
            if rect[0] - 1 <= x <= rect[2] + 1 and rect[1] - 1 <= y <= rect[3] + 1:
                rows.append(dict(kind="seam_site", site=name, at=[x, y], pair="%s|%s" % (a, b), gap_um=round(gap, 3)))
                break
    return rows


# ------------------------------------------------------------------------------------------------ driver
def analyze(raw, plan_dir, repo=None, types=None, rules=RULES, signed=None):
    repo = Path(repo or HERE.parents[1]).resolve()
    plan_dir = Path(plan_dir)
    die = (raw.get("die") or {}).get("name") or plan_dir.name
    die_dir = repo / "physical" / "die_plan" / die
    if not die_dir.is_dir():
        die_dir = plan_dir
    signed = signed if signed is not None else load_signed_pairs(die_dir / "signed_tile_pairs.json")
    old, orig = list(RS.REF_DIRS), _cache_json()
    RS.REF_DIRS[:] = [str(plan_dir)]
    res = {}
    try:
        for tn, t in raw["partition_types"].items():
            if not isinstance(t, dict) or (types and not re.search(types, tn)):
                continue
            row = {}
            pairs = []
            if t.get("hard_cores") and ("R1" in rules or "R4" in rules):
                pairs = AG.type_pairs(tn, t, die_dir, repo, dict(AG.DEFAULTS, channel_um=FLOOR_UM))
            if "R1" in rules and t.get("hard_cores"):
                row["R1"] = r1_face(tn, t, die_dir, repo, signed)
            if "R2" in rules and t.get("outline_um"):
                row["R2"] = dict(channels=[c for c in r2_channels(tn, t) if c["flag"]], band=r2_band(tn, t))
            if "R3" in rules and t.get("outline_um"):
                gr = RD.grid(dict(t, internal_stations=[])) if t.get("ft_slots") else None
                row["R3"] = r3_pile(tn, t, gr)
            if "R4" in rules and t.get("hard_cores"):
                row["R4"] = r4_view(tn, t, repo, die_dir, pairs)
            res[tn] = row
    finally:
        RS.REF_DIRS[:] = old
        RS.read_json = orig
    return res


def flags(row):
    """-> {rule: n} flagged items of one type"""
    f = {}
    if row.get("R1"):
        f["R1"] = len(row["R1"])
    r2 = row.get("R2") or {}
    n2 = len(r2.get("channels") or [])         # the over-core band is information only: it reads the same on the failing and the routed t60 plan
    if n2:
        f["R2"] = n2
    if row.get("R3"):
        f["R3"] = len(row["R3"])
    if row.get("R4"):
        f["R4"] = len(row["R4"])
    return f


def family(tn):
    return tn.split("__")[0]


def summary(res):
    byrule = collections.defaultdict(list)
    fam = collections.defaultdict(lambda: collections.Counter())
    for tn, row in res.items():
        fam[family(tn)]["types"] += 1
        for r, n in flags(row).items():
            byrule[r].append(tn)
            fam[family(tn)][r] += 1
    return dict(types=len(res), flagged={r: len(v) for r, v in sorted(byrule.items())},
                types_any=len({t for v in byrule.values() for t in v}),
                families={k: dict(v) for k, v in sorted(fam.items())})


def lines(res, limit=40):
    out = []
    for tn, row in sorted(res.items()):
        f = flags(row)
        if not f:
            continue
        s = "FLAG %s %s" % (tn, " ".join("%s=%d" % kv for kv in sorted(f.items())))
        if row.get("R1"):
            w = max(row["R1"], key=lambda r: (r["need"] - r["gap_um"], r.get("unrouted") or 0))
            s += "; R1 worst %s|%s gap %.3f need %.2f um (%s, %s unrouted)" % (w["a"], w["b"], w["gap_um"], w["need"], w["why"], w.get("unrouted"))
        r2 = row.get("R2") or {}
        if r2.get("channels"):
            w = max(r2["channels"], key=lambda c: (c["ft_use"], c["station_use"]))
            s += "; R2 channel %s|%s %.2f um: %d ft bits use %.2f (width for 0.7 = %.1f um), %d station bits use %.2f" % (
                w["a"], w["b"], w["gap_um"], w["ft_bits"], w["ft_use"], w["need_um"], w["station_bits"], w["station_use"])
        if r2.get("channels") and (r2.get("band") or {}).get("worst_region_core_gcells", 0) >= BAND_MIN_CELLS:
            s += "; (info) over-core band %d hot gcells (peak %.2f)" % (r2["band"]["worst_region_core_gcells"], r2["band"]["peak_util"])
        if row.get("R3"):
            w = row["R3"][0]
            s += "; R3 %d bins, worst x%d y%d site util %.2f track %.2f" % (len(row["R3"]), w["x"], w["y"], w["site_util"], w["track_use"])
        if row.get("R4"):
            s += "; R4 %d (%s)" % (len(row["R4"]), ",".join(sorted({r["kind"] for r in row["R4"]})))
        out.append(s)
    return out[:limit] if limit else out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--types")
    ap.add_argument("--repo")
    ap.add_argument("--rules", default=",".join(RULES))
    ap.add_argument("--json")
    ap.add_argument("--tsv")
    ap.add_argument("--signed-pairs")
    ap.add_argument("--kit", action="append", default=[])
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--block", action="store_true", help="exit 1 when anything is flagged (default: advisory, exit 0)")
    a = ap.parse_args(argv)
    path = Path(a.plan).resolve()
    blob = path.read_bytes()
    raw = json.loads(gzip.decompress(blob) if path.suffix == ".gz" else blob)
    rules = tuple(x for x in a.rules.split(",") if x in RULES)
    res = analyze(raw, path.parent, a.repo, a.types, rules, load_signed_pairs(a.signed_pairs) if a.signed_pairs else None)
    summ = summary(res)
    kit_bad = 0
    for kd in a.kit:
        errors, _ = KC.edge_obstruction_hooks(kd)
        kit_bad += bool(errors)
        print(("FLAG " if errors else "PASS ") + "R4 kit hooks " + str(kd) + "".join("\n  " + e for e in errors))
    for ln in lines(res, a.limit):
        print(ln)
    print("SUMMARY " + json.dumps(summ))
    if a.json:
        Path(a.json).write_text(json.dumps(dict(schema=SCHEMA, plan=str(path), summary=summ, types=res), indent=1) + "\n")
    if a.tsv:
        Path(a.tsv).write_text("type\tfamily\t" + "\t".join(RULES) + "\n" + "".join(
            "%s\t%s\t%s\n" % (tn, family(tn), "\t".join(str(flags(row).get(r, 0)) for r in RULES)) for tn, row in sorted(res.items())))
    return 1 if (a.block and (summ["types_any"] or kit_bad)) else 0


if __name__ == "__main__":
    sys.exit(main())
