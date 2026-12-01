"""Metal edges below the minimum feature length, and the rectangles that fill them.

TritonRoute accepts a single short edge where two stacked NDR vias sit on different tracks (VIA78 on the M7 track,
VIA89 on the M9 track, 8-24 nm apart): the deck's M8.L.1 / M9.L.1 (40 nm) does not.  A fill is the bounding box of the
net's own metal within 120 nm of the short edge, so it only grows the junction by the offset itself."""
MIN_EDGE = 40
REACH = 120


def short_edges(rects, min_len=MIN_EDGE):
    """[(x0, y0, x1, y1)] boundary edges of the union of rects shorter than min_len"""
    xs = sorted({v for r in rects for v in (r[0], r[2])})
    ys = sorted({v for r in rects for v in (r[1], r[3])})
    ix = {v: i for i, v in enumerate(xs)}
    iy = {v: i for i, v in enumerate(ys)}
    inside = set()
    for x0, y0, x1, y1 in rects:
        for i in range(ix[x0], ix[x1]):
            for j in range(iy[y0], iy[y1]):
                inside.add((i, j))
    out = []
    for swap, a, b in ((False, xs, ys), (True, ys, xs)):
        cell = (lambda i, j: (j, i) in inside) if swap else (lambda i, j: (i, j) in inside)
        for i in range(len(a)):
            start, side = 0, None
            for j in range(len(b)):
                now = None
                if j < len(b) - 1:
                    lo, hi = i > 0 and cell(i - 1, j), i < len(a) - 1 and cell(i, j)
                    if lo != hi:
                        now = lo
                if now != side:
                    if side is not None and b[j] - b[start] < min_len:
                        out.append((b[start], a[i], b[j], a[i]) if swap else (a[i], b[start], a[i], b[j]))
                    start, side = j, now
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
