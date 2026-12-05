"""Trace CBF M6 child stripes through the written parent DEF vias onto M7 straps.

This is an independent witness for the qfd_tile_nk_a0c layout, supplementary
to the PSM whole-net check. All coordinates are in the DEF's integer units.
"""
import argparse
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

SUPPLIES = ("VDD", "VSS")
MASTER = "qfd_tile_nk_a0c"
VIA = "via6_7_288_288_4_1_322_66"
wire = re.compile(r"(?:ROUTED|NEW) (M[67]) (\d+) \+ SHAPE STRIPE \( (\d+) (\d+) \) \( (\d+|\*) (\d+|\*) \)")
via = re.compile(r"(?:ROUTED|NEW) M6 0 \+ SHAPE STRIPE \( (\d+) (\d+) \) " + VIA + r"\b")
inst = re.compile(r"- (\S+) " + MASTER + r" \+ FIXED \( (\d+) (\d+) \) (\w+) ;")


def geometry(lines, child):
    stripes = {net: [] for net in SUPPLIES}
    contacts = {net: defaultdict(set) for net in SUPPLIES}
    instances = {}
    size = units = None
    in_special = checked_via = False
    net = None
    for line in lines:
        s = line.strip()
        if s.startswith("UNITS DISTANCE MICRONS "):
            units = int(s.split()[3])
        elif s.startswith("DIEAREA "):
            x, y, width, height = map(int, re.findall(r"-?\d+", s))
            if x or y:
                raise ValueError("unexpected nonzero die origin")
            size = (width, height)
        elif s.startswith("- " + VIA + " "):
            checked_via = "+ LAYERS M6 V6 M7 " in s and "+ CUTSIZE 288 32 " in s and "+ ROWCOL 4 1 " in s
        elif s.startswith("SPECIALNETS "):
            in_special = True
        elif s == "END SPECIALNETS":
            break
        elif in_special:
            if s.startswith("- "):
                net = s.split()[1]
            if net not in SUPPLIES or "SHAPE STRIPE" not in s:
                continue
            v = via.search(s)
            if v and not child:
                x, y = map(int, v.groups())
                contacts[net][y].add(x)
            w = wire.search(s)
            if w and w[1] == ("M6" if child else "M7"):
                thick, x, y = map(int, w.groups()[1:4])
                end_x = x if w[5] == "*" else int(w[5])
                end_y = y if w[6] == "*" else int(w[6])
                if thick != 288 or (child and y != end_y) or (not child and x != end_x):
                    raise ValueError("unexpected supply stripe geometry: " + s)
                stripes[net].append((min(x, end_x), min(y, end_y), max(x, end_x), max(y, end_y)))
        elif not child and MASTER in s:
            m = inst.fullmatch(s)
            if m:
                instances[m[1]] = (int(m[2]), int(m[3]), m[4])
    if units != 1000 or not size or not all(stripes.values()):
        raise ValueError("missing or incompatible DEF geometry")
    if not child and (not checked_via or len(instances) != 4):
        raise ValueError("expected the M6/M7 via definition and four placed NK instances")
    if child and any(len(set(rects)) != 266 or len(rects) != 266 for rects in stripes.values()):
        raise ValueError("expected 266 distinct M6 straps on each child supply")
    return size, stripes, contacts, instances


def run(parent, child):
    with subprocess.Popen(["zstd", "-dc", child], stdout=subprocess.PIPE, text=True) as proc:
        (width, height), stripes, _, _ = geometry(proc.stdout, True)
        # Consume the remaining stream to ensure zstd validates the whole frame.
        for _ in proc.stdout:
            pass
    if proc.returncode:
        raise ValueError("child DEF decompression failed")
    with parent.open() as f:
        _, grid, contacts, instances = geometry(f, False)
    rows = []
    for name, (dx, dy, orientation) in sorted(instances.items()):
        if orientation not in ("FN", "FS", "N", "S"):
            raise ValueError("unsupported orientation " + orientation)
        for net in SUPPLIES:
            counts = []
            for x0, y, x1, _ in stripes[net]:
                if orientation in ("FN", "S"):
                    x0, x1 = width - x1, width - x0
                if orientation in ("FS", "S"):
                    y = height - y
                y += dy
                possible = {x for x, lo, _, hi in grid[net]
                            if dx + x0 + 144 <= x <= dx + x1 - 144 and lo + 144 <= y <= hi - 144}
                counts.append(len(possible & contacts[net][y]))
            rows.append(dict(instance=name, orientation=orientation, net=net, stripes=len(counts),
                             uncovered=counts.count(0), minimum=min(counts), contacts=sum(counts)))
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("parent", type=Path)
    ap.add_argument("child", type=Path)
    args = ap.parse_args()
    rows = run(args.parent, args.child)
    print(json.dumps(rows, indent=1))
    raise SystemExit(int(any(row["uncovered"] for row in rows)))
