"""pin_gap_rules.py: ONE place for the minimum gap between two different-net block pins per layer and direction (nm).

Source: the technology LEF stack13.lef (see LEF_TECH below; 12-23 correction) after asap7.lydrc as measured by TRUTH-RECHECK 12-22: side by side the side
value, tip to tip the tip value, wide wires 72 nm.  Minimum-width M7: 32 nm in x, 40 nm in y.  Used by view_pin_gap.py, pin_gap_repair.py (and #720 pinfix).
Interface (integers = nm unless the name says dbu):
  to_nm(v_dbu, dbu_per_um)            database units -> nm (int, stops if not a whole nm)
  min_gap_nm(layer, axis, table=None) -> int ; axis 'x' (gap measured in x) or 'y'; RuleError for unknown layer / axis / empty table
  pair_gap_nm(a, b, layer, table=None) -> (gap_nm, kind, min_nm) ; a, b = (x0, y0, x1, y1) in nm;
      kind 'gap-in-x' | 'gap-in-y' | 'corner' | 'overlap'; gap is euclidean for a corner, 0 for an overlap
  violates(a, b, layer, table=None) -> bool   (gap < min; the deck-level verdict)
  pair_gap_wide_nm / violates_wide: the rules_wide verdict (72 nm for a wide wire tip to tip too); separate, never used by repairs or guards
"""
# Technology table, read from physical/common_flow/stack13/stack13.lef (the routing technology; 12-23, PIN-GAP, corrected from the
# earlier asap7.lydrc-only values).  Units nm / nm^2.  dir = routing direction; side = min spacing of two wires side by side
# (LEF SPACING; LEF58_SPACING SPACING for M7 is 30 but the plain SPACING 32 is the larger); tip = end-to-end spacing (LEF58_SPACING
# ENDTOEND); corner = LEF58_CORNERSPACING; wide_w/wide_gap = SPACINGTABLE PARALLELRUNLENGTH 0 row: a wire at least wide_w wide needs
# wide_gap to a parallel wire (M4/M5 >= 25 nm, M6/M7 >= 33 nm -> 72 nm); width = min width; area = LEF AREA.
LEF_TECH = {
    "M1": dict(dir="V", width=18, side=18, tip=18, corner=18, wide_w=None, wide_gap=None, area=666),
    "M2": dict(dir="H", width=18, side=18, tip=31, corner=20, wide_w=None, wide_gap=None, area=666),
    "M3": dict(dir="V", width=18, side=18, tip=31, corner=20, wide_w=None, wide_gap=None, area=666),
    "M4": dict(dir="H", width=24, side=24, tip=40, corner=40, wide_w=25, wide_gap=72, area=2000),
    "M5": dict(dir="V", width=24, side=24, tip=40, corner=40, wide_w=25, wide_gap=72, area=2000),
    "M6": dict(dir="H", width=32, side=32, tip=40, corner=40, wide_w=33, wide_gap=72, area=2187.5),
    "M7": dict(dir="V", width=32, side=32, tip=40, corner=40, wide_w=33, wide_gap=72, area=2187.5),
    "M8": dict(dir="H", width=40, side=40, tip=40, corner=40, wide_w=None, wide_gap=None, area=7520),
    "M9": dict(dir="V", width=40, side=40, tip=40, corner=40, wide_w=None, wide_gap=None, area=7520),
}
# (min gap measured in x, min gap measured in y) of a MINIMUM-WIDTH wire: vertical layer = side in x / tip in y, horizontal the reverse.
RULES_NM = {L: ((t["side"], t["tip"]) if t["dir"] == "V" else (t["tip"], t["side"])) for L, t in LEF_TECH.items()}


class RuleError(Exception):
    pass


def to_nm(v, dbu_per_um):
    if not dbu_per_um or dbu_per_um <= 0:
        raise RuleError(f"bad dbu_per_um {dbu_per_um!r}")
    nm = v * 1000.0 / dbu_per_um
    if abs(nm - round(nm)) > 1e-6:
        raise RuleError(f"{v} dbu at {dbu_per_um} dbu/um is not a whole nm")
    return int(round(nm))


def _table(table):
    t = RULES_NM if table is None else table
    if not t:
        raise RuleError("empty rule table")
    return t


def min_gap_nm(layer, axis, table=None):
    t = _table(table)
    if axis not in ("x", "y"):
        raise RuleError(f"axis {axis!r}: need 'x' or 'y'")
    if layer not in t:
        raise RuleError(f"no gap rule for layer {layer!r}")
    r = t[layer]
    r = (r, r) if not isinstance(r, (tuple, list)) else r
    return int(r[0] if axis == "x" else r[1])


def _width(r):
    return min(r[2] - r[0], r[3] - r[1])


def _pair_gap(a, b, layer, table, wide_tip):
    rx, ry = min_gap_nm(layer, "x", table), min_gap_nm(layer, "y", table)
    dx = max(b[0] - a[2], a[0] - b[2])
    dy = max(b[1] - a[3], a[1] - b[3])
    tech = LEF_TECH.get(layer) if table is None else None
    wide = bool(tech and tech["wide_w"] and max(_width(a), _width(b)) >= tech["wide_w"])
    wg = tech["wide_gap"] if wide else None
    if dx < 0 and dy < 0:
        return 0.0, "overlap", max(rx, ry)
    if dy < 0:
        return dx, "gap-in-x", (wg if wide and (wide_tip or tech["dir"] == "V") else rx)
    if dx < 0:
        return dy, "gap-in-y", (wg if wide and (wide_tip or tech["dir"] == "H") else ry)
    if dx == 0 or dy == 0:          # touching along one axis: parallel run length 0 -> the side-by-side rule of that axis
        if dy == 0 and dx > 0:
            return dx, "gap-in-x", (wg if wide and (wide_tip or tech["dir"] == "V") else rx)
        if dx == 0 and dy > 0:
            return dy, "gap-in-y", (wg if wide and (wide_tip or tech["dir"] == "H") else ry)
    g = (dx * dx + dy * dy) ** 0.5
    if tech:
        return g, "corner", tech["corner"]
    return g, "corner", rx if dx >= dy else ry


def pair_gap_nm(a, b, layer, table=None):
    """The DECK-level verdict of a pair (what the repair and the kit guards decide on).  With the default table (table None) the technology is
    applied in full: a pair where either wire is wider than the minimum width (M4/M5 >= 25 nm, M6/M7 >= 33 nm) needs 72 nm SIDE BY SIDE
    (parallel run >= 0), tip to tip stays at the tip value (40 nm), and a true corner pair needs the LEF corner spacing (40 nm on M4-M9).  A
    caller-supplied table is a plain directional (x, y) minimum and gets the old arithmetic."""
    return _pair_gap(a, b, layer, table, False)


def pair_gap_wide_nm(a, b, layer, table=None):
    """The rules_wide verdict (COORD ruling 12-24: PIN-GAP's rules_wide scan decides pin gaps for the count).  Same as pair_gap_nm, except that the
    SPACINGTABLE PARALLELRUNLENGTH 0 row of stack13.lef (wide wire >= 25 / 33 nm: 72 nm to any facing edges) is applied tip to tip as well.
    STRICTER than the deck (stack13.lydrc has no 72 nm rule): it is a separate verdict, never used by the repair or the kit guards."""
    return _pair_gap(a, b, layer, table, True)


def pair_min_xy(a, b, layer, table=None):
    """(min gap in x, min gap in y) that applies to THIS pair: the plain directional minimum, raised to the wide-wire 72 nm on the side-by-side
    axis when either wire is wide (default table only).  The one function view_pin_gap and pinfix use, so a scan and a repair agree."""
    rx, ry = min_gap_nm(layer, "x", table), min_gap_nm(layer, "y", table)
    t = LEF_TECH.get(layer) if table is None else None
    if t and t["wide_w"] and max(_width(a), _width(b)) >= t["wide_w"]:
        if t["dir"] == "V":
            rx = max(rx, t["wide_gap"])
        else:
            ry = max(ry, t["wide_gap"])
    return rx, ry


def max_gap_nm(layer, table=None):
    """largest minimum gap any pair on this layer can need (search window)"""
    t = LEF_TECH.get(layer) if table is None else None
    return max(min_gap_nm(layer, "x", table), min_gap_nm(layer, "y", table), (t or {}).get("wide_gap") or 0)


def violates(a, b, layer, table=None):
    g, _, m = pair_gap_nm(a, b, layer, table)
    return g < m


def violates_wide(a, b, layer, table=None):
    """True when the pair is under the rules_wide minimum (pair_gap_wide_nm): includes every deck violation"""
    g, _, m = pair_gap_wide_nm(a, b, layer, table)
    return g < m


def min_area_nm2(layer):
    if layer not in LEF_TECH:
        raise RuleError(f"no area rule for layer {layer!r}")
    return LEF_TECH[layer]["area"]


def min_width_nm(layer):
    if layer not in LEF_TECH:
        raise RuleError(f"no width rule for layer {layer!r}")
    return LEF_TECH[layer]["width"]


def trim_check(old, new, layer, must_cover=(), same_net_metal=()):
    """Every check a trimmed pin owes (rects (x0, y0, x1, y1) nm).  Returns a list of failure strings; [] = the trim is acceptable.
      inside   the new shape lies inside the old one (a trim never grows a pin)
      width    both sides >= the layer minimum width
      area     area of the new shape plus the same-net metal it still touches (union) >= the layer LEF AREA
      coverage every rect in must_cover (via landings / port pads / contact shapes that were inside the old pin) is still inside the new one"""
    bad = []
    if not (old[0] <= new[0] and old[1] <= new[1] and new[2] <= old[2] and new[3] <= old[3] and new[0] < new[2] and new[1] < new[3]):
        bad.append(f"inside: {tuple(new)} is not inside {tuple(old)}")
        return bad
    mw = min_width_nm(layer)
    if _width(new) < mw:
        bad.append(f"width: {_width(new)} nm < {mw} nm")
    area = _union_area([tuple(new)] + [tuple(r) for r in same_net_metal if _touch(new, r)])
    if area < min_area_nm2(layer):
        bad.append(f"area: {area} nm2 < {min_area_nm2(layer)} nm2")
    for c in must_cover:
        if not (new[0] <= c[0] and new[1] <= c[1] and new[2] >= c[2] and new[3] >= c[3]):
            bad.append(f"coverage: {tuple(c)} no longer inside the trimmed pin {tuple(new)}")
    return bad


def _touch(a, b):
    return max(b[0] - a[2], a[0] - b[2]) <= 0 and max(b[1] - a[3], a[1] - b[3]) <= 0


def _union_area(rects):
    xs = sorted({r[0] for r in rects} | {r[2] for r in rects})
    tot = 0
    for x0, x1 in zip(xs, xs[1:]):
        iv, cur, end = sorted((r[1], r[3]) for r in rects if r[0] <= x0 and r[2] >= x1), 0, None
        for y0, y1 in iv:
            if end is None or y0 > end:
                cur += y1 - y0
                end = y1
            elif y1 > end:
                cur += y1 - end
                end = y1
        tot += cur * (x1 - x0)
    return tot
