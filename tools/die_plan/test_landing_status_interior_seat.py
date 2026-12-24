"""SVC-LO-RTL 12-24: a ready/fault seat left inside the die by a height growth follows the current landing-band alias."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import landing_place as LP  # noqa: E402

BAND = {"instance": "u_cland_hbm_i0", "rect_um": [1534.375, 4110.48, 1661.743, 4155.84], "ring_place": "ff"}
OUT = {"outline_um": [1812.0, 4173.12]}


def _row(xy, pin=None):
    return {"name": "hbm_i0", "band": BAND, "ready": "landing_ready_hbm_i0", "fault": "landing_fault_hbm_i0",
            "xy_um": xy, "pin_xy_um": pin or xy}


def _src(xy):
    return {"name": "hbm_i0", "ready": "landing_ready_hbm_i0", "fault": "landing_fault_hbm_i0", "xy_um": xy}


def test_interior_stale_seat_follows_unique_alias():
    alias = [1598.059, 4173.12]
    assert LP._soft_status_site("t", OUT, _src([1261.099, 2980.8]), [_row(alias)], BAND) == tuple(alias)


def test_seat_on_its_published_row_or_within_reach_of_it_is_unchanged():
    alias = [1598.059, 4173.12]
    for xy in (alias, [1598.059 + 17.0, 4173.12], [1598.059, 4170.0]):
        assert LP._soft_status_site("t", OUT, _src(xy), [_row(alias)], BAND) == xy


def test_edge_seat_far_along_the_edge_from_its_row_follows_the_row():
    # x=0 edge seats of the grown kits: 1192.32 um along the edge from the published pin
    row = _row([0.0, 1865.63])
    assert LP._soft_status_site("t", OUT, _src([0.0, 673.31]), [row], BAND) == (0.0, 1865.63)
    # just beyond the reach moves, just inside does not
    assert LP._soft_status_site("t", OUT, _src([0.0, 1865.63 - 17.5]), [row], BAND) == (0.0, 1865.63)
    assert LP._soft_status_site("t", OUT, _src([0.0, 1865.63 - 17.0]), [row], BAND) == [0.0, 1865.63 - 17.0]


def test_edge_seat_without_a_unique_row_is_kept():
    assert LP._soft_status_site("t", OUT, _src([0.0, 673.31]), [], BAND) == [0.0, 673.31]


def test_interior_seat_without_alias_is_kept_by_default_and_refused_on_request(monkeypatch):
    monkeypatch.delenv("OT_CLAND_STATUS_INTERIOR", raising=False)
    assert LP._soft_status_site("t", OUT, _src([1261.099, 2980.8]), [], BAND) == [1261.099, 2980.8]
    monkeypatch.setenv("OT_CLAND_STATUS_INTERIOR", "refuse")
    with pytest.raises(ValueError, match="stale pre-growth seat"):
        LP._soft_status_site("t", OUT, _src([1261.099, 2980.8]), [], BAND)


def test_ambiguous_alias_does_not_move_the_seat(monkeypatch):
    monkeypatch.delenv("OT_CLAND_STATUS_INTERIOR", raising=False)
    rows = [_row([1598.059, 4173.12]), _row([1700.0, 4173.12])]
    assert LP._soft_status_site("t", OUT, _src([1261.099, 2980.8]), rows, BAND) == [1261.099, 2980.8]


def test_resited_band_with_other_derived_figures_still_follows_its_row():
    row = _row([1598.059, 4173.12]); row["band"] = dict(BAND, band_use=0.5, rect_um=[1.0, 2.0, 3.0, 4.0])
    assert LP._soft_status_site("t", OUT, _src([1261.099, 2980.8]), [row], BAND) == (1598.059, 4173.12)
