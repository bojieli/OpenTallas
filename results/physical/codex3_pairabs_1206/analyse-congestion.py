"""Attribute saved 2D congestion excess to projected macro footprints."""
import collections
import re
import sys
from pathlib import Path

ARM = sys.argv[1]
TYPE = ARM.split("-", 1)[0]
records = Path(f"input/{TYPE}.inventory.log").read_text().splitlines()


def stretched_gaps(pairs, limit):
    current = 0
    out = []
    for low, high in sorted(pairs):
        if low > current:
            out.append((current, low))
        current = max(current, high)
    if current < limit:
        out.append((current, limit))
    return out


geometry = []
for line in records:
    if line.startswith("die "):
        _, _, high_x, high_y = map(int, line.split()[1:])
    if not line.startswith("macro "):
        continue
    full, master, _, a, b, c, d = line[6:].rsplit(maxsplit=6)
    geometry.append((full, master, tuple(map(int, (a, b, c, d)))))

stretched = [box for name, master, box in geometry if re.search(
    r"kv3_head_eighth_|u_columns\.u_q[0-3]$|kv3_pv_pair|ot_qwen_tp8_pv_join_t", name + " " + master
) or re.search(r"u_columns\.u_q[0-3]$", name)]
xg = stretched_gaps([(a, c) for a, _, c, _ in stretched], high_x)
yg = stretched_gaps([(b, d) for _, b, _, d in stretched], high_y)


def warp(x, gaps, factor):
    return x + factor * sum(max(0, min(x, high) - low) for low, high in gaps)


macros = []
for name, master, (a, b, c, d) in geometry:
    x = warp(a, xg, 1 if TYPE == "pv" else 3)
    y = warp(b, yg, 3)
    macros.append((name, master, x, y, x + c - a, y + d - b))

pattern = re.compile(
    r"violation type: (Horizontal|Vertical) congestion\n\tsrcs: (.*)\n"
    r"\tcomment: capacity:(\d+) usage:(\d+) congestion:(\d+)\n"
    r"\tbbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\) on Layer -"
)
by_owner = collections.Counter()
by_macro = collections.Counter()
total = collections.Counter()
zero = collections.Counter()
for direction, sources, capacity, usage, count, x0, y0, x1, y1 in pattern.findall(
    Path(f"{ARM}/congestion.rpt").read_text()
):
    amount = int(count)
    x = 500 * (float(x0) + float(x1))
    y = 500 * (float(y0) + float(y1))
    total[direction] += amount
    if int(capacity) == 0:
        zero[direction] += amount
    owner = "open_or_channel"
    for name, master, a, b, c, d in macros:
        if a <= x <= c and b <= y <= d:
            owner = "target" if re.match(r"kv3_head_eighth_|kv3_pv_pair", master) else "other_macro"
            by_macro[(name, direction)] += amount
            break
    by_owner[(owner, direction)] += amount
if not total:
    raise SystemExit("No final 2D congestion records")
print(f"{ARM} ESTIMATE 2D final congestion report: {dict(total)}")
print(f"  zero capacity: {dict(zero)}")
print(f"  by owner: {dict(by_owner)}")
print(f"  highest macros: {by_macro.most_common(8)}")
