"""S81 leaf t46 (3_3 OT_CLAND BAND FAIL u_cland_reader_start_ft0_i_4 / ft3_i_4: 57 / 63 cells need 23.0 / 25.4 um2, band 18.7):
stage-4 START windows at y 1224.72 on a 1226.88 die lie above the placement core (top 1222.56), so the runtime START grow
(window must touch the core) is skipped.  A START window outside the 4.32 um outline edge band moves to the nearest in-band
window; a window already inside the band is unchanged."""
import landing_place as LP

OUTLINE = [1442.88, 1226.88]
T = {"outline_um": OUTLINE, "hard_cores": []}


def _rect(x, y):
    return LP._chain_clear_of_hard_cores(T, None, [{"xy_um": [x, y]}])[0]


def test_t46_stage4_windows_inside_core_edge():
    for x in (42.61, 818.718):
        r = _rect(x, 1224.72)
        assert r[3] <= OUTLINE[1] - 4.32 + 1e-6, r
        assert abs((r[2] - r[0]) - 4.32) < 1e-6 and abs((r[3] - r[1]) - 4.32) < 1e-6
        assert abs((r[0] + r[2]) / 2 - x) < 1e-6          # only y moves


def test_window_inside_band_unchanged():
    r = _rect(100.0, 600.0)
    assert r == [97.84, 597.84, 102.16, 602.16]
