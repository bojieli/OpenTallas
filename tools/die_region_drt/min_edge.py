"""Metal edges below the minimum feature length, and the rectangles that fill them.

TritonRoute accepts a single short edge where two stacked NDR vias sit on different tracks (VIA78 on the M7 track,
VIA89 on the M9 track, 8-24 nm apart): the deck's M8.L.1 / M9.L.1 (40 nm) does not.  A fill is the bounding box of the
net's own metal within 120 nm of the short edge, so it only grows the junction by the offset itself."""
MIN_EDGE = 40
REACH = 120


def _union(iv):
    out = []
    for lo, hi in sorted(iv):
        if out and lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


def _minus(a, b):
    """parts of the merged intervals a not covered by the merged intervals b"""
    out, k = [], 0
    for lo, hi in a:
        while k < len(b) and b[k][1] <= lo:
            k += 1
        j = k
        while j < len(b) and b[j][0] < hi:
            if b[j][0] > lo:
                out.append((lo, b[j][0]))
            lo = max(lo, b[j][1])
            j += 1
        if lo < hi:
            out.append((lo, hi))
    return out


def short_edges(rects, min_len=MIN_EDGE):
    """[(x0, y0, x1, y1)] boundary edges of the union of rects shorter than min_len (one sweep per direction)"""
    out = []
    for swap in (False, True):
        rs = sorted((r[1], r[0], r[3], r[2]) if swap else tuple(r) for r in rects)
        active, k = [], 0
        for a in sorted({v for r in rs for v in (r[0], r[2])}):
            while k < len(rs) and rs[k][0] <= a:
                active.append(rs[k])
                k += 1
            active = [r for r in active if r[2] >= a]
            before = _union([(r[1], r[3]) for r in active if r[0] < a])
            after = _union([(r[1], r[3]) for r in active if r[2] > a])
            for lo, hi in _minus(before, after) + _minus(after, before):
                if hi - lo < min_len:
                    out.append((lo, a, hi, a) if swap else (a, lo, a, hi))
    return sorted(out)


def fills(rects, min_len=MIN_EDGE, reach=REACH, rounds=4):
    """rectangles to add to `rects` until no short edge is left (or `rounds` passes): -> (fills, edges still short)"""
    added, cur = [], list(rects)
    for _ in range(rounds):
        bad = short_edges(cur, min_len)
        if not bad:
            return added, []
        new = []
        for e in bad:
            w = (e[0] - reach, e[1] - reach, e[2] + reach, e[3] + reach)
            near = [r for r in cur if r[0] <= e[2] and e[0] <= r[2] and r[1] <= e[3] and e[1] <= r[3]]
            clips = [(max(r[0], w[0]), max(r[1], w[1]), min(r[2], w[2]), min(r[3], w[3])) for r in near]
            if not clips:
                continue
            f = (min(c[0] for c in clips), min(c[1] for c in clips), max(c[2] for c in clips), max(c[3] for c in clips))
            if f not in cur and f not in new:
                new.append(f)
        if not new:
            break
        added += new
        cur += new
    return added, short_edges(cur, min_len)
