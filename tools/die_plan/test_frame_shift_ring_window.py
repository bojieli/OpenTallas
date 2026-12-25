"""RING-WINDOW (KV-PV-REBUILD 12-16): a landing ring's band and its recorded entry pin move with the face window they land from.

The fixture is the measured case: kv3_pv_v4n / i_vport_W_N_vo_d2 of the KV plan of record (plan_row_KV-AREA-C5.json,
sha256 8357b39a4765..., against its 1080-wide predecessor plan_row_REFLOOR-KV.json).  The bus carries no window of its own --
partition_types.kv3_pv_v4n.buses[] holds only dir/kind/name/width -- so the geometry lives on the die port L2342_0 and maps, through
the MX replica pv_N_4 at origin 4570.56, to the type-local window 518.7296-568.1856 on face S.  The cut at x 540 falls inside it.

Before the row: window 518.7296-568.1856, pin 543.4576 (its centre), band 630.72..719.28, far hop 498.5 um.
After it, on main: window UNCHANGED (the die port anchors on its low edge and keeps the width), pin 1623.4576 and band
1581.12..1669.68 -- each thrown +1080 by its own x.  Far hop 1202.7 um: a 543-bit bus with no register for ~1,070 um along the die
edge, and the plan's own reach check still passed, because it measured from the pin it had just moved.
"""
import copy
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame_shift as FS  # noqa: E402
import rows_kv_xgrow as X  # noqa: E402

TN = "kv3_pv_v4n"
BUS = "i_vport_W_N_vo_d2"
SIB = "i_vport_W_N_vo_d3"
ORIGIN = 4570.56
DECL = [0.0, 1080.0, [[540.0, 1080.0]]]          # frame_shift_um.kv3_pv_v4n of the plan of record


def _band(rect, hop):
    return dict(instance="u_cland_" + BUS, hard_core="cl_" + BUS, rect_um=list(rect), max_pin_to_band_hop_um=hop,
                resized_from_um=[508.302, 239.76, 594.702, 349.92], width=543, ring_width=576)


def _pv_plan():
    t = {"outline_um": [1080.0, 1520.64],
         "buses": [{"dir": "in", "kind": "data", "name": BUS, "width": 543},
                   {"dir": "in", "kind": "data", "name": SIB, "width": 543}],
         "hard_cores": [{"inst": "cl_" + BUS, "origin_um": [630.72, 267.84], "outline_um": [88.56, 54.864]}],
         "clock": {"taps": [], "landing_contract": {
             "bands": {BUS: _band([630.72, 267.84, 719.28, 322.704], 352.256),
                       SIB: dict(_band([982.8, 241.92, 1071.36, 296.784], 239.264), hard_core="cl_" + SIB,
                                 rects_um=[[982.8, 241.92, 1020.0, 296.784], [1030.0, 241.92, 1071.36, 296.784]])},
             "collector_local_sources": [
                 dict(name=BUS, node="rst_n_t8", tap=8, xy_um=[543.4576, 0.0], pin_xy_um=[543.4576, 0.0],
                      band=_band([630.72, 267.84, 719.28, 322.704], 352.256)),
                 dict(name=SIB, node="rst_n_t9", tap=9, xy_um=[1014.0432, 0.0], pin_xy_um=[1014.0432, 0.0],
                      band=dict(_band([982.8, 241.92, 1071.36, 296.784], 239.264), hard_core="cl_" + SIB,
                                rects_um=[[982.8, 241.92, 1020.0, 296.784], [1030.0, 241.92, 1071.36, 296.784]]))]}}}
    return {"die": {"outline_um": [12000.0, 24000.0]}, "partitions": [{"name": "pv_N_4", "type": TN, "orient": "MX",
                                                                      "origin_um": [ORIGIN, 18403.2]}],
            "partition_types": {TN: t}, "lanes": [], "latency": {"lanes": {}},
            # the two die ports that carry the geometry: face S, destination side, so the type face is S through the MX replica
            "ports": [{"id": "L2342_0", "face": "S", "window_um": [ORIGIN + 518.7296, ORIGIN + 568.1856],
                       "src": {"part": "pv_N_3e", "bus": "o_vport_W_N_vo_d1"}, "dst": {"part": "pv_N_4", "bus": BUS}},
                      {"id": "L2343_0", "face": "S", "window_um": [ORIGIN + 989.3152, ORIGIN + 1038.7712],
                       "src": {"part": "pv_N_3e", "bus": "o_vport_W_N_vo_d2"}, "dst": {"part": "pv_N_4", "bus": SIB}}]}


def _apply(raw, windows):
    t = raw["partition_types"][TN]
    FS.shift_type(t, DECL[0], DECL[1], cuts=DECL[2], windows=windows, tname=TN)
    return t


def test_the_no_cuts_path_keeps_and_rigidly_moves_every_ring_record():
    """review of #89 re-check: deleting _ring_release left all 52 tests green, because every test passed cuts=.  Under a
    uniform shift (no cuts) the held bands and collector_local_sources must come BACK (not be dropped with the pop in
    _ring_hold), in their original key order, each translated by its window's displacement."""
    raw = _pv_plan()
    t = raw["partition_types"][TN]
    old = t["clock"]["landing_contract"]
    # a key BETWEEN the two ring keys, and one first: popping and re-appending the rings would reorder these
    t["clock"]["landing_contract"] = {"zz_first": 1, "bands": old["bands"], "pins": [], "collector_local_sources":
                                      old["collector_local_sources"]}
    lc0 = copy.deepcopy(t["clock"]["landing_contract"])
    FS.shift_type(t, 100.0, 100.0, windows=FS.bus_windows(raw)[TN], tname=TN)
    lc = t["clock"]["landing_contract"]
    assert list(lc) == list(lc0), "bands / collector_local_sources must be put back where they were"
    assert set(lc["bands"]) == {BUS, SIB} and [q["name"] for q in lc["collector_local_sources"]] == [BUS, SIB]
    rect, pin, band_copy, xy = _ring(t, BUS)
    assert rect == [730.72, 267.84, 819.28, 322.704]                 # +100 rigid, y untouched
    assert pin == [643.4576, 0.0] and xy == [643.4576, 0.0] and band_copy == rect
    srect = lc["bands"][SIB]["rects_um"]
    assert srect == [[1082.8, 241.92, 1120.0, 296.784], [1130.0, 241.92, 1171.36, 296.784]]
    assert t["outline_um"][0] == 1180.0


def test_the_no_cuts_path_with_no_rings_is_a_plain_shift():
    raw = _pv_plan()
    t = raw["partition_types"][TN]
    t["clock"]["landing_contract"] = {}
    FS.shift_type(t, 100.0, 100.0, windows=None, tname=TN)
    assert t["clock"]["landing_contract"] == {} and t["outline_um"][0] == 1180.0


def _ring(t, bus):
    lc = t["clock"]["landing_contract"]
    src = next(q for q in lc["collector_local_sources"] if q["name"] == bus)
    return lc["bands"][bus]["rect_um"], src["pin_xy_um"], src["band"]["rect_um"], src["xy_um"]


def test_windows_resolve_from_the_die_port_through_the_replica_orient():
    w = FS.bus_windows(_pv_plan())
    assert w[TN][BUS] == {"face": "S", "window_um": [518.7296, 568.1856]}
    assert w[TN][SIB] == {"face": "S", "window_um": [989.3152, 1038.7712]}
    assert FS.window_anchor(w[TN][BUS], 1080.0) == 518.7296          # the LOW edge: an N/S window is rigid
    assert FS.window_anchor({"face": "E"}, 1080.0) == 1080.0 and FS.window_anchor({"face": "W"}, 1080.0) == 0.0


def test_band_and_pin_follow_a_straddled_window_instead_of_their_own_x():
    raw = _pv_plan()
    wins = FS.bus_windows(raw)[TN]
    before = copy.deepcopy(raw["partition_types"][TN]["clock"]["landing_contract"])
    pin = X.window_pin(wins[BUS], 1080.0, 1520.64)
    assert pin == (543.4576, 0.0) and before["collector_local_sources"][0]["pin_xy_um"] == [543.4576, 0.0]
    hop0 = round(X.far_hop([before["bands"][BUS]["rect_um"]], pin), 2)
    assert hop0 == 498.53

    t = _apply(raw, wins)
    rect, ppin, copy_rect, xy = _ring(t, BUS)
    # the window straddles the cut, so it moves with the cut as one rigid span -- by zero -- and so does its ring
    assert rect == [630.72, 267.84, 719.28, 322.704] and copy_rect == rect
    assert ppin == [543.4576, 0.0] and xy == [543.4576, 0.0]
    assert round(X.far_hop([rect], pin), 2) == hop0                 # the cut adds nothing to the hop
    assert t["clock"]["landing_contract"]["bands"][BUS]["max_pin_to_band_hop_um"] == 352.256   # rigid: still whatever it was
    assert t["outline_um"] == [2160.0, 1520.64] and t["hard_cores"][0]["origin_um"] == [1710.72, 267.84]
    # the band's own pre-resize record straddles the cut and stays whole; the plan of record stretched it to ..1674.702
    assert t["clock"]["landing_contract"]["bands"][BUS]["resized_from_um"] == [508.302, 239.76, 594.702, 349.92]
    # what mapping each record by its own x gives, and what the plan of record therefore holds
    f = FS.cut_fn(DECL[2])
    assert [f(630.72), f(719.28)] == [1710.72, 1799.28] and f(543.4576) == 1623.4576
    assert ppin[0] != 1623.4576 and rect[2] != 1799.28            # the ring did NOT take the map of its own x
    assert round(X.far_hop([[1581.12, 21.6, 1669.68, 76.464]], pin), 1) == 1202.7
    assert round(X.far_hop([[1581.12, 21.6, 1669.68, 76.464]], (1623.4576, 0.0)), 1) == 122.7   # what the stale pin reported


def test_a_ring_east_of_the_cut_moves_with_it_window_pin_and_band_together():
    """the sibling of the same type: window 989.3-1038.8 is east of the cut, so window, band and pin all take the same +1080"""
    raw = _pv_plan()
    wins = FS.bus_windows(raw)
    t = _apply(raw, wins[TN])
    rect, ppin, copy_rect, _ = _ring(t, SIB)
    assert rect == [2062.8, 241.92, 2151.36, 296.784] and copy_rect == rect and ppin == [2094.0432, 0.0]
    moved = dict(face="S", window_um=[2069.3152, 2118.7712])
    assert FS.rigid_window(wins[TN][SIB]["window_um"], FS.cut_fn(DECL[2])) == moved["window_um"]
    assert ppin[0] == sum(moved["window_um"]) / 2                   # still the centre of its own window
    assert round(X.far_hop([rect], X.window_pin(moved, 2160.0, 1520.64)), 1) == 354.1


def test_a_straddling_n_s_window_keeps_its_width_and_never_stretches():
    raw = _pv_plan()
    raw["partition_types"][TN]["buses"][0]["face"] = "S"
    raw["partition_types"][TN]["buses"][0]["window_um"] = [518.7296, 568.1856]
    t = _apply(raw, FS.bus_windows(raw)[TN])
    assert t["buses"][0]["window_um"] == [518.7296, 568.1856]        # low edge west of the cut: the whole span stays
    assert FS.rigid_window([700.0, 800.0], FS.cut_fn([[750.0, 300.0]])) == [700.0, 800.0]
    assert FS.rigid_window([700.0, 800.0], FS.cut_fn([[650.0, 300.0]])) == [1000.0, 1100.0]


def test_a_ring_with_no_resolvable_window_whose_records_straddle_a_cut_is_refused():
    raw = _pv_plan()
    raw["ports"] = []                                               # nothing resolves the window now
    lc = raw["partition_types"][TN]["clock"]["landing_contract"]
    lc["bands"][BUS]["rect_um"] = [508.302, 239.76, 594.702, 349.92]        # the pre-resize rect: it straddles the cut at 540
    lc["collector_local_sources"][0]["band"]["rect_um"] = [508.302, 239.76, 594.702, 349.92]
    with pytest.raises(ValueError, match=r"i_vport_W_N_vo_d2.*straddle"):
        _apply(raw, FS.bus_windows(raw).get(TN))
    # the same ring with a window resolves instead of refusing, and the straddling rect stays whole
    ok = _apply(_pv_plan(), FS.bus_windows(_pv_plan())[TN])
    assert ok["clock"]["landing_contract"]["bands"][BUS]["rect_um"] == [630.72, 267.84, 719.28, 322.704]


def test_a_monitor_ring_lands_from_its_contract_pin_and_keeps_its_size():
    """kv3_hub_C monitor_3 of the plan of record: an 8.64 x 25.92 um body at 539.352-547.992, across the cut at 540, with no bus
    window at all.  Its entry is the contract pin cland_dn_ready_3 at x 543.648, east of the cut, so the body moves +1080 whole.
    Mapping its two corners apart (what main does) makes it 1,088.64 um wide."""
    raw = _pv_plan()
    lc = raw["partition_types"][TN]["clock"]["landing_contract"]
    lc["bands"]["monitor_3"] = dict(instance="u_cland_monitor_3", rect_um=[539.352, 43.2, 547.992, 69.12],
                                    max_pin_to_band_hop_um=73.44)
    lc["pins"] = [{"name": "cland_dn_ready_3", "xy_um": [543.648, 2.656], "kind": "ctl"}]
    t = _apply(raw, FS.bus_windows(raw)[TN])
    got = t["clock"]["landing_contract"]["bands"]["monitor_3"]["rect_um"]
    assert got == [1619.352, 43.2, 1627.992, 69.12] and round(got[2] - got[0], 6) == 8.64
    assert lc["pins"][0]["xy_um"] == [1623.648, 2.656]           # the pin took the same +1080 as the body it anchors
    fresh = [{"name": "cland_dn_ready_3", "xy_um": [543.648, 2.656]}]
    assert FS._ring_pin_anchor("monitor_3", fresh) == 543.648 and FS._ring_pin_anchor("monitor_9", fresh) is None


def test_the_pin_anchor_is_read_in_the_input_frame_not_after_the_walker_moved_it():
    """kv3_hg's declaration has TWO cuts ([[654.001, 1270.08], [968.001, 1270.08]]).  A pin between them takes 1270.08, but the
    walker has already moved it by then, and the moved pin reads as east of BOTH cuts: 2540.16.  So the anchor is snapshotted."""
    cuts = [[654.001, 1270.08], [968.001, 1270.08]]
    t = {"outline_um": [1136.0, 500.0],
         "clock": {"landing_contract": {"bands": {"monitor_0": {"rect_um": [700.0, 10.0, 708.64, 36.0]}},
                                        "pins": [{"name": "cland_dn_ready_0", "xy_um": [700.0, 2.656]}]}}}
    FS.shift_type(t, 0.0, sum(g for _, g in cuts), cuts=cuts, tname="kv3_hg")
    lc = t["clock"]["landing_contract"]
    assert lc["bands"]["monitor_0"]["rect_um"] == [1970.08, 10.0, 1978.72, 36.0]       # +1270.08, not +2540.16
    assert lc["pins"][0]["xy_um"] == [1970.08, 2.656]                                   # the pin itself took the same step


def test_a_multi_rect_band_moves_every_rect_with_the_window():
    """a band may be split into rects_um, and a multi-rect band IS its rects: cland_band_fit, the reach census and
    rows_kv_pvbands all measure `rects_um or [rect_um]`.  Leaving them behind splits the band in two, so they are in the ring
    walk -- and the SIB ring here straddles nothing, so its rects must take the window's full +1080 along with its rect_um.
    (COORD 12-16: `RING_RECTLIST_KEYS = set()` was the one mutant the reviewer could not kill -- this is the branch it names.)"""
    raw = _pv_plan()
    t = _apply(raw, FS.bus_windows(raw)[TN])
    lc = t["clock"]["landing_contract"]
    assert lc["bands"][SIB]["rect_um"] == [2062.8, 241.92, 2151.36, 296.784]
    assert lc["bands"][SIB]["rects_um"] == [[2062.8, 241.92, 2100.0, 296.784], [2110.0, 241.92, 2151.36, 296.784]]
    assert lc["collector_local_sources"][1]["band"]["rects_um"] == lc["bands"][SIB]["rects_um"]
    # and the gap between the two rects is preserved, i.e. they moved as one body rather than each by its own x
    got = lc["bands"][SIB]["rects_um"]
    assert round(got[1][0] - got[0][2], 6) == 10.0


def test_the_contract_keeps_its_key_order():
    """holding the ring records out and putting them back must not rewrite the contract's JSON: popping bands (index 0) and
    collector_local_sources (index 3) and re-appending them moved both to the end of every shifted contract (COORD 12-16)."""
    raw = _pv_plan()
    before = list(raw["partition_types"][TN]["clock"]["landing_contract"].keys())
    t = _apply(raw, FS.bus_windows(raw)[TN])
    assert list(t["clock"]["landing_contract"].keys()) == before


def test_a_ring_whose_replicas_disagree_gets_no_window():
    raw = _pv_plan()
    raw["partitions"].append({"name": "pv_N_9", "type": TN, "orient": "MX", "origin_um": [ORIGIN + 8.64, 18403.2]})
    raw["ports"].append({"id": "L9999_0", "face": "S", "window_um": [ORIGIN + 518.7296, ORIGIN + 568.1856],
                         "src": {"part": "pv_N_3e", "bus": "o_x"}, "dst": {"part": "pv_N_9", "bus": BUS}})
    assert BUS not in (FS.bus_windows(raw).get(TN) or {})            # 8.64 um apart in the type frame: ambiguous, so left out
    assert SIB in FS.bus_windows(raw)[TN]


def test_ring_window_mutants_are_killed():
    import inspect
    src = inspect.getsource(FS)
    muts = {"ring moved by its own x": ('lc, held, pins, order = _ring_hold(t)', 'lc, held, pins, order = (None, None, None, None)'),
            "multi-rect band left behind": ('RING_RECTLIST_KEYS = {"rects_um"}', 'RING_RECTLIST_KEYS = set()'),
            "window ignored": ('return exact6(mv(a) - a), "window"', 'pass'),
            "window anchored on its high edge": ('return float(win[0]) if numlist(win, (2,)) else None',
                                                'return float(win[1]) if numlist(win, (2,)) else None'),
            "window stretched": ('return [lo, exact6(lo + (win[1] - win[0]))]', 'return [lo, mv(win[1])]'),
            "straddle not refused": ('    raise ValueError(\n        f"frame_shift_um.{tname', '    return min(ds), "guess"\n    raise ValueError(\n        f"frame_shift_um.{tname')}

    def run(mod):
        raw = _pv_plan()
        t = raw["partition_types"][TN]
        mod.shift_type(t, DECL[0], DECL[1], cuts=DECL[2], windows=mod.bus_windows(raw)[TN], tname=TN)
        lc = t["clock"]["landing_contract"]
        straddle = _pv_plan()
        straddle["ports"] = []
        straddle["partition_types"][TN]["clock"]["landing_contract"]["bands"][BUS]["rect_um"] = [508.302, 239.76, 594.702, 349.92]
        try:
            mod.shift_type(straddle["partition_types"][TN], DECL[0], DECL[1], cuts=DECL[2], windows=None, tname=TN)
            refused = False
        except ValueError:
            refused = True
        return (lc["bands"][BUS]["rect_um"], lc["collector_local_sources"][0]["pin_xy_um"],
                lc["bands"][SIB]["rect_um"], lc["bands"][SIB].get("rects_um"),
                mod.rigid_window([518.7296, 568.1856], mod.cut_fn(DECL[2])), refused)
    good = run(FS)
    assert good == ([630.72, 267.84, 719.28, 322.704], [543.4576, 0.0], [2062.8, 241.92, 2151.36, 296.784],
                    [[2062.8, 241.92, 2100.0, 296.784], [2110.0, 241.92, 2151.36, 296.784]],
                    [518.7296, 568.1856], True)
    for name, (a, b) in muts.items():
        assert src.count(a) == 1, name
        m = types.ModuleType("fs_mut")
        m.__dict__["__name__"] = "fs_mut"
        exec(compile(src.replace(a, b, 1), "<fs_mut>", "exec"), m.__dict__)
        try:
            r = run(m)
        except Exception:
            continue
        assert r != good, "mutant survived: " + name
