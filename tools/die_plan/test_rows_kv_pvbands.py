import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvbands as R  # noqa: E402


def _type(rect, cores=()):
    band = dict(instance="u_cland_ft0_i", rect_um=list(rect), max_pin_to_band_hop_um=0.0)
    src = dict(name="ft0_i", pin_xy_um=[1700.0, 0.0], band=dict(band))
    return dict(outline_um=[2160.0, 1520.0], hard_cores=list(cores),
                clock=dict(landing_contract=dict(bands=dict(ft0_i=band), collector_local_sources=[src])))


def test_band_moves_to_its_port_face_and_both_copies_move():
    core = dict(inst="pvg0_p0", module="kv3_pv_pair", origin_um=[1500.0, 40.0], outline_um=[380.16, 190.08], orient="R0")
    t = _type([580.0, 25.92, 620.0, 43.2], [core])
    r = R.move_type(t, 405.0)
    c = t["clock"]["landing_contract"]
    q = c["bands"]["ft0_i"]["rect_um"]
    assert r["over_before"] == 1 and r["moved"] == 1 and not r["left"]
    assert c["collector_local_sources"][0]["band"]["rect_um"] == q
    assert R.far_hop(q, [1700.0, 0.0]) <= 405.0 and not R.hit(q, (1500.0, 40.0, 1880.16, 230.08))


def test_band_within_reach_is_not_touched():
    t = _type([1700.0, 25.92, 1740.0, 43.2])
    assert R.move_type(t, 405.0)["moved"] == 0


def test_left_with_reason_when_nothing_is_free():
    wall = dict(inst="m", module="x", origin_um=[1000.0, 0.0], outline_um=[1160.0, 1520.0], orient="R0")
    r = R.move_type(_type([20.0, 25.92, 60.0, 43.2], [wall]), 405.0)
    assert r["left"] and r["left"][0][0] == "ft0_i"


def test_long_strip_is_reshaped_with_the_same_area():
    t = _type([580.0, 25.92, 1703.2, 43.2])
    r = R.move_type(t, 405.0)
    q = t["clock"]["landing_contract"]["bands"]["ft0_i"]["rect_um"]
    assert r["reshaped"] and not r["left"] and R.far_hop(q, [1700.0, 0.0]) <= 405.0
    assert abs((q[2] - q[0]) * (q[3] - q[1]) - 1123.2 * 17.28) < 1.0


def test_reshaped_bands_respect_aspect_and_reserve():
    b = dict(rect_um=[0.0, 0.0, 1097.0, 112.0], area_reserve_um2=1666.0)
    seen = list(R.shapes(b, 405.0))
    assert seen[0][2] is None
    for w, h, why in seen[1:]:
        assert max(w / h, h / w) <= R.MAX_ASPECT + 1e-9 and w * h >= R.MIN_USE * 1666.0 - 1e-6


def test_band_holding_its_own_pins_is_moved_off_them():
    t = _type([1650.0, 0.0, 1750.0, 40.0])
    t["clock"]["landing_contract"]["pins"] = [dict(name="fclk_in_ft0_i", xy_um=[1700.0, 0.096])]
    assert list(R.pin_hits(t)) == ["ft0_i"]
    r = R.move_type(t, 405.0)
    assert r["pin_overlap_before"] == 1 and r["pin_overlap_after"] == [] and not r["left"]
    q = t["clock"]["landing_contract"]["bands"]["ft0_i"]["rect_um"]
    assert not (q[0] - 1 <= 1700.0 <= q[2] + 1 and q[1] - 1 <= 0.096 <= q[3] + 1)


def test_slab_inside_the_limit_is_reshaped_too():
    t = _type([1650.0, 25.92, 1650.0 + 230.0, 25.92 + 10.0])        # 23 : 1, near its pin, nothing wrong but the aspect
    r = R.move_type(t, 405.0)
    q = t["clock"]["landing_contract"]["bands"]["ft0_i"]["rect_um"]
    assert r["slabs_before"] == ["ft0_i"] and r["slabs_after"] == [] and not r["left"]
    assert R.aspect(q) <= R.MAX_ASPECT and abs((q[2] - q[0]) * (q[3] - q[1]) - 2300.0) < 1.0
