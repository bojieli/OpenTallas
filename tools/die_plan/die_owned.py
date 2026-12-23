#!/usr/bin/env python3
"""die_owned.py -- die-owned clocked cells in a die kit (DIE-INTEG CLKBAY): clock taps and cell rectangles that belong to
no plan partition (the die START tree's stage and reset-relay flops).

  die_trial kit --extra-taps clock_taps.tsv    every row (tap_port, x_um, y_um, flops) becomes an ordinary clock tree tap
                                              named exactly tap_port (t_<id>__<pin>), in the clock region of the nearest
                                              block tap
  die_trial kit --die-cells start_stages.json  the flop rectangles those taps clock: no die clock cell may overlap them,
                                              and with --die-cell-bays DIR (flop-sized bay maps) the abstracts are opened
                                              at them like at the clock bays
"""
import csv
import json
import re
from pathlib import Path


def load_extra_taps(path, P):
    """[dict(part, tap, port, x, y, flops)] in file order; part is the die-owned pseudo name (never a plan partition)"""
    lines = [l for l in Path(path).read_text().splitlines() if l.strip() and not l.startswith("#")]
    out, seen = [], set()
    for r in csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE):
        port = r["tap_port"]
        m = re.fullmatch(r"t_(\w+?)__(\w+)", port)
        if not m:
            raise ValueError(f"--extra-taps: {port!r} is not t_<id>__<pin>")
        part, tap = m.groups()
        if part in P.parts:
            raise ValueError(f"--extra-taps: {port}: {part} is a plan partition, not a die-owned name")
        if port in seen:
            raise ValueError(f"--extra-taps: duplicate tap {port}")
        seen.add(port)
        x, y = float(r["x_um"]), float(r["y_um"])
        if not (0 <= x <= P.W and 0 <= y <= P.H):
            raise ValueError(f"--extra-taps: {port} at ({x}, {y}) is off the die")
        out.append(dict(part=part, tap=tap, port=port, x=round(x, 3), y=round(y, 3), flops=int(r.get("flops") or 1)))
    if not out:
        raise ValueError(f"--extra-taps: no tap rows in {path}")
    return out


def tap_tuples(extra):
    return [(e["part"], e["tap"], e["x"], e["y"]) for e in extra]


def assign_regions(block_taps, extra, regions, cell=200.0):
    """regions {part: region} extended with every die-owned part: the region of the nearest block tap (Manhattan)"""
    grid = {}
    for part, _, x, y in block_taps:
        if part in regions:
            grid.setdefault((int(x // cell), int(y // cell)), []).append((x, y, part))
    if not grid:
        raise ValueError("--extra-taps: no block tap has a clock region")
    res = dict(regions)
    for e in extra:
        i, j = int(e["x"] // cell), int(e["y"] // cell)
        best, r = None, 0
        while best is None or best[0] > (r - 1) * cell:
            for a in range(i - r, i + r + 1):
                for b in range(j - r, j + r + 1):
                    if max(abs(a - i), abs(b - j)) == r:
                        for x, y, part in grid.get((a, b), ()):
                            c = (abs(x - e["x"]) + abs(y - e["y"]), part)
                            best = c if best is None or c < best else best
            r += 1
        res[e["part"]] = regions[best[1]]
    return res


def read_die_cells_file(path):
    """the --die-cells file, read ONCE: {path (absolute), data (the bytes), sha256}.  The cells in use are parsed from these bytes
    (parse_die_cells) and the kit records and copies exactly these bytes, so a file replaced later cannot be recorded for cells it never gave."""
    import hashlib
    p = Path(path).resolve()
    data = p.read_bytes()
    return dict(path=str(p), data=data, sha256=hashlib.sha256(data).hexdigest())


def load_die_cells(path):
    """[(name, x0, y0, x1, y1)] um of every die-owned flop of a START stage manifest (stages[].flop_rects_um and the reset
    relays)"""
    return parse_die_cells(Path(path).read_bytes(), path)


def parse_die_cells(data, path="<die-cells>"):
    """load_die_cells of bytes already read"""
    d = json.loads(data)
    out = []
    for s in d["stages"]:
        for k, r in enumerate(s["flop_rects_um"]):
            out.append((f"{s['id']}/{k}", *map(float, r)))
        for q in s.get("reset_relays", ()):
            out.append((str(q["id"]), *map(float, q["rect_um"])))
    for q in d.get("reset_relays", []) if isinstance(d.get("reset_relays"), list) else []:
        if "rect_um" in q and not any(n == str(q.get("id")) for n, *_ in out):
            out.append((str(q["id"]), *map(float, q["rect_um"])))
    if not out:
        raise ValueError(f"--die-cells: no flop rectangles in {path}")
    return out


def node_regions(nodes):
    """{node id: region of the tree it hangs in}: the region_root of the nearest ancestor-or-self that carries one"""
    out = {}
    for i in nodes:
        j, chain = i, []
        while j is not None and j not in out and nodes[j].get("region_root") is None:
            chain.append(j)
            j = nodes[j]["parent"]
        r = out[j] if j in out else (None if j is None else nodes[j]["region_root"])
        for k in chain + ([j] if j is not None and j not in out else []):
            out[k] = r
    return out


def attach_late(nodes, extra, part_region=None, reach_um=405.0, margin_um=15.0):
    """die-owned taps as late leaves: every tap hangs from the nearest leaf node (a node that drives block taps and no node)
    of ITS region, by Manhattan distance node -> tap pin, within reach_um - margin_um.  The tree itself (centroid, stage
    count, merge order) is untouched; only nodes[i]["taps"] grows.  -> (stats, {tap port: node id})"""
    reg = node_regions(nodes)
    leaves = [i for i, n in sorted(nodes.items()) if n["taps"] and not n["kids"]]
    if not leaves:
        raise ValueError("--extra-taps: the tree has no leaf node to hang die-owned taps from")
    by_region = {}
    for i in leaves:
        by_region.setdefault(reg.get(i), []).append(i)
    limit, at, dist, fallback = reach_um - margin_um, {}, [], 0
    for e in extra:
        want = (part_region or {}).get(e["part"])
        pool = by_region.get(want) if want is not None and by_region.get(want) else None
        if pool is None:
            pool, fallback = leaves, fallback + (want is not None)
        best = min(pool, key=lambda i: (abs(nodes[i]["x"] - e["x"]) + abs(nodes[i]["y"] - e["y"]), i))
        d = abs(nodes[best]["x"] - e["x"]) + abs(nodes[best]["y"] - e["y"])
        if d > limit:
            raise ValueError(f"--extra-taps: {e['port']} is {d:.0f} um from the nearest leaf node of region {want} "
                             f"(limit {limit:g} um): it needs its own leg, not a late leaf")
        nodes[best]["taps"].append((e["part"], e["tap"], e["x"], e["y"]))
        at[e["port"]] = best
        dist.append(d)
    dist.sort()
    return dict(mode="late", taps=len(extra), leaves_used=len(set(at.values())), region_fallbacks=fallback, limit_um=limit,
                dist_um=dict(p50=round(dist[len(dist) // 2], 1), p95=round(dist[int(.95 * (len(dist) - 1))], 1), max=round(dist[-1], 1))), at
