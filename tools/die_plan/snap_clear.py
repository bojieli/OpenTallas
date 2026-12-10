#!/usr/bin/env python3
"""snap_clear: one snap-to-grid + clearance check for generated rectangles, all layers (nm integers).

Glue / landing generators emitted 1-11 nm slivers (228 markers <= 3 nm): an edge a few nm off the manufacturing grid, or two same-layer rects a
few nm apart.  snap() moves a coordinate to the grid; snap_rect() snaps a rect outward (never shrinks it); check() lists every off-grid edge,
every rect narrower than min_width, and every pair of same-layer rects whose gap is 0 < gap < min_space (a sliver between them).
Rects are (layer, x0, y0, x1, y1) in nm."""


def snap(v, grid):
    return int(round(v / float(grid))) * grid


def snap_rect(r, grid):
    layer, x0, y0, x1, y1 = r
    fl = lambda v: (v // grid) * grid
    ce = lambda v: -((-v) // grid) * grid
    return (layer, fl(x0), fl(y0), ce(x1), ce(y1))


def _gap(a, b):
    dx = max(a[1] - b[3], b[1] - a[3], 0)
    dy = max(a[2] - b[4], b[2] - a[4], 0)
    return None if (dx == 0 and dy == 0) else (dx if dy == 0 else dy if dx == 0 else (dx * dx + dy * dy) ** 0.5)


def check(rects, grid, min_width, min_space):
    """-> list of (kind, detail) with kind in off_grid / narrow / sliver_gap; [] = clean.  An empty rect list is an error (checked nothing)."""
    if not rects:
        raise ValueError("snap_clear.check: no rectangles: nothing was inspected")
    out = []
    for r in rects:
        if any(v % grid for v in r[1:]):
            out.append(("off_grid", r))
        if min(r[3] - r[1], r[4] - r[2]) < min_width:
            out.append(("narrow", r))
    by = {}
    for r in rects:
        by.setdefault(r[0], []).append(r)
    for rs in by.values():
        rs = sorted(rs, key=lambda r: r[1])
        for i, a in enumerate(rs):
            for b in rs[i + 1:]:
                if b[1] - a[3] >= min_space:
                    break
                g = _gap(a, b)
                if g is not None and 0 < g < min_space:
                    out.append(("sliver_gap", (a, b, g)))
    return out
