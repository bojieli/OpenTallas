"""Facts a view contains are READ, never typed (DIECOMP v1 item 2): outline and pins from LEF.  Views are addressed by
sha256; a locator path in the type file is only a place to look first."""
import hashlib
from pathlib import Path


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def find(ref, dirs=()):
    """ref = {"sha256":..., "locator": path} -> Path of a file with that content, or None"""
    cands = [Path(ref["locator"])] if ref.get("locator") else []
    for d in dirs:
        if ref.get("locator"):
            cands += list(Path(d).glob("**/" + Path(ref["locator"]).name))
    for c in cands:
        if c.is_file() and sha(c) == ref["sha256"]:
            return c
    return None


def lef(path):
    """-> dict(size=(w, h), pins={name: dict(dir, use, rects=[(layer, x, y)])})"""
    size, pins, pin, layer = None, {}, None, None
    for line in Path(path).read_text().splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == "SIZE":
            size = (float(t[1]), float(t[3]))
        elif t[0] == "PIN":
            pin = t[1]
            pins[pin] = dict(dir=None, use=None, rects=[])
        elif t[0] == "DIRECTION" and pin:
            pins[pin]["dir"] = t[1]
        elif t[0] == "USE" and pin:
            pins[pin]["use"] = t[1]
        elif t[0] == "LAYER" and pin:
            layer = t[1]
        elif t[0] == "RECT" and pin:
            v = [float(x) for x in t if x.lstrip("-").replace(".", "", 1).isdigit()][-4:]
            pins[pin]["rects"].append((layer, (v[0] + v[2]) / 2, (v[1] + v[3]) / 2))
        elif t[0] == "END" and pin and len(t) > 1 and t[1] == pin:
            pin = None
        elif t[0] == "OBS":
            pin = None
    return dict(size=size, pins=pins)


def bus_facts(view, bus):
    """-> dict(bits, dir, face) of bus `bus` in a parsed LEF, or None"""
    pre = bus + "["
    got = [p for n, p in view["pins"].items() if n.startswith(pre)]
    if not got:
        got = [view["pins"][bus]] if bus in view["pins"] else []
    if not got:
        return None
    w, h = view["size"]
    votes = {}
    for p in got:
        for _, x, y in p["rects"][:1]:
            f = min((("W", x), ("E", w - x), ("S", y), ("N", h - y)), key=lambda q: q[1])[0]
            votes[f] = votes.get(f, 0) + 1
    return dict(bits=len(got), dir={"INPUT": "in", "OUTPUT": "out"}.get(got[0]["dir"], "inout"),
                face=max(votes, key=votes.get) if votes else None)


def pin_table(path):
    """{pin: sorted [(layer, x0, y0, x1, y1)]} of every non-supply pin, exactly as written"""
    out, pin, layer, supply = {}, None, None, False
    for line in Path(path).read_text().splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == "PIN":
            pin, supply = t[1], False
            out[pin] = []
        elif t[0] == "USE" and pin and t[1] in ("POWER", "GROUND"):
            supply = True
        elif t[0] == "LAYER" and pin:
            layer = t[1]
        elif t[0] == "RECT" and pin:
            r = [float(x) for x in t if x.lstrip("-").replace(".", "", 1).isdigit()][-4:]
            out[pin].append((layer, *r))
        elif t[0] == "END" and pin and len(t) > 1 and t[1] == pin:
            if supply:
                out.pop(pin)
            pin = None
        elif t[0] == "OBS":
            pin = None
    return {k: sorted(x) for k, x in out.items()}


def pin_diff(a, b):
    """exact comparison of two pin tables -> {pin: "only_a" | "only_b" | (rects_a, rects_b)}"""
    out = {}
    for k in sorted(set(a) | set(b)):
        if k not in b:
            out[k] = "only_a"
        elif k not in a:
            out[k] = "only_b"
        elif a[k] != b[k]:
            out[k] = (a[k], b[k])
    return out


def plan_pin_diff(table, view):
    """plan pin rows (bus, bit, layer, x, y, ...) of a type against a view pin table: a row matches only if the view
    pin of that name has a rect on the SAME layer containing the point.  -> {pin: reason}"""
    out = {}
    for row in table:
        bus, bit, layer, x, y = row[:5]
        name = f"{bus}[{bit}]" if f"{bus}[{bit}]" in view else (bus if bus in view and not bit else f"{bus}[{bit}]")
        rects = view.get(name)
        if rects is None:
            out[name] = "not in view"
        elif not any(ly == layer and x0 - 1e-6 <= x <= x1 + 1e-6 and y0 - 1e-6 <= y <= y1 + 1e-6
                     for ly, x0, y0, x1, y1 in rects):
            out[name] = f"plan {layer} ({x}, {y}) vs view {rects[:2]}"
    return out
