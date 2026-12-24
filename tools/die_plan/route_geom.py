#!/usr/bin/env python3
"""route_geom: DEF / LEF text -> placed geometry, used by route_digest.py (SIGNOFF-INTEG A 12-03).  Pure python: the same code
reads OpenROAD's write_def / write_lef output in the sign-off container and the committed fixtures of the unit tests.

  filler rule   which instances added after routing are benign fillers (see benign())
  opens()       signal nets whose terminals are not all joined by wire / via / pin metal
Coordinates are DEF database units.  Anything this reader cannot resolve is reported, never skipped as clean."""
import collections
import math
import re

TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|\S+')
SUPPLY = ("POWER", "GROUND")
ORIENTS = ("N", "S", "W", "E", "FN", "FS", "FW", "FE")


# ---- DEF ------------------------------------------------------------------------------------------------------------
def def_items(lines):
    """-> (section or None, tokens) for every header statement (section None) and every section entry ('- ... ;')"""
    section, buf = None, []
    for line in lines:
        toks = TOKEN.findall(line) if '"' in line else line.split()
        if not toks or toks[0].startswith("#"):
            continue
        if not buf:
            if toks[0] == "END":
                section = None
                continue
            if section is None and (toks[0] in ("PROPERTYDEFINITIONS", "BEGINEXT")
                                    or (len(toks) == 3 and toks[2] == ";" and toks[1].isdigit())):
                section = toks[0]
                continue
        if section == "PROPERTYDEFINITIONS":
            continue
        for t in toks:
            if t == ";":
                if buf:
                    yield section, buf
                buf = []
            else:
                buf.append(t)
    if buf:
        yield section, buf


def options(tokens):
    """split an entry at '+' -> (head tokens, [option tokens])"""
    parts = [[]]
    for t in tokens:
        if t == "+":
            parts.append([])
        else:
            parts[-1].append(t)
    return parts[0], [p for p in parts[1:] if p]


def placement(opts):
    p = next((o for o in opts if o[0] in ("PLACED", "FIXED", "COVER") and len(o) >= 6), None)
    return (int(p[2]), int(p[3]), p[5]) if p else None


def path(tokens):
    """one wiring statement with every '*' coordinate resolved -> token list"""
    out, last, i = [], [None, None], 0
    while i < len(tokens):
        t = tokens[i]
        if t == "RECT" and i + 6 <= len(tokens) and tokens[i + 1] == "(":
            j = tokens.index(")", i + 2)
            out.extend(["RECT"] + tokens[i + 1:j + 1])
            i = j + 1
        elif t == "(":
            j = tokens.index(")", i + 1)
            pt = tokens[i + 1:j]
            for k in (0, 1):
                if pt[k] == "*":
                    pt[k] = last[k]
                last[k] = pt[k]
            out.extend(["("] + pt + [")"])
            i = j + 1
        else:
            out.append(t)
            i += 1
    return out


def net(tokens):
    """a NETS / SPECIALNETS entry -> (name, [terminals], [attribute token lists], [resolved wiring paths])"""
    name, i, terms = tokens[1], 2, []
    while i < len(tokens) and tokens[i] == "(":
        j = tokens.index(")", i + 1)
        terms.append(tuple(tokens[i + 1:j]))
        i = j + 1
    attrs, paths, cur, wiring = [], [], None, False
    while i < len(tokens):
        t = tokens[i]
        if t == "+":
            key = tokens[i + 1]
            if key in ("ROUTED", "FIXED", "COVER", "NOSHIELD"):
                cur, wiring, i = (["NOSHIELD"] if key == "NOSHIELD" else []), True, i + 2
                paths.append(cur)
                continue
            if key == "SHIELD":
                cur, wiring, i = ["SHIELD=" + tokens[i + 2]], True, i + 3
                paths.append(cur)
                continue
            if wiring and key in ("SHAPE", "STYLE", "MASK"):
                cur.extend((key, tokens[i + 2]))
                i += 3
                continue
            wiring = False
            attrs.append([])
            i += 1
            continue
        if wiring:
            if t == "NEW":
                cur = []
                paths.append(cur)
            else:
                cur.append(t)
        elif attrs:
            attrs[-1].append(t)
        else:
            attrs.append([t])
        i += 1
    return name, terms, [a for a in attrs if a], [path(p) for p in paths if p]


def net_use(attrs):
    return next((a[1] for a in attrs if a[0] == "USE" and len(a) > 1), "SIGNAL")


# ---- LEF ------------------------------------------------------------------------------------------------------------
_EOL_RX = re.compile(r"^\s*SPACING\s+([\d.]+)\s+ENDOFLINE\s+([\d.]+)\s+WITHIN\s+([\d.]+)(?:\s+ENDTOEND\s+([\d.]+))?"
                     r"(?:\s+PARALLELEDGE\s+([\d.]+)\s+WITHIN\s+([\d.]+))?\s*$")
_CORNER_RX = re.compile(r"^\s*CORNERSPACING\s+CONVEXCORNER(?:\s+CORNERONLY\s+[\d.]+)?\s+WIDTH\s+[\d.]+\s+SPACING\s+([\d.]+)\s*$")
_KEEPOUT_RX = re.compile(r"^\s*EOLKEEPOUT\s+([\d.]+)\s+EXTENSION\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)(?:\s+CORNERONLY)?\s*$")
_PLAIN_SPACING_RX = re.compile(r"^\s*SPACING\s+([\d.]+)(?:\s+RANGE\s+[\d.]+\s+[\d.]+)?\s*$", re.M)


def geo_rules(name, body, spacing, default, has_table, table_ok, dbu):
    """the default spacing rules of one layer in a form route_bind.exempt can apply to GEOMETRY (EXEMPT-GEOM 12-23, COORD): dict(default, corner,
    eol=[(kind, edge_max, within, need)]) in dbu (floats), or None when any spacing rule of the layer is not read exactly (a SPACINGTABLE, a
    LEF58 spacing statement of another form, an EOL spacing above the default, a corner rule of another form, a SPACING statement with a qualifier
    other than RANGE at or below the default): then the caller keeps the largest value, rule_min.
    kind "e2e" (LEF58_SPACING ENDOFLINE .. ENDTOEND): both facing edges are end edges shorter than edge_max and the offset is within `within`.
    kind "keepout" (LEF58_EOLKEEPOUT eolWidth EXTENSION back side forward): ONE facing edge shorter than eolWidth, the other shape inside the side
    extension; the keepout depth `forward` is the spacing asked (the larger reading of the 18.25 nm tip rule: in doubt the largest value)."""
    if default is None or has_table or not table_ok or "SPACINGTABLE" in body:
        return None
    for m in re.finditer(r"^\s*SPACING\s+[\d.]+\s*([^;]*);", body, re.M):
        if m.group(1).strip():
            q = _PLAIN_SPACING_RX.match("SPACING " + m.group(0).split(None, 1)[1].rstrip(";"))
            if not q or "RANGE" in m.group(0) and float(m.group(0).split()[1]) > default + 1e-9:
                return None             # a qualifier other than RANGE, or a RANGE spacing above the default: not read
    props = re.findall(r"PROPERTY\s+(LEF58_\w+)\s*\"(.*?)\"", body, re.S)
    corner, eol = 0.0, []
    for key, val in props:
        stmts = [x for x in (t.strip() for t in re.sub(r"\s+", " ", val).split(";")) if x]
        if key == "LEF58_SPACING":
            for st in stmts:
                m = _EOL_RX.match(st)
                if not m or float(m.group(1)) > default or m.group(4) is None:
                    return None
                eol.append(("e2e", float(m.group(2)), float(m.group(3)), float(m.group(4))))
        elif key == "LEF58_CORNERSPACING":
            for st in stmts:
                m = _CORNER_RX.match(st)
                if not m:
                    return None
                corner = max(corner, float(m.group(1)))
        elif key == "LEF58_EOLKEEPOUT":
            for st in stmts:
                m = _KEEPOUT_RX.match(st)
                if not m:
                    return None
                eol.append(("keepout", float(m.group(1)), float(m.group(3)), float(m.group(4))))
        elif "SPACING" in key or "EOL" in key:
            return None
    to = lambda v: round(v * dbu, 3)      # noqa: E731
    return dict(default=to(default), corner=to(corner), eol=[(k, to(a), to(b), to(c)) for k, a, b, c in eol])


def edge_pieces(rects, r, axis, hi):
    """MERGED-EDGE 1224 (COORD, sle_fw_v3 cl1cbb7497): the length of the edge of the METAL POLYGON that the facing side of rectangle r belongs to.
    axis 0 = the vertical edge at x = r[2] (hi) or r[0] (not hi), axis 1 = the horizontal edge at y; rects = every rectangle of the same
    owner on the layer (one pin, one instance's obstructions, one net).  Collinear edges of touching rectangles of the owner join; a part of
    the line another rectangle of the owner continues across is not boundary.  The L-shaped M1 pin of a clock buffer (a 18 nm tall bar end
    on a 216 nm tall bar) has ONE edge of 216 nm there, not an 18 nm end-of-line edge."""
    a, b = (1, 3) if axis == 0 else (0, 2)              # the span runs along coordinate a..b
    c = (2 if hi else 0) if axis == 0 else (3 if hi else 1)
    x = r[c]
    lo, up = r[a], r[b]
    line = [q for q in rects if q[c] == x]
    grown = True
    while grown:
        grown = False
        for q in line:
            if q[a] <= up and q[b] >= lo and (q[a] < lo or q[b] > up):
                lo, up, grown = min(lo, q[a]), max(up, q[b]), True
    cut = sorted((q[a], q[b]) for q in rects
                 if q[a] < up and q[b] > lo and (q[c ^ 2] <= x < q[c] if hi else q[c] < x <= q[c ^ 2]))
    # a rectangle that starts on the line (or before it) and ends beyond it, on the outer side, continues the metal across the line
    pieces, at = [], lo
    for s0, e0 in cut:
        if s0 > at:
            pieces.append((at, min(s0, up)))
        at = max(at, e0)
    if at < up:
        pieces.append((at, up))
    return [p for p in pieces if p[0] < r[b] and p[1] > r[a]]


def edge_len(rects, r, axis, hi):
    """length of the merged polygon's edge that r's facing side belongs to (0 = the side is interior to the merged metal, not a boundary)"""
    return max([p[1] - p[0] for p in edge_pieces(rects, r, axis, hi)] or [0])


def real_corner(rects, r, cx, cy):
    """MERGE-SAME-NET 1224 (COORD): rectangle r's corner point (cx, cy) is a corner of the polygon formed by MERGING the touching / overlapping
    rectangles of the same owner (same net, same layer): the merged horizontal edge through it must END at cx.  A pad + patch that form one bar
    have no corner where the pad's own end lies inside the bar."""
    hi = cy == r[3]
    return any(cx in p for p in edge_pieces(rects, r, 1, hi))


def pair_need_rule(geo, a, b, ea=None, eb=None, ca=None, cb=None):
    """the spacing (dbu) the layer's default rules ask between two rectangles a, b of different nets, from their geometry, or None in any doubt
    (touching / overlapping, no rules read).  Default spacing always; corner spacing when the nearest points are two corners (both axes apart);
    the end-to-end value only when the facing edges are both end edges (shorter than ENDOFLINE) and the other end lies inside the WITHIN window; the
    end-of-line keepout depth only when one facing edge is an end edge (narrower than the keepout's eolWidth) and the other shape is inside its side
    extension.  The facing edges are the horizontal ones when the rectangles are apart in y, the vertical ones when apart in x; at a diagonal both
    readings are tried (the larger wins).  Never lower than the default.  MEASURE-1223: pair_need_rule also names the rule that sets the value.
    MERGED-EDGE 1224: ea / eb = edge_len callables (rect, axis, hi) of the two owners: the length of an edge is the length of the merged polygon's
    edge, not of the rectangle alone (None: the rectangle's own side, as before)."""
    if not geo:
        return None, None
    if (ea is None) != (eb is None) or (ca is None) != (cb is None) or (ea is None) != (ca is None):
        raise ValueError("pair_need_rule: ea, eb, ca, cb come together (merged-shape judgement) or not at all (single-rectangle judgement)")
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    if dx == 0 and dy == 0:
        return None, None
    need, rule = geo["default"], "default spacing"
    if dx > 0 and dy > 0:
        # ca / cb = real_corner callables (rect, x, y): the nearest corner of a shape that lies inside the merged same-net metal is no corner
        ax_, ay_ = (a[2] if b[0] >= a[2] else a[0]), (a[3] if b[1] >= a[3] else a[1])
        bx_, by_ = (b[0] if b[0] >= a[2] else b[2]), (b[1] if b[1] >= a[3] else b[3])
        real = (not ca or ca(a, ax_, ay_)) and (not cb or cb(b, bx_, by_))
        if real and geo["corner"] > need:
            need, rule = geo["corner"], "corner spacing"
    views = []                                  # (len_a, len_b, offset) per facing axis
    if dy > 0:
        up = b[1] >= a[3]
        views.append((ea(a, 1, up) if ea else a[2] - a[0], eb(b, 1, not up) if eb else b[2] - b[0], dx))
    if dx > 0:
        right = b[0] >= a[2]
        views.append((ea(a, 0, right) if ea else a[3] - a[1], eb(b, 0, not right) if eb else b[3] - b[1], dy))
    for la, lb, off in views:
        if (ea or eb) and (la == 0 or lb == 0):
            continue                            # 0 = the facing side is interior to the merged metal, not an edge: its boundary is judged in its own pair
        for kind, edge, within, v in geo["eol"]:
            if kind == "e2e" and la < edge and lb < edge and off <= within and v > need:
                need, rule = v, "end-to-end spacing"
            elif kind == "keepout" and (la < edge or lb < edge) and off <= within and v > need:
                need, rule = v, "end-of-line keepout"
    return need, rule


def pair_need(geo, a, b):
    """pair_need_rule()'s value only: the spacing (dbu) the layer's default rules ask between two rectangles, or None in any doubt"""
    return pair_need_rule(geo, a, b)[0]


def tech(text, dbu):
    """tech LEF -> dict(layers={name: dict(type, width, spacing, eol)}, order=[routing names], vias={name: [(layer, rect)]})"""
    layers, order = collections.OrderedDict(), []
    for m in re.finditer(r"^LAYER\s+(\S+)\s*$(.*?)^END\s+\1\s*$", text, re.M | re.S):
        name, body = m.group(1), m.group(2)
        kind = re.search(r"^\s*TYPE\s+(\S+)", body, re.M)
        width = re.search(r"^\s*WIDTH\s+([\d.]+)", body, re.M)
        spacing = [float(x) for x in re.findall(r"^\s*SPACING\s+([\d.]+)", body, re.M)]
        default = spacing[0] if spacing else None                 # the layer's own SPACING statement
        spacing += [float(x) for x in re.findall(r"CORNERSPACING[^;]*?\sSPACING\s+([\d.]+)", body)]
        e2e = [float(x) for x in re.findall(r"\bENDTOEND\s+([\d.]+)", body)]   # LEF58_SPACING end-of-line end-to-end spacing
        table, table_ok = [], True        # SPACINGTABLE / LEF58_SPACINGTABLE of the layer: every spacing value (wide metal, parallel run length)
        for blk in re.findall(r"SPACINGTABLE(.*?);", body, re.S):
            if re.search(r"TWOWIDTHS|INFLUENCE", blk):
                table_ok = False                                  # a form this parser does not read: no exemption on the layer
            for row in re.findall(r"^\s*WIDTH\s+([^\n]*)", blk, re.M):
                table += [float(x) for x in row.split()[1:]]
        eol = [0.0]
        for e in re.findall(r"EOLKEEPOUT\s+[\d.]+\s+EXTENSION\s+([\d.\s]+)", body):
            eol.extend(float(x) for x in e.split()[2:3])
        geo = geo_rules(name, body, spacing, default, bool(table), table_ok, dbu)
        layers[name] = dict(type=kind.group(1) if kind else None, width=int(round(float(width.group(1)) * dbu)) if width else 0,
                            spacing=int(round(max(spacing or [0.0]) * dbu)),
                            default=None if default is None else int(round(default * dbu)), eol=int(round(max(eol) * dbu)),
                            # every default rule of the layer: its SPACING, corner spacing, end-of-line end-to-end spacing and all SPACINGTABLE values
                            rule_min=int(round(max(spacing + e2e + table or [0.0]) * dbu)) if table_ok else None, geo=geo)
        if layers[name]["type"] == "ROUTING":
            order.append(name)
    vias = {}
    for m in re.finditer(r"^VIA\s+(\S+)[^\n]*$(.*?)^END\s+\1\s*$", text, re.M | re.S):
        out, cur = [], None
        for line in m.group(2).splitlines():
            t = line.split()
            if t and t[0] == "LAYER":
                cur = t[1]
            elif t and t[0] == "RECT" and cur:
                v = [x for x in t[1:] if x != ";"][-4:]
                out.append((cur, tuple(int(round(float(x) * dbu)) for x in v)))
        if out:
            vias[m.group(1)] = out
    return dict(layers=layers, order=order, vias=vias)


class Macro:
    def __init__(self, name, body, dbu, vias):
        self.name = name
        size = re.search(r"^\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", body, re.M)
        org = re.search(r"^\s*ORIGIN\s+(-?[\d.]+)\s+(-?[\d.]+)", body, re.M)
        self.w, self.h = (int(round(float(v) * dbu)) for v in (size.groups() if size else ("0", "0")))
        self.org = tuple(int(round(float(v) * dbu)) for v in (org.groups() if org else ("0", "0")))
        self.spacer = bool(re.search(r"^\s*CLASS\s+CORE\s+SPACER\b", body, re.M))
        self.pins, self.use, self.obs, self.unresolved = {}, {}, [], False
        pin, cur, in_obs = None, None, False
        for line in body.splitlines():
            t = line.split()
            if not t:
                continue
            if t[0] == "PIN":
                pin, in_obs = t[1], False
                self.pins[pin], self.use[pin] = [], "SIGNAL"
            elif t[0] == "OBS":
                pin, in_obs = None, True
            elif t[0] == "USE" and pin:
                self.use[pin] = t[1]
            elif t[0] == "LAYER":
                cur = t[1]
            elif t[0] in ("RECT", "POLYGON") and cur and (pin or in_obs):
                v = [x for x in t[1:] if x not in (";", "MASK")]
                v = [float(x) for x in v][-(4 if t[0] == "RECT" else len(v)):]
                xs, ys = v[0::2], v[1::2]
                r = tuple(int(round(a * dbu)) for a in (min(xs), min(ys), max(xs), max(ys)))
                (self.pins[pin] if pin else self.obs).append((cur, r))
            elif t[0] == "VIA" and (pin or in_obs):
                v = [x for x in t[1:] if x != ";"]
                if len(v) >= 3 and v[-1] in vias:
                    x, y = int(round(float(v[-3]) * dbu)), int(round(float(v[-2]) * dbu))
                    (self.pins[pin] if pin else self.obs).extend(
                        (ly, (r[0] + x, r[1] + y, r[2] + x, r[3] + y)) for ly, r in vias[v[-1]])
                else:
                    self.unresolved = True
            elif t[0] == "PATH" and (pin or in_obs):
                self.unresolved = True

    def placed(self, shapes, xy):
        """macro-frame (layer, rect) list of an instance placed at xy = (x, y, orient) -> die-frame list"""
        x, y, o = xy
        w, h, (ox, oy) = self.w, self.h, self.org
        out = []
        for layer, r in shapes:
            a, b = turn(r[0] + ox, r[1] + oy, o, w, h), turn(r[2] + ox, r[3] + oy, o, w, h)
            out.append((layer, (x + min(a[0], b[0]), y + min(a[1], b[1]), x + max(a[0], b[0]), y + max(a[1], b[1]))))
        return out

    def box(self, xy):
        x, y, o = xy
        w, h = (self.h, self.w) if o in ("W", "E", "FW", "FE") else (self.w, self.h)
        return (x, y, x + w, y + h)


def turn(px, py, o, w, h):
    """a point of the w x h macro box under orientation o (lower-left of the oriented box at 0,0)"""
    return {"N": (px, py), "S": (w - px, h - py), "W": (h - py, px), "E": (py, w - px),
            "FN": (w - px, py), "FS": (px, h - py), "FW": (py, px), "FE": (h - py, w - px)}[o]


def macros(text, dbu, vias):
    return {m.group(1): Macro(m.group(1), m.group(2), dbu, vias)
            for m in re.finditer(r"^MACRO\s+(\S+)\s*$(.*?)^END\s+\1\s*$", text, re.M | re.S)}


def macro_texts(text):
    return {m.group(1): m.group(2) for m in re.finditer(r"^MACRO\s+(\S+)\s*$(.*?)^END\s+\1\s*$", text, re.M | re.S)}


# ---- DEF shapes -----------------------------------------------------------------------------------------------------
def def_via(tokens):
    """a DEF VIAS entry -> (name, [(layer, rect)] or None)"""
    head, opts = options(tokens[1:])
    o = {x[0]: x[1:] for x in opts}
    rects = []
    for x in opts:
        if x[0] == "RECT":
            v = [int(t) for t in x[2:] if t not in "()"]
            rects.append((x[1], tuple(v[-4:])))
        elif x[0] == "POLYGON":
            return head[0], None
    if rects:
        return head[0], rects
    try:
        cx, cy = map(int, o["CUTSIZE"][:2])
        bot, cut, top = o["LAYERS"][:3]
        sx, sy = map(int, o["CUTSPACING"][:2])
        ebx, eby, etx, ety = map(int, o["ENCLOSURE"][:4])
        rows, cols = map(int, o.get("ROWCOL", ["1", "1"])[:2])
        gx, gy = map(int, o.get("ORIGIN", ["0", "0"])[:2])
        obx, oby, otx, oty = map(int, o.get("OFFSET", ["0", "0", "0", "0"])[:4])
    except (KeyError, ValueError):
        return head[0], None
    w, h = cols * cx + (cols - 1) * sx, rows * cy + (rows - 1) * sy
    x0, y0 = gx - w // 2, gy - h // 2
    base = (x0, y0, x0 + w, y0 + h)

    def grow(ex, ey, dx, dy):
        return (base[0] - ex + dx, base[1] - ey + dy, base[2] + ex + dx, base[3] + ey + dy)
    return head[0], [(bot, grow(ebx, eby, obx, oby)), (cut, base), (top, grow(etx, ety, otx, oty))]


def ndr_widths(tokens):
    """a NONDEFAULTRULES entry -> (name, {layer: width})"""
    head, opts = options(tokens[1:])
    out = {}
    for o in opts:
        if o[0] == "LAYER" and "WIDTH" in o:
            out[o[1]] = int(o[o.index("WIDTH") + 1])
    return head[0], out


def wire_shapes(p, special, T, vias, ndr, rule):
    """one resolved wiring path -> [(element, [(layer, rect)])]; element = one segment, via or patch.  Raises on the unknown."""
    i = 0
    if p and (p[0] == "NOSHIELD" or p[0].startswith("SHIELD=")):
        i = 1
    layer = p[i]
    i += 1
    width = None
    if special:
        width = int(p[i])
        i += 1
    taper = False
    use_rule = rule
    out, last = [], None
    while i < len(p):
        t = p[i]
        if t in ("TAPER",):
            taper = True
            i += 1
        elif t == "TAPERRULE":
            use_rule = p[i + 1]
            i += 2
        elif t in ("SHAPE", "STYLE", "MASK"):
            i += 2
        elif t == "VIRTUAL":
            j = p.index(")", i)
            last = (int(p[i + 2]), int(p[i + 3]), None)
            i = j + 1
        elif t == "(":
            j = p.index(")", i)
            v = p[i + 1:j]
            pt = (int(v[0]), int(v[1]), int(v[2]) if len(v) > 2 else None)
            if last is not None:
                w = width
                if w is None:
                    w = (None if taper else ndr.get(use_rule, {}).get(layer)) or T["layers"][layer]["width"]
                half = w // 2
                dflt = 0 if special else half
                e0, e1 = (dflt if last[2] is None else last[2]), (dflt if pt[2] is None else pt[2])
                if last[1] == pt[1]:
                    (a, ea), (b, eb) = sorted([(last[0], e0), (pt[0], e1)])
                    out.append(("wire", [(layer, (a - ea, pt[1] - half, b + eb, pt[1] + half))]))
                elif last[0] == pt[0]:
                    (a, ea), (b, eb) = sorted([(last[1], e0), (pt[1], e1)])
                    out.append(("wire", [(layer, (pt[0] - half, a - ea, pt[0] + half, b + eb))]))
                else:
                    raise ValueError("non-orthogonal wire")
            last = pt
            i = j + 1
        elif t == "RECT":
            j = p.index(")", i)
            d = [int(v) for v in p[i + 2:j]]
            out.append(("patch", [(layer, (last[0] + d[0], last[1] + d[1], last[0] + d[2], last[1] + d[3]))]))
            i = j + 1
        else:
            if t not in vias or last is None:
                raise ValueError("unknown wiring token %s" % t)
            i += 1
            o = "N"
            if i < len(p) and p[i] in ORIENTS:
                o = p[i]
                i += 1
            at = [(last[0], last[1])]
            if i < len(p) and p[i] == "DO":
                nx, ny, sx, sy = int(p[i + 1]), int(p[i + 3]), int(p[i + 5]), int(p[i + 6])
                at = [(last[0] + a * sx, last[1] + b * sy) for a in range(nx) for b in range(ny)]
                i += 7
            for x, y in at:
                rs = []
                for ly, r in vias[t]:
                    a, b = turn(r[0], r[1], o, 0, 0), turn(r[2], r[3], o, 0, 0)
                    rs.append((ly, (x + min(a[0], b[0]), y + min(a[1], b[1]), x + max(a[0], b[0]), y + max(a[1], b[1]))))
                out.append(("via", rs))
            metal = [ly for ly, _ in vias[t] if T["layers"].get(ly, {}).get("type") == "ROUTING"]
            if layer in metal and len(metal) == 2:
                layer = metal[1 - metal.index(layer)]
    return out


def pin_shapes(tokens, vias):
    """a DEF PINS entry -> (pin name, net name, use, [(layer, rect)])"""
    head, opts = options(tokens[1:])
    name, netname, use = head[0], head[0], "SIGNAL"
    ports = [[]]
    for o in opts:
        if o[0] == "NET":
            netname = o[1]
        elif o[0] == "USE":
            use = o[1]
        elif o[0] == "PORT":
            ports.append([])
        else:
            ports[-1].append(o)
    out = []
    for port in ports:
        xy = placement(port)
        if not xy:
            continue
        for o in port:
            if o[0] == "LAYER":
                v = [int(t) for t in o[2:] if re.fullmatch(r"-?\d+", t)][-4:]
                a, b = turn(v[0], v[1], xy[2], 0, 0), turn(v[2], v[3], xy[2], 0, 0)
                out.append((o[1], (xy[0] + min(a[0], b[0]), xy[1] + min(a[1], b[1]), xy[0] + max(a[0], b[0]), xy[1] + max(a[1], b[1]))))
            elif o[0] == "VIA":
                v = [t for t in o[1:] if t not in "()"]
                x, y = int(v[1]), int(v[2])
                out.extend((ly, (xy[0] + x + r[0], xy[1] + y + r[1], xy[0] + x + r[2], xy[1] + y + r[3])) for ly, r in vias[v[0]])
    return name, netname, use, out


# ---- geometry --------------------------------------------------------------------------------------------------------
def overlap(a, b):
    """positive-area intersection"""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def touch(a, b):
    return a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]


def too_close(f, o, spacing, eol, vertical_ends=True):
    """does obstacle o come closer to filler rectangle f than the layer allows: touching, a gap below the spacing, or inside the
    end-of-line keepout ahead of the filler shape's short edges"""
    dx = max(o[0] - f[2], f[0] - o[2], 0)
    dy = max(o[1] - f[3], f[1] - o[3], 0)
    if (dx == 0 and dy == 0) or dx * dx + dy * dy < spacing * spacing:
        return True
    if eol:
        if f[2] - f[0] >= f[3] - f[1]:                       # horizontal shape: ends are its left and right edges
            return overlap(o, (f[2], f[1], f[2] + eol, f[3])) or overlap(o, (f[0] - eol, f[1], f[0], f[3]))
        return overlap(o, (f[0], f[3], f[2], f[3] + eol)) or overlap(o, (f[0], f[1] - eol, f[2], f[1]))
    return False


class Grid:
    def __init__(self, cell=1080):
        self.cell, self.g = cell, collections.defaultdict(list)

    def keys(self, r, m=0):
        c = self.cell
        for i in range((r[0] - m) // c, (r[2] + m) // c + 1):
            for j in range((r[1] - m) // c, (r[3] + m) // c + 1):
                yield i, j

    def add(self, r, item):
        for k in self.keys(r):
            self.g[k].append(item)

    def near(self, r, m=0):
        seen = set()
        for k in self.keys(r, m):
            for it in self.g.get(k, ()):
                if id(it) not in seen:
                    seen.add(id(it))
                    yield it


class Fillers:
    """the filler rule.  An instance that exists only in the final database is benign when ALL hold: its master is CLASS CORE
    SPACER with supply pins only and no routing / cut shape above the lowest routing layer; it stands on a site of a ROW with that
    row's orientation; it overlaps no other instance; and its lowest-layer shapes keep the layer's spacing and end-of-line room to
    every signal pin and obstruction of other instances, block pins, signal wires (regular and special, vias and patches) and
    shapes of the opposite supply.  No signal net may name it."""

    def __init__(self, T, lib, rows):
        self.T, self.lib, self.rows = T, lib, collections.defaultdict(list)
        for x, y, o, nx, step in rows:
            self.rows[y].append((x, o, nx, step))
        self.low = T["order"][0] if T["order"] else None
        info = T["layers"].get(self.low, {})
        self.spacing, self.eol = info.get("spacing", 0), info.get("eol", 0)
        self.margin = max(self.spacing, self.eol)
        self.cand, self.bad, self.grid = {}, {}, Grid()

    def reject(self, name, why):
        self.bad.setdefault(name, why)

    def shapes(self, m, xy):
        """[(kind P/G/O, rect)] on the lowest layer, or None when the master cannot be a benign filler"""
        if not (m and m.spacer and not m.unresolved and m.w and xy[2] in ORIENTS):
            return None
        if any(u not in SUPPLY for u in m.use.values()):
            return None
        out = []
        for pin, shapes in list(m.pins.items()) + [(None, m.obs)]:
            for layer, r in m.placed(shapes, xy):
                kind = self.T["layers"].get(layer, {}).get("type")
                if kind == "CUT" or (kind == "ROUTING" and layer != self.low) or kind is None:
                    return None
                if layer == self.low:
                    out.append(("O" if pin is None else m.use[pin][0], r))   # "O": filler obstruction metal, clear of all
        return out

    def on_row(self, m, xy):
        for x, o, nx, step in self.rows.get(xy[1], ()):
            if o == xy[2] and step > 0 and x <= xy[0] and (xy[0] - x) % step == 0 and xy[0] + m.w <= x + nx * step:
                return True
        return False

    def add(self, name, master, xy):
        m = self.lib.get(master)
        s = self.shapes(m, xy) if xy else None
        if s is None:
            self.reject(name, "not a supply-only core spacer on the lowest layer")
            return
        if not self.on_row(m, xy):
            self.reject(name, "off the row sites / row orientation")
            return
        box = m.box(xy)
        for other in self.grid.near(box):
            if overlap(box, other[1]):
                self.reject(name, "overlaps filler %s" % other[0])
                return
        c = (name, box, s)
        self.cand[name] = c
        self.grid.add(box, c)

    def instance(self, name, master, xy):
        """an instance that is not an added filler"""
        m = self.lib.get(master)
        if not (m and xy):
            return
        box = m.box(xy)
        near = [c for c in self.grid.near(box, self.margin + 2 * self.spacing) if touch(c[1], (
            box[0] - self.margin, box[1] - self.margin, box[2] + self.margin, box[3] + self.margin))]
        if not near:
            return
        for c in near:
            if overlap(box, c[1]):
                self.reject(c[0], "overlaps instance %s" % name)
        for pin, shapes in list(m.pins.items()) + [(None, m.obs)]:
            kind = "S" if pin is None or m.use[pin] not in SUPPLY else m.use[pin][0]
            for layer, r in m.placed(shapes, xy):
                if layer == self.low:
                    self.obstacle(kind, r, "instance %s" % name, near)

    def obstacle(self, kind, r, what, near=None):
        """lowest-layer metal of kind S (signal / obstruction), P or G"""
        for c in near if near is not None else self.grid.near(r, self.margin + self.spacing):
            if any(k != kind and too_close(f, r, self.spacing, self.eol) for k, f in c[2]):
                self.reject(c[0], "too close to " + what)

    def benign(self):
        return set(self.cand) - set(self.bad)


# ---- connectivity ---------------------------------------------------------------------------------------------------
def connected(elements):
    """elements = [[(layer, rect)]]: -> component id of each element (shapes touching on one layer join their elements)"""
    parent = list(range(len(elements)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    by_layer = collections.defaultdict(list)
    for i, el in enumerate(elements):
        for layer, r in el:
            by_layer[layer].append((r, i))
    for rects in by_layer.values():
        rects.sort()
        active = []
        for r, i in rects:
            active = [(a, j) for a, j in active if a[2] >= r[0]]
            for a, j in active:
                if a[1] <= r[3] and r[1] <= a[3]:
                    parent[find(i)] = find(j)
            active.append((r, i))
    return [find(i) for i in range(len(elements))]


def open_terms(terms, wires):
    """terms = [(label, [(layer, rect)])] of one net, wires = [[(layer, rect)]] -> labels not joined to the first terminal"""
    comp = connected([s for _, s in terms] + wires)
    return [terms[i][0] for i in range(1, len(terms)) if comp[i] != comp[0]]


# ---- router markers measured on the database's own geometry (legacy exemption, route_bind.exempt) -------------------------
WINDOW = 600      # nm around a marker box that is read
MARKER = re.compile(r"^(.*?) \| srcs: (.*?) \| bbox = \(\s*([-\d.]+), ([-\d.]+)\s*\) - \(\s*([-\d.]+), ([-\d.]+)\s*\) on Layer (\S+)")


def plain(name):
    return name.replace("\\", "")


def parse_marker(marker, dbu=1000):
    """one-line marker -> dict(type, layer, box, srcs=[(kind, name)]) or None"""
    m = MARKER.match(marker)
    if not m:
        return None
    srcs = [tuple(s.split(":", 1)) for s in m.group(2).split() if ":" in s]
    box = tuple(int(round(float(m.group(i)) * dbu)) for i in (3, 4, 5, 6))
    return dict(type=m.group(1).strip(), layer=m.group(7), box=box, srcs=[(k, plain(n)) for k, n in srcs])


def gap_between(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0)
    dy = max(b[1] - a[3], a[1] - b[3], 0)
    return (dx * dx + dy * dy) ** 0.5


def covered(box, rects):
    """is the area `box` inside the union of rects"""
    x0, y0, x1, y1 = box
    rs = [r for r in rects if r[0] < x1 and x0 < r[2] and r[1] < y1 and y0 < r[3]]
    xs = sorted({x0, x1} | {v for r in rs for v in (r[0], r[2]) if x0 < v < x1})
    ys = sorted({y0, y1} | {v for r in rs for v in (r[1], r[3]) if y0 < v < y1})
    return all(any(r[0] <= (a + b) / 2 <= r[2] and r[1] <= (c + d) / 2 <= r[3] for r in rs)
               for a, b in zip(xs, xs[1:]) for c, d in zip(ys, ys[1:]))


def notch_clear(box, rects, spacing):
    """one net's own metal at a marker box: True when the net has metal there and no gap between its shapes (across x or across y,
    anywhere in the box) is narrower than `spacing`, and no two of its shapes face each other corner to corner closer than that
    across room at the box that its metal does not fill, i.e. there is no same-net notch or slot below the default spacing"""
    x0, y0, x1, y1 = box
    wx0, wy0, wx1, wy1 = x0 - spacing, y0 - spacing, x1 + spacing, y1 + spacing
    rs = [r for r in rects if r[0] < wx1 and wx0 < r[2] and r[1] < wy1 and wy0 < r[3]]
    if not any(r[0] <= x1 and x0 <= r[2] and r[1] <= y1 and y0 <= r[3] for r in rs):
        return False
    for i, p in enumerate(rs):                              # corner to corner
        for q in rs[i + 1:]:
            dx, dy = max(q[0] - p[2], p[0] - q[2]), max(q[1] - p[3], p[1] - q[3])
            if dx > 0 and dy > 0 and dx * dx + dy * dy < spacing * spacing:
                g = (min(p[2], q[2]), min(p[3], q[3]), max(p[0], q[0]), max(p[1], q[1]))
                if g[0] <= x1 and x0 <= g[2] and g[1] <= y1 and y0 <= g[3] and not covered(g, rs):
                    return False
    for a in (0, 1):                                       # a = the axis the gap is measured along
        b = 1 - a
        lo, hi = (x0, y0)[a], (x1, y1)[a]
        edges = sorted({(y0, x0)[a], (y1, x1)[a]} | {v for r in rs for v in (r[b], r[b + 2]) if (y0, x0)[a] < v < (y1, x1)[a]})
        for c in [(p + q) / 2 for p, q in zip(edges, edges[1:])] or edges[:1]:
            spans = sorted((r[a], r[a + 2]) for r in rs if r[b] <= c <= r[b + 2])
            end = None
            for s, e in spans:
                if end is not None and s > end and s - end < spacing and s >= lo and end <= hi:
                    return False
                end = e if end is None else max(end, e)
    return True


def measure(side, markers):
    """-> {marker text: dict(spacing, gap | notch_clear, shapes, inst_on_net)}; a marker that cannot be read is absent"""
    T, lib = side.T, side.lib
    todo = {}
    for text in markers:
        m = parse_marker(text, side.dbu)
        if m and m["layer"] in T["layers"] and 1 <= len(m["srcs"]) <= 2:
            b = m["box"]
            m["win"] = (b[0] - WINDOW, b[1] - WINDOW, b[2] + WINDOW, b[3] + WINDOW)
            todo[text] = m
    if not todo:
        return {}
    nets = {n for m in todo.values() for k, n in m["srcs"] if k == "net"}
    insts = {n for m in todo.values() for k, n in m["srcs"] if k == "inst"}
    grid = Grid(4000)
    for t, m in todo.items():
        grid.add(m["win"], (t, m))
    shapes = collections.defaultdict(list)               # (marker, source index) -> rects on the marker layer
    comps, uses, terms_of, vias, ndr = {}, {}, collections.defaultdict(set), dict(T["vias"]), {}
    inst_pin_net = {}
    near_supply = []                                     # (master, xy) of instances close to a marker that names a supply net

    kind_of = {}                                         # (marker, source index, rect) -> where the shape comes from (MERGED-EDGE 1224)

    def give(src, layer, rect, kind="wire"):
        for t, m in grid.near(rect):
            if m["layer"] == layer and touch(rect, m["win"]):
                for i, s in enumerate(m["srcs"]):
                    if s == src:
                        shapes[t, i].append(rect)
                        kind_of.setdefault((t, i, rect), kind)
    need_terms = set()
    for section, tok in def_items(side.source()):
        if section in ("NETS", "SPECIALNETS"):
            name, terms, attrs, _ = net(tok)
            n = plain(name)
            if n in nets:
                uses[n] = net_use(attrs)
                for t in terms:
                    if len(t) >= 2 and t[0] != "*":
                        terms_of[n].add((plain(t[0]), plain(t[1])))
                        need_terms.add(plain(t[0]))
            for t in terms:
                if len(t) >= 2 and plain(t[0]) in insts:
                    inst_pin_net[plain(t[0]), plain(t[1])] = n
    for section, tok in def_items(side.source()):
        if section == "COMPONENTS":
            name = plain(tok[1])
            _, opts = options(tok[3:])
            xy = placement(opts)
            if xy is None or tok[2] not in lib:
                continue
            if name in insts or name in need_terms:
                comps[name] = (tok[2], xy)
            box = lib[tok[2]].box(xy)
            for _t, m in grid.near(box, 40):
                if touch(box, m["win"]) and any(k == "net" and uses.get(n) in SUPPLY for k, n in m["srcs"]):
                    near_supply.append((tok[2], xy))
                    break
        elif section == "VIAS":
            n, rs = def_via(tok)
            if rs:
                vias[n] = rs
        elif section == "NONDEFAULTRULES":
            n, w = ndr_widths(tok)
            ndr[n] = w
        elif section == "PINS":
            name, netname, _, rects = pin_shapes(tok, vias)
            if plain(netname) in nets:
                for layer, r in rects:
                    give(("net", plain(netname)), layer, r, "die pin")
        elif section in ("NETS", "SPECIALNETS"):
            name, _, attrs, paths = net(tok)
            n = plain(name)
            if n not in nets:
                continue
            rule = next((a[1] for a in attrs if a[0] == "NONDEFAULTRULE"), None)
            for p in paths:
                for _, rs in wire_shapes(p, section == "SPECIALNETS", T, vias, ndr, rule):
                    for layer, r in rs:
                        give(("net", n), layer, r)
    for n, ts in terms_of.items():
        for inst, pin in ts:
            if inst in comps:
                master, xy = comps[inst]
                for layer, r in lib[master].placed(lib[master].pins.get(pin, []), xy):
                    give(("net", n), layer, r, "cell pin")
    for master, xy in near_supply:
        mac = lib[master]
        for pin, use in mac.use.items():
            if use in SUPPLY:
                for layer, r in mac.placed(mac.pins[pin], xy):
                    for n, u in uses.items():
                        if u == use:
                            give(("net", n), layer, r, "cell pin")
    for text, m in todo.items():
        for i, (kind, name) in enumerate(m["srcs"]):
            if kind == "inst" and name in comps:
                master, xy = comps[name]
                mac = lib[master]
                own = {s for k, s in m["srcs"] if k == "net"}
                for pin, rects in list(mac.pins.items()) + [(None, mac.obs)]:
                    if pin is not None and inst_pin_net.get((name, pin)) in own:
                        continue
                    for layer, r in mac.placed(rects, xy):
                        if layer == m["layer"] and touch(r, m["win"]):
                            shapes[text, i].append(r)
                            kind_of.setdefault((text, i, r), "cell pin" if pin is not None else "cell obstruction")
    out = {}
    for text, m in todo.items():
        srcs = m["srcs"]
        rec = dict(spacing=T["layers"][m["layer"]]["default"], shapes=[len(shapes[text, i]) for i in range(len(srcs))],
                   inst_on_net=all(any(inst == s[1] for k, n in srcs if k == "net" for inst, _ in terms_of.get(n, ()))
                                   for s in srcs if s[0] == "inst"))
        if any(k == "inst" and (n_ not in comps or lib[comps[n_][0]].unresolved) for k, n_ in srcs):
            rec["unread"] = True        # an instance whose library cell has shapes this reader does not resolve (PATH, unknown VIA): route_bind.exempt refuses
        if m["layer"] not in ("M1", "M2"):
            rec["rule_min"] = T["layers"][m["layer"]]["rule_min"]       # route_bind.exempt above M2 needs it (a missing value = no exemption)
        if len(srcs) == 2:
            a, b = shapes[text, 0], shapes[text, 1]
            rec["gap"] = round(min(gap_between(x, y) for x in a for y in b), 1) if a and b else None
            geo = T["layers"][m["layer"]].get("geo")
            if a and b and geo:
                # EXEMPT-GEOM 12-23: the requirement from the rules the GEOMETRY triggers, per pair of shapes (route_geom.pair_need).  pairs_ok = every
                # pair closer than the layer's largest default rule meets its own requirement; a touching pair or one the rules cannot be read for = absent.
                thr = max([geo["default"], geo["corner"]] + [e[3] for e in geo["eol"]])
                needs, bad, rules, close = [], False, {}, []
                ea = lambda r, ax, hi: edge_len(a, r, ax, hi)           # noqa: E731 - MERGED-EDGE 1224: edges of the merged polygons
                eb = lambda r, ax, hi: edge_len(b, r, ax, hi)           # noqa: E731
                ca = lambda r, cx, cy: real_corner(a, r, cx, cy)         # noqa: E731 - MERGE-SAME-NET 1224
                cb = lambda r, cx, cy: real_corner(b, r, cx, cy)         # noqa: E731
                for x in a:
                    for y in b:
                        d = gap_between(x, y)
                        if d < thr:
                            need, why = pair_need_rule(geo, x, y, ea, eb, ca, cb)
                            bad = bad or need is None
                            needs.append((d, need))
                            rules[need] = why
                            close.append((d, x, y))
                if not bad:
                    rec["pair_need"] = max([n_ for _, n_ in needs] or [geo["default"]])
                    rec["pairs_ok"] = all(d_ >= n_ for d_, n_ in needs)
                    rec["need_rule"] = rules.get(rec["pair_need"], "default spacing")      # MEASURE-1223: the rule that sets pair_need
                if close:
                    d0, x0, y0 = min(close)                                              # the nearest pair, with where each shape comes from
                    rec["nearest"] = dict(gap=round(d0, 1), a=list(x0), b=list(y0), kind_a=kind_of.get((text, 0, x0)), kind_b=kind_of.get((text, 1, y0)))
                    rec["pair_kinds"] = [sorted({kind_of.get((text, i, p)) or "?" for _, x_, y_ in close for p in (x_ if i == 0 else y_,)})
                                         for i in (0, 1)]
        else:
            rec["notch_clear"] = rec["spacing"] is not None and notch_clear(m["box"], shapes[text, 0], rec["spacing"])
        out[text] = rec
    return out
