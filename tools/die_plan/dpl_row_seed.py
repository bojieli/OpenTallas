"""Assign single-height DPL starting locations, respecting up to one rectangular fence.

R x y end_x end_y describes one continuous row fragment. A multiset of hard
obstacles (B) precedes all movable cell rectangles (M). A leading grid line
G pitch height limit and optional fence F precede rows. Coordinates use DBU.
"""
import bisect
import sys


def cut(row, a, b):
    """Subtract [a,b) from a sorted, disjoint list of free intervals."""
    i = max(0, bisect.bisect_left(row, (a,)) - 1)
    if i < len(row) and row[i][1] <= a:
        i += 1
    if i == len(row) or row[i][0] >= b:
        return
    j = bisect.bisect_left(row, (b,), i)
    left, right = row[i][0], row[j - 1][1]
    row[i:j] = ([(left, a)] if left < a else []) + ([(b, right)] if right > b else [])


def reserve(rows, levels, x, y, width, snap, limit):
    """Minimize Manhattan distance to a full free span, preferring upper rows and then left spans."""
    hi = bisect.bisect_left(levels, y)
    lo = hi - 1
    best = limit + 1
    while True:
        below = y - levels[lo] if lo >= 0 else best
        above = levels[hi] - y if hi < len(levels) else best
        dy = min(above, below)
        if dy >= best:
            break
        if below < above:
            level = levels[lo]
            lo -= 1
        else:
            level = levels[hi]
            hi += 1
        row = rows[level]
        right = bisect.bisect_right(row, (x, float("inf")))
        for start, stop, step in ((right - 1, -1, -1), (right, len(row), 1)):
            for i in range(start, stop, step):
                a, b = row[i]
                if (x + width - b if step == -1 else a - x) + dy >= best:
                    break
                if b - a >= width:
                    px = min(max(snap, a), b - width)
                    cost = abs(px - x) + dy
                    if cost < best:
                        best, target = cost, (px, level)
                    break
    if best > limit:
        raise ValueError(f"no row span for {width} DBU near ({x},{y}) within {limit} DBU")
    px, py = target
    cut(rows[py], px, px + width)
    return target


def pressure_order(cells, rows, dx, limit):
    """Prioritize cells whose neighbors compete for the same small row supply.

    Count site origins in square tiles of 1/16 the movement limit. Aggregate
    within five Manhattan tile steps so cells on opposite sides of a narrow
    corridor share one estimate. Each fence domain has its own supply.
    """
    tile = max(dx, limit // 16)
    demand, supply = {}, {}
    for x, y, width, domain in cells:
        key = domain, x // tile, y // tile
        demand[key] = demand.get(key, 0) + width // dx
    for domain, levels in enumerate(rows):
        for y, row in levels.items():
            for a, b in row:
                while a < b:
                    key = domain, a // tile, y // tile
                    end = min(b, (a // tile + 1) * tile)
                    sites = (end - a + dx - 1) // dx
                    supply[key] = supply.get(key, 0) + sites
                    a += sites * dx
    pressure = {}
    for key in demand:
        domain, x, y = key
        need = capacity = 0
        for i in range(-5, 6):
            r = 5 - abs(i)
            for j in range(-r, r + 1):
                neighbor = domain, x + i, y + j
                need += demand.get(neighbor, 0)
                capacity += supply.get(neighbor, 0)
        # Decile buckets preserve wide-first ordering in comparable regions.
        pressure[key] = min(20, 10 * need // max(1, capacity))

    def priority(index):
        x, y, width, domain = cells[index]
        return -pressure[domain, x // tile, y // tile], -width

    return sorted(range(len(cells)), key=priority)


def seeds(lines, *, pressure=False):
    grid = origin = fence = None
    rows = ({}, {})
    cells = []
    phase = 0
    for line in lines:
        kind, *parts = line.split()
        if kind == "G" and grid is None:
            grid = dx, dy, limit = tuple(map(int, parts))
            if min(grid) <= 0:
                raise ValueError("invalid site grid or movement limit")
            continue
        if grid is None:
            raise ValueError("missing grid")
        x, y, u, v = map(int, parts[:4])
        if x >= u or y >= v:
            raise ValueError("empty rectangle")
        if kind == "F" and fence is None and origin is None:
            fence = a, b, c, d = (x, y, u, v)
        elif kind == "R" and phase == 0:
            if origin is None:
                origin = x0, y0 = (x % dx, y % dy)
                if fence and ((a-x0) % dx or (c-x0) % dx or (b-y0) % dy or (d-y0) % dy):
                    raise ValueError("off-grid fence")
            if v - y != dy or x % dx != x0 or u % dx != x0 or y % dy != y0:
                raise ValueError("incompatible rows")
            rows[0].setdefault(y, []).append((x, u))
        elif kind in ("B", "M") and origin is not None:
            if phase == 0:
                for level, row in rows[0].items():
                    row.sort()
                    if any(r[1] > s[0] for r, s in zip(row, row[1:])):
                        raise ValueError("overlapping rows")
                    if fence and b <= level < d:
                        rows[1][level] = [(max(a, i), min(c, j)) for i, j in row if i < c and a < j]
                        cut(row, a, c)
                phase = 1
            if kind == "B":
                if phase != 1:
                    raise ValueError("obstacle after movable cell")
                left, right = x - (x-x0) % dx, u + (x0-u) % dx
                for level in range(y - (y-y0) % dy, v, dy):
                    for domain in rows:
                        if level in domain:
                            cut(domain[level], left, right)
            else:
                phase = 2
                member, = map(int, parts[4:])
                if member not in (0, 1) or member and not fence:
                    raise ValueError("invalid fence membership")
                if v - y != dy or (u-x) % dx:
                    raise ValueError("unsupported cell geometry")
                cells.append((x, y, u - x, member))
        else:
            raise ValueError(f"unexpected record {kind}")
    if origin is None:
        raise ValueError("no rows")
    levels = [sorted(domain) for domain in rows]
    out = [None] * len(cells)
    # Keep wide-first within each priority and preserve input order on ties.
    order = (pressure_order(cells, rows, dx, limit) if pressure else
             sorted(range(len(cells)), key=lambda k: -cells[k][2]))
    for index in order:
        x, y, width, member = cells[index]
        snap = x + dx // 2
        snap -= (snap - x0) % dx
        out[index] = reserve(rows[member], levels[member], x, y, width, snap, limit)
    return out


if __name__ == "__main__":
    with open(sys.argv[1]) as src:
        positions = seeds(src, pressure=sys.argv[3:] == ["--pressure"])
    with open(sys.argv[2], "w") as dst:
        for x, y in positions:
            print(x, y, file=dst)
