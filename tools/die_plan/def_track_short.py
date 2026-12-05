#!/usr/bin/env python3
"""def_track_short: same-track overlap between DIFFERENT nets in the NETS section of a routed DEF, every routing layer, both
directions (wire centrelines and RECT patches; via enclosures and overlaps of different tracks are NOT covered).  An overlap
reported here is two nets' metal on the same line of the same layer: a short.

  def_track_short.py 6_final.def [--nets NAME_FILE]      -> counts per layer, pairs; --nets: report only pairs touching them
"""
import argparse, collections, re, sys

HEAD = re.compile(r"(?:ROUTED|FIXED|COVER|NOSHIELD|NEW)\s+(M\d)\b")
ITEM = re.compile(r"RECT\s*\(\s*(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s*\)|VIRTUAL\s*\(\s*(\d+|\*)\s+(\d+|\*)\s*\)|\(\s*(\d+|\*)\s+(\d+|\*)(?:\s+-?\d+)?\s*\)")


def scan(lines, header=True):
    """-> ({(layer, 'H'|'V', coord): [(lo, hi, net)]}, nets seen)"""
    seg = collections.defaultdict(list)
    inside, net, seen = not header, None, 0
    for ln in lines:
        if not inside:
            inside = ln.startswith("NETS ")
            continue
        if ln.startswith("END NETS"):
            break
        s = ln.lstrip().lstrip("=").lstrip()
        if s.startswith("- "):
            net = s.split()[1]
            seen += 1
        if net is None:
            continue
        heads = list(HEAD.finditer(ln))
        for i, h in enumerate(heads):
            lay = h[1]
            body = ln[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(ln)]
            x = y = None
            for m in ITEM.finditer(body):
                if m[1] is not None:                      # RECT patch relative to the current point: a short H segment on its centre line
                    if x is None:
                        continue
                    a, b, c, d = int(m[1]), int(m[2]), int(m[3]), int(m[4])
                    if (b + d) == 0 and c > a:
                        seg[(lay, "H", y)].append((x + a, x + c, net))
                    elif (a + c) == 0 and d > b:
                        seg[(lay, "V", x)].append((y + b, y + d, net))
                    continue
                if m[5] is not None:
                    x = x if m[5] == "*" else int(m[5])
                    y = y if m[6] == "*" else int(m[6])
                    continue
                nx = x if m[7] == "*" else int(m[7])
                ny = y if m[8] == "*" else int(m[8])
                if x is not None:
                    if ny == y and nx != x:
                        seg[(lay, "H", y)].append((min(x, nx), max(x, nx), net))
                    elif nx == x and ny != y:
                        seg[(lay, "V", x)].append((min(y, ny), max(y, ny), net))
                x, y = nx, ny
    return seg, seen


def overlaps(seg, only=None):
    out = {}
    for key, rows in seg.items():
        rows.sort()
        active = []
        for lo, hi, net in rows:
            active = [q for q in active if q[0] > lo]
            for end, other in active:
                if other != net and (only is None or net in only or other in only):
                    out.setdefault((key,) + tuple(sorted((net, other))), (lo, min(hi, end)))
            active.append((hi, net))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("deffile")
    ap.add_argument("--no-header", action="store_true", help="the file is a NETS excerpt")
    ap.add_argument("--nets")
    a = ap.parse_args(argv)
    only = set(open(a.nets).read().split()) if a.nets else None
    with open(a.deffile, errors="replace") as fh:
        seg, seen = scan(fh, header=not a.no_header)
    got = overlaps(seg, only)
    by = collections.Counter(k[0][0] for k in got)
    print("DTS nets", seen, "tracks", len(seg), "segments", sum(map(len, seg.values())))
    print("DTS same_track_overlap_pairs", len(got), dict(sorted(by.items())))
    for (key, n1, n2), span in sorted(got.items())[:40]:
        print("DTS", key[0], key[1], key[2], span, n1, n2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
