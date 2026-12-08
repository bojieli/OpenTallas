#!/usr/bin/env python3
"""softcs_spread.py KIT [--apply]: spread a packed pile of soft credit-store (is_soft_cs_banks) flop seats of a kit before placement.

The seats of istations.tcl's is_soft_cs_banks are placed FIRM, so placement knobs cannot move them.  A cluster of seats (x gaps < 20 um)
whose 5 x 5 um bins hold >= 60 flops in at least 20 bins is a pile (S81 leaf t61: 10,138 seats in x 1084-1154 before three lane pin
faces).  The pile is stretched in x, away from the nearer macro, up to the next macro (minus 5 um) and at most --max-factor times;
seats stay on the site grid and y is unchanged.  Physical only: no netlist or latency change.  Without --apply it only reports."""
import argparse
import collections
import glob
import os
import re
import sys

SITE = 0.054
SEAT = re.compile(r"\{(\d+(?:\.\d+)?) (\d+(?:\.\d+)?)\}")


def piles(seats, gap=20.0, dens=60, nbins=20):
    """-> [(x0, x1, y0, y1, n, dense_bins)] for the x clusters of seats that are piles"""
    out, xs = [], sorted(set(x for x, _ in seats))
    if not xs:
        return out
    groups, cur = [], [xs[0], xs[0]]
    for x in xs[1:]:
        if x - cur[1] < gap:
            cur[1] = x
        else:
            groups.append(cur)
            cur = [x, x]
    groups.append(cur)
    for x0, x1 in groups:
        pts = [(x, y) for x, y in seats if x0 <= x <= x1]
        bins = collections.Counter((int(x // 5), int(y // 5)) for x, y in pts)
        dense = sum(1 for v in bins.values() if v >= dens)
        if dense >= nbins:
            out.append((x0, x1, min(y for _, y in pts), max(y for _, y in pts), len(pts), dense))
    return out


def room(pile, macros, width, margin=5.0):
    """-> (side, free um): side -1 = stretch west, +1 = stretch east; away from the nearer macro"""
    x0, x1, y0, y1 = pile[:4]
    over = [m for m in macros if min(m[3], y1) > max(m[1], y0)]
    west = x0 - max([m[2] for m in over if m[2] <= x0 + 1e-6] + [0.0]) - margin
    east = min([m[0] for m in over if m[0] >= x1 - 1e-6] + [width]) - x1 - margin
    return (-1, max(0.0, west)) if west >= east else (1, max(0.0, east))


def mapping(pile, side, free, max_factor):
    x0, x1 = pile[0], pile[1]
    span = max(x1 - x0, SITE)
    f = min(max_factor, (span + free) / span)

    def move(x):
        if not x0 <= x <= x1:
            return x
        d = (x1 - x) * (f - 1) if side < 0 else (x - x0) * (f - 1)
        return x + side * round(d / SITE) * SITE
    return f, move


def macro_boxes(kit):
    size = {}
    for lef in glob.glob(os.path.join(kit, "macros", "*.lef")):
        for m in re.finditer(r"MACRO (\S+).*?SIZE ([\d.]+) BY ([\d.]+)", open(lef).read(), re.S):
            size[m[1]] = (float(m[2]), float(m[3]))
    keys = (("rxsb", "dsfd_su_t_rxsb"), ("rxsf", "dsfd_su_t_rxsf"), ("ve_u_m", "ot_s81sl_ve_m"), ("ve_u_s", "ot_s81sl_ve_s"),
            ("vn_u_a", "ot_s81sl_vn_a"), ("vn_u_b", "ot_s81sl_vn_b"), ("_u_l", "ot_dsrom_su_hcpost_lane_pr"), ("vsw", "ot_s81sl_vsw"),
            ("_vq", "ot_s81sl_vq"), ("_vs", "ot_s81sl_vs"))
    out = []
    for m in re.finditer(r"-macro_name \{([^}]*)\} -location \{([\d.]+) ([\d.]+)\}", open(os.path.join(kit, "macro_place.tcl")).read()):
        w, h = 169.4, 29.2
        for suf, name in keys:
            if m[1].endswith(suf):
                for k in sorted(size, key=len):
                    if k == name or k.startswith(name + "_"):
                        w, h = size[k]
                        break
                break
        out.append((float(m[2]), float(m[3]), float(m[2]) + w, float(m[3]) + h))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--max-factor", type=float, default=2.5)
    a = ap.parse_args(argv)
    kit = a.kit.rstrip("/")
    path = os.path.join(kit, "istations.tcl")
    lines = open(path).read().split("\n")
    idx = [i for i, ln in enumerate(lines) if ln.startswith("is_soft_cs_banks {{")]
    name = os.path.basename(kit)
    if not idx:
        print(name, "no soft CS banks")
        return 0
    seats = [(float(x), float(y)) for i in idx for x, y in SEAT.findall(lines[i])]
    found = piles(seats)
    if not found:
        print(name, "no pile (%d soft CS seats)" % len(seats))
        return 0
    width = float(re.findall(r"(?m)^export DIE_AREA\s*=\s*0 0 (\S+)", open(os.path.join(kit, "config.mk")).read())[-1])
    macros = macro_boxes(kit)
    moves = []
    for p in found:
        side, free = room(p, macros, width)
        f, mv = mapping(p, side, free, a.max_factor)
        moves.append(mv)
        print(name, "PILE x %.0f-%.0f y %.0f-%.0f seats %d dense_bins %d -> %s factor %.2f (free %.0f um)"
              % (p[0], p[1], p[2], p[3], p[4], p[5], "west" if side < 0 else "east", f, free))
    if a.apply:
        def sub(m):
            x = float(m[1])
            for mv in moves:
                nx = mv(x)
                if nx != x:
                    return "{%s %s}" % (("%.3f" % nx).rstrip("0").rstrip("."), m[2])
            return m[0]
        for i in idx:
            lines[i] = SEAT.sub(sub, lines[i])
        st = os.stat(path)
        os.chmod(path, st.st_mode | 0o200)
        with open(path, "w") as fh:
            fh.write("\n".join(lines))
        os.utime(path, (st.st_atime, st.st_mtime))
        os.chmod(path, st.st_mode)
        after = [(float(x), float(y)) for i in idx for x, y in SEAT.findall(lines[i])]
        print(name, "applied: dense piles left %d" % len(piles(after)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
