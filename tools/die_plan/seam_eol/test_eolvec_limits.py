"""Boundary / rule-value tests for eolvec (each one fails if the named single-line mutation is made).
Rule values are the drt db values (nm) of the LEF EOLKEEPOUT lines; see README."""
import pytest
pytest.importorskip("shapely")
import eolvec


def hits(shapes, L, marker):
    return [h for r in eolvec.analyse(shapes, L, marker) for h in r["inside"]]


def wire_tip(L, h):
    """horizontal wire of height h whose right tip is the edge x=0, y 0..h (net 'a')"""
    return ("a", "wire", -600, 0, 0, h)


def lateral(L, h, y, x=10):
    """foreign wire (net b) whose top-left corner is (x, y) below the tip (lateral offset -y below y=0)"""
    return ("b", "wire", x, y - 30, x + 600, y)


# ---- side extension per layer: corner at lateral distance side-1 is red, at side is legal (boundary)
@pytest.mark.parametrize("L,h,side", [("M2", 18, 13), ("M3", 18, 13), ("M4", 24, 24), ("M5", 24, 24), ("M6", 32, 32), ("M7", 32, 32)])
def test_side_extension(L, h, side):
    m = (0, 0, 0, h)
    assert hits([wire_tip(L, h), lateral(L, h, -(side - 1))], L, m), "%s: lateral %d < side must be red" % (L, side - 1)
    assert not hits([wire_tip(L, h), lateral(L, h, -side)], L, m), "%s: lateral %d = side is boundary, legal" % (L, side)
    assert hits([wire_tip(L, h), lateral(L, h, -(side - 2))], L, m), "%s: lateral %d is also red" % (L, side - 2)


# ---- forward extension: facing tip at fwd-1 red, at fwd legal; M1 fwd 31 (eolW 18)
@pytest.mark.parametrize("L,h,fwd", [("M1", 17, 31), ("M2", 18, 31), ("M5", 24, 48), ("M7", 32, 48)])
def test_forward_extension(L, h, fwd):
    m = (0, 0, 0, h)
    far = lambda x: ("b", "wire", x, 5 if L == "M1" else 2, x + 600, h + 5)   # corner (x, 5/2) is inside the lateral range
    assert hits([wire_tip(L, h), far(fwd - 1)], L, m)
    assert not hits([wire_tip(L, h), far(fwd)], L, m)


# ---- EOL width: an end edge of exactly eolw nm is NOT an end-of-line edge; eolw-1 is
@pytest.mark.parametrize("L,eolw", [("M2", 25), ("M4", 25), ("M6", 50), ("M7", 50), ("M1", 18)])
def test_eol_width_boundary(L, eolw):
    f = lambda h: [wire_tip(L, h), ("b", "wire", 10, 5, 610, 400)]   # tall: b has no EOL edge of its own
    assert hits(f(eolw - 1), L, (0, 0, 0, eolw - 1)), "%s edge %d < eolw is EOL" % (L, eolw - 1)
    assert not hits(f(eolw), L, (0, 0, 0, eolw)), "%s edge %d == eolw is not EOL" % (L, eolw)


# ---- the clk_t97 place (M2): lateral 12 and 13 differ only if side is 13 (db) and not 12
def test_m2_side_is_13_not_12():
    A = [("a", "wire", -600, 0, 0, 18)]
    red = A + [("b", "wire", 14, -30, 600, -12)]       # corner y=-12: strictly inside side 13
    legal = A + [("b", "wire", 14, -31, 600, -13)]     # corner y=-13: on the boundary
    assert hits(red, "M2", (0, 0, 0, 18)) and not hits(legal, "M2", (0, 0, 0, 18))


# ---- both end corners of the edge must be convex: a concave corner at EITHER end means it is not an EOL edge
def _tip_edge_hits(shapes):
    return [r for r in eolvec.analyse(shapes, "M4", (0, 0, 0, 24)) if r["edge"][0][0] == 0 and r["edge"][1][0] == 0
            and sorted((r["edge"][0][1], r["edge"][1][1])) == [0, 24] and r["inside"]]


def test_far_corner_convexity():
    a = ("a", "wire", -600, 0, 0, 24)
    step = ("a", "wire", -50, 24, 300, 48)              # same net: merges, upper end corner (0,24) becomes concave
    foreign = ("b", "wire", 14, -10, 614, 10)           # corner (14,-10) inside the box of a 24-nm tip
    assert hits([a, foreign], "M4", (0, 0, 0, 24))
    assert not _tip_edge_hits([a, step, foreign])


def test_near_corner_convexity():
    a = ("a", "wire", -600, 0, 0, 24)
    step = ("a", "wire", -50, -24, 300, 0)              # merges below: lower end corner (0,0) becomes concave
    foreign = ("b", "wire", 14, 5, 614, 405)            # corner (14,5) inside the box, no overlap with the step
    assert hits([a, foreign], "M4", (0, 0, 0, 24))
    assert not _tip_edge_hits([a, step, foreign])


# ---- vertices of a foreign polygon's hole count (ring built so that only the hole corners lie inside the keep-out box)
def test_foreign_hole_vertex():
    a = ("a", "wire", -600, 0, 0, 24)
    ring = [("b", "wire", 1, -300, 10, 300), ("b", "wire", 200, -300, 600, 300), ("b", "wire", 10, 10, 200, 300), ("b", "wire", 10, -300, 200, -10)]
    assert hits([a] + ring, "M4", (0, 0, 0, 24)), "hole vertices (10,-10),(10,10) are strictly inside the keep-out box"


# ---- marker pad: an edge up to 130 nm outside the marker window is still reported, 200 nm is not
def test_marker_pad():
    a = [("a", "wire", -600, 0, 0, 24)]
    assert len(eolvec.analyse(a, "M4", (0, 84, 0, 104))) == 1
    assert len(eolvec.analyse(a, "M4", (0, 400, 0, 420))) == 0


# ---- obstructions (net '-') are other pins whose vertices count, but their own edges are never judged
def test_obstruction_pins():
    a = ("a", "wire", -600, 0, 0, 18)
    assert hits([a, ("-", "obs", 14, -100, 300, 5)], "M2", (0, 0, 0, 18)), "obstruction corner (14,5) is inside the box"
    tall = ("b", "wire", 14, -300, 600, 300)                       # no EOL edge of its own
    assert eolvec.analyse([tall, ("-", "obs", -600, 0, 0, 18)], "M2", (0, 0, 0, 18)) == []


# ---- zero-area shapes are ignored
def test_zero_area_ignored():
    a = ("a", "wire", -600, 0, 0, 24)
    assert not hits([a, ("b", "wire", 14, -10, 14, 10)], "M4", (0, 0, 0, 24))
