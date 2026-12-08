"""small synthetic head-group type for rows_kv_hgtile8"""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hgtile8 as R


def core(name, x, y, w, h):
    return dict(inst=name, origin_um=[x, y], outline_um=[w, h], orient="R0")


def synth(W=3818.88):
    xs = [483.84, 1183.68, 2047.68, 2911.68]
    cores = [core(f"h{c}_{k}", x, y, 216.0, 216.0) for c, x in enumerate(xs) for k, y in enumerate((17.28, 336.96, 725.76, 1002.24))]
    cores += [core(f"e{c}", x, 1321.92, 216.0, 172.8) for c, x in enumerate(xs)]
    cores += [core(f"a{c}", x + 21.6, 604.8, 190.08, 112.32) for c, x in enumerate(xs)]
    cores += [core("land_w", 8.64, 175.5, 43.2, 219.0), core("land_s", 1097.28, 259.2, 105.0, 55.3)]
    return dict(outline_um=[W, 1520.64], hard_cores=cores, buses=[dict(name="b", face="S", window_um=[1, 2])],
                ft_slots=[dict(name="ft0", width=1, in_face="E", out_face="W", stations=2,
                               regs_um=[[W, 26.0], [1900.0, 26.0]], bit_sites_um=[[[1900.0, 26.0]]])],
                internal_stations=[dict(from_um=[600.0, 250.0], to_um=[2100.0, 250.0], regs_um=[[1300.0, 250.0]])],
                relay_sites={"r.q[0]": [700.0, 300.0], "r.q[1]": [702.2, 300.0]},
                clock=dict(added_taps=[dict(name="t0", xy=[500.0, 300.0])]), reset=dict(consumer_sites_um=[["clk", 500.0, 40.0]]))


def test_retile_is_8x2_and_clean():
    t = synth()
    new, rep = R.retile(t, keep=False)
    assert rep["violations"] == []
    heads = [c for c in new["hard_cores"] if c["outline_um"] == [216.0, 216.0]]
    assert len({c["origin_um"][0] for c in heads}) == 8 and len({c["origin_um"][1] for c in heads}) == 2
    assert rep["min_head_gap_um"] >= R.MIN_CHANNEL and rep["row_gap_um"] >= R.MIN_CHANNEL
    assert rep["min_landing_gap_um"] >= R.LAND_CLEAR
    assert rep["moved_port_windows"] == 0 and new["buses"] == t["buses"]
    a, b = rep["street_um"]
    assert b - a >= R.STREET - 1e-6
    for c in new["hard_cores"]:
        assert c["origin_um"][0] >= b or c["origin_um"][0] + c["outline_um"][0] <= a
    assert rep["counts"]["relay_sites"] == [2, 0]
    assert rep["counts"]["clock_taps"] == [1, 0]
    assert rep["counts"]["ft_slots"] == [1, 0]
    assert rep["counts"]["internal_station_hops_over"] == 0
    assert rep["counts"]["strip_pitch_max_um"] <= 1000 and "die_bays" in rep["bay_model"]


def test_pair_partners_stay_neighbours():
    t = synth()
    new, _ = R.retile(t, keep=True)
    pos = {c["inst"]: c["origin_um"] for c in new["hard_cores"]}
    for c in (0, 2):
        for k in range(4):
            left, right = pos[f"h{c}_{k}"], pos[f"h{c + 1}_{k}"]
            assert left[1] == right[1] and 0 < right[0] - left[0] - 216.0 < 300


def test_keep_counts_leaves_register_counts():
    t = synth()
    new, rep = R.retile(t, keep=True)
    assert len(new["ft_slots"][0]["regs_um"]) == 2 and len(new["internal_stations"][0]["regs_um"]) == 1
    assert rep["counts"]["ft_registers_added"] == 0 and rep["counts"]["internal_registers_added"] == 0


def test_refuses_narrow_outline_and_second_pass():
    with pytest.raises(ValueError, match="channel"):
        R.solve(synth(W=3000.0))
    new, _ = R.retile(synth(), keep=True)
    with pytest.raises(ValueError):
        R.solve(new)


def test_input_not_modified():
    t = synth()
    t0 = copy.deepcopy(t)
    R.retile(t, keep=False)
    assert t == t0


def test_blockages_never_overlap_landing_areas():
    t = synth()
    t["clock"]["landing_contract"] = dict(bands=dict(b0=dict(rect_um=[300.0, 60.0, 900.0, 103.0])),
                                          collector_tree=dict(relays=[dict(xy=[500.0, 400.0])]))
    t["clock"]["landing_reader_start"] = dict(origin_rect_um=[150.0, 317.0, 168.0, 330.0],
                                              branches=dict(b=dict(stages=[dict(xy_um=[640.0, 320.0])])))
    new, rep = R.retile(t, keep=True)
    seats = R.landing_rects(new)
    assert seats and rep["face_bands"]
    blocks = [tuple(b["rect"]) for b in rep["face_bands"]]
    assert not [(a, b) for a in blocks for b in seats if R.overlap(a, b)]


def test_carve_removes_the_hole_only():
    got = R.carve((0.0, 0.0, 10.0, 10.0), [(4.0, 4.0, 6.0, 6.0)])
    area = sum((c - a) * (d - b) for a, b, c, d in got)
    assert abs(area - 96.0) < 1e-6 and not [g for g in got if R.overlap(g, (4.0, 4.0, 6.0, 6.0))]


def test_wide_banks_are_spread_bands():
    t = synth()
    t["internal_stations"].append(dict(bits=1560, from_um=[600.0, 760.0], to_um=[3000.0, 760.0], regs_um=[[1200.0, 760.0], [2400.0, 760.0]],
                                       bit_sites_um=[[[1200.0, 760.0]] * 1560, [[2400.0, 760.0]] * 1560]))
    t["ft_slots"].append(dict(name="ft3", width=1056, in_face="W", out_face="E", stations=3, regs_um=[[0.0, 500.0], [900.0, 500.0], [2400.0, 500.0]]))
    new, rep = R.retile(t, keep=True)
    rows = R.spread_banks(new, [(a, b) for _, a, b in rep["strips_um"]])
    assert [r["sites"] for r in rows] == [3120, 2114]
    st = new["internal_stations"][-1]
    groups = st["bit_sites_um"] + new["ft_slots"][-1]["bit_sites_um"]
    every = [tuple(p) for g in groups for p in g]
    assert len(every) == len(set(every)) == 3120 + 2114
    boxes = [R.box(c) for c in new["hard_cores"]]
    for g in groups:
        ys = [p[1] for p in g]
        assert max(ys) - min(ys) >= 40.0
        per_row = {}
        for x, y in g:
            per_row.setdefault(y, []).append(x)
        for xs in per_row.values():
            assert all(b - a >= 2 * 1.404 - 0.06 for a, b in zip(sorted(xs), sorted(xs)[1:]))
        for x, y in g:
            assert abs((x - 4.32) / 0.054 - round((x - 4.32) / 0.054)) < 1e-3 and abs((y - 4.32) / 0.27 - round((y - 4.32) / 0.27)) < 1e-3
            assert not any(x + 1.404 > b[0] - 15 and x < b[2] + 15 and y + 0.27 > b[1] - 15 and y < b[3] + 15 for b in boxes)



def test_row_emits_no_bay_geometry():
    _, rep = R.retile(synth(), keep=True)
    tcl = R.kit_tcl(rep)
    assert "create_obstruction" not in tcl and "OT_GEN_DIE_BAYS=1" in tcl and "bays" not in rep


def test_die_spots_never_end_under_a_macro():
    t = synth()
    x, y = t["hard_cores"][0]["origin_um"]                     # a spot on a head today rides with it: it must be re-seated
    t["clock"]["reserved_sites_um"] = [dict(kind="die_clock_tree", rect_um=[10.0, 760.32, 12.0, 761.4], stack_um=[[10.0, 760.32, 12.0, 761.4]])]
    t["clock"]["die_islands_um"] = [[x + 50.0, y + 50.0, x + 52.7, y + 50.81], [10.0, 770.04, 12.7, 770.85]]
    new, rep = R.retile(t, keep=True)
    assert R.spots_under_macros(new) == [] and rep["violations"] == []
    assert rep["die_spots"]["total"] == 3 and rep["die_spots"]["under_macro_before"] == 1 and rep["die_spots"]["moved"] == 1
    r = new["clock"]["die_islands_um"][0]
    assert abs((r[2] - r[0]) - 2.7) < 1e-6 and abs((r[3] - r[1]) - 0.81) < 1e-6
    e = new["clock"]["reserved_sites_um"][0]
    assert e["stack_um"][0] == e["rect_um"]


def test_spot_check_sees_a_covered_spot():
    t = synth()
    x, y = t["hard_cores"][0]["origin_um"]
    t["clock"]["die_islands_um"] = [[x + 1.0, y + 1.0, x + 2.0, y + 2.0]]
    assert len(R.spots_under_macros(t)) == 1
