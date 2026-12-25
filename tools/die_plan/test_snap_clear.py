import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pytest
import snap_clear as C


def test_snap_and_outward():
    assert C.snap(1003, 5) == 1005 and C.snap(1002, 5) == 1000
    assert C.snap_rect(("M2", 1002, 1002, 1998, 1998), 5) == ("M2", 1000, 1000, 2000, 2000)


def test_check_finds_sliver_offgrid_narrow():
    ok = [("M2", 0, 0, 100, 40), ("M2", 100, 0, 200, 40)]
    assert C.check(ok, 5, 18, 18) == []
    bad = C.check([("M2", 0, 0, 100, 40), ("M2", 103, 0, 200, 40), ("M3", 0, 0, 100, 7)], 5, 18, 18)
    kinds = sorted(k for k, _ in bad)
    assert kinds == ["narrow", "off_grid", "sliver_gap"] or "sliver_gap" in kinds and "narrow" in kinds and "off_grid" in kinds


def test_empty_input_is_an_error():
    with pytest.raises(ValueError):
        C.check([], 5, 18, 18)
