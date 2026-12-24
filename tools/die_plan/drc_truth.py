#!/usr/bin/env python3
"""drc_truth: an ABSOLUTE DRC count for a fresh routed database (DRC-TRUTH 12-08, STACK-TOOLS; rules from DRC-TRUTH classify.py v2).

Standalone drt::check_drc is not the router's judgement: it measures a via pad or a router patch RECT WITHOUT the metal it sits on.
Every report marker is judged on the MERGED same-net geometry dumped from the database (drc_truth_geo.py, with the wire RECT patches
read from a DEF written by the same session) and split into

  class A  single-net Metal Spacing / EOL keep-out inside that net's own solid metal (gap between two via pads bridged by its wire)
  class B  two-net Metal Spacing where the merged shapes meet the spacing table (marker run is one via pad; also the diagonal form)
  class C  Corner Spacing (nets only) where a marker corner is NOT a convex corner of the merged metal and plain spacing holds
  class D  single-net Min Width / Min Step on a router patch rectangle flush on the net's own metal (merged width legal)
  class E  M2 / M3 two-net EOL keep-out drawn from the SIDE of a class-D patch (never above M3)
  real     EVERYTHING ELSE: Short, any pin / instance / obstruction source, cut layers, uncovered gaps, true tip-to-tip corners ...

COUNT RULE (COORD 12-08): router DRC 0 bound to this database by sha256 AND 0 real candidates (count_rule()); the numbers are recorded.

  drc_truth.py --odb X.odb [--image IMG] [--threads 8] [--mem 32] [--out result.json]

LOAD-BOX (QC-DRC-CLASS + SEAM-REVIEW 12-22; rewritten 12-24, COORD order after PR-REVIEW-2's finding), DEFAULT OFF, one switch: OT_DRC_TRUTH_LOAD_BOX=1.
drt::check_drc cuts the design into windows of 7 x 7 gcells and fills each check worker with the objects that touch window + MTSAFEDIST
(2000 nm), but keeps the markers of every worker without a filter to window + DRCSAFEDIST (TritonRoute.cpp getDRCMarkers).  A shape at the
edge of that load box is judged without the metal just outside, so false markers appear on the lines  origin + 7k*step - 2000 / + 2000.
The first version dismissed such a marker when another pass with a moved gcell origin reported nothing there.  That is void: at step 570 the
window is 3990 nm, about 2 x MTSAFEDIST, the half-window shift puts every seam of pass 2 on a load-box line of pass 1, and a marker on a
seam is absent in pass 2 for the same reason it was false in pass 1 (slw_hc2__cldc737267: 6 boxes within 24 nm of a seam).
Now (basis "centred-window/1"): a REAL-CANDIDATE within 60 nm of a load-box line of pass 1 is decided by a WINDOW-CENTRED check on the same
database (winscan.py of DRC-TRUTH-POOL: drt::check_drc -box, marker box +-10 um): reported = real, not reported = ARTIFACT-L, but only when the
controls of the same run hold: every known marker (reported by pass 1 and pass 2, more than 60 nm from every line of both) is reported by its own
centred check, and a clean place (no pass-1 marker within 30 um) gives no marker; with no known marker, no clean place or a failing control every
candidate is UNDECIDED and stays real.  Pass 2 (half-window shift) is still run, to find the known markers and to stop on a hidden marker
(LoadBoxStop).  Min-cut markers, markers without a box and boxes longer than 1000 nm are never dismissed.  The receipt (result["load_box"])
lists, per judged marker, the box, the centred result, the distances to the load-box lines AND to the window seams of every pass, plus the
controls.  A result json without load_box.basis "centred-window/1" that carries L dismissals is refused by tally_marks.drc_truth_rows
("load_box_basis: far-pass (void)").  CLI exit codes with the switch on: 0 no real, 1 real or undecided, 2 stop, 3 a pass failed.
"""
import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
SCHEMA = "opentallas.drc_truth.v1"
PAD_RUN_NM = 43            # the run a single 40 nm via pad measures; the PRL table judges <= 43 at 25 nm
MIN_GAP_NM = 24
A_RULES = ("Metal Spacing", "Lef58EolKeepOut", "Lef58SpacingEndOfLine")      # the only rules a class A artifact is seen on (DRC-TRUTH)

LOAD_BOX_ENV = "OT_DRC_TRUTH_LOAD_BOX"      # "1" = judge real candidates with moved-origin passes; anything else = off (the default)
LB_MT = 2000               # MTSAFEDIST of drt (drt-global.h): the load box of a check window is the window bloated by this
LB_TOL = 60                # a false marker lies within this distance of a load-box line (99.92 % of 116,364 measured raw markers)
LB_NEAR = 100              # "no marker there" = no marker on that layer within this distance of the box
LB_CLEAR = 200             # the deciding pass must keep its lines at least this far away (M1 to M7)
LB_LONG = 1000             # a marker box longer than this is never dismissed
LB_CLEAR_HI = 1100         # ... and this far for spacing and cut rules on the thick layers, whose rule distances reach 1000 nm
LB_HI_LAYERS = ("M8", "M9", "Pad", "V8", "V9")
LB_LOCAL_RULES = ("Min Step", "Min Width", "Min Area", "Rect Only")       # rules that look at one shape only
LB_SHIFTS = ((7, 2), (7, 4))                                             # pass 2: origin + 7*step/2, pass 3: origin + 7*step/4
LB_REGRID = """import odb, os
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["ODB"]); blk = db.getChip().getBlock(); d = blk.getDieArea()
x0, sx, y0, sy = (int(os.environ[k]) for k in ("X0", "SX", "Y0", "SY"))
for net in blk.getNets(): net.clearGuides()
gg = blk.getGCellGrid(); gg.resetGrid()
gg.addGridPatternX(x0, -(-(d.xMax() - x0) // sx), sx); gg.addGridPatternY(y0, -(-(d.yMax() - y0) // sy), sy)
odb.write_db(db, os.environ["OUT"])
"""


class LoadBoxStop(ValueError):
    """a marker reported with full context is missing in another pass: hidden or non-deterministic violation, never count"""


def load_box_enabled(flag=None):
    return (os.environ.get(LOAD_BOX_ENV) == "1") if flag is None else bool(flag)


def parse_grid(log):
    """check_drc log -> (x origin, x step, y origin, y step) of the gcell grid the check used, or None"""
    gx = set(re.findall(r"GCELLGRID X (-?\d+) DO \d+ STEP (\d+)", log))
    gy = set(re.findall(r"GCELLGRID Y (-?\d+) DO \d+ STEP (\d+)", log))
    if len(gx) != 1 or len(gy) != 1:                   # none, or two different grids in one log
        return None
    (x0, sx), (y0, sy) = gx.pop(), gy.pop()
    if int(sx) <= 0 or int(sy) <= 0:
        return None
    return int(x0), int(sx), int(y0), int(sy)


def parse_shapes(log):
    """check_drc log -> ((layer, number of shapes loaded into the region query), ...): equal in every pass over the same metal"""
    return tuple((layer, int(n)) for layer, n in re.findall(r"DRT-0033\] (\S+) shape region query size = (\d+)", log))


def _lb_axis(lo, hi, origin, step):
    per, best = 7 * step, None
    for line in (origin + LB_MT, origin - LB_MT):
        if (lo - line) // per != (hi - line) // per:
            return 0                                   # a line runs through the box
        d = min(min((v - line) % per, per - (v - line) % per) for v in (lo, hi))
        best = d if best is None else min(best, d)
    return best


def load_box_dist(box, grid):
    """distance in nm from a marker box to the nearest load-box line of a pass with that grid (0 = a line touches or crosses it)"""
    return min(_lb_axis(box[0], box[2], grid[0], grid[1]), _lb_axis(box[1], box[3], grid[2], grid[3]))


def _lb_key(m):
    return (m["rule"], m["layer"], tuple(m["box"]))


def _lb_never(m):
    # no box or layer; a min-cut rule (the router names it "Minimum Cut"); a box longer than LB_LONG, which crosses lines in every pass
    b = m.get("box")
    return (b is None or m.get("layer") is None or re.search(r"min(imum)?\s*-?\s*cut", m["rule"], re.I) is not None
            or max(b[2] - b[0], b[3] - b[1]) > LB_LONG)


def _lb_clear(m):
    return LB_CLEAR_HI if (m["layer"] in LB_HI_LAYERS and m["rule"] not in LB_LOCAL_RULES) else LB_CLEAR


def load_box_judge(passes):
    """passes: [(grid, marks)], pass 1 first, all on the same metal.  -> ({key: (verdict, detail)} for the markers of pass 1, anomalies)
    verdict REAL / ARTEFACT / UNDECIDED / NEVER; anomalies = markers of ANY pass that lie off that pass's lines and are missing elsewhere"""
    keyed = [(g, {_lb_key(m): m for m in marks if m.get("box") is not None and m.get("layer") is not None}) for g, marks in passes]
    out, anomalies = {}, []
    for i, (g, M) in enumerate(keyed):
        for k, m in M.items():
            ds = [load_box_dist(m["box"], q[0]) for q in keyed]
            has = [k in q[1] for q in keyed]
            b = m["box"]
            clean = [not any(o[1] == k[1] and o[2][0] <= b[2] + LB_NEAR and o[2][2] >= b[0] - LB_NEAR and o[2][1] <= b[3] + LB_NEAR and o[2][3] >= b[1] - LB_NEAR
                             for o in q[1]) for q in keyed]
            if ds[i] > LB_TOL and not all(has):
                v = "ANOMALY"
                anomalies.append(dict(first_pass=i + 1, rule=k[0], layer=k[1], box=list(k[2]), nm_to_lines=ds, reported=has))
            elif _lb_never(m):
                v = "NEVER"
            elif any(h and d > LB_TOL for h, d in zip(has, ds)):
                v = "REAL"
            elif any((not h) and d >= _lb_clear(m) and c for h, d, c in zip(has, ds, clean)):
                v = "ARTEFACT"
            else:
                v = "UNDECIDED"
            if i == 0:
                out[k] = (v, dict(nm_to_lines=ds, reported=has))
    return out, anomalies


def parse_report(text):
    """check_drc report -> [dict(rule, srcs, box nm, layer)]; an entry that cannot be read is KEPT as unreadable (counts as real)"""
    out = []
    for e in text.split("violation type: ")[1:]:
        b = re.search(r"bbox = \( *([-\d.]+), *([-\d.]+) *\) - \( *([-\d.]+), *([-\d.]+) *\) on Layer (\S+)", e)
        s = re.search(r"srcs:\s*(.*)", e)
        rule = e.split("\n")[0].strip()
        srcs = s.group(1).split() if s else []
        if not b:
            out.append(dict(rule=rule, srcs=srcs, box=None, layer=None))
            continue
        out.append(dict(rule=rule, srcs=srcs, box=[int(round(float(b.group(i)) * 1000)) for i in range(1, 5)], layer=b.group(5)))
    return out


def report_complete(text):
    """a check_drc report that was cut short (killed run, full disk) must never be read as a smaller, cleaner one:
    empty, or ends with a newline and its last entry carries its box.  (The check log of this OpenROAD build prints no violation
    count to compare with; measured on every pass log of the lane, 12-22.)"""
    if not text.strip():
        return True
    last = text.rsplit("violation type: ", 1)[-1]
    return text.endswith("\n") and re.search(r"bbox = \(.*\) - \(.*\) on Layer \S+", last) is not None


def area_cov(box, rects):
    x0, y0, x1, y1 = box
    if x1 == x0 or y1 == y0:      # zero-width marker = a line: covered if every point of it lies in (or on the edge of) own metal
        horiz = y1 == y0; lo, hi = (x0, x1) if horiz else (y0, y1); c = y0 if horiz else x0
        iv = sorted(((r[0], r[2]) if horiz else (r[1], r[3])) for r in rects if ((r[1] <= c <= r[3]) if horiz else (r[0] <= c <= r[2])))
        p = lo
        for a, b in iv:
            if a <= p: p = max(p, b)
        return 1.0 if p >= hi else 0.0
    xs = sorted({x0, x1} | {min(max(r[i], x0), x1) for r in rects for i in (0, 2)}); ys = sorted({y0, y1} | {min(max(r[i], y0), y1) for r in rects for i in (1, 3)})
    cov = tot = 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            a = (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]); tot += a; cx = (xs[i] + xs[i + 1]) / 2; cy = (ys[j] + ys[j + 1]) / 2
            if any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rects): cov += a
    return cov / tot if tot else 0
def merged_run(seed, rects, horiz):
    lo, hi = (seed[0], seed[2]) if horiz else (seed[1], seed[3]); c = (seed[1], seed[3]) if horiz else (seed[0], seed[2]); ch = True
    while ch:
        ch = False
        for r in rects:
            rc = (r[1], r[3]) if horiz else (r[0], r[2]); a, b = (r[0], r[2]) if horiz else (r[1], r[3])
            if rc[0] <= c[0] and rc[1] >= c[1] and a <= hi and b >= lo and (a < lo or b > hi): lo = min(lo, a); hi = max(hi, b); ch = True
    return lo, hi
MINW = dict(M1=18, M2=18, M3=18, M4=24, M5=24, M6=32, M7=32, M8=40, M9=40)      # ASAP7 min width = min spacing per layer (nm)
def quads(pt, rects):
    """how many of the 4 quadrants around pt are metal: 1 = convex corner, 2 = on an edge, 3 = concave corner, 4 = inside, 0 = not touching"""
    return sum(1 for sx in (-.5, .5) for sy in (-.5, .5) if any(r[0] <= pt[0] + sx <= r[2] and r[1] <= pt[1] + sy <= r[3] for r in rects))
def plain_ok(A, B, need):
    """no overlap and no facing pair (positive projection overlap) closer than need between rect sets A and B"""
    for a in A:
        for b in B:
            dx = max(0, a[0] - b[2], b[0] - a[2]); dy = max(0, a[1] - b[3], b[1] - a[3])
            if dx == 0 and dy == 0:
                if min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1]): return False
                continue
            if (dx == 0) != (dy == 0) and max(dx, dy) < need:
                ov = (min(a[2], b[2]) - max(a[0], b[0])) if dx == 0 else (min(a[3], b[3]) - max(a[1], b[1]))
                if ov > 0: return False
    return True
def corner_judge(b, ra, rb, need):
    """-> (artifact?, why).  ra / rb = merged-metal rects of the two sides (the same list for a single-net marker)"""
    pts = [(b[0], b[1]), (b[2], b[3]), (b[0], b[3]), (b[2], b[1])]
    for p, q in ((pts[0], pts[1]), (pts[1], pts[0]), (pts[2], pts[3]), (pts[3], pts[2])):
        qa, qb = quads(p, ra), quads(q, rb)
        if qa and qb:
            if qa == 1 and qb == 1: return False, "true corner to corner dx %d dy %d" % (b[2] - b[0], b[3] - b[1])
            if not plain_ok(ra, rb, need) and ra is not rb: return False, "not a corner but plain spacing under %d" % need
            return True, "marker corner is not a corner of the merged metal (quadrants %d/%d)" % (qa, qb)
    return False, "marker corners do not touch the nets' metal"
def patch_judge(b, own, minw):
    """Min Width / Min Step marker box b = the narrow patch; artifact when own metal abuts a full long side and makes the width legal"""
    w, h = b[2] - b[0], b[3] - b[1]
    for r in own:
        if r == b: continue
        if h <= w and r[0] <= b[0] and r[2] >= b[2] and (r[3] >= b[1] >= r[1] or r[1] <= b[3] <= r[3]):       # joined along a horizontal side
            if max(r[3], b[3]) - min(r[1], b[1]) >= minw: return True, "patch %dx%d joins own metal, merged height %d" % (w, h, max(r[3], b[3]) - min(r[1], b[1]))
        if w <= h and r[1] <= b[1] and r[3] >= b[3] and (r[2] >= b[0] >= r[0] or r[0] <= b[2] <= r[2]):       # joined along a vertical side
            if max(r[2], b[2]) - min(r[0], b[0]) >= minw: return True, "patch %dx%d joins own metal, merged width %d" % (w, h, max(r[2], b[2]) - min(r[0], b[0]))
    return False, "no own metal joins the narrow shape"
def maximal(rects):
    out = set()
    for r in rects:
        lo, hi = merged_run(r, rects, True); out.add((lo, r[1], hi, r[3]))
        lo, hi = merged_run(r, rects, False); out.add((r[0], lo, r[2], hi))
    return {r for r in out if not any(o != r and o[0] <= r[0] and o[1] <= r[1] and o[2] >= r[2] and o[3] >= r[3] for o in out)}


def _wide_rectangles(rects, width=33):
    """Cover every width by width square in the metal union, including staggered stripes.

    Use the rectangle edges as grid lines. For each row the histogram holds
    the continuous depth of metal below its upper edge. Popping a bar gives
    its entire horizontal span at that depth. Every inscribed rectangle can
    expand to grid edges and then to one of these spans.
    """
    xs = sorted({x for a, _, c, _ in rects for x in (a, c)})
    ys = sorted({y for _, b, _, d in rects for y in (b, d)})
    index = {x: i for i, x in enumerate(xs)}
    heights = [0] * len(xs)
    for bottom, top in zip(ys, ys[1:]):
        delta = [0] * len(xs)
        for a, b, c, d in rects:
            if b <= bottom and top <= d:
                delta[index[a]] += 1
                delta[index[c]] -= 1
        stack = []
        active = 0
        for i, x in enumerate(xs):  # final x returns to zero and drains the stack
            active += delta[i]
            heights[i] = heights[i] + top - bottom if active else 0
            left = x
            while stack and stack[-1][1] > heights[i]:
                left, depth = stack.pop()
                if depth >= width and x - left >= width:
                    yield left, top - depth, x, top
            if heights[i] and (not stack or stack[-1][1] < heights[i]):
                stack.append((left, heights[i]))


def _wide_clear(A, B, width=33):
    # The stack13 M6/M7 table has one PRL column starting at zero. The
    # wide row requires 72 nm. Retain ambiguous boundary and diagonal
    # cases conservatively. Test both owners; the opposing metal can be
    # checked piece by piece because distance to a union is the minimum.
    for a in _wide_rectangles(A, width):
        for b in B:
            dx = max(0, a[0] - b[2], b[0] - a[2])
            dy = max(0, a[1] - b[3], b[1] - a[3])
            if dx * dx + dy * dy < 72 ** 2:
                return False
    return True


def table_ok(A, B, layer, need, *, short_prl=True):
    """merged maximal rectangles of two nets against the spacing table (PRL form on M4/M5)"""
    prl_layer = short_prl and layer in ("M4", "M5")
    if layer in ("M6", "M7"):
        need = max(32, need)
        if not _wide_clear(A, B) or not _wide_clear(B, A):
            return False
    for a in maximal(A):
        for b in maximal(B):
            dx = max(0, a[0] - b[2], b[0] - a[2]); dy = max(0, a[1] - b[3], b[1] - a[3])
            if dx == 0 and dy == 0: return False
            if dx and dy:
                if dx * dx + dy * dy < (max(25, need) if prl_layer else need) ** 2: return False
            else:
                gap = dx or dy; prl = (min(a[3], b[3]) - max(a[1], b[1])) if dx else (min(a[2], b[2]) - max(a[0], b[0]))
                if gap < need or (prl_layer and gap < 25 and prl <= 43): return False
    return True

# LEF58_EOLKEEPOUT of the ASAP7 tech LEF on the upper layers: (EOL width < nm, backward, side, forward extension nm), CORNERONLY; M4/M6 run horizontal, M5/M7 vertical
EOLKO = dict(M4=(25, 48, 24.25, 48), M5=(25, 48, 24.25, 48), M6=(50, 48, 32.25, 48), M7=(50, 48, 32.25, 48))
EOLKO_HORIZ = dict(M4=True, M5=False, M6=True, M7=False)
def _exposed(rects, right):
    """exposed vertical edge segments of the union of rects (right edges when `right`, else left edges) -> [(x, y0, y1)]; collinear touching pieces are one edge"""
    out = collections.defaultdict(list)
    for r in rects:
        x = r[2] if right else r[0]
        cov = sorted((a[1], a[3]) for a in rects if ((a[0] <= x < a[2]) if right else (a[0] < x <= a[2])))
        p = r[1]
        for lo, hi in cov:
            if lo >= r[3]: break  # remaining spans start at or above the edge end
            if hi <= p: continue
            if r[1] < lo < r[3] and lo > p: out[x].append((p, lo))
            p = max(p, hi)
            if p >= r[3]: break
        if p < r[3]: out[x].append((p, r[3]))
    segs = []
    for x, iv in out.items():
        iv.sort(); cur = list(iv[0])
        for lo, hi in iv[1:]:
            if lo <= cur[1]: cur[1] = max(cur[1], hi)
            else: segs.append((x, cur[0], cur[1])); cur = [lo, hi]
        segs.append((x, cur[0], cur[1]))
    return segs
def eol_keepout_check(m):
    """two-net Lef58EolKeepOut marker on M4-M7 -> (status, why).  The keep-out window of every EOL edge of each net's MERGED metal (an edge shorter than the
    layer's EOL width) that reaches the marker is tested for other-net metal.  CONFIRMED = such a window holds other-net metal (the marker is real geometry and
    the blocker is named); UNJUDGED = anything else.  Neither is ever an artifact: this only says what the geometry shows."""
    layer = str(m.get("layer")); nets = [s[4:] for s in m["srcs"] if s.startswith("net:")]
    if layer not in EOLKO or len(nets) != 2 or len(nets) != len(m["srcs"]) or not m.get("box") or not m.get("near"):
        return "UNJUDGED", "not a two-net M4-M7 marker with a geometry dump"
    tr = (lambda b: list(b)) if EOLKO_HORIZ[layer] else (lambda b: [b[1], b[0], b[3], b[2]])      # work with horizontal wires: EOL edges are vertical
    by = {o: [tr(b) for b in boxes] for o, boxes in _by_owner(m).items()}
    mb = tr(m["box"]); eolw, back, side, fwd = EOLKO[layer]
    if not all(by.get(n) for n in nets):
        return "UNJUDGED", "a net of the marker has no shape in the dump"
    seen = 0
    for n in nets:
        oth = [(o, r) for o, rs in by.items() if o != n for r in rs]
        for right in (True, False):
            for x, y0, y1 in _exposed(by[n], right):
                if y1 - y0 >= eolw: continue
                w = (x - back if right else x - fwd, y0 - side, x + fwd if right else x + back, y1 + side)
                if not (w[0] - 1 <= mb[2] and mb[0] <= w[2] + 1 and w[1] - 1 <= mb[3] and mb[1] <= w[3] + 1): continue
                seen += 1
                blk = [(o, r) for o, r in oth if r[0] < w[2] and w[0] < r[2] and r[1] < w[3] and w[1] < r[3]]
                if blk:
                    return "CONFIRMED", "EOL edge of %s (%s edge at %s, width %s) has %s inside its keep-out window" % (n, "right" if right else "left", x, y1 - y0, blk[0][0])
    return "UNJUDGED", "no merged EOL edge window that reaches the marker holds other-net metal (%d window(s) reach it)" % seen


def _by_owner(m):
    by = collections.defaultdict(list)
    for n in m.get("near", ()):
        o = n["owner"]
        o = o.split(" net=")[1] if " net=" in o else o
        by[o].append(n["box"])
    return by


def _profile(layer, probe):
    """Recognize the two measured ASAP7 profiles. Reject missing or partial tables."""
    if layer not in ("M4", "M5"):
        return None
    stock = [24, 24, 24, 24, 24]
    patched = [25, 25, 24, 24, 24]
    wide = [72] * 5
    for name, narrow in (("stock", stock), ("prl", patched)):
        expected = dict(layer=layer, dbu=1000, widths=[24, 25, 26, 120], runs=[20, 43, 44, 106, 1632],
                        spacing=[narrow, narrow, wide, wide])
        if probe == expected and json.dumps(probe, sort_keys=True) == json.dumps(expected, sort_keys=True):
            return name
    return None


def judge(m, need=MIN_GAP_NM, *, historical=False):
    """A fresh M4/M5 two-net spacing dismissal also requires the routed spacing profile."""
    verdict, why = _geometry_verdict(m, need)
    layer = m.get("layer")
    if verdict not in ("ARTIFACT-B", "ARTIFACT-C") or layer not in ("M4", "M5") or len(m["srcs"]) != 2:
        return verdict, why
    if historical and "spacing_probe" not in m:
        return verdict, why
    profile = _profile(layer, m.get("spacing_probe"))
    if not profile:
        return "REAL-CANDIDATE", "missing or unsupported M4/M5 spacing probe"
    by = _by_owner(m)
    a, b = (by[s[4:]] for s in m["srcs"])
    if not table_ok(a, b, layer, max(24, need), short_prl=profile == "prl"):
        return "REAL-CANDIDATE", "M4/M5 measured spacing table not met"
    # In both profiles WIDTH 0.025 selects the 72 nm row strictly above
    # 25 nm. This check is additional to the existing short-run guard.
    if not _wide_clear(a, b, 26) or not _wide_clear(b, a, 26):
        return "REAL-CANDIDATE", "M4/M5 wide metal inside 72 nm spacing"
    return verdict, why


def _geometry_verdict(m, need=MIN_GAP_NM):
    """one marker with its `near` shapes ([{box, kind, owner}]) -> (verdict, why); verdict ARTIFACT-A..E | REAL-CANDIDATE.
    Class E needs the class-D patches of the whole report and is decided in classify()."""
    if not m.get("box") or not m.get("layer"):
        return "REAL-CANDIDATE", "marker not readable"
    nets = [s[4:] for s in m["srcs"] if s.startswith("net:")]
    other = [s for s in m["srcs"] if not s.startswith("net:")]
    by = _by_owner(m)
    b, rule, layer = m["box"], m["rule"], str(m["layer"])
    if rule == "Short" or other:
        return "REAL-CANDIDATE", "short or non-net source"
    if not layer.startswith("M"):
        return "REAL-CANDIDATE", "%s on cut layer %s is never waved through" % (rule, layer)
    if rule == "Corner Spacing" and len(nets) in (1, 2):
        ra = by.get(nets[0], [])
        rb = by.get(nets[-1], []) if len(nets) == 2 else ra
        ok, why = corner_judge(b, ra, rb, MINW.get(layer, 10 ** 6))
        if ok and len(nets) == 2 and layer in ("M6", "M7") and not table_ok(ra, rb, layer, need):
            return "REAL-CANDIDATE", "non-corner with insufficient metal spacing"
        return ("ARTIFACT-C" if ok else "REAL-CANDIDATE"), why
    if rule in ("Min Width", "Min Step") and len(nets) == 1:
        ok, why = patch_judge(b, by.get(nets[0], []), MINW.get(layer, 10 ** 6))
        return ("ARTIFACT-D" if ok else "REAL-CANDIDATE"), why
    if len(nets) == 1 and rule in A_RULES:
        c = area_cov(b, by.get(nets[0], []))
        if c >= 0.999:
            return "ARTIFACT-A", "inside own solid metal"
        return "REAL-CANDIDATE", "own-metal cover %.2f" % c
    if len(nets) == 2 and rule == "Metal Spacing":
        horiz = (b[2] - b[0]) >= (b[3] - b[1])
        gap = (b[3] - b[1]) if horiz else (b[2] - b[0])
        runs = []
        for n in nets:
            if horiz:
                cand = [r for r in by.get(n, []) if (r[3] == b[1] or r[1] == b[3]) and r[0] <= b[2] and r[2] >= b[0]]
            else:
                cand = [r for r in by.get(n, []) if (r[2] == b[0] or r[0] == b[2]) and r[1] <= b[3] and r[3] >= b[1]]
            if cand:
                runs.append((min(merged_run(r, by[n], horiz)[0] for r in cand), max(merged_run(r, by[n], horiz)[1] for r in cand)))
        why = "bounding shapes not found"
        if len(runs) == 2:
            prl = min(runs[0][1], runs[1][1]) - max(runs[0][0], runs[1][0])
            mprl = (b[2] - b[0]) if horiz else (b[3] - b[1])
            # On M6/M7 the via-pad shortcut cannot establish the width of a
            # neighboring supply stripe. Require the full spacing table below.
            if layer not in ("M6", "M7") and prl > PAD_RUN_NM and gap >= need and mprl <= PAD_RUN_NM:
                return "ARTIFACT-B", "gap %d nm, merged parallel run %d nm, marker run %d nm = via pad" % (gap, prl, mprl)
            why = "gap %d merged run %d" % (gap, prl)
        if by.get(nets[0]) and by.get(nets[1]) and table_ok(by[nets[0]], by[nets[1]], layer, max(need, MINW.get(layer, 10 ** 6))):
            return "ARTIFACT-B", "merged maximal rectangles of the two nets meet the spacing table (marker measured on a via pad alone)"
        return "REAL-CANDIDATE", why
    if len(nets) == 2 and rule == "Lef58EolKeepOut":
        if layer in EOLKO:          # M4-M7: measured on real databases, never waved through; the geometry only says which of CONFIRMED / UNJUDGED it is
            st, why = eol_keepout_check(m)
            return "REAL-CANDIDATE", "two-net EOL keep-out %s: %s" % (st, why)
        return "REAL-CANDIDATE", "two-net EOL keep-out"          # M2/M3 class E is decided against the report's class-D patches in classify()
    return "REAL-CANDIDATE", "two-net non-spacing" if len(nets) == 2 else "not a judged class"


def real_all(rows):
    """COORD 12-24: EVERY real candidate of the report (real_first keeps 20), so a dismissal can be matched box by box: rule, layer, box (nm), nets, why
    (the class text of the judgement).  len(real_all) == real_candidates.  Embedding callers drop it like real_first (records stay small)."""
    return [dict(rule=r["rule"], layer=r["layer"], box=r["box"], nets=r["nets"], why=r["why"]) for r in rows if r["verdict"] == "REAL-CANDIDATE"]


def _real_examples(rows, limit=32):
    """Keep the first real marker per rule and layer, prioritizing shorts when capped."""
    groups = {}
    for row in rows:
        if row["verdict"] == "REAL-CANDIDATE":
            groups.setdefault((row["rule"], row["layer"]), row)
    # Stable order within each priority preserves the report's first occurrence.
    keys = sorted(groups, key=lambda key: key[0] != "Short")
    return [groups[k] for k in keys[:limit]], max(0, len(keys) - limit)


def classify(marks, need=MIN_GAP_NM, *, historical=False, load_box=None):
    """Classify measured markers. Only explicit offline historical replay may omit spacing probes.
    load_box: None (off, the default) or a function rows -> receipt that may turn REAL-CANDIDATE rows into ARTIFACT-L (run())."""
    rows = []
    profiles = {}
    for m in marks:
        layer = m.get("layer")
        probe = m.get("spacing_probe")
        if probe is not None and _profile(layer, probe) and profiles.setdefault(layer, probe) != probe:
            raise ValueError("inconsistent routed spacing probes on %s" % layer)
        v, why = judge(m, need, historical=historical)
        rows.append(dict(verdict=v, rule=m["rule"], layer=m.get("layer"), box=m.get("box"), nets=[s[4:] for s in m["srcs"] if s.startswith("net:")], why=why))
    dbox = collections.defaultdict(list)
    for r in rows:
        if r["verdict"] == "ARTIFACT-D":
            dbox[(r["layer"], r["nets"][0])].append(r["box"])
    for r in rows:
        if r["verdict"] != "REAL-CANDIDATE" or not r["box"]:
            continue
        b, rule, layer, nets = r["box"], r["rule"], r["layer"], r["nets"]
        if rule == "Lef58EolKeepOut" and len(nets) == 2 and layer in ("M2", "M3"):      # E: never above M3
            L = max(b[2] - b[0], b[3] - b[1])
            hit = [d for n in nets for d in dbox.get((layer, n), []) if d[0] - 1 <= b[2] and b[0] <= d[2] + 1 and d[1] - 1 <= b[3] and b[1] <= d[3] + 1]
            if hit and min(b[2] - b[0], b[3] - b[1]) == 0 and L >= 13:
                r.update(verdict="ARTIFACT-E", why="drawn from the side of class-D patch %s, other net %d nm to the side" % (hit[0], L))
        elif rule == "Min Step" and len(nets) == 1 and min(b[2] - b[0], b[3] - b[1]) == 0:   # edge of a class-D patch
            hit = [d for d in dbox.get((layer, nets[0]), []) if d[0] <= b[0] and b[2] <= d[2] and d[1] <= b[1] and b[3] <= d[3] and (b[1] in (d[1], d[3]) or b[0] in (d[0], d[2]))]
            if hit:
                r.update(verdict="ARTIFACT-D", why="edge of class-D patch %s" % (hit[0],))
    receipt = load_box(rows) if load_box is not None else None
    # Stage 1 trims real_first to five rows. Save a separate sample after all reclassifications.
    examples, omitted = _real_examples(rows)
    cnt = collections.Counter(r["verdict"] for r in rows)
    by_rule = collections.Counter("%s %s %s" % (r["verdict"], r["rule"], r["layer"]) for r in rows)
    return dict(**({"spacing_probes": profiles} if profiles else {}), report_markers=len(rows), class_a=cnt["ARTIFACT-A"], class_b=cnt["ARTIFACT-B"], class_c=cnt["ARTIFACT-C"], class_d=cnt["ARTIFACT-D"],
                class_e=cnt["ARTIFACT-E"], **({"class_l": cnt["ARTIFACT-L"], "load_box": receipt} if receipt is not None else {}), real_candidates=cnt["REAL-CANDIDATE"],
                eol_m4_m7_confirmed=sum(1 for r in rows if "EOL keep-out CONFIRMED" in r["why"]), eol_m4_m7_unjudged=sum(1 for r in rows if "EOL keep-out UNJUDGED" in r["why"]), by_rule=dict(sorted(by_rule.items())),
                real_rule_layer_examples=examples, real_rule_layers_omitted=omitted,
                real_first=[r for r in rows if r["verdict"] == "REAL-CANDIDATE"][:20],
                real_all=real_all(rows))


def count_rule(router_drc, router_sha, odb_sha, truth):
    """COORD 12-08 count rule -> (ok, reason).  router DRC 0 BOUND to this database (same sha256) and 0 real candidates"""
    if not isinstance(router_drc, int) or isinstance(router_drc, bool):
        return False, "router DRC count not recorded"
    if router_drc != 0:
        return False, "router DRC %d" % router_drc
    if not (isinstance(router_sha, str) and len(router_sha) == 64 and router_sha == odb_sha):
        return False, "router count not bound to this database by sha256"
    if isinstance(truth, dict) and truth.get("error"):
        return False, "NOT MEASURED (absolute DRC count did not run: %s)" % truth["error"]
    if not isinstance(truth, dict) or not isinstance(truth.get("real_candidates"), int) or isinstance(truth.get("real_candidates"), bool) or truth["real_candidates"] < 0:
        return False, "no absolute DRC count (drc_truth) recorded"
    if truth["real_candidates"] != 0:
        return False, "%d real DRC candidate(s) (class A %s, class B %s)" % (truth["real_candidates"], truth.get("class_a"), truth.get("class_b"))
    return True, "router 0 bound by sha, 0 real candidates (class A %s, class B %s)" % (truth.get("class_a"), truth.get("class_b"))


LB_BASIS = "centred-window/1"        # receipt field load_box.basis: every ARTIFACT-L was decided by a window-centred check with a control in the same run
CW_MARGIN = 10000                    # the window of that check: marker box +- 10 um (DRC-TRUTH-POOL winscan.py)
CW_CONTROLS_PER_CLASS = 2            # known markers (reported by both passes, away from every line) of each candidate rule+layer the centred check must ALL report
CW_CLEAN_STEP = 10000                # lattice of the clean-place probe, nm
CW_CLEAN_NEAR = 80000                # the clean place has a pass-1 marker (so routed metal) at most this far
CW_CLEAN_GUARD = 40000               # the clean place has no pass-1 marker within this distance of its centre (40-80 um band, COORD 12-24)


def _seam_axis(lo, hi, origin, step):
    per = 7 * step
    if (lo - origin) // per != (hi - origin) // per:
        return 0                                           # a window seam runs through the box
    return min(min((v - origin) % per, per - (v - origin) % per) for v in (lo, hi))


def seam_dist(box, grid):
    """distance in nm from a marker box to the nearest WINDOW SEAM (origin + 7k*step) of a pass with that grid (0 = a seam touches or crosses it).
    load_box_dist measures the load-box lines only; a worker boundary that coincides with a line of another pass (step 570: the half-window shift
    puts every pass-2 seam on a pass-1 line) was never measured"""
    return min(_seam_axis(box[0], box[2], grid[0], grid[1]), _seam_axis(box[1], box[3], grid[2], grid[3]))


def shifted(grid, shift):
    num, den = shift
    return (grid[0] + num * grid[1] // den, grid[1], grid[2] + num * grid[3] // den, grid[3])


def pick_controls(marks1, marks2, grid1, grid2, classes, per_class=CW_CONTROLS_PER_CLASS):
    """known markers per candidate class: reported by pass 1 AND pass 2 (same rule, layer, box), more than LB_TOL from every load-box line of both passes,
    never-dismissed kinds excluded, SAME rule and layer as the class (a control on M4 spacing says nothing about M2 EOL).  classes = {(rule, layer)}.
    Deterministic: sorted by key, spread over the list.  -> [dict(kind='control', rule, layer, box)]"""
    keys2 = {_lb_key(m) for m in marks2 if m.get("box") is not None and m.get("layer") is not None}
    out = []
    for rule, layer in sorted(classes):
        ok = sorted({_lb_key(m) for m in marks1 if m.get("box") is not None and m.get("layer") is not None and not _lb_never(m) and _lb_key(m) in keys2
                     and (m["rule"], m["layer"]) == (rule, layer) and load_box_dist(m["box"], grid1) > LB_TOL and load_box_dist(m["box"], grid2) > LB_TOL})
        if len(ok) > per_class:
            ok = [ok[i * (len(ok) - 1) // (per_class - 1)] for i in range(per_class)] if per_class > 1 else ok[:1]
        out += [dict(kind="control", rule=k[0], layer=k[1], box=list(k[2])) for k in ok]
    return out


def pick_clean(marks1, step=CW_CLEAN_STEP, guard=CW_CLEAN_GUARD, near=CW_CLEAN_NEAR):
    """a probe box (1 nm square) in a ROUTED area: no pass-1 marker within `guard` of its centre (Chebyshev) and the nearest one between `guard` and `near`
    away, so there is metal and checking nearby, and the centred check must still be silent.  Lattice `step` over the hull of the pass-1 markers, the point
    whose nearest marker is closest to the middle of that band first.  None when there is none"""
    bx = [m["box"] for m in marks1 if m.get("box") is not None]
    if not bx:
        return None
    x0, y0, x1, y1 = min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)
    mid = (guard + near) / 2
    best = None
    for y in range(y0, y1 + 1, step):
        for x in range(x0, x1 + 1, step):
            d = min(max(b[0] - x, x - b[2], b[1] - y, y - b[3], 0) for b in bx)
            if guard < d <= near and (best is None or abs(d - mid) < best[0]):
                best = (abs(d - mid), x, y)
    return dict(kind="clean", rule=None, layer=None, box=[best[1], best[2], best[1] + 1, best[2] + 1]) if best else None


def window_hit(probe, markers):
    """a check_drc marker of the window run that is the probe's own: same rule and layer, boxes overlapping (touching counts)"""
    b = probe["box"]
    return any(m.get("rule") == probe["rule"] and m.get("layer") == probe["layer"] and m.get("box") is not None
               and m["box"][0] <= b[2] and m["box"][2] >= b[0] and m["box"][1] <= b[3] and m["box"][3] >= b[1] for m in markers)


def load_box_apply(rows, marks, grid, more, centred):
    """rows: classify() rows of pass 1 (same order as marks).  A REAL-CANDIDATE near a load-box line of pass 1 is decided by a WINDOW-CENTRED check
    (centred(probes) -> [{"markers": [...]}] one entry per probe: drt::check_drc -box on probe box +- 10 um, on the same database) and never by a far
    pass: reported = stays real, not reported = ARTIFACT-L, but only when the controls of the same run hold (every known marker, reported by pass 1
    and pass 2 away from all lines, is reported by its own centred check; a clean place gives no marker).  Otherwise UNDECIDED, stays real.
    Pass 2 (half-window shift) is run only to find those known markers and to stop on a hidden one (LoadBoxStop)."""
    passes = [(grid, marks)] if grid else []

    def cand():
        return [r for r in rows if r["verdict"] == "REAL-CANDIDATE" and r["box"] is not None and r["layer"] is not None]
    near = [r for r in cand() if grid and not _lb_never(r) and load_box_dist(r["box"], grid) <= LB_TOL]
    controls, clean, ctl_ok, results, class_ok = [], None, False, {}, {}
    if near:
        g2 = shifted(grid, LB_SHIFTS[0])
        passes.append((g2, more(g2)))
        _, anomalies = load_box_judge(passes)
        if anomalies:
            raise LoadBoxStop("load-box passes: %d marker(s) reported with full context are missing in another pass, first %s" % (len(anomalies), anomalies[0]))
        controls = pick_controls(marks, passes[1][1], grid, g2, {(r["rule"], r["layer"]) for r in near})
        clean = pick_clean(marks)
        probes = [dict(kind="cand", rule=r["rule"], layer=r["layer"], box=list(r["box"])) for r in near] + controls + ([clean] if clean else [])
        got = centred(probes)
        if len(got) != len(probes):
            raise ValueError("centred check returned %d results for %d probes" % (len(got), len(probes)))
        for p, g in zip(probes, got):
            p["window_markers"] = len(g["markers"])
            p["reported"] = window_hit(p, g["markers"]) if p["kind"] != "clean" else len(g["markers"]) > 0
        nc = len(near)
        results = {(r["rule"], r["layer"], tuple(r["box"])): p for r, p in zip(near, probes[:nc])}
        ctl = probes[nc:nc + len(controls)]
        clean_ok = clean is not None and not probes[-1]["reported"]
        for c in {(r["rule"], r["layer"]) for r in near}:
            mine = [x for x in ctl if (x["rule"], x["layer"]) == c]
            class_ok[c] = bool(mine) and all(x["reported"] for x in mine) and clean_ok          # EVERY control of the class, and the clean place
        ctl_ok = bool(class_ok) and all(class_ok.values())
    before, gone, judged, undecided = len([r for r in rows if r["verdict"] == "REAL-CANDIDATE"]), [], [], 0
    for r in near:
        p = results[(r["rule"], r["layer"], tuple(r["box"]))]
        d = dict(rule=r["rule"], layer=r["layer"], box=r["box"], nets=r["nets"], window_markers=p["window_markers"],
                 nm_to_lines=[load_box_dist(r["box"], g) for g, _ in passes], nm_to_seams=[seam_dist(r["box"], g) for g, _ in passes])
        if p["reported"]:
            d["centred"] = "reported"
        elif class_ok.get((r["rule"], r["layer"])):
            d["centred"] = "absent"
            r.update(verdict="ARTIFACT-L", why="reported in the pass-1 window only: the window-centred check (+-%d nm, same database) has no %s %s marker there, controls held (was: %s)"
                     % (CW_MARGIN, r["rule"], r["layer"], r["why"][:120]))
            gone.append(d)
        else:
            d["centred"] = "undecided (controls of %s %s did not hold)" % (r["rule"], r["layer"])
            undecided += 1
        judged.append(d)
    return dict(rule="dismiss only a marker within %d nm of a load-box line of pass 1 that the window-centred check (box +-%d nm, same database) does not report, and only when the controls of the same run hold"
                     % (LB_TOL, CW_MARGIN),
                basis=LB_BASIS, mtsafedist_nm=LB_MT, tol_nm=LB_TOL, margin_nm=CW_MARGIN,
                never_dismissed=["min-cut rules", "markers without a box or layer", "marker boxes longer than %d nm" % LB_LONG],
                passes=[dict(origin=[g[0], g[2]], step=[g[1], g[3]], lines="origin + 7k*step - %d and + %d" % (LB_MT, LB_MT),
                             seams="origin + 7k*step", markers=len(m)) for g, m in passes],
                controls=dict(ok=ctl_ok, classes={"%s %s" % c: v for c, v in sorted(class_ok.items())}, known=[dict(rule=c["rule"], layer=c["layer"], box=c["box"], reported=c.get("reported")) for c in controls],
                              clean=(dict(box=clean["box"], window_markers=clean["window_markers"]) if clean else None)),
                real_before=before, dismissed=len(gone), undecided_kept_real=undecided, real_after=before - len(gone),
                candidates=judged, dismissed_markers=gone)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def centred_windows(base, mounts, image, threads, d, odb_name, probes, timeout):
    """one openroad session, one drt::check_drc -box per probe (probe box +- CW_MARGIN), on the database itself -> [{"markers": [...]}] in probe order.
    A report that is missing or cut short is an error: nothing is read as clean"""
    tcl = ["read_db /d/%s" % odb_name]
    for i, p in enumerate(probes):
        b = p["box"]
        tcl.append("drt::check_drc -box {%d %d %d %d} -output_file /w/win_%d.rpt" % (b[0] - CW_MARGIN, b[1] - CW_MARGIN, b[2] + CW_MARGIN, b[3] + CW_MARGIN, i))
    tcl.append("puts WINDONE")
    (Path(d) / "win.tcl").write_text("\n".join(tcl) + "\n")
    with open(Path(d) / "win.log", "w") as log:
        subprocess.check_call(base + mounts + [image, OR, "-threads", str(threads), "-no_init", "-exit", "/w/win.tcl"], stdout=log, stderr=subprocess.STDOUT, timeout=timeout)
    if "WINDONE" not in (Path(d) / "win.log").read_text():
        raise ValueError("centred window run did not finish")
    out = []
    for i in range(len(probes)):
        f = Path(d) / ("win_%d.rpt" % i)
        text = f.read_text() if f.is_file() else None
        if text is None or not report_complete(text):
            raise ValueError("centred window report %d is missing or cut short" % i)
        out.append({"markers": parse_report(text)})
        f.unlink()
    return out


TIMEOUT_S = int(os.environ.get("OT_DRC_TRUTH_TIMEOUT", "5400"))      # bounded wait of each container step


def run(odb, image="openroad/orfs:asap7lock-ot6", threads=8, mem=32, docker=("docker",), halo=120, work=None, timeout=None, load_box=None):
    """check_drc + geometry dump + classification of one database.  -> result dict (schema, odb_sha256, the three numbers, tool shas)"""
    odb = Path(odb).resolve()
    sha = sha256_file(odb)
    ctx = tempfile.TemporaryDirectory(dir=work) if work else tempfile.TemporaryDirectory(dir=str(odb.parent))
    with ctx as d:
        d = Path(d)
        (d / "c.tcl").write_text("read_db /d/%s\ndrt::check_drc -output_file /w/c.rpt\n" % odb.name)
        (d / "drc_truth_geo.py").write_text((HERE / "drc_truth_geo.py").read_text())
        (d / "drc_truth_def.py").write_text((HERE / "drc_truth_def.py").read_text())
        user = ["--user", "%d:%d" % (os.getuid(), os.getgid())]
        base = list(docker) + ["run", "--rm", "--network", "none", "--memory", "%sg" % mem] + user
        mounts = ["-v", "%s:/d:ro" % odb.parent, "-v", "%s:/w" % d]
        timeout = timeout or TIMEOUT_S
        lb = load_box_enabled(load_box)
        if lb:
            with open(d / "check.log", "w") as log:
                subprocess.check_call(base + mounts + [image, OR, "-threads", str(threads), "-no_init", "-exit", "/w/c.tcl"], stdout=log, stderr=subprocess.STDOUT, timeout=timeout)
        else:
            subprocess.check_call(base + mounts + [image, OR, "-threads", str(threads), "-no_init", "-exit", "/w/c.tcl"], stdout=subprocess.DEVNULL, timeout=timeout)
        rpt = (d / "c.rpt").read_text()
        if lb and not report_complete(rpt):
            raise ValueError("pass 1 report is cut short (last entry incomplete): nothing counted")
        marks = parse_report(rpt)
        if marks:
            (d / "c.rpt").write_text(rpt)
            subprocess.check_call(base + mounts + ["-e", "ODB=/d/%s" % odb.name, "-e", "RPT=/w/c.rpt", "-e", "OUT=/w/geo.json", "-e", "HALO=%d" % halo,
                                                   image, OR, "-python", "-no_init", "-exit", "/w/drc_truth_geo.py"], stdout=subprocess.DEVNULL, timeout=timeout)
            measured = json.loads((d / "geo.json").read_text())
            if len(measured) != len(marks) or any(any(raw[k] != item.get(k) for k in raw)
                                                   for raw, item in zip(marks, measured)):
                raise ValueError("raw DRC markers and geometry report disagree")
            marks = measured

        def more(grid):
            """one more pass: private copy with the gcell origin at grid, guides cleared, metal untouched -> its raw markers"""
            n = "lb_%d_%d" % (grid[0], grid[2])
            (d / (n + ".py")).write_text(LB_REGRID)
            (d / (n + ".tcl")).write_text("read_db /w/%s.odb\ndrt::check_drc -output_file /w/%s.rpt\n" % (n, n))
            env = ["-e", "ODB=/d/%s" % odb.name, "-e", "OUT=/w/%s.odb" % n] + [x for k, v in zip(("X0", "SX", "Y0", "SY"), grid) for x in ("-e", "%s=%d" % (k, v))]
            try:
                subprocess.check_call(base + mounts + env + [image, OR, "-python", "-no_init", "-exit", "/w/%s.py" % n], stdout=subprocess.DEVNULL, timeout=timeout)
                with open(d / (n + ".log"), "w") as log:
                    subprocess.check_call(base + mounts + [image, OR, "-threads", str(threads), "-no_init", "-exit", "/w/%s.tcl" % n], stdout=log, stderr=subprocess.STDOUT, timeout=timeout)
                text = (d / (n + ".log")).read_text()
                got = parse_grid(text)
                if got != tuple(grid):
                    raise ValueError("load-box pass ran on grid %s, wanted %s" % (got, tuple(grid)))
                if not shapes or parse_shapes(text) != shapes:   # proof that the moved pass loaded the same metal as pass 1
                    raise ValueError("load-box pass %s did not load the same shapes as pass 1 (%d layer counts against %d)"
                                     % (n, len(parse_shapes(text)), len(shapes)))
                rtext = (d / (n + ".rpt")).read_text()
                if not report_complete(rtext):
                    raise ValueError("load-box pass %s report is cut short (last entry incomplete)" % n)
                return parse_report(rtext)
            finally:
                (d / (n + ".odb")).unlink(missing_ok=True)

        def centred(probes):
            return centred_windows(base, mounts, image, threads, d, odb.name, probes, timeout)

        dismiss = None
        if lb:
            grid = parse_grid((d / "check.log").read_text()) if marks else None
            shapes = parse_shapes((d / "check.log").read_text())
            if marks and grid is None:
                raise ValueError("load-box passes: the check log names no single gcell grid (none, or two different ones)")
            dismiss = lambda rows: load_box_apply(rows, marks, grid, more, centred)       # noqa: E731
        res = classify(marks, load_box=dismiss)
        if lb and sha256_file(odb) != sha:
            raise ValueError("the database changed while it was checked")
    res.update(schema=SCHEMA, odb_sha256=sha, tool_sha256=hashlib.sha256((HERE / "drc_truth.py").read_bytes()).hexdigest(),
               geo_sha256=hashlib.sha256((HERE / "drc_truth_geo.py").read_bytes() + (HERE / "drc_truth_def.py").read_bytes()).hexdigest())
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--image", default="openroad/orfs:asap7lock-ot6")
    ap.add_argument("--threads", default="8")
    ap.add_argument("--mem", default="32")
    ap.add_argument("--docker", default="docker")
    ap.add_argument("--work", help="scratch directory (default: next to the database)")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if load_box_enabled():
        try:
            r = run(a.odb, a.image, a.threads, a.mem, tuple(a.docker.split()), work=a.work)
        except LoadBoxStop as exc:
            print("DRC_TRUTH STOP %s" % exc)
            return 2
        except (subprocess.SubprocessError, OSError, ValueError) as exc:
            step = ""
            if isinstance(exc, subprocess.CalledProcessError):      # step and exit status first, the command line after
                step = "step %s exit %s: " % (Path(str(exc.cmd[-1])).name if exc.cmd else "?", exc.returncode)
            print("DRC_TRUTH FAILED %s: %s%s" % (type(exc).__name__, step, str(exc)[-300:] if step else str(exc)[:300]))
            return 3
    else:
        r = run(a.odb, a.image, a.threads, a.mem, tuple(a.docker.split()), work=a.work)
    if a.out:
        Path(a.out).write_text(json.dumps(r, indent=1) + "\n")
    print("DRC_TRUTH markers %d class_a %d class_b %d %sreal %d odb %s" % (r["report_markers"], r["class_a"], r["class_b"],
          ("class_l %d " % r["class_l"]) if "class_l" in r else "", r["real_candidates"], r["odb_sha256"][:12]))
    return 0 if r["real_candidates"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
