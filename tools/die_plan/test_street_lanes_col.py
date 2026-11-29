"""unit tests for street_lanes.py COLUMN pass (C-STREET-COL, QC-R3-SUL1ST 11-29): pure-geometry parts, no plan file."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import street_lanes as SL  # noqa: E402


def _type():
    # su_l1 form: lane stack x 17-432, E column to 622
    return dict(outline_um=[622.08, 1399.68], hard_cores=[
        dict(inst="u_lane4", origin_um=[17.28, 129.6], outline_um=[414.72, 267.84]),
        dict(inst="u_lane5", origin_um=[17.28, 440.65], outline_um=[414.72, 267.84]),
        dict(inst="cl_x", origin_um=[527.04, 187.92], outline_um=[77.76, 89.856])],
        clock=dict(taps=[dict(name="u_lane5.clk", xy=[224.616, 440.654477]), dict(name="cl_x.clk", xy=[527.094, 232.4]),
                         dict(name="free", xy=[500.0, 600.0])]))


def test_strip_is_between_stack_and_face():
    lo, hi = SL.col_strip(_type(), "E")
    assert abs(lo - 436.32) < 1e-6 and abs(hi - 617.76) < 1e-6
    assert SL.col_strip(_type(), "W") is None          # 17-um W street is no column


def test_core_tap_nudge_moves_snap_residue_out_only():
    t, log = _type(), []
    assert SL.core_tap_nudge(t, log) == 2
    xy = {tp["name"]: tp["xy"] for tp in t["clock"]["taps"]}
    assert xy["u_lane5.clk"][1] < 440.65 and xy["cl_x.clk"][0] < 527.04 and xy["free"] == [500.0, 600.0]
    assert SL.core_tap_nudge(t, []) == 0               # idempotent


def test_metric_counts_stacked_column_and_spread_bands():
    t = _type()
    stacked = [("a", [[(470.0, 300.0), (470.0, 700.0)] for _ in range(400)])]
    spread = [("a", [[(437.0 + 0.1 * b, 300.0), (437.0 + 0.1 * b, 700.0)] for b in range(400)])]
    m0, m1 = SL.col_metric(t, stacked), SL.col_metric(t, spread)
    assert m0["col_v"] > 1.0 and m1["col_v"] < m0["col_v"] / 3
    assert m0["col_v_top"][0][0] == "a"


def test_abut_moves_sliver_core_with_its_tap():
    t, log = _type(), []
    t["internal_stations"] = []
    moved = SL.col_abut(t, "E", SL.col_strip(t, "E"), log)
    assert moved == ["cl_x"]
    h = next(h for h in t["hard_cores"] if h["inst"] == "cl_x")
    assert abs(h["origin_um"][0] - (527.04 + 12.96)) < 1e-6
    assert abs(next(tp for tp in t["clock"]["taps"] if tp["name"] == "cl_x.clk")["xy"][0] - (527.094 + 12.96)) < 1e-6


def test_glue_tap_deep_in_core_moves_to_free_gap_core_tap_kept():
    t, log = _type(), []
    t["clock"]["taps"] += [dict(name="glue_00", kind="glue", xy=[311.04, 352.18]),
                           dict(name="u_lane4.deep", kind="core", xy=[200.0, 200.0])]
    SL.core_tap_nudge(t, log)
    xy = {tp["name"]: tp["xy"] for tp in t["clock"]["taps"]}
    x, y = xy["glue_00"]
    for c in SL.core_rects(t):
        assert not (c[0] - 4.32 < x < c[2] + 4.32 and c[1] - 4.32 < y < c[3] + 4.32)
    assert abs(y - (129.6 + 267.84 + 4.32)) < 1e-6        # N edge of u_lane4 (45 um away) beats S (222 um)
    assert xy["u_lane4.deep"] == [200.0, 200.0]
    assert any(r.get("tap") == "u_lane4.deep" and r.get("result") == "KEPT" for r in log)


def test_abut_refuses_core_overlap():
    t, log = _type(), []
    t["internal_stations"] = []
    t["hard_cores"].append(dict(inst="cl_blk", origin_um=[606.0, 150.0], outline_um=[10.0, 200.0]))
    assert "cl_x" not in SL.col_abut(t, "E", SL.col_strip(t, "E"), log)
    assert any(r.get("core") == "cl_x" and r.get("result") == "KEPT" for r in log)


def test_ft_respace_equal_arclength_same_count():
    import numpy as np
    cw, ch = SL.CELL
    # 4 stations crowded at the S end of a 1400-um N-S ft; pins at y 0 / 1399.68
    s = dict(bit_sites_um=[[(500.0 - cw / 2, y - ch / 2)] for y in (100.0, 400.0, 720.0, 1074.0)])
    a, b = np.array([[570.0, 0.0]]), np.array([[570.0, 1399.68]])
    ys = SL._ft_respace_y(s, a, b, 450.0, 470.0, (436.32, 617.76))
    assert sorted(ys) == [0, 1, 2, 3]
    hops = np.diff([0.0] + [ys[i] for i in range(4)] + [1399.68])
    assert hops.max() - hops[1:-1].min() < 120.0         # end hops carry the 110-um horizontal legs
    tot = 110 + 1399.68 + 110
    assert abs(ys[1] - ys[0] - tot / 5) < 1e-6
