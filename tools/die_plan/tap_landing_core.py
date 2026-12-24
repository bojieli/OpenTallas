"""tap_landing_core.py : does the metal of ONE net form a continuous path from a tap's port shape to the pin metal of its instance terminal?
Pure geometry (no OpenROAD).  A shape is (layer, x0, y0, x1, y1); LAYERS is the stack bottom to top, cut layers sit between two metals.
Path rule: same metal layer shapes join when they share area or an edge segment; a cut shape joins the metal shapes of the layer below and of the layer
above that it overlaps with positive area.  LANDED when the port's component holds
  (a) a cut shape between the pin layer and the layer above whose area overlaps the pin shape with positive area (the via's pad sits on the pin metal), or
  (b) a shape on the pin layer that overlaps the pin shape with positive area (a wire laid onto the pin).
A tap that merely lies near the pin, a wire ending beside the pin with no via, or a via pad beside the pin is NOT landed.
The tap point alone is never evidence: only metal of the net counts (that is the point of the test, see the NEAR class of tapgate.py)."""
LAYERS = ["M1", "V1", "M2", "V2", "M3", "V3", "M4", "V4", "M5", "V5", "M6", "V6", "M7", "V7", "M8", "V8", "M9", "V9", "M10", "V10", "M11", "V11", "M12", "V12", "M13"]


def _is_cut(layer): return layer.startswith("V")


def _touch(a, b):   # closed intersection with a non-empty extent in x and y (area, or an edge segment, but not a single corner point)
    ox = min(a[3], b[3]) - max(a[1], b[1]); oy = min(a[4], b[4]) - max(a[2], b[2])
    return (ox > 0 and oy >= 0) or (ox >= 0 and oy > 0)


def _area(a, b):
    return min(a[3], b[3]) > max(a[1], b[1]) and min(a[4], b[4]) > max(a[2], b[2])


def _adjacent(a, b):
    la, lb = LAYERS.index(a[0]), LAYERS.index(b[0])
    if a[0] == b[0]: return _touch(a, b)
    if abs(la - lb) == 1: return _area(a, b)      # adjacent stack entries are always one metal and one cut
    return False


def _inter(a, b):
    return (max(a[1], b[1]), max(a[2], b[2]), min(a[3], b[3]), min(a[4], b[4]))


def _covered(box, rects):    # is `box` (x0,y0,x1,y1) wholly inside the union of `rects`?  coordinate compression
    xs = sorted({box[0], box[2]} | {v for r in rects for v in (r[0], r[2]) if box[0] < v < box[2]})
    ys = sorted({box[1], box[3]} | {v for r in rects for v in (r[1], r[3]) if box[1] < v < box[3]})
    for i in range(len(xs) - 1):
        for k in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[k] + ys[k + 1]) / 2
            if not any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rects): return False
    return True


def _cut_on_pin(cut, pn, pads):
    """the cut sits wholly on metal that belongs to the pin (the pin plus the same-net pin-layer shapes joined to it, transitively), and the pad that carries it
    overlaps the pin by at least the cut's smaller side in BOTH directions: a sliver of overlap, or a cut half beside the pin, is not a landing."""
    comp = [pn]; rest = list(pads); grew = True
    while grew:
        grew = False
        for q in list(rest):
            if any(_touch(q, c) for c in comp): comp.append(q); rest.remove(q); grew = True
    cb = (cut[1], cut[2], cut[3], cut[4]); side = min(cb[2] - cb[0], cb[3] - cb[1])
    if not _covered(cb, [(c[1], c[2], c[3], c[4]) for c in comp]): return False
    for q in comp:
        if q is pn or not _area(q, cut): continue
        ix = _inter(q, pn)
        if ix[2] - ix[0] >= side and ix[3] - ix[1] >= side: return True
    return False


def landing(port, shapes, pin, pin_layer):
    """port: the tap's shape; shapes: every shape of the net; pin: (x0,y0,x1,y1) of one pin geometry; -> (landed:bool, how:str)"""
    nodes = [port] + [s for s in shapes if s != port]
    seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for j, s in enumerate(nodes):
            if j not in seen and _adjacent(nodes[i], s): seen.add(j); todo.append(j)
    up = LAYERS[LAYERS.index(pin_layer) + 1]; pn = (pin_layer,) + tuple(pin)
    cut_name = up if _is_cut(up) else None
    pads = [nodes[j] for j in seen if nodes[j][0] == pin_layer]
    for j in seen:
        s = nodes[j]
        if cut_name and s[0] == cut_name and _area(s, pn) and _cut_on_pin(s, pn, pads): return True, "via_on_pin"
    for j in seen:
        s = nodes[j]
        if s[0] == pin_layer and j != 0 and _area(s, pn):      # a wire/pad laid onto the pin: overlap at least the pin's narrow side in both directions, not a sliver
            ix = _inter(s, pn); need = min(pn[3] - pn[1], pn[4] - pn[2])
            if ix[2] - ix[0] >= need and ix[3] - ix[1] >= need: return True, "wire_on_pin"
    return False, "no_path" if len(seen) == 1 else "path_misses_pin"
