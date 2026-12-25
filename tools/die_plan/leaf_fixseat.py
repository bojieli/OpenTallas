#!/usr/bin/env python3
"""leaf_fixseat.py PLAN_IN TYPE PLAN_OUT [die_bays.tsv] [--halo UM] [--x-pitch UM] [--y-pitch UM]

PLACE-S81-LEAF 12-08 (lane script fixseat.py), 12-10 (halo / pitch from the comb): move every soft seat that stands on a macro (+halo), a
clock landing band, a die bay or a feed-through bit cell, or that shares a lattice slot with another seat, to the nearest free slot.
Physical only; bank ids, globs and counts unchanged.

The halo and the lattice pitch MUST be the ones the comb used (leaf_softcs_row.py row --halo H --x-pitch X --y-pitch Y): with the default
10 um halo and a 2.16 x 1.08 um lattice after a 6.48 um / 2.16 x 0.81 um comb every comb seat looks like a collision, 128-305 seats are
re-seated up to 52-130 um and 2-5 banks end up 120-138 um off their station (leaf_resite bank_stale).  With the comb's own halo and pitch
the same plans (t22 / t46 / t72) leave 0 / 1 / 2 stale banks."""
import argparse
import csv
import json
import math
import sys

ROT = ("R90", "R270", "MXR90", "MYR90")
SW, SH = 1.4, 0.27
G = 21.6


def obstacles(t, bays, halo):
    ob = []
    for c in t["hard_cores"]:
        w, h = c["outline_um"]
        if c.get("orient") in ROT:
            w, h = h, w
        x, y = c["origin_um"]
        ob.append((x - halo, y - halo, x + w + halo, y + h + halo))
    for b in ((t["clock"].get("landing_contract") or {}).get("bands") or {}).values():
        if b.get("rect_um"):
            r = b["rect_um"]
            ob.append((r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2))
    for r in bays or []:
        ob.append((float(r["x0_um"]) - 1, float(r["y0_um"]) - 1, float(r["x1_um"]) + 1, float(r["y1_um"]) + 1))
    nft = 0
    for s in t.get("ft_slots") or []:
        cw, ch = s.get("bit_site_cell_um") or [1.4, 0.27]
        for g in s.get("bit_sites_um") or []:
            if g and isinstance(g[0], list):
                for p in g:
                    ob.append((p[0] - 0.3, p[1] - 0.3, p[0] + cw + 0.3, p[1] + ch + 0.3))
                    nft += 1
    for e in t.get("internal_stations") or []:
        if e.get("bit_sites_um"):
            cw, ch = e.get("bit_site_cell_um") or [1.4, 0.27]
            for g in e["bit_sites_um"]:
                for p in (g if g and isinstance(g[0], list) else [g]):
                    ob.append((p[0] - 0.3, p[1] - 0.3, p[0] + cw + 0.3, p[1] + ch + 0.3))
    return ob, nft


def fix_seats(t, bays=None, halo=10.0, px=2.16, py=1.08):
    """re-seat the colliding soft seats of type dict t in place -> (seats moved, max move um, obstacles, ft cells)"""
    W, H = t["outline_um"]
    ob, nft = obstacles(t, bays, halo)
    grid = {}
    for b in ob:
        for gx in range(int(b[0] // G), int(b[2] // G) + 1):
            for gy in range(int(b[1] // G), int(b[3] // G) + 1):
                grid.setdefault((gx, gy), []).append(b)

    def blocked(x, y):
        if not (4.32 <= x <= W - 4.32 - SW and 4.32 <= y <= H - 4.32 - SH):
            return True
        for gx in {int(x // G), int((x + SW) // G)}:
            for gy in {int(y // G), int((y + SH) // G)}:
                for b in grid.get((gx, gy), ()):
                    if x < b[2] and x + SW > b[0] and y < b[3] and y + SH > b[1]:
                        return True
        return False

    occ, bad = set(), []
    for bk in t["clock"]["soft_reg_banks"]:
        for p in bk["bit_sites_um"]:
            k = (round(p[0] / px), round(p[1] / py))
            if blocked(p[0], p[1]) or k in occ:
                bad.append(p)
            else:
                occ.add(k)
    mv = []
    for p in bad:
        k0 = (round(p[0] / px), round(p[1] / py))
        done = False
        for r in range(1, 400):
            cand = [(k0[0] + dx, k0[1] + dy) for dx in range(-r, r + 1) for dy in (-(r - abs(dx)), r - abs(dx))]
            cand.sort(key=lambda k: math.hypot(k[0] * px - p[0], k[1] * py - p[1]))
            for k in cand:
                x, y = round(k[0] * px, 3), round(k[1] * py, 3)
                if k not in occ and not blocked(x, y):
                    mv.append(math.hypot(x - p[0], y - p[1]))
                    p[0], p[1] = x, y
                    occ.add(k)
                    done = True
                    break
            if done:
                break
        if not done:
            raise ValueError("leaf_fixseat: no slot for a seat at %s" % (p,))
    return len(bad), (max(mv) if mv else 0.0), len(ob), nft


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inp")
    ap.add_argument("type")
    ap.add_argument("out")
    ap.add_argument("bays", nargs="?")
    ap.add_argument("--halo", type=float, default=10.0)
    ap.add_argument("--x-pitch", type=float, default=2.16)
    ap.add_argument("--y-pitch", type=float, default=1.08)
    a = ap.parse_args(argv)
    P = json.load(open(a.inp))
    t = P["partition_types"][a.type]
    bays = list(csv.DictReader(open(a.bays), delimiter="\t")) if a.bays else None
    try:
        n, far, nob, nft = fix_seats(t, bays, a.halo, a.x_pitch, a.y_pitch)
    except ValueError as e:
        print("PSL_FIXSEAT REFUSED", e)
        return 1
    t["note"] = t.get("note", "") + " | PLACE-S81-LEAF: %d soft seats moved off macro halo / clock band / die bay / ft cells (leaf_fixseat.py)" % n
    json.dump(P, open(a.out, "w"))
    json.dump(t, open(a.out + ".type.json", "w"))
    print("PSL_FIXSEAT moved", n, "max_um %.1f" % far, "obstacles", nob, "ft_cells", nft)
    return 0


if __name__ == "__main__":
    sys.exit(main())
