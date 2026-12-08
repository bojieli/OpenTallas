#!/usr/bin/env python3
"""short_scan.py -- geometry short scan of a routed ODB on ALL layers, independent of the router's own marker list.

Why (DRC-INTEG 12-05): an ECO2 re-sign whose ECO route reported 0 violations carried 6 real clock-wire vs data-wire M2 shorts (clock
nets held on pre-ECO FIXED wire).  An ECO output is not DRC 0 until the shapes themselves are checked.

    openroad -python -exit short_scan.py            env SS_DB=<routed.odb> SS_OUT=<report.json>

Shapes read: every regular net wire (segments with their default or non-default width and end extension, patch rectangles, via metal
and cuts) and every special (supply) wire and via.  A SHORT is a positive-area overlap of two shapes of DIFFERENT nets on one layer.
NOT covered (drt::check_drc covers them): net against instance pins / obstructions, spacing, and shapes that only abut.
Prints `SHORT_SCAN shorts N net_pairs M shapes S`; exit 0 also when N > 0 (the caller judges), 2 = could not read."""
import json
import os
import sys

BAND = 200          # band height in DBU for the overlap sweep


def overlaps(shapes, limit=1000, band=BAND):
    """shapes [(x0, y0, x1, y1, net)] of one layer -> (set of net pairs, [example (pair, box)]); positive-area overlap of different nets only.
    The layer is cut into bands across its long-wire direction (a wire falls in one or two bands whatever its length) and each band is swept."""
    flip = sum(s[3] - s[1] for s in shapes) > sum(s[2] - s[0] for s in shapes)      # long axis becomes u
    bands = {}
    for x0, y0, x1, y1, n in shapes:
        if x1 <= x0 or y1 <= y0:
            continue
        t = (y0, x0, y1, x1, n) if flip else (x0, y0, x1, y1, n)
        for g in range(t[1] // band, (t[3] - 1) // band + 1):
            bands.setdefault(g, []).append(t)
    pairs, examples = set(), []
    for g in sorted(bands):
        row = bands.pop(g)
        row.sort()
        active, drop = [], 64
        for u0, v0, u1, v1, n in row:
            if len(active) > drop:
                active = [a for a in active if a[0] > u0]
                drop = max(64, 2 * len(active))
            for e, c0, c1, m in active:
                if e > u0 and c0 < v1 and v0 < c1 and m != n:
                    pair = (n, m) if n < m else (m, n)
                    if pair not in pairs:
                        pairs.add(pair)
                        if len(examples) < limit:
                            box = (u0, max(v0, c0), min(u1, e), min(v1, c1))
                            examples.append((pair, (box[1], box[0], box[3], box[2]) if flip else box))
            active.append((u1, v0, v1, n))
    return pairs, examples


def segment(p, q, width, pext, qext):
    """centre-line p -> q of a wire of this width with end extensions -> rectangle; None for a point or a diagonal"""
    (x0, y0), (x1, y1), h = p, q, width // 2
    if (x0 == x1) == (y0 == y1):
        return None
    if x0 > x1 or y0 > y1:
        x0, y0, x1, y1, pext, qext = x1, y1, x0, y0, qext, pext
    if y0 == y1:
        return (x0 - pext, y0 - h, x1 + qext, y0 + h)
    return (x0 - h, y0 - pext, x0 + h, y1 + qext)


ORIENTS = {"N", "S", "E", "W", "FN", "FS", "FE", "FW"}


def net_statements(lines):
    """the statements of a DEF NETS section -> token lists"""
    inside, buf = False, []
    for ln in lines:
        if not inside:
            inside = ln.startswith("NETS ")
            continue
        if ln.startswith("END NETS"):
            return
        t = ln.split()
        buf += t
        if t and t[-1] == ";":
            yield buf
            buf = []


def wire_shapes(t, width_of, via_of):
    """one DEF regular-net statement (tokens) -> (net name, [(layer, box)]).  width_of(layer, rule or None) -> DBU;
    via_of(name) -> ([(layer, box relative to the via origin)], (metal, metal))"""
    name, out, i, n = t[1], [], 2, len(t)
    ndr = t[t.index("NONDEFAULTRULE") + 1] if "NONDEFAULTRULE" in t else None
    wiring = False
    layer = width = prev = pext = None
    while i < n:
        k = t[i]
        if k == "+":
            wiring = i + 1 < n and t[i + 1] in ("ROUTED", "FIXED", "COVER", "NOSHIELD")
            if not wiring:
                i += 2
                continue
            i, k = i + 1, "NEW"                              # t[i] is ROUTED / FIXED: the layer follows, as after NEW
        if not wiring:
            i += 1
            continue
        if k == "NEW":
            j = i + 1
            layer, rule, prev = t[j], ndr, None
            j += 1
            while j < n and t[j] in ("TAPER", "TAPERRULE", "STYLE"):
                if t[j] == "TAPER":
                    rule, j = None, j + 1
                elif t[j] == "TAPERRULE":
                    rule, j = t[j + 1], j + 2
                else:
                    j += 2
            width, i = width_of(layer, rule), j
            continue
        if k == "(":
            e = t.index(")", i)
            x = prev[0] if t[i + 1] == "*" else int(t[i + 1])
            y = prev[1] if t[i + 2] == "*" else int(t[i + 2])
            ext = int(t[i + 3]) if e - i > 3 else width // 2
            if prev is not None:
                r = segment(prev, (x, y), width, pext, ext)
                if r:
                    out.append((layer, r))
            prev, pext, i = (x, y), ext, e + 1
            continue
        if k == "RECT":
            d = [int(v) for v in t[i + 2:i + 6]]
            out.append((layer, (prev[0] + d[0], prev[1] + d[1], prev[0] + d[2], prev[1] + d[3])))
            i += 7
            continue
        if k == "VIRTUAL":
            prev, i = (prev[0] if t[i + 2] == "*" else int(t[i + 2]), prev[1] if t[i + 3] == "*" else int(t[i + 3])), i + 5
            continue
        if k == "MASK":
            i += 2
            continue
        if k == ";":
            break
        shapes, metals = via_of(k)                       # anything else inside wiring is a via name
        for lay, b in shapes:
            out.append((lay, (prev[0] + b[0], prev[1] + b[1], prev[0] + b[2], prev[1] + b[3])))
        other = [m for m in metals if m != layer]
        if other:
            layer = other[0]
            width = width_of(layer, ndr)
            pext = width // 2
        i += 2 if i + 1 < n and t[i + 1] in ORIENTS else 1
    return name, out


def collect(block, odb, def_path):
    """-> {layer name: [(x0, y0, x1, y1, net index)]}, [net names]: regular wires from the DEF text of the database, supply wires from the database"""
    tech = block.getDataBase().getTech()
    layers, names, vcache, wcache = {}, [], {}, {}

    def add(layer, box, net):
        layers.setdefault(layer, []).append((box[0], box[1], box[2], box[3], net))

    def width_of(layer, rule):
        if (layer, rule) not in wcache:
            lay = tech.findLayer(layer)
            w = lay.getWidth()
            if rule:
                r = block.findNonDefaultRule(rule) or tech.findNonDefaultRule(rule)
                lr = r.getLayerRule(lay)
                w = lr.getWidth() if lr else w
            wcache[(layer, rule)] = w
        return wcache[(layer, rule)]

    def boxes_of(via):
        return ([(b.getTechLayer().getName(), (b.xMin(), b.yMin(), b.xMax(), b.yMax())) for b in via.getBoxes()],
                (via.getBottomLayer().getName(), via.getTopLayer().getName()))

    def via_of(name):
        if name not in vcache:
            v = block.findVia(name) or tech.findVia(name)
            if v is None:
                raise ValueError("unknown via %s" % name)
            vcache[name] = boxes_of(v)
        return vcache[name]

    index = {}

    def net_id(name):
        if name not in index:
            index[name] = len(names)
            names.append(name)
        return index[name]

    for net in block.getNets():
        swires = net.getSWires()
        if not swires:
            continue
        k = net_id(net.getName())
        for sw in swires:
            for s in sw.getWires():
                if s.isVia():
                    v = s.getBlockVia() or s.getTechVia()
                    xy = s.getViaXY()
                    x, y = (xy.x(), xy.y()) if hasattr(xy, "x") else (xy[0], xy[1])
                    for lay, b in boxes_of(v)[0]:
                        add(lay, (x + b[0], y + b[1], x + b[2], y + b[3]), k)
                else:
                    add(s.getTechLayer().getName(), (s.xMin(), s.yMin(), s.xMax(), s.yMax()), k)
    with open(def_path) as f:
        units = None
        for ln in f:
            if ln.startswith("UNITS DISTANCE MICRONS"):
                units = int(ln.split()[3])
                break
        if units != block.getDbUnitsPerMicron():
            raise ValueError("DEF units %s differ from the database's %s" % (units, block.getDbUnitsPerMicron()))
        for t in net_statements(f):
            name, shapes = wire_shapes(t, width_of, via_of)
            if shapes:
                k = net_id(name)
                for lay, b in shapes:
                    add(lay, b, k)
    return layers, names


def main():
    """ONE scanner (REVIEW-R22 B9): the check itself is tools/die_plan/odb_short_scan.py (wires, vias, special wires, block pins,
    macro and standard-cell pins), found beside this script or in ../../die_plan.  Exit 0 = scanned, 0 shorts; 1 = shorts; 2 = not run.
    (overlaps / collect above stay for die_pg_cell_stacks, which needs the raw wire shapes.)"""
    here = os.path.dirname(os.path.abspath(__file__))
    d = next((x for x in (here, os.path.join(here, "..", "..", "die_plan")) if os.path.isfile(os.path.join(x, "odb_short_scan.py"))), None)
    if d is None:
        print("SHORT_SCAN FAILED odb_short_scan.py is not beside this script", flush=True)
        return 2
    sys.path.insert(0, os.path.abspath(d))
    import odb_short_scan as S
    try:
        shapes, dbu, stats, name = S.load_odb(os.environ["SS_DB"])
        if not stats.get("wired"):
            raise ValueError("no wired net: nothing routed was read")
        rep = S.scan(shapes, dbu=dbu, max_list=1000)
    except Exception as exc:  # noqa: BLE001 - a scan that did not run must never read as zero shorts
        print("SHORT_SCAN FAILED %s: %s" % (type(exc).__name__, exc), flush=True)
        return 2
    by_layer = {}
    for x in rep["sites"]:
        by_layer[x["layer"]] = by_layer.get(x["layer"], 0) + 1
    res = {"db": os.environ["SS_DB"], "block": name, "shapes": rep["shapes"], "shorts": rep["shorts"], "net_pairs": rep["short_pairs"],
           "by_layer": by_layer, "macro_overlaps": rep["macro_overlaps"], "loaded": stats,
           "examples": [{"layer": x["layer"], "bbox_um": x["bbox_um"], "nets": [x["a"], x["b"]]} for x in rep["sites"]]}
    with open(os.environ["SS_OUT"], "w") as f:
        json.dump(res, f, indent=1)
    print("SHORT_SCAN shorts %d net_pairs %d shapes %d" % (res["shorts"], res["net_pairs"], res["shapes"]), flush=True)
    return 1 if res["shorts"] else 0


if __name__ == "__main__" or os.environ.get("SS_DB"):
    if os.environ.get("SS_DB"):
        rc = main()
        sys.stdout.flush()
        os._exit(rc)
