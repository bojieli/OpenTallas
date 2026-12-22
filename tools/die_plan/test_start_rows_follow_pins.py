"""DIE-QC2 12-22: START provider rows compared with the loaded landing pins by exact equality; view-centre rounding broke 64 rows."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import start_rows_follow_pins as SR  # noqa: E402


def _edges():
    return [dict(part="p", pin="cland_tstart_in", dst_rect_um=[10.0, 20.0, 10.0, 20.0], src_rect_um=[1, 1, 1, 1], src_stage="s"),
            dict(part="q", pin="cland_tstart_out", src_rect_um=[30.0, 40.0, 30.0, 40.0], dst_rect_um=[2, 2, 2, 2], dst_stage="s"),
            dict(src_stage="a", dst_stage="b", src_rect_um=[5, 5, 5, 5], dst_rect_um=[6, 6, 6, 6])]


PIN = {("p", "cland_tstart_in"): [10.0000, 20.0002, 10.0000, 20.0002], ("q", "cland_tstart_out"): [30.0, 40.0, 30.0, 40.0]}


def test_rounding_sized_difference_is_followed_on_the_pin_side_only():
    e = _edges()
    ch, ref = SR.follow(e, lambda p, n: PIN[(p, n)])
    assert [c[:2] for c in ch] == [("p", "cland_tstart_in")] and ref == []
    assert e[0]["dst_rect_um"] == [10.0, 20.0002, 10.0, 20.0002] and e[0]["src_rect_um"] == [1, 1, 1, 1]      # stage side untouched
    assert e[1]["src_rect_um"] == [30.0, 40.0, 30.0, 40.0] and e[2]["src_rect_um"] == [5, 5, 5, 5]


def test_a_real_move_is_refused_not_rewritten():
    e = _edges()
    pin = dict(PIN)
    pin[("q", "cland_tstart_out")] = [30.0, 41.5, 30.0, 41.5]
    ch, ref = SR.follow(e, lambda p, n: pin[(p, n)])
    assert [r[:2] for r in ref] == [("q", "cland_tstart_out")] and ref[0][2] > 1.0
    assert e[1]["src_rect_um"] == [30.0, 40.0, 30.0, 40.0]                     # the row keeps its value


def test_tolerance_is_the_named_one():
    e = _edges()
    ch, ref = SR.follow(e, lambda p, n: PIN[(p, n)], tol_um=0.0001)             # 0.2 nm shift > 0.1 nm tolerance
    assert ref and ref[0][:2] == ("p", "cland_tstart_in") and not ch
    assert SR.TOL_UM == 0.001
