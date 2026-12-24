"""pinfix core (pure python, no odb): different-net pin boxes of ONE master on one layer.
Boxes come in DATABASE UNITS; everything inside (rule, GAP, MINLEN, distances, report) is in nm: analyse() converts with dbu_per_um.
A box = [layer, x0, y0, x1, y1, net, ...].  rule(layer, axis) -> nm is INJECTED (the shared per-layer, per-direction rule function of PIN-GAP, #707; it stops on an
empty table): axis 'x' = side-by-side gap, 'y' = tip-to-tip gap along the vertical pin direction.  This module holds no rule table.
overlap  (dx = dy = 0 in nm): the legacy fix (trim the shorter box to GAP nm off the longer along y), always applied.
close    (dx < rule_x and dy < rule_y, not overlapping): ALWAYS reported; trimmed to rule_y only with trim_close=True (default off: if the rectangles are real
         metal in the merge, trimming the abstract hides the error).  A short pin CONTAINED in the long pin's y-span cannot be trimmed: reported
         (kind close, contained True), never trimmed silently."""
import math

GAP = 48.0       # nm, legacy overlap fix
MINLEN = 64.0    # nm, shortest pin piece kept


def dist(a, c):
    dx = max(0, c[1] - a[3], a[1] - c[3]); dy = max(0, c[2] - a[4], a[2] - c[4])
    return (math.hypot(dx, dy) if dx and dy else max(dx, dy)), dx, dy


def trim_to(s, l, gap):
    """shorter box s trimmed along y to `gap` off box l; None if the remaining piece is < MINLEN"""
    below = (s[1], s[2], s[3], min(s[4], l[2] - gap)); above = (s[1], max(s[2], l[4] + gap), s[3], s[4])
    new = max((below, above), key=lambda r: r[3] - r[1])
    return new if new[3] - new[1] >= MINLEN else None


def inside(new, old):
    return old[0] <= new[0] and old[1] <= new[1] and new[2] <= old[2] and new[3] <= old[3] and new[0] < new[2] and new[1] < new[3]


def analyse(name, boxes_dbu, rule, dbu_per_um, trim_close=False, pair_rule=None, max_rule=None, pair_gap=None, trim_boxes=None):
    """-> (report list [nm], edits {id(box_dbu): (x0, y0, x1, y1) in dbu})
    trim_boxes = {(master, pin): {"layer", "new_nm": [x0, y0, x1, y1]}} (explicit list from the block owner): a close pair is trimmed ONLY by replacing a box of a LISTED
    pin by its listed new box (inside the old box, and the pair no longer violates by the same test that reported it); every other pair stays reported (fixed False),
    never trimmed silently.  The legacy y-trim of trim_close is off while a list is given."""
    k = 1000.0 / dbu_per_um
    nm = {id(b): [b[0]] + [v * k for v in b[1:5]] + [b[5]] for b in boxes_dbu}
    order = sorted(boxes_dbu, key=lambda b: (b[0], b[2]))
    layers = {b[0] for b in boxes_dbu}
    maxry = {L: (max_rule(L) if max_rule else max(rule(L, "x"), rule(L, "y"))) for L in layers}          # stops on an empty table (the injected rule function)
    rep, edits = [], {}
    for i, A in enumerate(order):
        a = nm[id(A)]
        for C in order[i + 1:]:
            if C[0] != A[0]:
                continue
            c = nm[id(C)]
            if c[2] - a[4] >= maxry[a[0]]:                                  # sorted by y0: no later box can be within the largest rule of a
                break
            if a[5] == c[5]:
                continue
            rx, ry = pair_rule(a[1:5], c[1:5], a[0]) if pair_rule else (rule(a[0], "x"), rule(a[0], "y"))   # pair_rule: width-aware (wide wires)
            d, dx, dy = dist(a, c)
            if pair_gap:                                                    # the scan's own test (pin_gap_rules.pair_gap_nm): a corner pair is judged by its distance, not per axis
                g, kind, m = pair_gap(a[1:5], c[1:5], a[0])
                if kind != "overlap" and not (dx == 0 and dy == 0) and g >= m:
                    continue
            elif dx >= rx or dy >= ry:
                continue
            S, Lg = (A, C) if (a[4] - a[2]) <= (c[4] - c[2]) else (C, A)
            s, l = nm[id(S)], nm[id(Lg)]
            if dx == 0 and dy == 0:                                         # overlap: legacy fix
                new = trim_to(s, l, GAP)
                if new is None or id(S) in edits:
                    rep.append(dict(master=name, pins=[s[5], l[5]], kind="overlap", fixed=False, contained=new is None)); continue
                edits[id(S)] = tuple(round(v / k) for v in new)
                rep.append(dict(master=name, pins=[s[5], l[5]], kind="overlap", fixed=True, layer=s[0], was_nm=s[1:5], now_nm=list(new)))
                continue
            r = dict(master=name, pins=[s[5], l[5]], kind="close", layer=a[0], dist_nm=round(d, 1), dx_nm=round(dx, 1), dy_nm=round(dy, 1), rule_x_nm=rx, rule_y_nm=ry,
                     boxes_nm=[a[1:5], c[1:5]], fixed=False)
            new = trim_to(s, l, ry) if dy == 0 else None                    # a trim along y only helps when the pins overlap in y (side by side)
            r["contained"] = dy == 0 and new is None
            if trim_boxes is not None:
                for X, Y in ((S, Lg), (Lg, S)):
                    x, y = nm[id(X)], nm[id(Y)]
                    ent = trim_boxes.get((name, x[5]))
                    if not ent or ent["layer"] != x[0] or id(X) in edits or not inside(ent["new_nm"], x[1:5]):
                        continue
                    nx = ent["new_nm"]
                    d2, dx2, dy2 = dist([x[0]] + nx, y)
                    if pair_gap:
                        g2, kind2, m2 = pair_gap(nx, y[1:5], x[0]); clear = g2 >= m2
                    else:
                        rx2, ry2 = rule(x[0], "x"), rule(x[0], "y"); clear = dx2 >= rx2 or dy2 >= ry2
                    if clear:
                        edits[id(X)] = tuple(round(v / k) for v in nx)
                        r.update(fixed=True, listed=True, trimmed_pin=x[5], was_nm=x[1:5], now_nm=list(nx), gap_after_nm=round(d2, 1))
                        break
                    r["listed_but_not_clearing"] = x[5]
            elif trim_close and new is not None and id(S) not in edits:
                edits[id(S)] = tuple(round(v / k) for v in new); r.update(fixed=True, was_nm=s[1:5], now_nm=list(new))
            rep.append(r)
    return rep, edits
