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
    if abs(la - lb) == 1 and (_is_cut(a[0]) != _is_cut(b[0])): return _area(a, b)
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
    for j in seen:
        s = nodes[j]
        if cut_name and s[0] == cut_name and _area(s, pn): return True, "via_on_pin"
    for j in seen:
        s = nodes[j]
        if s[0] == pin_layer and j != 0 and _area(s, pn): return True, "wire_on_pin"
    return False, "no_path" if len(seen) == 1 else "path_misses_pin"
