"""pin_gap_rules.py: ONE place for the minimum gap between two different-net block pins per layer and direction (nm).

Source: asap7.lydrc as measured by TRUTH-RECHECK 12-22 (hub lanes/evidence/TRUTH-RECHECK/M7-PIN): side by side in x the x value,
tip to tip in y the y value.  M7 32 nm in x, 40 nm in y.  Used by view_pin_gap.py, pin_gap_repair.py (and #720 pinfix).
Interface (integers = nm unless the name says dbu):
  to_nm(v_dbu, dbu_per_um)            database units -> nm (int, stops if not a whole nm)
  min_gap_nm(layer, axis, table=None) -> int ; axis 'x' (gap measured in x) or 'y'; RuleError for unknown layer / axis / empty table
  pair_gap_nm(a, b, layer, table=None) -> (gap_nm, kind, min_nm) ; a, b = (x0, y0, x1, y1) in nm;
      kind 'gap-in-x' | 'gap-in-y' | 'corner' | 'overlap'; gap is euclidean for a corner, 0 for an overlap
  violates(a, b, layer, table=None) -> bool   (gap < min)
"""
RULES_NM = {"M1": (18, 18), "M2": (18, 18), "M3": (18, 18), "M4": (40, 24), "M5": (24, 40), "M6": (40, 32), "M7": (32, 40),
            "M8": (40, 40), "M9": (40, 40)}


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


def pair_gap_nm(a, b, layer, table=None):
    rx, ry = min_gap_nm(layer, "x", table), min_gap_nm(layer, "y", table)
    dx = max(b[0] - a[2], a[0] - b[2])
    dy = max(b[1] - a[3], a[1] - b[3])
    if dx < 0 and dy < 0:
        return 0.0, "overlap", max(rx, ry)
    if dy < 0:
        return dx, "gap-in-x", rx
    if dx < 0:
        return dy, "gap-in-y", ry
    return (dx * dx + dy * dy) ** 0.5, "corner", rx if dx >= dy else ry


def violates(a, b, layer, table=None):
    g, _, m = pair_gap_nm(a, b, layer, table)
    return g < m
