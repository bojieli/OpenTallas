#!/usr/bin/env python3
"""pin_gap_scan.py: pin pairs of DIFFERENT nets on one layer that violate pin_gap_rules, from pin_gap_dump.py dumps.

    python3 -I pin_gap_scan.py OUT.tsv UNIT-SHA12.tsv [...]       (dump files are named <unit>-<sha12>.tsv)

OUT.tsv: unit sha12 layer gap_nm kind min_nm net_a net_b rect_a_nm rect_b_nm (header only = 0 pairs).
Rules: pin_gap_rules.pair_gap_wide_nm, the rules_wide verdict (stack13.lef: M4/M5 wires >= 25 nm and M6/M7 wires >= 33 nm wide need 72 nm side by side
and tip to tip, else side/tip/corner of the table).  POWER/GROUND rows are skipped; a pair is skipped only when both rows carry the
same net name (column 8, else column 2 of an old-format dump), so a pair of different nets is always judged.
"""
import os
import sys

import pin_gap_rules as PR

HEADER = "unit\tsha12\tlayer\tgap_nm\tkind\tmin_nm\tnet_a\tnet_b\trect_a_nm\trect_b_nm\n"


def read_dump(path):
    """{layer: [(x0, y0, x1, y1, net)]} in nm, power/ground rows dropped"""
    dbu, rects = 1000, {}
    for line in open(path):
        c = line.rstrip("\n").split("\t")
        if c[0] == "#DBU":
            dbu = int(c[1])
            continue
        if len(c) > 6 and c[6] in ("POWER", "GROUND"):
            continue
        k = 1000.0 / dbu
        rects.setdefault(c[0], []).append(tuple([round(int(v) * k, 3) for v in c[2:6]] + [c[7] if len(c) > 7 else c[1]]))
    return rects


def scan_rects(rects):
    """[(layer, gap, kind, min, net_a, net_b, rect_a, rect_b)] of every violating pair of different nets"""
    out = []
    for layer, rs in rects.items():
        if layer not in PR.LEF_TECH:
            continue
        rs = sorted(rs)
        lim = PR.max_gap_nm(layer)
        for i, a in enumerate(rs):
            for b in rs[i + 1:]:
                if b[0] - a[2] >= lim:
                    break
                if a[4] == b[4]:
                    continue
                g, kind, m = PR.pair_gap_wide_nm(a[:4], b[:4], layer)
                if g < m:
                    out.append((layer, round(g, 1), kind, m, a[4], b[4], a[:4], b[:4]))
    return out


def main(argv):
    with open(argv[1], "w") as out:
        out.write(HEADER)
        for f in argv[2:]:
            unit, sha = os.path.basename(f)[:-4].rsplit("-", 1)
            pairs = scan_rects(read_dump(f))
            for p in pairs:
                out.write("\t".join(map(str, [unit, sha, *p])) + "\n")
            print(unit, sha, len(pairs))


if __name__ == "__main__":
    main(sys.argv)
