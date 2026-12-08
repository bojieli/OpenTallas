"""softcs_spread: a packed column is found and stretched away from the pin-face macro; a sparse set is left alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import softcs_spread as S


def _column(x0=1100.0, nx=30, ny=300):
    return [(x0 + 0.3 * i, 500 + 0.27 * j) for i in range(nx) for j in range(ny)]


def test_pile_found_and_spread_west():
    seats = _column()
    p = S.piles(seats)
    assert len(p) == 1 and p[0][4] == len(seats)
    macros = [(1160.0, 480.0, 1270.0, 600.0), (700.0, 480.0, 900.0, 600.0)]
    side, free = S.room(p[0], macros, 1500.0)
    assert side == -1 and free > 150
    f, move = S.mapping(p[0], side, free, 2.5)
    assert f == 2.5
    after = [(move(x), y) for x, y in seats]
    assert max(x for x, _ in after) <= p[0][1] + 1e-6 and min(x for x, _ in after) < p[0][0] - 10
    assert abs(((move(1100.0) - 1100.0) / S.SITE) % 1) < 1e-6 or abs(((move(1100.0) - 1100.0) / S.SITE) % 1 - 1) < 1e-6


def test_sparse_left_alone():
    assert S.piles([(10.0 * i, 10.0 * i) for i in range(100)]) == []


def _kit(tmp_path, macro_xy, band=None, bays=False):
    """KNOWN-BAD shape of 12-08: a dense column plus a thin tail of seats at another y, beside a macro the first version did not see"""
    k = tmp_path / "ot_x"
    (k / "macros").mkdir(parents=True)
    (k / "macros" / "v.lef").write_text("MACRO ot_s81sl_vq_tpl\n  SIZE 50.0 BY 40.0 ;\nEND\n")
    (k / "macro_place.tcl").write_text("place_macro -macro_name {u_vq} -location {%s %s} -orientation R0\n" % macro_xy)
    (k / "config.mk").write_text("export DIE_AREA = 0 0 1500 1500\n" + ("export POST_PDN_TCL = /work/die_bays.tcl\n" if bays else ""))
    seats = _column() + [(1101.2, 900 + 0.27 * j) for j in range(10)]
    (k / "istations.tcl").write_text("is_soft_cs_banks {{b p {%s} 1.4 0.27}}\n" % " ".join("{%.3f %.3f}" % s for s in seats))
    if band:
        (k / "landing_placement.tcl").write_text("set cland_groups {\n  {u_a {%s %s %s %s} x}\n}\nset cland_optional_groups {}\nset cland_status {}\n" % band)
    return k, seats


def _seats(k):
    return [(float(x), float(y)) for x, y in S.SEAT.findall((k / "istations.tcl").read_text())]


def test_known_bad_macro_inside_the_pile_range(tmp_path):
    k, seats = _kit(tmp_path, (1042.0, 880.0))
    old = S.mapping(S.piles(seats)[0], -1, 200.0, 2.5)[1]
    assert S.violations(seats, [(old(x), y) for x, y in seats], S.macro_boxes(str(k)), [])[0] > 0   # what the first version wrote
    before = (k / "istations.tcl").read_text()
    assert S.main([str(k), "--apply"]) == 0
    assert S.violations(seats, _seats(k), S.macro_boxes(str(k)), S.grown(S.macro_boxes(str(k)), 2.0)) == (0, 0)
    assert (k / "istations.tcl.pre_spread").read_text() == before


def test_refuses_a_seat_already_in_a_macro(tmp_path):
    k, _ = _kit(tmp_path, (1095.0, 500.0))
    before = (k / "istations.tcl").read_text()
    assert S.main([str(k), "--apply"]) == 2 and (k / "istations.tcl").read_text() == before


def test_landing_band_limits_the_spread_and_unknown_bays_refuse(tmp_path):
    k, seats = _kit(tmp_path, (1300.0, 100.0), band=("1070.000", "500.000", "1080.000", "590.000"))
    assert S.main([str(k), "--apply"]) == 0
    assert not any(S.hits(x, y, [(1070.0, 500.0, 1080.0, 590.0)]) for x, y in _seats(k))
    k2, _ = _kit(tmp_path / "b", (1300.0, 100.0), bays=True)
    try:
        S.main([str(k2), "--apply"])
        raise AssertionError("applied without die_bays.tsv")
    except SystemExit as e:
        assert "die_bays.tsv" in str(e)


def test_leaf_sram_banks_are_sized_and_unknown_macros_refuse(tmp_path):
    (tmp_path / "macros").mkdir()
    (tmp_path / "macros" / "s.lef").write_text("PROPERTYDEFINITIONS\n  MACRO width INTEGER ;\nEND PROPERTYDEFINITIONS\nMACRO ot_sram_1r1w_512x128_m4_r0c0\n  SIZE 169.368 BY 29.160 ;\nEND\n")
    mp = tmp_path / "macro_place.tcl"
    mp.write_text("place_macro -macro_name {u_bound.u_u_lf1_u_vp_u_b0} -location {10.0 20.0} -orientation R0\n")
    assert S.macro_boxes(str(tmp_path)) == [(10.0, 20.0, 10.0 + 169.368, 20.0 + 29.16)]
    mp.write_text("place_macro -macro_name {u_new} -location {10.0 20.0} -orientation R0\n")
    try:
        S.macro_boxes(str(tmp_path))
        raise AssertionError("unknown macro accepted")
    except SystemExit as e:
        assert "unknown" in str(e)
