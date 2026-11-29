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
