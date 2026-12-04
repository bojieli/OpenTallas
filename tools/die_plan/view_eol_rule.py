#!/usr/bin/env python3
"""view_eol_rule: the macro-view obstruction line-end rule that breaks detailed routing (C-POROUS-VIEW-EOL-STALL; OWNER-approved static check, 11-29).

ASAP7 EOLKEEPOUT 0.025 (M4/M5) or 0.05 (M6/M7) EXTENSION 0.048 backward, 0.02425 / 0.03225 side, 0.048 forward, CORNERONLY.  A macro view fails when a signal pin end has,
within 48 nm ahead or behind and 24.25 nm to the side, a corner of an obstruction LINE END (an edge < 25 nm with both corners convex) of the MERGED
obstruction polygons of that layer.  The router connects the pin and then cannot clear the marker: the count is fixed per pin, DRT stalls.
Rules of the geometry (each is what the measurements show: view-alone probes at the kit origin and orientation, synthetic sweep 11-29, kit DRC reports):
  * obstruction rects are merged first: a stub that runs into a wide obstruction, or a copy under the pin plus a >= 50 nm stub, leaves no line end there;
  * an obstruction ending inside or flush with a short pin still counts (a copy under the pin with nothing past it is marked);
  * a lone OBS copy wholly under a signal pin that ends within 48 nm inside a pin end fails whatever the pin length or neighbours (underpin());
  * a pin end on the macro boundary is not judged (the route continues out of the macro there, so the pin has no corner);
  * only pins whose end the router's via reaches are marked: length < 130 nm, and on M4 only with a neighbouring pin within 144 nm; a pin of 300 nm
    or more only when obstruction runs on past its end with nothing under it.
Limit: an isolated M4 pin end was marked a few times inside a congested kit (leaf hcpost lane, 64 marks on 11 instances) though never view-alone; not judged.
M6 / M7 use the same predicate with their tech-LEF widths (S81 ot_s81sl_xrt1: 2154 view-alone marks on its M6 pins).
  python3 -I view_eol_rule.py check LEF...        rc 1 when any view fails; per layer failing pin counts
  python3 -I view_eol_rule.py reparent IN OUT     opt-in: OBS abutting a signal pin end on its own track (own conductor) moves into the PIN
  python3 -I view_eol_rule.py fix IN OUT          corrected view: for each failing pin end add one obstruction rect = the pin footprint extended
                                                  PAD past that end (no pin or foreign metal moves; rc 1 when pins still fail, e.g. a neighbour's
                                                  line end, or when the pad would reach another pin)
  python3 -I view_eol_rule.py check LEF --core self.json    also the stale / false PG port check against the core DB (merged_drc_record.false_pg_ports;
                                    self.json from: MDRC_ODB=core.odb MDRC_OUT=DIR openroad -python -exit mdrc_extract.py).  A publish-time check:
                                    kit preflight has no core DB.
Pure python, no OpenROAD: kit_preflight stages it into kits.  Measured proof: tools/die_plan/view_probe.py (view-alone DRT)."""
import re
import sys
from pathlib import Path

LAYERS = ("M4", "M5", "M6", "M7")
LINE_END_MAX = {"M4": 25, "M5": 25, "M6": 50, "M7": 50}      # nm: an edge shorter than this with two convex corners is a line end (tech LEF EOLKEEPOUT)
CLEAR = 48                 # nm forward / backward
SIDE = {"M4": 23, "M5": 23, "M6": 31, "M7": 31}
                           # lateral gap a corner may have from the pin edge and still count.  The LEF side extensions (24.25 / 32.25) also take a line end on
                           # the NEXT track; routed-clean kits carry exactly that (ot_s81_cfg7_seq_bfp 6a3888b3: DRC 0 in 16 kits), so it is not counted
PAD = 60                   # nm the corrected obstruction runs past a failing pin end
QUIET_PIN = (130, 300)     # nm: a pin shape whose length is in [130, 300) is never marked (measured: 132-192 nm pins probe 0 whatever sits at their end)
M4_DENSE = 144             # nm: an M4 pin end is marked only with another M4 pin this close beside it (an isolated M4 pin end is always escaped)
_REACH = 130               # nm of context read each way along the pin
_MARGIN = 60               # nm of context read each side
_CELL = 2000
_RECT = re.compile(r"^\s*RECT\s+(?:MASK\s+\d+\s+)?(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s*;")


def parse(text):
    """-> (size nm (W, H), {layer: [(pin, rect)]} for SIGNAL/CLOCK pins, {layer: [obs rect]}, [other pin shapes per layer])"""
    size = re.findall(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", text)
    W, H = (round(float(v) * 1000) for v in size[-1]) if size else (10 ** 12, 10 ** 12)
    pins, obs, other = {L: [] for L in LAYERS}, {L: [] for L in LAYERS}, {L: [] for L in LAYERS}
    cur, sig, lay, in_obs = None, False, None, False
    for ln in text.splitlines():
        s = ln.split()
        if not s:
            continue
        if s[0] == "OBS":
            in_obs, lay = True, None
        elif s[0] == "PIN" and len(s) > 1:
            cur, sig, in_obs = s[1], False, False
        elif s[0] == "USE" and len(s) > 1:
            sig = s[1] in ("SIGNAL", "CLOCK")
        elif s[0] == "LAYER" and len(s) > 1:
            lay = s[1]
        elif s[0] == "RECT" and lay in LAYERS:
            m = _RECT.match(ln)
            if m:
                r = tuple(round(float(v) * 1000) for v in m.groups())
                if in_obs:
                    obs[lay].append(r)
                elif cur and sig:
                    pins[lay].append((cur, r))
                elif cur:
                    other[lay].append(r)
    return (W, H), pins, obs, other


def merge_pins(shapes, width=25):
    """[(pin, rect)] with one pin's touching rects on one track (same narrow span) joined: a stub moved into a pin is one longer pin, not two"""
    groups = {}
    for pin, r in shapes:
        a = 0 if (r[2] - r[0]) >= (r[3] - r[1]) else 1
        if r[3 - a] - r[1 - a] >= width:
            a = -1                                    # not wire-like: kept as drawn
        key = (pin, a, r[1 - a], r[3 - a]) if a >= 0 else (pin, a, r)
        groups.setdefault(key, []).append(r)
    out = []
    for (pin, a, *_), rs in groups.items():
        if a < 0:
            out += [(pin, r) for r in rs]
            continue
        rs.sort(key=lambda r: r[a])
        cur = list(rs[0])
        for r in rs[1:]:
            if r[a] <= cur[a + 2]:
                cur[a + 2] = max(cur[a + 2], r[a + 2])
            else:
                out.append((pin, tuple(cur)))
                cur = list(r)
        out.append((pin, tuple(cur)))
    return out


class _Index:
    def __init__(self, rects):
        self.rects, self.grid, self.big = list(rects), {}, []
        for i, r in enumerate(self.rects):
            nx, ny = r[2] // _CELL - r[0] // _CELL + 1, r[3] // _CELL - r[1] // _CELL + 1
            if nx * ny > 400:              # a blanket: always looked at, never spread over thousands of bins
                self.big.append(i)
                continue
            for bx in range(r[0] // _CELL, r[2] // _CELL + 1):
                for by in range(r[1] // _CELL, r[3] // _CELL + 1):
                    self.grid.setdefault((bx, by), []).append(i)

    def hits(self, w):
        """rects with positive overlap with window w"""
        ids = set(self.big)
        for bx in range(w[0] // _CELL, w[2] // _CELL + 1):
            for by in range(w[1] // _CELL, w[3] // _CELL + 1):
                ids.update(self.grid.get((bx, by), ()))
        return [r for r in (self.rects[i] for i in sorted(ids)) if r[0] < w[2] and r[2] > w[0] and r[1] < w[3] and r[3] > w[1]]


def line_end_corners(win, rects, line_end_max=25):
    """corners (x, y) of the line ends (edges < line_end_max) of the merged `rects` inside `win`"""
    rects = [(max(r[0], win[0]), max(r[1], win[1]), min(r[2], win[2]), min(r[3], win[3])) for r in rects]
    xs = sorted({v for r in rects for v in (r[0], r[2])} | {win[0], win[2]})
    ys = sorted({v for r in rects for v in (r[1], r[3])} | {win[1], win[3]})
    xi, yi = {v: i for i, v in enumerate(xs)}, {v: i for i, v in enumerate(ys)}
    nx, ny = len(xs) - 1, len(ys) - 1
    keep = {(i, j) for r in rects for i in range(xi[r[0]], xi[r[2]]) for j in range(yi[r[1]], yi[r[3]])}
    out = []
    for vertical in (True, False):
        lines, spans = (xs, ys) if vertical else (ys, xs)
        n_span = ny if vertical else nx

        def at(i, j, vertical=vertical):
            return ((i, j) if vertical else (j, i)) in keep
        for k in range(1, len(lines) - 1):                   # an edge on the window border is a clipping artefact
            for inside, outside in ((k - 1, k), (k, k - 1)):
                j = 0
                while j < n_span:
                    if not (at(inside, j) and not at(outside, j)):
                        j += 1
                        continue
                    j0 = j
                    while j < n_span and at(inside, j) and not at(outside, j):
                        j += 1
                    a, b = spans[j0], spans[j]
                    if b - a >= line_end_max or j0 == 0 or j == n_span:
                        continue
                    if any(at(inside, e) or at(outside, e) for e in (j0 - 1, j)):
                        continue                              # a concave corner: a notch or a jog, not a line end
                    p = lines[k]
                    out += [(p, a), (p, b)] if vertical else [(a, p), (b, p)]
    return out


def underpin(parsed):
    """C-VIEW-UNDERPIN-OBS (LEAF-VIEWEOL 12-03): after an own-wire stub moved into the pin, the old OBS copy of the pin footprint stays UNDER the longer
    pin, its line end within CLEAR of the new pin end (leaf t31 / t24: 70-72 M4 EOL markers, all on such pins; pin lengths 119-131 nm, isolated pins, so
    neither M4_DENSE nor QUIET_PIN applies).  The pin metal already blocks other nets, so the copy is redundant.  -> [(layer, pin, pin rect, end, obs rect)]
    for M4 OBS rects wholly inside a signal pin shape that touch no other OBS."""
    (W, H), pins, obs, _ = parsed
    out = []
    for L in ("M4",):                     # measured in kits on M4 only; the same M5 shape probes 0 (ve_m), left as it is
        oi = _Index(obs[L])
        for pin, r in merge_pins(pins[L], LINE_END_MAX[L]):
            a = 0 if (r[2] - r[0]) >= (r[3] - r[1]) else 1
            if r[3 - a] - r[1 - a] >= LINE_END_MAX[L]:
                continue
            for q in oi.hits(r):
                if q[0] < r[0] or q[1] < r[1] or q[2] > r[2] or q[3] > r[3]:
                    continue
                if len(oi.hits((q[0] - 1, q[1] - 1, q[2] + 1, q[3] + 1))) != 1:
                    continue              # part of a larger obstruction: not a lone footprint copy
                for end, E, c, edge in ((0, r[a], q[a], 0), (1, r[a + 2], q[a + 2], (W, H)[a])):
                    if E != edge and 0 < abs(c - E) < CLEAR:
                        out.append((L, pin, r, end, q))
                        break
    return out


def strip_underpin(text):
    """remove the OBS rects underpin() names (no pin, foreign metal or other OBS moves) -> (new text, {layer: rects removed})"""
    drop = {(L, q) for L, _, _, _, q in underpin(parse(text))}
    out, count, in_obs, lay = [], {}, False, None
    for ln in text.splitlines(True):
        s = ln.split()
        if s[:1] == ["OBS"]:
            in_obs, lay = True, None
        elif s[:1] == ["PIN"]:
            in_obs = False
        elif s[:1] == ["LAYER"] and len(s) > 1:
            lay = s[1]
        elif in_obs and s[:1] == ["RECT"]:
            m = _RECT.match(ln)
            if m and (lay, tuple(round(float(v) * 1000) for v in m.groups())) in drop:
                count[lay] = count.get(lay, 0) + 1
                continue
        out.append(ln)
    return "".join(out), count


def failures(text):
    """-> [dict(layer, pin, rect, end 0|1 (low/high end along the pin), corner (x, y))], one per failing pin end"""
    parsed = parse(text)
    out = [dict(layer=L, pin=pin, rect=r, end=end, corner=(q[0] if end == 0 else q[2], q[1]) if r[2] - r[0] >= r[3] - r[1]
                else (q[0], q[1] if end == 0 else q[3]), underpin=True) for L, pin, r, end, q in underpin(parsed)]
    (W, H), pins, obs, other = parsed
    for L in LAYERS:
        if not pins[L] or not obs[L]:
            continue
        pins[L] = merge_pins(pins[L], LINE_END_MAX[L])
        oi = _Index(obs[L])
        pi = _Index([r for _, r in pins[L]] + other[L])
        own = {}
        for pin, r in pins[L]:
            own.setdefault(pin, []).append(r)
        for pin, r in pins[L]:
            horiz = (r[2] - r[0]) >= (r[3] - r[1])
            a, n = (0, 1) if horiz else (1, 0)
            if r[n + 2] - r[n] >= LINE_END_MAX[L]:
                continue                  # only a line-end-width pin shape has a pin end (a wide landing pad has no keep-out box)
            if QUIET_PIN[0] <= r[a + 2] - r[a] < QUIET_PIN[1]:
                continue
            if L == "M4":
                box = list(r)
                box[n], box[n + 2] = r[n] - M4_DENSE, r[n + 2] + M4_DENSE
                if not any(q != r and q not in own[pin] and abs(q[n] - r[n]) <= M4_DENSE for q in pi.hits(box)):
                    continue
            for end, E, edge in ((0, r[a], 0), (1, r[a + 2], (W, H)[a])):
                if (end == 0 and E <= edge) or (end == 1 and E >= edge):
                    continue
                if any(q != r and q[n] <= r[n] and q[n + 2] >= r[n + 2] and (q[a] < E <= q[a + 2] if end == 0 else q[a] <= E < q[a + 2])
                       for q in own[pin]):
                    continue              # the pin's own metal carries on past this edge: not a pin end
                w = [0, 0, 0, 0]
                w[a], w[a + 2] = E - _REACH, E + _REACH
                w[n], w[n + 2] = r[n] - _MARGIN, r[n + 2] + _MARGIN
                near = oi.hits(w)
                if not near:
                    continue
                if r[a + 2] - r[a] >= QUIET_PIN[1]:
                    behind = list(r)      # the last nm of the pin behind this end
                    behind[a], behind[a + 2] = (E, E + 1) if end == 0 else (E - 1, E)
                    if oi.hits(behind):
                        continue          # a long pin whose end has obstruction under it is never marked (only an obstruction running on past it)
                for c in line_end_corners(w, near, LINE_END_MAX[L]):
                    if abs(c[a] - E) < CLEAR and r[n] - SIDE[L] <= c[n] <= r[n + 2] + SIDE[L]:
                        out.append(dict(layer=L, pin=pin, rect=r, end=end, corner=c))
                        break
    return out


def summary(text):
    """-> {layer: number of failing signal pins}; {} = the view passes"""
    got = {}
    for f in failures(text):
        got.setdefault(f["layer"], set()).add(f["pin"])
    return {L: len(v) for L, v in sorted(got.items())}


def fix_text(text):
    """-> (corrected LEF text, report). Redundant under-pin footprint copies are removed (strip_underpin); then obstruction rects are added."""
    count = lambda fs: {L: len({f["pin"] for f in fs if f["layer"] == L}) for L in sorted({f["layer"] for f in fs})}
    start = failures(text)
    text, removed = strip_underpin(text)
    (W, H), pins, _, other = parse(text)
    pins = {L: merge_pins(v, LINE_END_MAX[L]) for L, v in pins.items()}
    before = failures(text)
    pi = {L: _Index([r for _, r in pins[L]] + other[L]) for L in LAYERS}
    mine = {}
    for L in LAYERS:
        for pin, r in pins[L]:
            mine.setdefault((L, pin), set()).add(r)
    add, blocked = {L: set() for L in LAYERS}, set()
    for f in before:
        L, r = f["layer"], f["rect"]
        a = 0 if (r[2] - r[0]) >= (r[3] - r[1]) else 1
        new = list(r)
        if f["end"] == 0:
            new[a] = max(0, r[a] - PAD)
        else:
            new[a + 2] = min((W, H)[a], r[a + 2] + PAD)
        if any(q not in mine[L, f["pin"]] for q in pi[L].hits(new)):
            blocked.add((L, f["pin"]))
            continue
        add[L].add(tuple(new))
    lines, out, in_obs, done = text.split("\n"), [], False, set()
    for ln in lines:
        s = ln.split()
        if s[:1] == ["OBS"]:
            in_obs = True
        out.append(ln)
        if in_obs and s[:1] == ["LAYER"] and s[1] in add and s[1] not in done:
            done.add(s[1])
            out += ["      RECT  %.3f %.3f %.3f %.3f ;" % tuple(v / 1000 for v in q) for q in sorted(add[s[1]])]
    missing = [L for L in LAYERS if add[L] and L not in done]
    if missing:
        raise ValueError("no OBS LAYER block for %s" % ",".join(missing))
    new = "\n".join(out)
    return new, dict(before=count(start), after=count(failures(new)), added=sum(len(v) for v in add.values()), blocked=len(blocked),
                     removed=sum(removed.values()))


def lef_view(text):
    """a view LEF as the geometry dict of mdrc_extract.py (size, origin, pins {name: use, rects [layer, x1, y1, x2, y2]}), for merged_drc_record"""
    size = re.findall(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", text)
    origin = re.search(r"^\s*ORIGIN\s+(-?[\d.]+)\s+(-?[\d.]+)", text, re.M)
    pins, cur, lay = {}, None, None
    for ln in text.split("\n  OBS")[0].splitlines():
        s = ln.split()
        if s[:1] == ["PIN"]:
            cur = pins[s[1]] = dict(use="SIGNAL", rects=[])
            lay = None
        elif cur is None:
            continue
        elif s[:1] == ["USE"]:
            cur["use"] = s[1]
        elif s[:1] == ["LAYER"]:
            lay = s[1]
        elif s[:1] == ["RECT"] and lay:
            m = _RECT.match(ln)
            if m:
                cur["rects"].append([lay] + [float(v) for v in m.groups()])
    return dict(size=[float(v) for v in size[-1]], origin=[float(v) for v in origin.groups()] if origin else [0.0, 0.0], pins=pins)


def false_pg(text, core_self_json):
    """C-PG-PORT-FALSE (MERGED-DRC 11-30): PG port rects of the view with no same-class metal in the core DB (parent PDN straps would short the core's
    signal metal there; route DRC reads 0).  The check is merged_drc_record.false_pg_ports; the core side is mdrc_extract.py's self.json."""
    import json
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import merged_drc_record as MDR
    return MDR.false_pg_ports(lef_view(text), json.loads(Path(core_self_json).read_text()))


def reparent_stubs(text, max_len=200):
    """OPT-IN view rule (S81 VIEW-PINEOL 12-03): an exact-abstract view exports a signal pin's own conductor, cut at the pin end, as OBS on the
    same track; the router treats it as foreign metal inside the pin's line-end keep-out (ot_dsrom_su_hcpost_lane_pr: 113 M4 + 81 M5 pins).
    Move every OBS rect that abuts a signal pin end with the same cross span (length <= max_len nm; chains followed) into that pin's PORT.  The
    OBS + PIN rectangle multiset is unchanged (no metal added or removed); a stub abutting two different pins is left alone.
    -> (new text, {layer: rects moved})"""
    lines = text.splitlines(True)
    pins, obs, cur, sig, lay, in_obs = [], {}, None, False, None, False
    for i, ln in enumerate(lines):
        s = ln.split()
        if not s:
            continue
        if s[0] == "OBS":
            in_obs, lay = True, None
        elif s[0] == "PIN" and len(s) > 1:
            cur, sig, in_obs = s[1], False, False
        elif s[0] == "USE" and len(s) > 1:
            sig = s[1] in ("SIGNAL", "CLOCK")
        elif s[0] == "LAYER" and len(s) > 1:
            lay = s[1]
        elif s[0] == "RECT" and lay in LAYERS:
            m = _RECT.match(ln)
            if not m:
                continue
            r = tuple(round(float(v) * 1000) for v in m.groups())
            if in_obs:
                a = 0 if (r[2] - r[0]) >= (r[3] - r[1]) else 1
                for ax in (0, 1):          # indexed by both axes: a stub may be shorter than it is wide
                    obs.setdefault((lay, ax, r[1 - ax], r[3 - ax]), []).append((i, r))
            elif cur and sig:
                pins.append((cur, lay, r, i))
    claim = {}                             # obs line -> {pin: pin rect line it follows}
    for pin, L, r, i in pins:
        for ax in (0, 1):
            if (r[ax + 2] - r[ax]) < (r[3 - ax] - r[1 - ax]):
                continue                   # only along the pin's long axis
            for end, step in ((r[ax], -1), (r[ax + 2], 1)):
                seen = set()
                while True:
                    hit = [(j, o) for j, o in obs.get((L, ax, r[1 - ax], r[3 - ax]), ())
                           if j not in seen and (o[ax + 2] == end if step < 0 else o[ax] == end) and o[ax + 2] - o[ax] <= max_len]
                    if not hit:
                        break
                    j, o = hit[0]
                    seen.add(j)
                    claim.setdefault(j, {}).setdefault(pin, (i, L))
                    end = o[ax] if step < 0 else o[ax + 2]
    move = {j: next(iter(c.values())) for j, c in claim.items() if len(c) == 1}
    after, count = {}, {}
    for j, (i, L) in move.items():
        after.setdefault(i, []).append(lines[j])
        count[L] = count.get(L, 0) + 1
    out = []
    for i, ln in enumerate(lines):
        if i in move:
            continue
        out.append(ln)
        out += after.get(i, [])
    return "".join(out), count


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) >= 2 and argv[0] == "check":
        argv = list(argv)
        core = None
        if "--core" in argv:                       # also judge the view's PG ports against the core DB (one view per call)
            i = argv.index("--core")
            core = argv[i + 1]
            del argv[i:i + 2]
            if len(argv) != 2:
                sys.exit("--core takes exactly one view")
        rc = 0
        for p in argv[1:]:
            got = summary(Path(p).read_text(errors="replace"))
            rc |= bool(got)
            print("VIEW_EOL_RULE %s %s %s" % ("FAIL" if got else "PASS", p, " ".join("%s:%d" % kv for kv in got.items())))
            if core:
                pg = false_pg(Path(p).read_text(errors="replace"), core)
                rc |= bool(pg["false"])
                print("VIEW_PG_PORTS %s %s false %d of %d %s" % ("FAIL" if pg["false"] else "PASS", p, pg["false"], pg["ports"], pg["by_layer"]))
        return rc
    if len(argv) == 3 and argv[0] == "fix":
        new, rep = fix_text(Path(argv[1]).read_text())
        Path(argv[2]).write_text(new)
        print("VIEW_EOL_RULE FIX %s %s" % (argv[2], rep))
        return int(bool(rep["after"]))
    if len(argv) == 3 and argv[0] == "reparent":
        new, count = reparent_stubs(Path(argv[1]).read_text())
        Path(argv[2]).write_text(new)
        print("VIEW_EOL_RULE REPARENT %s moved %s (OBS + PIN rects unchanged; then probe with view_probe.py before binding)" % (argv[2], count or 0))
        return 0
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
