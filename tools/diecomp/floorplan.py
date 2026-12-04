"""Relative floorplan -> coordinates.  A seed floorplan is a slicing tree with NO coordinates:
"name" | "pre[0:10]post" (a run of instances, ascending or descending) | {"gap":[w,h]} | {"h":[...]} (left to right)
| {"v":[...]} (bottom to top).  Coordinates and the die outline follow from core outlines + the seal margin."""
import re

RUN = re.compile(r"^(.*)\[(\d+):(\d+)\](.*)$")
G6 = 6


class FloorplanError(ValueError):
    pass


def expand(node, direction):
    if isinstance(node, str):
        m = RUN.match(node)
        if not m:
            return [node]
        a, b = int(m.group(2)), int(m.group(3))
        step = 1 if b >= a else -1
        return [f"{m.group(1)}{i}{m.group(4)}" for i in range(a, b + step, step)]
    return [node]


def measure(node, size):
    if isinstance(node, str):
        if RUN.match(node):
            raise FloorplanError(f"run {node} outside h/v")
        return size[node]
    if "gap" in node:
        return tuple(node["gap"])
    if "free" in node:
        return tuple(node["size"])
    d = "h" if "h" in node else "v"
    kids = [measure(k, size) for c in node[d] for k in expand(c, d)]
    ws, hs = [k[0] for k in kids], [k[1] for k in kids]
    same = hs if d == "h" else ws
    if max(same) - min(same) > 1e-3:
        raise FloorplanError(f"{d} children differ in {'height' if d == 'h' else 'width'}: {sorted(set(same))[:6]}")
    return (round(sum(ws), G6), max(hs)) if d == "h" else (max(ws), round(sum(hs), G6))


def place(tree, size, seal):
    """-> (origins {name: [x, y]}, gaps [rect], die outline [W, H])"""
    origins, gaps = {}, []

    def walk(node, x, y):
        if isinstance(node, str):
            if node in origins:
                raise FloorplanError(f"{node} placed twice")
            origins[node] = [round(x, 4), round(y, 4)]
        elif "gap" in node:
            gaps.append([round(x, 4), round(y, 4), round(x + node["gap"][0], 4), round(y + node["gap"][1], 4)])
        elif "free" in node:                    # a block no guillotine cut splits: offsets are seed state
            for n, (dx, dy) in node["free"].items():
                origins[n] = [round(x + dx, 4), round(y + dy, 4)]
        else:
            d = "h" if "h" in node else "v"
            for c in node[d]:
                for k in expand(c, d):
                    walk(k, x, y)
                    w, h = measure(k, size)
                    if d == "h":
                        x = x + w
                    else:
                        y = y + h

    w, h = measure(tree, size)
    walk(tree, seal, seal)
    missing = sorted(set(size) - set(origins))
    if missing:
        raise FloorplanError(f"instances not in the floorplan: {missing[:8]} ({len(missing)})")
    return origins, gaps, [round(w + 2 * seal, 4), round(h + 2 * seal, 4)]


def row_fallback(inp_instances, flows, size):
    """No seed: one row, instances in breadth-first order of the dataflow graph.  This is NOT a floorplanner; it only
    lets chain-shaped dies compile without hints."""
    adj = {n: [] for n in inp_instances}
    indeg = {n: 0 for n in inp_instances}
    for s, d in flows:
        if s in adj and d in adj:
            adj[s].append(d)
            adj[d].append(s)
            indeg[d] += 1
    order, seen = [], set()
    for root in sorted(adj, key=lambda n: (indeg[n], list(inp_instances).index(n))):
        queue = [root]
        while queue:
            n = queue.pop(0)
            if n in seen:
                continue
            seen.add(n)
            order.append(n)
            queue += [m for m in adj[n] if m not in seen]
    if len({size[n][1] for n in order}) != 1:
        raise FloorplanError("no seed floorplan and cores differ in height: the row fallback cannot tile them")
    return {"h": order}


def slice_tree(rects, box):
    """rects {name: (x0,y0,x1,y1)} inside box -> slicing tree (gaps explicit).  Used only by extract.py (migration)."""
    x0, y0, x1, y1 = box
    r4 = lambda v: round(v, 4)  # noqa: E731
    if not rects:
        return {"gap": [r4(x1 - x0), r4(y1 - y0)]}
    if len(rects) == 1:
        (n, r), = rects.items()
        if max(abs(r[0] - x0), abs(r[1] - y0), abs(r[2] - x1), abs(r[3] - y1)) < 1e-3:
            return n
    for d, lo, hi, a, b in (("v", y0, y1, 1, 3), ("h", x0, x1, 0, 2)):
        cuts = sorted({round(r[i], 4) for r in rects.values() for i in (a, b)})
        cuts = [c for c in cuts if lo + 1e-3 < c < hi - 1e-3
                and not any(r[a] + 1e-3 < c < r[b] - 1e-3 for r in rects.values())]
        if not cuts:
            continue
        edges = [lo] + cuts + [hi]
        kids = []
        for s0, s1 in zip(edges, edges[1:]):
            sub = {n: r for n, r in rects.items() if r[a] >= s0 - 1e-3 and r[b] <= s1 + 1e-3}
            bx = (x0, s0, x1, s1) if d == "v" else (s0, y0, s1, y1)
            kids.append(slice_tree(sub, bx))
        return {d: kids}
    return {"free": {n: [r4(r[0] - x0), r4(r[1] - y0)] for n, r in rects.items()}, "size": [r4(x1 - x0), r4(y1 - y0)]}


def size_of_tree(tree):
    """(instance tokens, gap tokens, free-offset instances)"""
    if isinstance(tree, str):
        return 1, 0, 0
    if "gap" in tree:
        return 0, 1, 0
    if "free" in tree:
        return len(tree["free"]), 0, len(tree["free"])
    t = [size_of_tree(k) for k in tree.get("h", tree.get("v"))]
    return tuple(sum(v) for v in zip(*t))
