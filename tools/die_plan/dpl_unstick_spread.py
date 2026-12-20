"""Opt-in, single-site seed placement for cells ejected by dpl_unstick.tcl.

Use actual fragmented rows. Reserve touched sites conservatively, including
all non-target cells. This only seeds DPL, which still owns legalization.
"""

import sys


def seeds(lines):
    free = {}
    grid = None
    cells = []
    for line in lines:
        kind, *p = line.split()
        if kind == "R":
            x, y, n, w, h = map(int, p[:5])
            if grid is None:
                grid = (w, h, p[5], x % w, y % h)
                x0, y0 = grid[3:]
            if grid != (w, h, p[5], x % w, y % h) or x < 0 or y < 0 or n <= 0:
                raise ValueError("requires one nonnegative site grid")
            i, j = x // w, y // h
            row = free.setdefault(j, bytearray())
            if len(row) < i + n:
                row.extend(bytes(i + n - len(row)))
            row[i : i + n] = b"1" * n
            continue
        if grid is None:
            raise ValueError("missing CORE rows")
        a, b, c, d = map(int, p[:4])
        # Keep even the old ejection points occupied. A cell without a
        # nearby site will stay put until DPL and cannot collide with a new seed.
        if kind in ("B", "M"):
            for j in range((b - y0) // h, (d - y0 + h - 1) // h):
                row = free.get(j)
                if row is not None:
                    lo = max(0, (a - x0) // w)
                    hi = min(len(row), (c - x0 + w - 1) // w)
                    if lo < hi:
                        row[lo:hi] = bytes(hi - lo)
        else:
            raise ValueError(kind)
        if kind == "M":
            if p[4] != grid[2] or d - b != h or c <= a or (c - a) % w:
                raise ValueError("requires single-row, site-aligned masters")
            cells.append(((c - a) // w, (a - x0 + w // 2) // w, (b - y0 + h // 2) // h))

    # Wide cells first. Search nearby rows in expanding square rings.
    out = [None] * len(cells)
    for k in sorted(range(len(cells)), key=lambda i: -cells[i][0]):
        n, x, y = cells[k]
        needle = b"1" * n
        for radius in (4, 16, 64, 128):
            dx = radius * h // w
            for dy in range(radius + 1):
                for j in (y - dy, y + dy) if dy else (y,):
                    row = free.get(j)
                    if row is None:
                        continue
                    left = row.rfind(needle, max(0, x - dx), max(0, x + n))
                    right = row.find(needle, max(0, x), max(0, x + dx + n))
                    i = (
                        left
                        if right < 0 or (left >= 0 and x - left <= right - x)
                        else right
                    )
                    if i >= 0:
                        row[i : i + n] = bytes(n)
                        out[k] = (i * w + x0, j * h + y0)
                        break
                if out[k] is not None:
                    break
            if out[k] is not None:
                break
        else:
            out[k] = None
    return out


if __name__ == "__main__":
    with open(sys.argv[1]) as src:
        positions = seeds(src)
    with open(sys.argv[2], "w") as dst:
        for pos in positions:
            print(*(pos or ("keep",)), file=dst)
    print("OT_DPL_SPREAD reserved", sum(bool(p) for p in positions), "row spans, kept", positions.count(None))
