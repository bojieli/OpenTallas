#!/usr/bin/env python3
"""station_strip_rows.py -- seat every wide die-plan station rank as an ordered strip sized from its bit count.

  station_strip_rows.py PLAN.json --out NEW.json [--types T1,T2] [--report R.tsv]

Rows transform keyed on the input plan (default off: nothing runs it unless a die lane does).  For each rank it writes
exact per-bit sites (the existing bit_sites_um keys that kit_istations / ft slots already place FIRM):
  ft slot      stages 1..stations-1 (stage 0 is the face register at the pins), width+1 sites each
  bus station  every regs_um, width+1 sites each
Strip: bit order ascending along the axis across travel, PITCH um per bit (5.7 um bin then holds <= 48 flops), inside
the outline, off hard cores, not overlapping another strip; where no straight strip fits it is folded into K columns
5.7 um apart (bits interleaved).  Existing sites that already meet the rules are kept unchanged.
Not handled (reported): core: chains, floating, join and or_groups rows.
Macros the plan does not carry (pad_ram pad RAMs) must be given with --avoid.
Never seated on: any exact bank of the plan (ft, internal, face, soft CS banks), relay_sites, die_clock_tree / ring bank
reserved rects, die islands, tap windows (clock.tap_reserved_um, band_keepout_um).  channel_keepout rects are avoided too, except for a rank with no other room
(report note in_channel_keepout).
Bus rows are written at the plan bus width and marked bit_sites_trim: kit_istations keeps the first bound-width+1
sites when synthesis bound a narrower bus.
Latency is unchanged (no station added); hops that grow past HOP_UM are reported.
Exit 0 = every rank seated, 4 = some rank has no room (the type needs area or another station), 2 = input error."""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit_fit import kit_core_area   # noqa: E402  rows exist only inside the kit CORE_AREA

BIN = 5.7
CAP = 48            # flops per bin, station_gate_rules
PITCH = 0.135       # um of strip per bit
CELL = (1.404, 0.27)
SX, RY = 0.054, 0.27
XSTEP = 1.458       # 27 sites: two cells side by side
FOLD_X, FOLD_Y = 106 * SX, 22 * RY     # folded column step: >= one bin and on the site / row grid
MIN_BITS = 8        # smaller ranks stay with the kit's point seat
HALO = 1.08
HOP_UM = 405.0
SLACK = 15.0        # an already long hop may grow this much
REACH = 420.0       # farthest a strip centre may move from its plan point
STEP = 2.85


def strip(n, across_x, k):
    """relative (x, y) lower-left of n cells; k = folded columns"""
    pts = []
    rows = math.ceil(XSTEP / PITCH)          # across x: rows used so that one row's neighbours do not overlap
    for i in range(n):
        col, j = i % k, i // k
        if across_x:
            x = round(j * PITCH / SX) * SX
            y = (j % rows) * RY + col * FOLD_Y
        else:
            per = int(round(RY / PITCH))     # 2 cells per row step
            x = (j % per) * XSTEP + col * FOLD_X
            y = (j // per) * RY
        pts.append((round(x, 3), round(y, 3)))
    return pts


class Room:
    def __init__(self, W, H, cores, core=None):
        self.W, self.H, self.cores = W, H, cores
        self.core = core or (0.0, 0.0, W, H)     # kit CORE_AREA: an exact site outside it has no row
        self.rects, self.bins = {}, {}       # rects: coarse hash -> [rect]
        self.count = {}
        self.soft, self.use_soft = [], False    # channel keepouts: avoided unless a rank has no other room

    def _keys(self, r):
        for i in range(int(r[0] // 50), int(r[2] // 50) + 1):
            for j in range(int(r[1] // 50), int(r[3] // 50) + 1):
                yield i, j

    def rect_free(self, r):
        if r[0] < self.core[0] or r[1] < self.core[1] or r[2] > self.core[2] or r[3] > self.core[3]:
            return False
        if any(r[0] < c[2] and c[0] < r[2] and r[1] < c[3] and c[1] < r[3] for c in self.cores):
            return False
        if not self.use_soft and any(r[0] < c[2] and c[0] < r[2] and r[1] < c[3] and c[1] < r[3] for c in self.soft):
            return False
        for key in self._keys(r):
            for o in self.rects.get(key, ()):
                if r[0] < o[2] and o[0] < r[2] and r[1] < o[3] and o[1] < r[3]:
                    return False
        return True

    def bins_of(self, pts):
        h = {}
        for x, y in pts:
            b = (int(x // BIN), int(y // BIN))
            h[b] = h.get(b, 0) + 1
        return h

    def take(self, pts, rect=None):
        for b, v in self.bins_of(pts).items():
            self.count[b] = self.count.get(b, 0) + v
        if rect:
            for key in self._keys(rect):
                self.rects.setdefault(key, []).append(rect)


def bbox(pts):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (min(xs), min(ys), max(xs) + CELL[0], max(ys) + CELL[1])


def offsets():
    n = int(REACH / STEP)
    o = [(i * STEP, j * STEP) for i in range(-n, n + 1) for j in range(-n, n + 1) if abs(i) + abs(j) <= n]
    o.sort(key=lambda d: (abs(d[0]) + abs(d[1]), abs(d[0]), d))
    return o


OFFS = offsets()


def blob(p, n):
    """where the gate (and the kit's point seat) puts an unseated rank: a block up to 100 um wide round p"""
    w = min(100.0, max(CELL[0], n * CELL[0] * CELL[1] / 0.6 / 15.0))
    cols = max(1, int(w / CELL[0]))
    rows = (n + cols - 1) // cols
    return [(p[0] - w / 2 + (i % cols) * CELL[0], p[1] - rows * CELL[1] / 2 + (i // cols) * CELL[1]) for i in range(n)]


def hop_ok(ctr, r):
    for q in (r["prev"], r["nxt"]):
        if q:
            a = abs(ctr[0] - q[0]) + abs(ctr[1] - q[1])
            if a > HOP_UM and a > abs(r["anchor"][0] - q[0]) + abs(r["anchor"][1] - q[1]) + SLACK:
                return False
    return True


def seat(room, n, anchor, across_x, r):
    """-> (pts, rect, move um, k, orientation) or None; nearest free place, then folded, then the other orientation"""
    best = None
    for turn, ax in enumerate((across_x, not across_x)):
        for k in (1, 2, 4, 8, 16):
            rel = strip(n, ax, k)
            bx0, by0, bx1, by1 = bbox(rel)
            w, h = bx1 - bx0, by1 - by0
            if w > room.core[2] - room.core[0] or h > room.core[3] - room.core[1]:
                continue
            penalty = 20.0 * (k - 1) + 40.0 * turn
            if best and penalty >= best[0]:
                continue
            cx = min(max(anchor[0] - w / 2, room.core[0]), room.core[2] - w)
            cy = min(max(anchor[1] - h / 2, room.core[1]), room.core[3] - h)
            clamp = abs(cx + w / 2 - anchor[0]) + abs(cy + h / 2 - anchor[1])
            for dx, dy in OFFS:
                d = abs(dx) + abs(dy)
                if best and d + penalty >= best[0]:
                    break
                x0, y0 = math.ceil((cx + dx) / SX - 1e-9) * SX, math.ceil((cy + dy) / RY - 1e-9) * RY
                rect = (x0, y0, x0 + w, y0 + h)
                if not room.rect_free(rect) or not hop_ok((x0 + w / 2, y0 + h / 2), r):
                    continue
                pts = [(round(x0 + x, 3), round(y0 + y, 3)) for x, y in rel]
                if any(room.count.get(b, 0) + v > CAP for b, v in room.bins_of(pts).items()):
                    continue
                move = abs(x0 + w / 2 - anchor[0]) + abs(y0 + h / 2 - anchor[1])
                best = (d + penalty + 0 * clamp, pts, rect, move, k, "x" if ax else "y")
                break
    return best[1:] if best else None


def reserve_bank(room, bank, cell):
    cells = {}
    for x, y in (q[:2] for q in bank):            # per bin, not one box: a bank may be a long diagonal
        cells.setdefault((int(x // BIN), int(y // BIN)), []).append((x, y))
    for c in cells.values():
        xs, ys = [q[0] for q in c], [q[1] for q in c]
        rect = (min(xs), min(ys), max(xs) + cell[0], max(ys) + cell[1])
        for k in room._keys(rect):
            room.rects.setdefault(k, []).append(rect)


def reserve_existing(room, t, ranked):
    """Every exact bank already in the plan keeps its place, whether or not its rank is handled here: a skipped
    (small, core, join ...) rank's sites stay FIRM and a new strip must not land on them.  Banks of handled ranks
    (ids in `ranked`) are reserved only when kept: a rejected one is replaced.  Counts are not added here."""
    for key in ("ft_slots", "internal_stations"):
        for e in t.get(key) or []:
            for bank in e.get("bit_sites_um") or []:
                if id(bank) not in ranked:
                    reserve_bank(room, bank, e.get("bit_site_cell_um") or CELL)
            for bank in e.get("bit_sites_deep_um") or []:  # the extra stages of a deeper delay are FIRM sites too
                if id(bank) not in ranked and bank not in (e.get("bit_sites_um") or []):
                    reserve_bank(room, bank, e.get("bit_site_cell_um") or CELL)
            if e.get("face_bit_sites_um"):          # flat list of points
                reserve_bank(room, e["face_bit_sites_um"], e.get("bit_site_cell_um") or CELL)
    for e in (t.get("soft_reg_banks") or []) + ((t.get("clock") or {}).get("soft_reg_banks") or []):
        if e.get("bit_sites_um"):                   # landing CS banks, FIRM too
            reserve_bank(room, e["bit_sites_um"], e.get("bit_site_cell_um") or CELL)
    reserve_bank(room, [v[:2] for v in (t.get("relay_sites") or {}).values()], CELL)
    # reserved rects (die clock tree sites with their 2-site edge pad, ring banks, channel keepouts) and die islands
    ck = t.get("clock") or {}
    reserved = (t.get("reserved_sites_um") or []) + (ck.get("reserved_sites_um") or [])
    room.soft += [tuple(r["rect_um"]) for r in reserved if r.get("kind") == "channel_keepout"]
    rects = [(r["rect_um"], 2 * SX) for r in reserved if r.get("kind") != "channel_keepout"]
    rects += [(r, 0.0) for r in (t.get("die_islands_um") or []) + (ck.get("die_islands_um") or [])]
    # tap windows: the landing-band planners keep flop banks off them so that a clock tap has a legal site
    rects += [(r, 0.0) for r in (ck.get("tap_reserved_um") or []) + (ck.get("band_keepout_um") or [])]
    for (x0, y0, x1, y1), pad in rects:
        for k in room._keys((x0 - pad, y0, x1 + pad, y1)):
            room.rects.setdefault(k, []).append((x0 - pad, y0, x1 + pad, y1))


def drop_stale_deep(t):
    """bit_sites_deep_um holds only while every planned bank is still one of its banks: a tool that moves bit_sites_um
    does not know the key, so a set that no longer matches is removed (it is rebuilt by --depths)"""
    for e in t.get("internal_stations") or []:
        deep, have = e.get("bit_sites_deep_um"), e.get("bit_sites_um") or []
        if deep is not None and not (have and len(deep) > len(have) and all(b in deep for b in have)):
            del e["bit_sites_deep_um"]


def deepen(regs, start, end, depth):
    """`depth` points for a delay bound deeper than the plan: the planned points kept, each extra one at the midpoint of
    the longest remaining hop of start -> points -> end.  -> [(point, planned index or None)]"""
    pts = [(tuple(p), k) for k, p in enumerate(regs)]
    head = [(tuple(start), None)] if start else []
    tail = [(tuple(end), None)] if end else []
    while len(pts) < depth:
        line = head + pts + tail
        if len(line) < 2:
            line = line * 2
        i = max(range(len(line) - 1), key=lambda j: abs(line[j + 1][0][0] - line[j][0][0]) + abs(line[j + 1][0][1] - line[j][0][1]))
        mid = tuple(round((line[i][0][d] + line[i + 1][0][d]) / 2, 3) for d in (0, 1))
        pts.insert(min(max(i + 1 - len(head), 0), len(pts)), (mid, None))
    return pts


def ranks_of(t, widths=None, depths=None):
    """-> (list of rank dicts, list of skipped (name, why, bits, point, existing sites or None))"""
    widths, depths = widths or {}, depths or {}
    buses = {b["name"]: b for b in t.get("buses", [])}
    out, skip = [], []

    def add(owner, idx, n, regs, k, prev, nxt, name, have):
        a, b = prev or regs[k], nxt or regs[k]
        out.append(dict(owner=owner, idx=idx, n=n, anchor=tuple(regs[k]), name=f"{name}[{k}]", have=have,
                        across_x=abs(b[1] - a[1]) >= abs(b[0] - a[0]), prev=prev, nxt=nxt))
    for s in t.get("ft_slots") or []:
        regs, W = s.get("regs_um") or [], int(s.get("width") or 0)
        K = int(s.get("stations", len(regs)) or 0)
        if W < MIN_BITS or K < 2 or len(regs) < K:
            for k in range(1, len(regs)):
                if W:
                    have, i = s.get("bit_sites_um") or [], k - (0 if s.get("explicit_stage0") else 1)
                    skip.append(("ft:" + s["name"], "small", W, tuple(regs[k]), have[i] if 0 <= i < len(have) else None))
            continue
        have = s.get("bit_sites_um")
        first = 0 if s.get("explicit_stage0") else 1
        for k in range(first, K):
            add(s, k - first, W + 1, regs, k, regs[k - 1] if k else None, regs[k + 1] if k + 1 < len(regs) else None,
                "ft:" + s["name"], have[k - first] if have else None)
    for e in t.get("internal_stations") or []:
        conn, regs = str(e.get("conn", "")), e.get("regs_um") or []
        bus = buses.get(conn[4:]) if conn.startswith("bus:") else None
        n = int(widths.get(conn[4:]) or (bus or {}).get("width") or e.get("bits") or e.get("native_width") or 0)
        if not regs or n <= 0:
            continue
        why = ("small" if n < MIN_BITS else "core chain" if not conn.startswith("bus:") else "no bus" if not bus else
               next((key for key in ("sites", "join", "or_groups", "bit_route", "face_bit_sites_um", "core") if e.get(key)), None))
        if why:
            have = e.get("bit_sites_um") or []
            for k, p in enumerate(regs):
                skip.append((conn or "ist", why, n, tuple(p), have[k] if k < len(have) else None))
            continue
        have = e.get("bit_sites_um")
        deep = e.get("bit_sites_deep_um") or []
        depth = int(depths.get(conn[4:]) or len(deep))      # a re-run keeps an existing deep set as this entry's banks
        if depth > len(regs):
            line = deepen(regs, e.get("from_um"), e.get("to_um"), depth)
        else:
            line = [(tuple(p), k) for k, p in enumerate(regs)]
        pts = [p for p, _ in line]
        for j, (_, k) in enumerate(line):
            old = (have[k] if have else None) if k is not None else (deep[j] if len(deep) == len(line) else None)
            add(e, j, len(have[0]) if have else n + 1, pts, j, pts[j - 1] if j else e.get("from_um"),
                pts[j + 1] if j + 1 < len(pts) else e.get("to_um"), conn, old)
            out[-1]["planned"] = k
    return out, skip


def merge_bus_entries(t):
    """One entry per bus before seating, as kit_istations.bus_entries merges them: a bus listed once per capture group is
    ONE register chain.  Only entries with identical regs_um and no explicit form; -> {merged id: original entries}"""
    by = {}
    for e in t.get("internal_stations") or []:
        c = str(e.get("conn", ""))
        if c.startswith("bus:") and not any(e.get(k) for k in ("core", "bit_route", "bit_sites_um", "face_bit_sites_um",
                                                                "sites", "join", "or_groups")):
            by.setdefault(c, []).append(e)
    undo = {}
    for es in by.values():
        if len(es) > 1 and all(e.get("regs_um") == es[0].get("regs_um") for e in es):
            # no merged_entries / per_core_rows: the plan schema has no such keys and exact sites do not need them
            m = dict(es[0], bits=sum(int(e.get("bits", 1)) for e in es))
            L = t["internal_stations"]
            at = next(i for i, e in enumerate(L) if e is es[0])
            L[at] = m
            t["internal_stations"] = [e for e in L if not any(e is x for x in es[1:])]
            undo[id(m)] = es
    return undo


def unmerge_unseated(t, undo):
    """a merged entry that got no sites goes back to its original rows (byte-identical plan for it)"""
    out = []
    for e in t.get("internal_stations") or []:
        out.extend(undo[id(e)] if id(e) in undo and "bit_sites_um" not in e else [e])
    if undo:
        t["internal_stations"] = out


def macros(t):
    """placed blocks a flop may not sit on: hard_cores, and the contents / physical_parts that carry a hardened view (lef);
    a contents entry without a lef is a soft guide"""
    out = list(t.get("hard_cores") or [])
    cores = {h.get("inst") for h in out}
    for c in t.get("contents") or []:
        out += c.get("physical_parts") or []
        if c.get("lef") and c.get("inst") not in cores:
            out.append(c)
    return [h for h in out if "origin_um" in h and "outline_um" in h]


def do_type(tn, t, widths=None, avoid=(), depths=None):
    W, H = t["outline_um"][:2]
    cores = [(h["origin_um"][0] - HALO, h["origin_um"][1] - HALO, h["origin_um"][0] + h["outline_um"][0] + HALO,
              h["origin_um"][1] + h["outline_um"][1] + HALO)
             for h in macros(t)]
    cores += [(a - HALO, b - HALO, c + HALO, d + HALO) for a, b, c, d in avoid]
    room = Room(W, H, cores, kit_core_area(t))
    drop_stale_deep(t)
    undo = merge_bus_entries(t)
    ranks, skip = ranks_of(t, widths, depths)
    reserve_existing(room, t, {id(r["have"]) for r in ranks if r["have"]})
    rows, todo = [], []
    for name, why, n, p, have in skip:       # keep their room: at their exact sites, else they sit (or float) round p
        room.take([tuple(q) for q in have] if have else blob(p, n))
        if why != "small":
            rows.append((tn, name, n, "SKIP:" + why, 0, 0, ""))
    for r in sorted((r for r in ranks if r["have"]), key=lambda r: -r["n"]):
        pts = [tuple(q) for q in r["have"]]
        rect = bbox(pts)
        raw = [(c[0] + HALO, c[1] + HALO, c[2] - HALO, c[3] - HALO) for c in cores]
        ok = (rect[0] >= room.core[0] and rect[1] >= room.core[1] and rect[2] <= room.core[2] and rect[3] <= room.core[3]
              and not any(c[0] < x < c[2] and c[1] < y < c[3] for x, y in pts for c in raw)
              and all(room.count.get(b, 0) + v <= CAP for b, v in room.bins_of(pts).items()))
        if ok:
            room.take(pts)
            reserve_bank(room, pts, r["owner"].get("bit_site_cell_um") or CELL)
            r["pts"] = pts
            rows.append((tn, r["name"], r["n"], "KEEP", 0, 1, ""))
        else:
            todo.append(r)
    todo += [r for r in ranks if not r["have"]]
    fail = 0
    for r in sorted(todo, key=lambda r: -r["n"]):
        got, in_channel = seat(room, r["n"], r["anchor"], r["across_x"], r), False
        if not got and room.soft:            # GPL-only blockage, released before DPL: legal, but reported
            room.use_soft = True
            got = seat(room, r["n"], r["anchor"], r["across_x"], r)
            room.use_soft, in_channel = False, bool(got)
        if not got:
            fail += 1
            if r["have"]:                    # its old sites stay in the plan
                reserve_bank(room, r["have"], r["owner"].get("bit_site_cell_um") or CELL)
            rows.append((tn, r["name"], r["n"], "NO_ROOM", 0, 0, ""))
            continue
        pts, rect, move, k, ax = got
        room.take(pts, rect)
        r["pts"], r["new"], r["ctr"] = pts, True, ((rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2)
        hops = []
        for q in (r["prev"], r["nxt"]):
            if q:
                hops.append((abs(r["ctr"][0] - q[0]) + abs(r["ctr"][1] - q[1]),
                             abs(r["anchor"][0] - q[0]) + abs(r["anchor"][1] - q[1])))
        flag = ";".join(f"hop {a:.0f}(was {b:.0f})" for a, b in hops if a > HOP_UM and a > b + 1)
        flag = ";".join(x for x in (flag, "in_channel_keepout" if in_channel else "") if x)
        rows.append((tn, r["name"], r["n"], "SEAT", round(move, 1), k, ax + (" " + flag if flag else "")))
    # write back: only owners whose every rank has sites
    owners = {}
    for r in ranks:
        owners.setdefault(id(r["owner"]), []).append(r)
    for rs in owners.values():
        e = rs[0]["owner"]
        if not any(r.get("new") for r in rs):
            continue
        if not all("pts" in r for r in rs):
            continue
        rs.sort(key=lambda r: r["idx"])
        banks = [[list(p) for p in r["pts"]] for r in rs]
        e["bit_sites_um"] = [b for b, r in zip(banks, rs) if r.get("planned", 0) is not None]
        e.pop("bit_sites_deep_um", None)
        if len(e["bit_sites_um"]) < len(banks):
            e["bit_sites_deep_um"] = banks
        e["bit_site_cell_um"] = list(CELL)
        if "width" not in e:                 # bus row: the bound bus may be narrower than the plan bus
            e["bit_sites_trim"] = True
    unmerge_unseated(t, undo)
    return rows, fail


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--types")
    ap.add_argument("--report")
    ap.add_argument("--widths", help="JSON {type: {bus: bound face-register width}} where the bound bus is narrower "
                                     "than the plan bus (the kit places bound width + 1 sites)")
    ap.add_argument("--avoid", help="JSON {type: [[x0, y0, x1, y1], ...]} of macros the plan does not carry, e.g. the pad "
                                    "RAMs the kit places for a pad_ram type (take them from the kit's macro placement)")
    ap.add_argument("--depths", help="JSON {type: {bus: bound delay depth}} where synthesis bound the packed delay deeper "
                                     "than the plan's regs_um: also writes one bank per bound stage (bit_sites_deep_um)")
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    types = a.types.split(",") if a.types else sorted(plan["partition_types"])
    widths = json.load(open(a.widths)) if a.widths else {}
    avoid = json.load(open(a.avoid)) if a.avoid else {}
    depths = json.load(open(a.depths)) if a.depths else {}
    allrows, bad = [], []
    for tn in types:
        t = plan["partition_types"][tn]
        if not t.get("outline_um"):
            continue
        if t.get("pad_ram") and tn not in avoid:
            print(f"STRIP_ROWS WARN {tn}: pad_ram macros are not in the plan; strips may land on them (give --avoid)", flush=True)
        rows, fail = do_type(tn, t, widths.get(tn), avoid.get(tn) or (), depths.get(tn))
        allrows += rows
        if fail:
            bad.append(tn)
        seated = [r for r in rows if r[3] == "SEAT"]
        print(f"STRIP_ROWS {tn} seated={len(seated)} kept={sum(r[3] == 'KEEP' for r in rows)} no_room={fail} "
              f"skipped={sum(r[3].startswith('SKIP') for r in rows)} max_move_um={max((r[4] for r in seated), default=0)} "
              f"long_hops={sum('hop ' in r[6] for r in seated)} "
              f"in_channel_keepout={sum('in_channel_keepout' in r[6] for r in seated)}", flush=True)
    json.dump(plan, open(a.out, "w"))
    if a.report:
        with open(a.report, "w") as f:
            f.write("type\trank\tsites\tstate\tmove_um\tfold\tnote\n")
            f.writelines("\t".join(map(str, r)) + "\n" for r in allrows)
    print(f"STRIP_ROWS total types={len(types)} no_room_types={len(bad)}")
    return 4 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
