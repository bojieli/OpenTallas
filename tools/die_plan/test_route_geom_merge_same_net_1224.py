"""MERGE-SAME-NET 1224 (COORD): before judging corners / line ends, touching or overlapping shapes of the SAME net on the SAME layer are one
polygon (pad + patch -> one bar).  Real case bb62c184 / clk_t97 (M2): wire, VIA12 pad, VIA23 pad and a 9 nm patch against the obstruction B[0]."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_geom as G  # noqa: E402

GEO = dict(default=18, corner=31, eol=[("e2e", 25, 20, 31)])
WIRE, V12, V23, PATCH = (156600, 178380, 156690, 178398), (156667, 178380, 156695, 178398), (156595, 178380, 156623, 178398), (156586, 178380, 156595, 178398)
B = [(156451, 178344, 156587, 178362), (155593, 178344, 156263, 178362), (155749, 178380, 156101, 178398)]


def need(A, x, Bs=B, bi=0, geo=GEO):
    y = Bs[bi]
    return G.pair_need_rule(geo, x, y, lambda r, ax, hi: G.edge_len(A, r, ax, hi), lambda r, ax, hi: G.edge_len(Bs, r, ax, hi),
                            lambda r, cx, cy: G.real_corner(A, r, cx, cy), lambda r, cx, cy: G.real_corner(Bs, r, cx, cy))


def test_real_case_pad_plus_patch_is_legal():
    A = [WIRE, V12, V23, PATCH]
    for x in A:
        assert need(A, x) == (18, "default spacing"), x


def test_without_patch_stays_red():
    A = [WIRE, V12, V23]
    assert need(A, V23) == (31, "corner spacing")           # the pad's own end is a real corner, 19.7 nm < 31
    assert G.gap_between(V23, B[0]) < 31


def test_control_corner_inside_stays_red():
    A = [(0, 0, 100, 18)]
    Bs = [(110, 36, 200, 54)]                               # diagonal, both corners real
    assert need(A, A[0], Bs, 0) == (31, "corner spacing")
    assert G.gap_between(A[0], Bs[0]) < 31


def test_two_bar_ends_facing_stay_e2e():
    A, Bs = [(0, 0, 100, 18)], [(118, 0, 200, 18)]
    assert need(A, A[0], Bs, 0) == (31, "end-to-end spacing")


def test_different_net_never_merged():
    # the patch belongs to ANOTHER net: the owner lists differ, so the V23 pad keeps its real corner
    assert need([WIRE, V12, V23], V23) == (31, "corner spacing")
    assert G.real_corner([V23], V23, 156595, 178380) and not G.real_corner([V23, PATCH], V23, 156595, 178380)


def test_gap_of_1nm_never_merged():
    P = (156585 - 8, 178380, 156594, 178398)                # ends 1 nm short of the pad
    assert G.real_corner([V23, P], V23, 156595, 178380)
    assert need([WIRE, V12, V23, P], V23) == (31, "corner spacing")


def test_overlap_merges():
    P = (156586, 178380, 156600, 178398)                    # overlaps the pad
    assert not G.real_corner([V23, P], V23, 156595, 178380)


# --- the same case through G.measure (wiring of the merge into the marker measure) ---
from test_route_bind_exempt_geom import TECH  # noqa: E402
from test_route_bind_ndr_cell_pin_1224 import side  # noqa: E402

TECH_M2 = TECH.replace("CORNERSPACING CONVEXCORNER WIDTH 0.0 SPACING 0.02 ;", "CORNERSPACING CONVEXCORNER WIDTH 0.0 SPACING 0.031 ;")
BOX = "bbox = (156.586, 178.362) - (156.600, 178.380) on Layer M2"
MK = "Metal Spacing | srcs: inst:u_flop net:clk | " + BOX


def measured(pin):
    s = side(pin=[("M2", r) for r in pin], obs=[("M2", B[0])], tech=G.tech(TECH_M2, 1000))
    return G.measure(s, [MK])[MK]


def test_measure_real_case_is_legal_and_without_patch_red():
    ok = measured([WIRE, V12, V23, PATCH])
    assert ok["pairs_ok"] is True and ok["pair_need"] == 18
    red = measured([WIRE, V12, V23])
    assert red["pairs_ok"] is False and red["pair_need"] == 31 and red["need_rule"] == "corner spacing"


def test_measure_other_net_shape_touching_is_not_merged_into_the_pad():
    # the flop's obstruction (another net) touches the pad's left end: it is a touch/short, never part of the net's bar -> no verdict from geometry
    s = side(pin=[("M2", r) for r in (WIRE, V12, V23)], obs=[("M2", B[0]), ("M2", (156586, 178380, 156595, 178398))], tech=G.tech(TECH_M2, 1000))
    r = G.measure(s, [MK])[MK]
    assert "pairs_ok" not in r


# --- COORD follow-up: the join never mixes nets or layers; callables come together ---
import pytest  # noqa: E402


def test_join_helpers_see_one_owner_list_only(monkeypatch):
    """touching shapes of DIFFERENT nets: every list handed to edge_len / real_corner holds one owner's shapes only (merge across nets = red)"""
    seen = []
    e0, c0 = G.edge_len, G.real_corner
    monkeypatch.setattr(G, "edge_len", lambda rects, *a: seen.append(tuple(rects)) or e0(rects, *a))
    monkeypatch.setattr(G, "real_corner", lambda rects, *a: seen.append(tuple(rects)) or c0(rects, *a))
    s = side(pin=[("M2", r) for r in (WIRE, V12, V23)], obs=[("M2", B[0]), ("M2", PATCH)], tech=G.tech(TECH_M2, 1000))
    G.measure(s, [MK])
    assert seen
    pin, obs = {WIRE, V12, V23}, {B[0], PATCH}
    for rects in seen:
        assert set(rects) <= pin or set(rects) <= obs, rects


def test_join_helpers_unit_other_net_extends_nothing():
    # edge_len / real_corner on a single owner's list: the other net's touching patch is simply not in the list
    assert G.edge_len([V23], V23, 1, False) == 28 and G.real_corner([V23], V23, 156595, 178380)


def test_other_layer_shape_never_joins(monkeypatch):
    seen = []
    e0 = G.edge_len
    monkeypatch.setattr(G, "edge_len", lambda rects, *a: seen.append(tuple(rects)) or e0(rects, *a))
    s = side(pin=[("M2", r) for r in (WIRE, V12, V23)] + [("M1", PATCH), ("M3", PATCH)], obs=[("M2", B[0])], tech=G.tech(TECH_M2, 1000))
    r = G.measure(s, [MK])[MK]
    assert r["pairs_ok"] is False and r["pair_need"] == 31          # the M1/M3 "patch" is no patch on M2: stays red
    assert all(PATCH not in rects for rects in seen)


@pytest.mark.parametrize("kw", [dict(ea=len), dict(ea=len, eb=len), dict(ca=bool, cb=bool), dict(ea=len, eb=len, ca=bool)])
def test_partial_callables_fail_loudly(kw):
    with pytest.raises(ValueError):
        G.pair_need_rule(GEO, V23, B[0], **kw)
