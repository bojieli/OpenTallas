"""pinfix core (pure python, no odb): different-net pin boxes of ONE master on one layer.
A box = [layer, x0, y0, x1, y1, net, ...].  rule_nm = {layer: min spacing nm} (from the tech LEF, never a constant).
overlap  (dx = dy = 0): the legacy fix (trim the shorter box to GAP nm off the longer along y), always applied.
close    (0 < distance < rule): ALWAYS reported; trimmed to the rule only with trim_close=True (default off: if the rectangles are real
         metal in the merge, trimming the abstract hides the error).  A short pin CONTAINED in the long pin's span along the trim axis
         cannot be trimmed: reported (kind close, contained True), never trimmed silently."""
import math

GAP = 48
MINLEN = 64


def dist(a, c):
    dx = max(0, c[1] - a[3], a[1] - c[3]); dy = max(0, c[2] - a[4], a[2] - c[4])
    return (math.hypot(dx, dy) if dx and dy else max(dx, dy)), dx, dy


def trim_to(s, l, gap):
    """shorter box s trimmed along y to `gap` nm off box l; None if the remaining piece is < MINLEN (contained or too short)"""
    below = (s[1], s[2], s[3], min(s[4], l[2] - gap)); above = (s[1], max(s[2], l[4] + gap), s[3], s[4])
    new = max((below, above), key=lambda r: r[3] - r[1])
    return new if new[3] - new[1] >= MINLEN else None


def analyse(name, boxes, rule_nm, trim_close=False):
    """-> (report list, edits {id(box): (x0, y0, x1, y1)})"""
    boxes = sorted(boxes, key=lambda q: (q[0], q[2]))
    rep, edits = [], {}
    for k, a in enumerate(boxes):
        for c in boxes[k + 1:]:
            if c[0] != a[0]:
                continue
            rule = rule_nm.get(a[0])
            if rule is None:
                raise KeyError(f"no spacing rule for layer {a[0]} (master {name})")
            if c[2] - a[4] >= rule:
                break
            if a[5] == c[5]:
                continue
            d, dx, dy = dist(a, c)
            if d >= rule:
                continue
            s, l = (a, c) if (a[4] - a[2]) <= (c[4] - c[2]) else (c, a)
            if d == 0 and not (c[1] > a[3] or a[1] > c[3]):         # overlap: legacy fix (x-ranges overlap and y overlap)
                new = trim_to(s, l, GAP)
                if new is None or id(s) in edits:
                    rep.append(dict(master=name, pins=[s[5], l[5]], kind="overlap", fixed=False, contained=new is None)); continue
                edits[id(s)] = new
                rep.append(dict(master=name, pins=[s[5], l[5]], kind="overlap", fixed=True, layer=s[0], was=s[1:5], now=list(new)))
                continue
            r = dict(master=name, pins=[s[5], l[5]], kind="close", layer=a[0], dist_nm=round(d, 1), rule_nm=rule, boxes=[a[1:5], c[1:5]], fixed=False)
            # trimming only helps along y: the short box must stick out of the long box's y-span by enough
            new = trim_to(s, l, rule) if dy == 0 else None
            r["contained"] = dy == 0 and new is None
            if dy:
                new = None                                   # already separated in y: the gap is in x, a trim along y cannot widen it
            if trim_close and new is not None and id(s) not in edits:
                edits[id(s)] = new; r.update(fixed=True, was=s[1:5], now=list(new))
            rep.append(r)
    return rep, edits
