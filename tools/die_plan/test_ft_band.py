"""LEAF-FTSTRIP: ft_band places ft register banks in a core-free perimeter band; off = unchanged; tests fail on the old (no-band) form."""
import copy, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import ft_band as FB

W, H = 600.0, 500.0


def mk(cfg=True, cores=((80, 80, 520, 420),)):
    t = dict(outline_um=[W, H], hard_cores=[dict(inst="c%d" % i, origin_um=[a, b], outline_um=[c - a, d - b]) for i, (a, b, c, d) in enumerate(cores)],
             ft_slots=[dict(name="ft0", width=7, stations=3, in_face="N", out_face="S")])
    if cfg:
        t["ft_band"] = dict(width_um=40.0, sides="WSEN")
    return t


def pins(slot, x=300.0):
    n = slot["width"] + 1
    a = np.array([(x + i * 0.2, H) for i in range(n)]); b = np.array([(x + i * 0.2, 0.0) for i in range(n)])
    return {**{(slot["name"] + "_i", i): tuple(a[i]) for i in range(n)}, **{(slot["name"] + "_o", i): tuple(b[i]) for i in range(n)}}


def test_off_is_identity():
    t = mk(cfg=False)
    out, led = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert out == t["ft_slots"] and led == []


def test_band_places_every_station_in_band_not_in_core():
    t = mk()
    out, led = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert led[0]["form"] == "band", led
    s = out[0]
    assert len(s["bit_sites_um"]) == 2 and all(len(st) == 8 for st in s["bit_sites_um"])
    for st in s["bit_sites_um"]:
        for x, y in st:
            in_core = 80 < x < 520 and 80 < y < 420
            assert not in_core
            # band: within 50 um of the outline (width 40 + margin)
            assert min(x, y, W - x, H - y) < 50
    assert max(led[0]["hops_um"]) <= FB.REACH


def test_no_usable_side_keeps_slot():
    t = mk(cores=((10, 80, 590, 420),))
    t["ft_band"]["sides"] = "W"
    out, led = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert led[0]["form"] == "kept" and out[0].get("bit_sites_um") is None


def test_old_behaviour_differs_without_option():
    # the no-option slot carries no band sites; with the option every internal station is on the rail
    a, _ = FB.band_type(None, "t", mk(cfg=False), pins=pins(mk()["ft_slots"][0]))
    b, _ = FB.band_type(None, "t", mk(), pins=pins(mk()["ft_slots"][0]))
    assert "bit_sites_um" not in a[0] and "bit_sites_um" in b[0]


def test_hop_over_budget_keeps_slot():
    t = mk(); t["ft_slots"][0]["stations"] = 2
    out, led = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]), reach=100.0)
    assert led[0]["form"] == "kept" and "hop" in led[0]["reason"]


def test_grow_needed_steps():
    t = mk(cores=((10, 80, 590, 420),))
    g = FB.grow_needed(t, 40.0)
    assert g["W"] > 0 and g["W"] % FB.STEP < 1e-6 and g["S"] == 0.0 or g["S"] >= 0
    assert FB.free_depth(t)["W"] < 40 + 2 * FB.MARGIN


def test_unusable_face_enters_through_adjacent_rail():
    t = mk(cores=((10, 80, 520, 420),))      # W unusable; a W-face slot runs along the face margin onto the S rail
    t["ft_slots"][0].update(in_face="W", out_face="E", stations=4)
    n = t["ft_slots"][0]["width"] + 1
    pn = {**{("ft0_i", i): (0.0, 40.0 + i * .2) for i in range(n)}, **{("ft0_o", i): (W, 40.0 + i * .2) for i in range(n)}}
    out, led = FB.band_type(None, "t", t, pins=pn)
    assert led[0]["form"] == "band", led
    for st in out[0]["bit_sites_um"]:
        for x, y in st:
            assert not (80 < x < 520 and 80 < y < 420)


def test_ledger_reports_stations_needed_when_ring_is_long():
    t = mk(cores=((10, 80, 520, 420),)); t["ft_band"]["sides"] = "SEN"; t["ft_slots"][0]["stations"] = 2
    out, led = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert led[0]["form"] == "kept" and led[0]["need_stations"] > 2


def test_plan_row_refuses_when_no_ft_type_matches():
    import pytest
    with pytest.raises(ValueError):
        FB.plan_row({"partition_types": {"x": mk(cfg=False)}}, "nomatch", 0.0, 40.0)


def test_shift_need_covers_w_and_s():
    t = mk(cores=((15, 30, 400, 300),))
    dx, dy = FB.shift_need(t, 60.0)
    assert dx >= 68.64 - 13.0 - 1e-6 and dy >= 68.64 - 28.0 - 1e-6 and abs(dx / 2.16 - round(dx / 2.16)) < 1e-6


def test_shift_row_y_moves_cores_not_pins():
    import leaf_grow as LG
    t = dict(outline_um=[600.0, 500.0], hard_cores=[dict(inst="c", origin_um=[20.0, 20.0], outline_um=[200.0, 200.0])],
             buses=[dict(xy=[100.0, 500.0])])
    g = LG.shift_row(t, 10.8, dy=21.6)
    assert g["hard_cores"][0]["origin_um"] == [30.8, 41.6]
    assert g["outline_um"] == [600.0, 500.0] and g["buses"][0]["xy"] == [100.0, 500.0]
    import pytest
    with pytest.raises(ValueError):
        LG.shift_row(t, 0.0, dy=400.0)


def test_band_leaves_landing_rects_free():
    t = mk()
    base, _ = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    x, y = base[0]["bit_sites_um"][0][0]
    t["clock"] = dict(band_fixed_um=dict(monitor=dict(rect_um=[x - 3.0, y - 3.0, x + 6.0, y + 3.0])))
    out, led = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert led[0]["form"] == "band", led
    r = t["clock"]["band_fixed_um"]["monitor"]["rect_um"]
    for st in out[0]["bit_sites_um"]:
        for a, b in st:
            assert not (a < r[2] and a + FB.CELL[0] > r[0] and b < r[3] and b + FB.CELL[1] > r[1])


def test_station_offset_changes_sites_without_adding_stages():
    t = mk()
    port_sites = pins(t["ft_slots"][0])
    before, _ = FB.band_type(None, "t", t, pins=port_sites)
    t["ft_band"]["station_offsets_um"] = {"ft0": 16.2}
    after, ledger = FB.band_type(None, "t", t, pins=port_sites)
    assert ledger[0]["form"] == "band"
    assert max(ledger[0]["hops_um"]) <= FB.REACH
    assert after[0]["bit_sites_um"] != before[0]["bit_sites_um"]
    assert list(map(len, after[0]["bit_sites_um"])) == [8, 8]


def test_station_offset_cannot_push_a_station_past_a_port():
    t = mk()
    t["ft_band"]["station_offsets_um"] = {"ft0": 1200}
    out, ledger = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert ledger[0]["form"] == "kept"
    assert ledger[0]["reason"] == "station offset would cross a port"
    assert out == t["ft_slots"]


def test_exit_offset_shortens_last_hop_without_adding_stations():
    t = mk()
    ports = pins(t["ft_slots"][0])
    _, before = FB.band_type(None, "t", t, pins=ports)
    t["ft_band"]["exit_offsets_um"] = {"ft0": 32.4}
    sites, after = FB.band_type(None, "t", t, pins=ports)
    assert after[0]["form"] == "band"
    assert after[0]["hops_um"][-1] < before[0]["hops_um"][-1]
    assert max(after[0]["hops_um"]) <= FB.REACH
    assert list(map(len, sites[0]["bit_sites_um"])) == [8, 8]


def test_exit_offset_refuses_a_reversed_station_order():
    t = mk()
    t["ft_band"]["exit_offsets_um"] = {"ft0": -2000}
    sites, ledger = FB.band_type(None, "t", t, pins=pins(t["ft_slots"][0]))
    assert sites == t["ft_slots"]
    assert ledger[0]["form"] == "kept"
