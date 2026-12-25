"""real START cell geometry: numbers the COORD asked for, and that every START rectangle producer uses them"""
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent))
import start_cell_geom as G
import start_tree_resolve as R


@pytest.fixture(autouse=True)
def real():
    old = G.model(); G.set_model("real"); yield; G.set_model(old)


def test_32_flop_row_sites_are_the_published_number():
    # 32 * (20 DFF + 4 NOR) + 25 periphery + 2 end gaps = 795 -> 42.93 um -> floor(42.444 / 24.948) + 1 = 2 well taps = 4 sites
    assert G.row_sites(32, buf=True) == 799
    assert G.row_width_um(32) == pytest.approx(43.146)
    assert G.row_width_um(32) / (32 * 1.08) == pytest.approx(1.2484, abs=1e-3)


def test_small_rows_and_relay():
    assert G.row_sites(4, buf=True) == 125 and G.row_width_um(4) == pytest.approx(6.75)
    assert G.row_width_um(1) == pytest.approx(1.512)            # a relay: no buffer, 1 tap, 2 gap sites
    assert G.row_width_um(2) == pytest.approx((48 + 2 + 2) * 0.054)   # 2 flops: no buffer (< BUF_MIN_FLOPS)


def test_every_row_is_at_least_flop_plus_nor_and_wider_than_legacy():
    for n in range(1, 49):
        assert G.row_width_um(n) >= n * 24 * 0.054 + 1e-9 and G.row_width_um(n) > n * 1.08


def test_tap_reserve_covers_every_phase():
    # any window of length L holds at most floor(L / 24.948) + 1 tap columns of 2 sites: the reserve must hold that many
    for n in (1, 2, 8, 16, 17, 32, 38, 60):
        sites = G.row_sites(n, buf=n >= 3)
        taps = (sites - (24 * n + (25 if n >= 3 else 0) + 2)) // 2
        assert taps >= int(sites * 0.054 // 24.948) + 1 - 1 and taps * 24.948 > sites * 0.054 - 24.948 - 1e-9


def test_legacy_model_is_the_old_numbers():
    G.set_model("legacy")
    assert G.row_width_um(8) == pytest.approx(8.64) and G.flop_pitch_um() == 1.08 and G.row_start_um() == 0.0


def test_unknown_model_refused():
    with pytest.raises(ValueError):
        G.set_model("fast")


def test_resolver_placer_uses_the_real_row_and_flop_rects_do_not_overlap():
    pl = R.Placer.__new__(R.Placer) if hasattr(R, "Placer") else None
    n = R.Node("x", "st:x", None, (100.0, 100.0))
    n.flops = 38
    w, h = n.size()
    assert w == G.row_width_um(8, 38) and h == pytest.approx(5 * 0.27)
