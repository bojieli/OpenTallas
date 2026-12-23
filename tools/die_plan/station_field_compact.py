#!/usr/bin/env python3
"""station_field_compact.py PLAN OUT --type T --station K[,K...] [--rows R] [--radius-um 80] [--why TEXT]

KV-PV-REBUILD 12-22 (COORD: "compact fields: write the generator as an own PR"). The exact bit-site groups of an internal station
(internal_stations[K].bit_sites_um[j] = the n bit cells of register j) were laid out per bit near the old pin rows, so their bounding boxes are
100 - 1,700 um wide (kv3_pv_v3 stations 4, 5, 6, 19, 22, 25).  chain_resite / station_move move a group rigidly with its register and need the whole
box legal, so no site exists.  This tool re-lays every group of the named stations as ONE compact column-major block, BIT ORDER KEPT
(bit i -> column i // rows, row i % rows), cells of bit_site_cell_um on the placement grid (0.054 x 0.27 um), as near its register as a legal block
fits (rings of whole sites, nearest block centre first).  A block is legal when it lies inside the outline less the 8 um inset, clear of every
placement obstacle (hard cores, +1 um halo) and on no site that another register of the plan already holds.
Refuses (rc 1, writes nothing) when: a named station has no bit_sites_um / bit_site_cell_um, or the cell is off the placement grid, or a group has
a different bit count than its siblings, or no legal block exists within --radius-um of a register (the register and pattern index are named).
Writes OUT (compact json) and OUT.field_compact.receipt.json (plan in/out sha256, per station and register: old bounding box, new bounding box,
rows x columns, offset of the block corner from the register)."""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "precheck"))

SITE_W, ROW_H, INSET, HALO = 0.054, 0.27, 8.0, 1.0


class FieldError(Exception):
    pass


def obstacle_rects(t):
    from placement_obstacles import placement_boxes
    return [tuple(r[:4]) for r in placement_boxes(t, halo=HALO).values()]


def on_grid(v, step):
    return abs(v / step - round(v / step)) < 1e-6


def cells_of(x, y, cw):
    """(ix, iy) keys of the placement sites a cell at (x, y) of width cw covers"""
    ix, iy = round(x / SITE_W), round(y / ROW_H)
    return [(ix + k, iy) for k in range(int(round(cw / SITE_W)))]


def default_rows(n, cw, ch):
    return max(1, int(round(math.sqrt(n * cw / ch))))


def layout(n, rows, cw, ch, ax, ay):
    return [(round(ax + (i // rows) * cw, 6), round(ay + (i % rows) * ch, 6)) for i in range(n)]


def legal_block(pts, cw, ch, rects, w, h, taken):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs) + cw, max(ys) + ch
    if x0 < INSET or y0 < INSET or x1 > w - INSET or y1 > h - INSET:
        return False
    if any(r[0] < x1 and x0 < r[2] and r[1] < y1 and y0 < r[3] for r in rects):
        return False
    return not any(k in taken for p in pts for k in cells_of(p[0], p[1], cw))


def find_block(reg, n, rows, cw, ch, rects, w, h, taken, radius):
    cols = math.ceil(n / rows)
    bw, bh = cols * cw, rows * ch
    ring_max = int(radius / (cw))
    cx0 = round((reg[0] - bw / 2) / SITE_W) * SITE_W
    cy0 = round((reg[1] - bh / 2) / ROW_H) * ROW_H
    cands = []
    for dx in range(-ring_max, ring_max + 1):
        for dy in range(-int(radius / ch / 4), int(radius / ch / 4) + 1):
            ax, ay = cx0 + dx * cw / 2, cy0 + dy * ch * 4
            ax, ay = round(round(ax / SITE_W) * SITE_W, 6), round(round(ay / ROW_H) * ROW_H, 6)
            cands.append((abs(ax + bw / 2 - reg[0]) + abs(ay + bh / 2 - reg[1]), ax, ay))
    for _d, ax, ay in sorted(set(cands)):
        if _d > radius:                       # --radius-um is a real bound: |block centre - register| (Manhattan) <= radius
            break
        pts = layout(n, rows, cw, ch, ax, ay)
        if legal_block(pts, cw, ch, rects, w, h, taken):
            return pts
    return None


def compact(raw, ttype, stations, rows=None, radius=80.0, rects_fn=obstacle_rects):
    if rows is not None and rows < 1:
        raise FieldError(f"--rows {rows}: must be >= 1")
    t = raw["partition_types"][ttype]
    w, h = t["outline_um"]
    ents = t["internal_stations"]
    rects = rects_fn(t)
    report = []
    own = set(stations)
    taken = set()
    for i, e in enumerate(ents):
        if i in own or not e.get("bit_sites_um") or not e.get("bit_site_cell_um"):
            continue
        cw = e["bit_site_cell_um"][0]
        for g in e["bit_sites_um"]:
            for x, y in g:
                taken.update(cells_of(x, y, cw))
    for k in stations:
        e = ents[k]
        g, cell = e.get("bit_sites_um"), e.get("bit_site_cell_um")
        if not g or not cell:
            raise FieldError(f"station {k} ({e.get('conn')}) has no exact bit sites / bit_site_cell_um")
        cw, ch = float(cell[0]), float(cell[1])
        if not (on_grid(cw, SITE_W) and on_grid(ch, ROW_H)):
            raise FieldError(f"station {k}: cell {cell} is off the placement grid")
        if len({len(p) for p in g}) != 1 or len(g) != len(e["regs_um"]):
            raise FieldError(f"station {k}: groups differ in bit count or do not match the registers")
        n = len(g[0])
        r = rows or default_rows(n, cw, ch)
        new_groups = []
        for j, (grp, reg) in enumerate(zip(g, e["regs_um"])):
            pts = find_block(reg, n, r, cw, ch, rects, w, h, taken, radius)
            if pts is None:
                raise FieldError(f"station {k} ({e.get('conn')}) register {j} at {reg}: no legal {math.ceil(n / r)} x {r} block within {radius:g} um")
            for p in pts:
                taken.update(cells_of(p[0], p[1], cw))
            ox, oy = [v[0] for v in grp], [v[1] for v in grp]
            report.append(dict(station=k, conn=e.get("conn"), reg=j, bits=n, rows=r, cols=math.ceil(n / r),
                               old_bbox=[min(ox), min(oy), max(ox) + cw, max(oy) + ch],
                               new_bbox=[min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts) + cw, max(p[1] for p in pts) + ch]))
            new_groups.append([[x, y] for x, y in pts])
        e["bit_sites_um"] = new_groups
    return report


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--type", required=True)
    ap.add_argument("--station", required=True)
    ap.add_argument("--rows", type=int)
    ap.add_argument("--radius-um", type=float, default=80.0,
                    help="largest Manhattan distance from a register to the centre of its new block")
    ap.add_argument("--why", default="")
    a = ap.parse_args(argv)
    if Path(a.out).exists():
        print(f"STATION-FIELD-COMPACT REFUSED: {a.out} exists")
        return 1
    raw = json.loads(Path(a.plan).read_text())
    try:
        rep = compact(raw, a.type, [int(s) for s in a.station.split(",")], a.rows, a.radius_um)
    except FieldError as e:
        print(f"STATION-FIELD-COMPACT REFUSED: {e}")
        return 1
    Path(a.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.out + ".field_compact.receipt.json").write_text(json.dumps(
        dict(tool="station_field_compact.py", plan_in=a.plan, plan_in_sha256=sha(a.plan), plan_out_sha256=sha(a.out), type=a.type, why=a.why, groups=rep), indent=1))
    print(f"STATION-FIELD-COMPACT OK stations {a.station} groups {len(rep)} -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
