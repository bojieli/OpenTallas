import sys
from collections import defaultdict

def overlapping_ids(lines):
    rows = defaultdict(list)
    for line in lines:
        idx, x0, y0, x1, y1 = map(int, line.split())
        # Project standard-cell rectangles onto narrow horizontal strips.
        for strip in range(y0 // 270, (y1 - 1) // 270 + 1):
            rows[strip].append((x0, x1, y0, y1, idx))
    hits = set()
    for rectangles in rows.values():
        live = []
        for x0, x1, y0, y1, idx in sorted(rectangles):
            live = [r for r in live if r[0] > x0]
            for _, lo, hi, other in live:
                if y0 < hi and lo < y1:
                    hits.update((idx, other))
            live.append((x1, y0, y1, idx))
    return hits

if __name__ == '__main__':
    with open(sys.argv[1]) as f:
        print(*sorted(overlapping_ids(f)))
