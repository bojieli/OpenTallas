#!/usr/bin/env python3
"""softcs_spread.py KIT [--apply]: spread a packed pile of soft credit-store (is_soft_cs_banks) flop seats of a kit before placement.

The seats of istations.tcl's is_soft_cs_banks are placed FIRM, so placement knobs cannot move them.  A cluster of seats (x gaps < 20 um)
whose 5 x 5 um bins hold >= 60 flops in at least 20 bins is a pile (S81 leaf t61: 10,138 seats in x 1084-1154 before three lane pin
faces).  The pile is stretched in x, away from the nearer macro, up to the next macro (minus 5 um) and at most --max-factor times;
seats stay on the site grid and y is unchanged.

DEFECT 12-08 (LEAF-REFUSED, S81-WIDEN-BIND): the first version only looked at macros beside the pile, so macros inside the pile's x range
at other y received seats (up to 7941 per kit, DPL-0033).  Now: the factor is reduced until no moved seat touches a forbidden region (macro
grown by --halo, clock landing band / status window of landing_placement.tcl, die bay of die_bays.tsv); the result is checked again and the
tool REFUSES (exit 2, nothing written) if any moved seat is in one or any seat is inside a macro; a kit that declares die bays but has no
die_bays.tsv yet is refused; an unknown macro instance is refused; the old file is kept as istations.tcl.pre_spread.  Physical only: no netlist or latency change.  Without --apply it only reports."""
import argparse
import collections
import glob
import os
import re
import shutil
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


def hits(x, y, boxes, w=1.4, h=0.27):
    """the seat footprint (x, y = its origin) overlaps one of the boxes"""
    return any(x < c and a < x + w and y < d and b < y + h for a, b, c, d in boxes)


def grown(boxes, by):
    return [(a - by, b - by, c + by, d + by) for a, b, c, d in boxes]


def safe_mapping(pile, side, free, max_factor, seats, forbidden, step=0.05):
    """mapping() with the largest factor <= max_factor that moves no seat into a forbidden box -> (factor, move)"""
    mine = [(x, y) for x, y in seats if pile[0] <= x <= pile[1]]
    f = max_factor
    while f > 1.0:
        got, move = mapping(pile, side, free, f)
        if not any(move(x) != x and hits(move(x), y, forbidden) for x, y in mine):
            return got, move
        f = min(f, got) - step
    return 1.0, lambda x: x


def violations(before, after, macros, forbidden):
    """-> (seats of the result inside a macro, moved seats touching a forbidden box); both must be 0 to write"""
    inside = sum(1 for x, y in after if hits(x + 0.7, y + 0.13, macros, 0.0, 0.0))
    moved = sum(1 for (x0, _), (x, y) in zip(before, after) if x != x0 and hits(x, y, forbidden))
    return inside, moved


def landing_boxes(kit, status_halo=2.16):
    """clock landing bands / windows (cland_groups, cland_optional_groups) and status windows (cland_status) of the kit"""
    path = os.path.join(kit, "landing_placement.tcl")
    if not os.path.exists(path):
        return []
    text, out = open(path).read(), []
    for name in ("cland_groups", "cland_optional_groups", "cland_status"):
        m = re.search(r"(?m)^set %s \{(\}|\n.*?\n\})[ \t]*$" % name, text, re.S)
        if not m:
            raise SystemExit("REFUSE: %s has no '%s' list" % (path, name))
        for line in m[1].split("\n"):
            if name == "cland_status":
                s = re.match(r"\s*\{\S+ ([\d.]+) ([\d.]+)\}", line)
                if s:
                    x, y = float(s[1]), float(s[2])
                    out.append((x - status_halo, y - status_halo, x + status_halo, y + status_halo))
            else:
                s = re.match(r"\s*\{\S+ \{([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)\}", line)
                if s:
                    out.append(tuple(float(v) for v in s.groups()))
    return out


def bay_boxes(kit):
    """die bays / relay rects of the build (die_bays.tsv); a kit that declares bays but has no list yet is refused"""
    files = glob.glob(os.path.join(kit, "run", "results", "*", "*", "base", "die_bays.tsv"))
    if files:
        return [tuple(float(v) for v in ln.split("\t")[:4]) for f in files for ln in open(f).read().split("\n")[1:] if ln]
    if "die_bays" in open(os.path.join(kit, "config.mk")).read() or glob.glob(os.path.join(kit, "die_bays.tcl")):
        raise SystemExit("REFUSE: %s declares die bays but has no die_bays.tsv yet (run after PDN)" % kit)
    return []


def macro_boxes(kit):
    size = {}
    for lef in glob.glob(os.path.join(kit, "macros", "*.lef")):
        for m in re.finditer(r"^MACRO (\S+)[ \t]*$.*?SIZE ([\d.]+) BY ([\d.]+)", open(lef).read(), re.S | re.M):
            size[m[1]] = (float(m[2]), float(m[3]))
    keys = (("rxsb", "dsfd_su_t_rxsb"), ("rxsf", "dsfd_su_t_rxsf"), ("ve_u_m", "ot_s81sl_ve_m"), ("ve_u_s", "ot_s81sl_ve_s"),
            ("vn_u_a", "ot_s81sl_vn_a"), ("vn_u_b", "ot_s81sl_vn_b"), ("_u_l", "ot_dsrom_su_hcpost_lane_pr"), ("vsw", "ot_s81sl_vsw"),
            ("_vq", "ot_s81sl_vq"), ("_vs", "ot_s81sl_vs"))
    out = []
    for m in re.finditer(r"-macro_name \{([^}]*)\} -location \{([\d.]+) ([\d.]+)\}", open(os.path.join(kit, "macro_place.tcl")).read()):
        wh = None
        for suf, name in keys:
            if m[1].endswith(suf):
                wh = next((size[k] for k in sorted(size, key=len) if k == name or k.startswith(name + "_")), None)
                break
        if wh is None and re.search(r"_u_vp_u_b\d+$", m[1]):            # the leaf's SRAM banks (plan module ot_sram_1r1w_512x128_*)
            wh = next((size[k] for k in size if k.startswith("ot_sram_1r1w_512x128")), None)
        if wh is None:
            raise SystemExit("REFUSE: size of macro instance %s is unknown" % m[1])
        w, h = wh
        out.append((float(m[2]), float(m[3]), float(m[2]) + w, float(m[3]) + h))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--max-factor", type=float, default=2.5)
    ap.add_argument("--halo", type=float, default=2.0)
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
    forbidden = grown(macros, a.halo) + landing_boxes(kit) + bay_boxes(kit)
    moves = []
    for p in found:
        side, free = room(p, macros, width)
        f, mv = safe_mapping(p, side, free, a.max_factor, seats, forbidden)
        moves.append(mv)
        print(name, "PILE x %.0f-%.0f y %.0f-%.0f seats %d dense_bins %d -> %s factor %.2f (free %.0f um)"
              % (p[0], p[1], p[2], p[3], p[4], p[5], "west" if side < 0 else "east", f, free))
    def new_seat(m):
        x = float(m[1])
        for mv in moves:
            nx = mv(x)
            if nx != x:
                return "{%s %s}" % (("%.3f" % nx).rstrip("0").rstrip("."), m[2])
        return m[0]
    for i in idx:
        lines[i] = SEAT.sub(new_seat, lines[i])
    after = [(float(x), float(y)) for i in idx for x, y in SEAT.findall(lines[i])]
    inside, moved = violations(seats, after, macros, forbidden)
    if inside or moved:
        print(name, "REFUSE: %d seats inside a macro, %d moved seats in a macro halo / landing band / die bay; nothing written" % (inside, moved))
        return 2
    if a.apply:
        if not os.path.exists(path + ".pre_spread"):
            shutil.copy2(path, path + ".pre_spread")
        st = os.stat(path)
        os.chmod(path, st.st_mode | 0o200)
        with open(path, "w") as fh:
            fh.write("\n".join(lines))
        os.utime(path, (st.st_atime, st.st_mtime))
        os.chmod(path, st.st_mode)
        print(name, "applied: dense piles left %d, backup istations.tcl.pre_spread" % len(piles(after)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
