"""cland_band_gate: every limit is pinned at its boundary, so a changed constant or operator makes a test fail."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cland_band_gate as G  # noqa: E402

BAND = [100.0, 100.0, 200.0, 120.0]          # 100 x 20 = 2000 um2


def _t(macros=(), band=BAND, hard=(), extra_bands=None):
    ms = []
    for k, mm in enumerate(macros):
        m = {"inst": "m%d" % k, "origin_um": [mm[0], mm[1]], "outline_um": [mm[2], mm[3]]}
        if len(mm) > 4:
            m["halo_um"] = mm[4]
        ms.append(m)
    bands = {"b0": {"rect_um": list(band), "width": 8}}
    bands.update(extra_bands or {})
    return {"outline_um": [1000.0, 1000.0], "contents": ms, "hard_cores": list(hard),
            "clock": {"landing_contract": {"bands": bands}}}


def _only(t, need=None):
    return G.check_type(t, {"b0": need} if need else None)[0]


def test_free_is_the_band_minus_the_union_of_halo_grown_macros():
    # macro right of the band; its box (+4.32) cuts a strip of width 5 -> 5 x 20 = 100 um2 of 2000
    t = _t([(200.0 + G.ROW_CUT - 5.0, 0.0, 50.0, 500.0)])
    assert abs(_only(t)["free_um2"] - 1900.0) < 0.5
    # two overlapping macros cover the same strip once (union, not the sum)
    t2 = _t([(200.0 + G.ROW_CUT - 5.0, 0.0, 50.0, 500.0), (200.0 + G.ROW_CUT - 5.0, 50.0, 50.0, 500.0)])
    assert abs(_only(t2)["free_um2"] - 1900.0) < 0.5


def test_row_cut_and_own_halo_widen_the_covered_strip():
    far = 200.0 + G.ROW_CUT + 0.5
    assert _only(_t([(far, 0.0, 50.0, 500.0)]))["free_um2"] == 2000.0           # just outside the row cut: no effect
    assert _only(_t([(far - 1.0, 0.0, 50.0, 500.0)]))["free_um2"] < 2000.0     # just inside it
    assert _only(_t([(far, 0.0, 50.0, 500.0, 2.0)]))["free_um2"] < 2000.0      # halo_um adds to the cut


def test_band_limit_095_is_judged_on_its_own_without_a_need():
    # cover 5.0 % = 100 um2 -> exactly 0.95 passes; 5.1 % fails
    ok = _only(_t([(200.0 + G.ROW_CUT - 5.0, 0.0, 50.0, 500.0)]))
    assert ok["ok"] and ok["need_um2"] is None and ok["free_over_need"] is None
    bad = _only(_t([(200.0 + G.ROW_CUT - 5.1, 0.0, 50.0, 500.0)]))
    assert not bad["ok"]


def test_need_limit_is_one_times_need_and_warn_is_13_times():
    t = _t()
    assert _only(t, 2000.0)["ok"] and not _only(t, 2000.0 + 0.1)["ok"]          # free 2000 vs need: 1.0 limit
    assert _only(t, 1538.0)["target_ok"] is True                                  # 2000 >= 1.3 x 1538 = 1999.4
    assert _only(t, 1539.0)["target_ok"] is False and _only(t, 1539.0)["ok"]      # below 1.3 x need: WARN only, still ok


def test_either_limit_fails_the_band():
    t = _t([(200.0 + G.ROW_CUT - 5.0, 0.0, 50.0, 500.0)])                          # free 1900 = 0.95 x band: band clause ok
    assert _only(t, 1900.0)["ok"] and not _only(t, 1900.5)["ok"]                  # need clause alone fails
    t = _t([(200.0 + G.ROW_CUT - 5.1, 0.0, 50.0, 500.0)])
    assert not _only(t, 100.0)["ok"]                                              # band clause alone fails (tiny need)


def test_hard_ring_bands_are_skipped_and_hit_macros_are_listed():
    t = _t([(150.0, 90.0, 10.0, 10.0)], hard=[{"inst": "cl_b0"}])
    assert G.check_type(t) == []
    t = _t([(150.0, 90.0, 10.0, 10.0)])
    assert _only(t)["macros"] == [0]


def test_band_rects_buses_and_failing_rects():
    t = _t([(150.0, 90.0, 10.0, 40.0)], extra_bands={"b1": {"rect_um": [400.0, 400.0, 420.0, 410.0], "width": 8}})
    assert len(G.band_rects(t)) == 2 and G.band_rects(t, {"b1"}) == [[400.0, 400.0, 420.0, 410.0]]
    rs, names = G.failing_rects(t, G.macro_boxes(t))
    assert names == {tuple(BAND): "b0"} and rs == [BAND]


def _write(tmp_path, t, name="p.json"):
    p = tmp_path / name
    p.write_text(json.dumps({"partition_types": {"T": t}}))
    return str(p)


def test_exit_codes_ok_fail_and_no_bands(tmp_path, capsys):
    assert G.main([_write(tmp_path, _t())]) == 0
    assert G.main([_write(tmp_path, _t([(150.0, 90.0, 10.0, 40.0)]))]) == 1
    nb = {"outline_um": [10.0, 10.0], "contents": [], "hard_cores": [], "clock": {}}
    assert G.main([_write(tmp_path, nb)]) == 2                                    # default regex, nothing found: not a pass
    assert G.main([_write(tmp_path, nb), "T"]) == 2                               # named type without bands
    out = capsys.readouterr().out
    assert "NOBANDS" in out


def test_bands_from_takes_the_rects_of_another_plan(tmp_path):
    nb = _t([(150.0, 90.0, 10.0, 40.0)])
    nb["clock"] = {}
    donor = _write(tmp_path, _t(), "donor.json")
    assert G.main([_write(tmp_path, nb), "T"]) == 2
    assert G.main([_write(tmp_path, nb), "T", "--bands-from", donor]) == 1


def test_covered_unions_boxes_that_overlap_partly_in_y():
    r = (0.0, 0.0, 10.0, 100.0)
    assert abs(G.covered(r, [(0.0, 0.0, 10.0, 60.0), (0.0, 40.0, 10.0, 90.0)]) - 900.0) < 1e-9        # union 0..90, not 60 + 50
    assert abs(G.covered(r, [(0.0, 0.0, 10.0, 60.0), (0.0, 10.0, 10.0, 30.0)]) - 600.0) < 1e-9        # nested box adds nothing


def test_exactly_095_of_the_band_passes_and_a_hair_below_fails(monkeypatch):
    monkeypatch.setattr(G, "ROW_CUT", 0.0)
    band = [0.0, 0.0, 100.0, 20.0]
    t = _t([(195.0 - 100.0, 0.0, 50.0, 500.0)], band=band)                         # covers x 95..100 -> exactly 5 % of 2000 um2
    r = _only(t)
    assert r["free_um2"] == 1900.0 and r["ok"]
    t = _t([(94.9, 0.0, 50.0, 500.0)], band=band)
    assert not _only(t)["ok"]


def test_macro_boxes_share_the_halo_formula_with_the_gate():
    t = _t([(300.0, 300.0, 10.0, 10.0, 3.0)])
    assert G.macro_boxes(t) == G._macros(t) and G.macro_boxes(t)[0][0] == 300.0 - G.ROW_CUT - 3.0
    assert G.macro_boxes(t, [(0.0, 0.0, 5.0, 5.0)])[0] == (-G.ROW_CUT - 3.0, -G.ROW_CUT - 3.0, 5.0 + G.ROW_CUT + 3.0, 5.0 + G.ROW_CUT + 3.0)


def test_a_selected_type_without_bands_exits_2_even_when_another_has_bands(tmp_path):
    nb = {"outline_um": [10.0, 10.0], "contents": [], "hard_cores": [], "clock": {}}
    p = tmp_path / "two.json"
    p.write_text(json.dumps({"partition_types": {"T1": _t(), "T2": nb}}))
    assert G.main([str(p), "T1"]) == 0
    assert G.main([str(p), "T"]) == 2


def test_warn_edge_at_exactly_13_times_need(monkeypatch):
    monkeypatch.setattr(G, "ROW_CUT", 0.0)
    band = [0.0, 0.0, 100.0, 20.0]
    t = _t([(65.0, 0.0, 50.0, 500.0)], band=band)                  # covers x 65..100 -> 700 um2, free exactly 1300
    r = _only(t, 1000.0)
    assert r["free_um2"] == 1300.0 and r["target_ok"] is True and r["ok"]
    t = _t([(64.9, 0.0, 50.0, 500.0)], band=band)
    assert _only(t, 1000.0)["target_ok"] is False
