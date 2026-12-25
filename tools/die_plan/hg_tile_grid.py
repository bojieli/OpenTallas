#!/usr/bin/env python3
"""hg_tile_grid.py (KV-HG-TILE 12-05): generic column-tile grid solver for the KV head-group types (kv3_hg*, and any type whose hard
cores stand in vertical columns, e.g. kv3_hgi).

A KV head-group type is a row of COLUMN TILES: each column holds a stack of hard cores (four head cores, an ectl block on top, an astk
slice between the head rows) at one x origin.  Flat kits of such a type fail in global route (kv3_hg_v1p5: 368,189 overflow; 72 pct of the
first 20,000 reported units inside head-core footprints, 28 pct in the 61 um channel at x 276-337).  The tile grid re-spaces the columns:
the type outline is given (strips already added by rows_kv_hgstrip), the two face margins and the column widths are fixed, and the
remaining width is shared between the column-to-column channels, equal or by weight.

    columns(cores)                  -> [ {x0, x1, members} ]       cores = [{inst, x, y, w, h}]
    solve(cores, new_w, old_w, ...) -> {col_x0, gaps, dx: {inst: dx}, report}
    deltas(solved)                  -> {inst: (dx, 0.0)}           ready for a street_rule edge_flips override
    overlaps(cores, dx)             -> pairs that overlap after the move

Rules (type frame, um, 8.64 lattice):
  * cores at least BIG um wide (head cores, ectl blocks) cluster by origin x; smaller cores (astk slices) join the column whose span
    contains them; one column = one new x0.
  * items left of the first column (W-face landings) move with the first column, items right of the last column (E-face landings) with
    the last column (their distance to the column is kept); items in a channel keep their relative centre position inside it.
  * margins L / R (face to first / last column) are the caller's choice; default = the current ones, so all surplus goes to channels.
    A strip left at a face = margin - the original margin.  Pass old_outline_w = outline_w when the outline does not change.
  * nothing is clipped: ValueError when the columns do not fit.
"""
G = 8.64


def lat(v, g=G):
    """snap down to the lattice"""
    return round(int(v / g + 1e-9) * g, 6)


def columns(cores, slack=1.0, min_cores=3):
    """phase 1: cluster every core by origin x (within slack); clusters with at least min_cores cores are the columns.  phase 2: each
    remaining core (astk slice, landing) joins the column whose span contains it, else it is a face or channel item."""
    cl = []
    for c in sorted(cores, key=lambda c: (c["x"], c["y"])):
        if c["inst"].startswith("phys:"):            # soft-content macros are never columns
            continue
        for k in cl:
            if abs(c["x"] - k["x0"]) <= slack:
                k["members"].append(c["inst"])
                k["x1"] = max(k["x1"], c["x"] + c["w"])
                break
        else:
            cl.append(dict(x0=c["x"], x1=c["x"] + c["w"], members=[c["inst"]]))
    cols = [k for k in cl if len(k["members"]) >= min_cores]
    inside = {m for k in cols for m in k["members"]}
    for c in cores:
        if c["inst"] in inside:
            continue
        for k in cols:
            if k["x0"] - slack <= c["x"] and c["x"] + c["w"] <= k["x1"] + slack:
                k["members"].append(c["inst"])
                break
    return cols


def head_columns(cores, min_cores=3, slack=1.0):
    """column clusters that hold at least min_cores cores: the real columns"""
    return columns(cores, slack, min_cores)


def solve(cores, outline_w, old_outline_w, left=None, right=None, weights=None, min_gap=None):
    """cores: [{inst,x,y,w,h}] in the current (post-strip) frame; outline_w the target width of the type; old_outline_w the current one.
    left/right: face-to-column margins in the new frame (default = current margins).  weights: relative share per channel."""
    cols = sorted(head_columns(cores), key=lambda c: c["x0"])
    if len(cols) < 2:
        raise ValueError("fewer than two head columns: nothing to space")
    widths = [c["x1"] - c["x0"] for c in cols]
    n = len(cols) - 1
    cur_gaps = [cols[i + 1]["x0"] - cols[i]["x1"] for i in range(n)]
    L = cols[0]["x0"] if left is None else float(left)
    R = (old_outline_w - cols[-1]["x1"]) if right is None else float(right)
    free = outline_w - L - R - sum(widths)
    w = list(weights) if weights else [1.0] * n
    if len(w) != n or min(w) <= 0:
        raise ValueError("weights must give one positive number per channel")
    mg = min(cur_gaps) if min_gap is None else float(min_gap)
    if free < mg * n - 1e-6:
        raise ValueError("columns do not fit: free %.2f um for %d channels of min %.2f" % (free, n, mg))
    s = sum(w)
    gaps = [lat(free * wi / s) for wi in w]
    gaps[-1] = round(free - sum(gaps[:-1]), 6)       # lattice rounding goes into the last channel
    x0s, x = [], L
    for i in range(len(cols)):
        x0s.append(round(x, 6))
        x += widths[i] + (gaps[i] if i < n else 0.0)
    old_x0 = [c["x0"] for c in cols]
    dx = {}
    for c in cores:
        cx = c["x"] + c["w"] / 2.0
        hit = next((i for i, col in enumerate(cols) if c["inst"] in col["members"]), None)
        if hit is not None:
            dx[c["inst"]] = round(x0s[hit] - old_x0[hit], 6)
        elif cx < cols[0]["x0"]:                        # W-face item: glued to the first column
            dx[c["inst"]] = round(x0s[0] - old_x0[0], 6)
        elif cx > cols[-1]["x1"]:                       # E-face item: glued to the last column
            dx[c["inst"]] = round(x0s[-1] - old_x0[-1], 6)
        else:                                          # inside a channel: keep the relative position
            k = max([i for i in range(n) if cols[i]["x1"] <= cx + 1e-9] or [0])
            ol, og = cols[k]["x1"], max(cur_gaps[k], 1e-6)
            nl = x0s[k] + widths[k]
            ncx = nl + (cx - ol) * (gaps[k] / og)                    # centre keeps its relative place in the channel
            nx = min(max(ncx - c["w"] / 2.0, nl), max(nl + gaps[k] - c["w"], nl))
            dx[c["inst"]] = round(nx - c["x"], 6)
    rep = dict(columns=[dict(x0_old=old_x0[i], x0_new=x0s[i], width=round(widths[i], 3), members=len(cols[i]["members"])) for i in range(len(cols))],
               gaps_old=[round(g, 3) for g in cur_gaps], gaps_new=gaps, left=round(L, 3), right=round(R, 3), outline_w=outline_w, free=round(free, 3))
    return dict(col_x0=x0s, gaps=gaps, dx=dx, report=rep)


def deltas(solved):
    return {k: (v, 0.0) for k, v in solved["dx"].items()}


def overlaps(cores, dx):
    """pairs that overlap after the move (touching is legal)"""
    bx = [(c["inst"], c["x"] + dx.get(c["inst"], 0.0), c["y"], c["x"] + dx.get(c["inst"], 0.0) + c["w"], c["y"] + c["h"]) for c in cores]
    out = []
    for i, a in enumerate(bx):
        for b in bx[i + 1:]:
            if a[1] < b[3] - 1e-6 and b[1] < a[3] - 1e-6 and a[2] < b[4] - 1e-6 and b[2] < a[4] - 1e-6:
                out.append((a[0], b[0]))
    return out


def cores_of_type(t, parts=False):
    """hard_cores of one plan partition type -> [{inst,x,y,w,h}].  parts=True adds the physical macros of the soft contents
    (contents[i].physical_parts[j], inst 'phys:i:j'): they are not legaliser cores, the caller moves them by dx['phys:i:j']."""
    out = []
    for c in t.get("hard_cores") or []:
        (x, y), (w, h) = c["origin_um"], c["outline_um"]
        out.append(dict(inst=c["inst"], x=float(x), y=float(y), w=float(w), h=float(h)))
    if parts:
        for i, ct in enumerate(t.get("contents") or []):
            for j, q in enumerate(ct.get("physical_parts") or []):
                if q.get("origin_um") and q.get("outline_um"):
                    out.append(dict(inst="phys:%d:%d" % (i, j), x=float(q["origin_um"][0]), y=float(q["origin_um"][1]),
                                    w=float(q["outline_um"][0]), h=float(q["outline_um"][1])))
    return out


def shift_parts(t, dx):
    """apply dx['phys:i:j'] to the physical_parts origins of type t (in place); returns how many moved"""
    n = 0
    for k, d in dx.items():
        if k.startswith("phys:") and d:
            _, i, j = k.split(":")
            q = t["contents"][int(i)]["physical_parts"][int(j)]
            q["origin_um"] = [round(q["origin_um"][0] + d, 6), q["origin_um"][1]]
            n += 1
    return n
