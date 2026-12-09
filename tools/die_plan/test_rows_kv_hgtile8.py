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


def test_added_taps_are_made_legal_without_renaming():
    boxes = [(100.0, 100.0, 300.0, 300.0)]
    table = [dict(name="clk_t1", xy=[200.0, 200.0]), dict(name="clk_t2", xy=[50.0, 50.0]), dict(name="clk_t3", xy=[52.0, 52.0]),
             dict(name="clk_t4", xy=[2.0, 400.0])]
    moves = R.seat_added_taps(table, 1000.0, 600.0, 8.64, boxes, [(500.0, 500.0)])
    assert [p["name"] for p in table] == ["clk_t1", "clk_t2", "clk_t3", "clk_t4"]
    assert {m["name"] for m in moves} == {"clk_t1", "clk_t3", "clk_t4"} and table[1]["xy"] == [50.0, 50.0]
    taken = [(500.0, 500.0)]
    for p in table:
        x, y = p["xy"]
        assert 8.64 <= x <= 991.36 and 8.64 <= y <= 591.36
        assert not (100.0 < x < 300.0 and 100.0 < y < 300.0)
        assert not any(abs(x - a) < 8.64 and abs(y - b) < 8.64 for a, b in taken)
        taken.append((x, y))


def test_added_tap_without_a_site_is_refused():
    with pytest.raises(ValueError, match="no legal site"):
        R.seat_added_taps([dict(name="clk_t1", xy=[50.0, 50.0])], 100.0, 100.0, 8.64, [(0.0, 0.0, 100.0, 100.0)], [], reach=40.0)


def test_ectl_width_parameter_keeps_channels_and_default():
    t = synth()
    base, rep0 = R.retile(t, keep=True)
    wide, rep = R.retile(t, keep=True, ectl_width=285.12)
    assert rep0["violations"] == [] and rep["violations"] == []
    assert [c["outline_um"] for c in base["hard_cores"]] == [c["outline_um"] for c in t["hard_cores"]]
    w = [c for c in wide["hard_cores"] if c["inst"].startswith("e") and c["outline_um"][1] == 172.8]
    assert len(w) == 4 and all(c["outline_um"][0] == 285.12 for c in w)
    assert all(e["min_gap_um"] >= R.ECTL_GAP - 1e-6 and not e["strips"] for e in rep["ectl"].values())
    xs = sorted((c["origin_um"][0], c["origin_um"][0] + 285.12) for c in w)
    assert all(b[0] - a[1] >= R.ECTL_GAP - 1e-6 for a, b in zip(xs, xs[1:]))


def test_wider_ectl_covers_no_reset_site_that_stood_free():
    t = synth()
    x, y = t["hard_cores"][17]["origin_um"]                    # an ECTL quarter, 216 wide: a site just east of it
    t["reset"]["consumer_sites_um"] = [["clk", x + 230.0, y + 30.0]]
    _, rep = R.retile(t, keep=True, ectl_width=285.12)
    assert rep["counts"]["reset_sites"] == [1, 0]


def test_far_reset_source_gets_a_local_tap(monkeypatch):
    import sys
    import types as T
    plan = {"partition_types": {"a": {
        "outline_um": [1000.0, 1500.0], "reset": {"local_taps_um": [[500.0, 500.0]]},
        "clock": {"landing_contract": {"collector_tree": {"hard": False},
                                       "collector_local_sources": [{"name": "q", "status_pins_xy_um": [[139.5, 1500.0]]}]}}}}}

    def for_type(P, tn):
        return {"root": [500.0, 500.0], "relays": [{"xy": p} for p in plan["partition_types"][tn]["reset"]["local_taps_um"]]}

    rt = T.SimpleNamespace(CLEAR_UM=2.16, blockages=lambda t: [], push_off=lambda p, b, o: p, for_type=for_type)
    monkeypatch.setitem(sys.modules, "schema", T.SimpleNamespace(Plan=lambda p, path: p))
    monkeypatch.setitem(sys.modules, "reset_tree", rt)
    monkeypatch.setattr(sys, "path", list(sys.path))
    viol = []
    assert R.far_sources(for_type(None, "a"), R.reset_sources(plan["partition_types"]["a"]))
    out = R.reset_reach(plan, ["a"], ".", "p.json", viol)
    assert viol == [] and len(out["a"]) == 1
    assert plan["partition_types"]["a"]["reset"]["local_taps_um"][0] == [500.0, 500.0]
    assert not R.far_sources(for_type(None, "a"), R.reset_sources(plan["partition_types"]["a"]))


def test_bare_work_dir_needs_plan_dir_and_lists_missing_inputs(tmp_path, monkeypatch):
    import json
    tree = tmp_path / "tree"
    por = tree / "physical" / "die" / "plan_of_record"
    work = tmp_path / "work"
    for d in (por / "pins", work):
        d.mkdir(parents=True)
    t = synth()
    for c in t["hard_cores"]:
        c["lef"] = "views/c.lef"
        c["pins_file"] = "pins/c.json"
    plan = {"partition_types": {"kv3_hg": t}, "partitions": []}
    (work / "in.json").write_text(json.dumps(plan))
    monkeypatch.chdir(work)                                    # restored after the test (main changes directory)
    args = ["in.json", "out.json", "rep.json", "--root", str(tree)]
    with pytest.raises(SystemExit) as e:                      # plan in a bare work dir, nothing named: both inputs listed
        R.main(args)
    assert "MISSING INPUTS" in str(e.value) and "views/c.lef" in str(e.value) and "pins/c.json" in str(e.value)
    assert not (work / "out.json").exists()
    (tree / "views").mkdir()
    (tree / "views" / "c.lef").write_text("MACRO c\n SIZE 10 BY 10 ;\nEND c\n")
    (por / "pins" / "c.json").write_text("{}")
    assert R.main(args + ["--plan-dir", str(por)]) == 0
    assert (work / "out.json").exists()


def test_core_delta_sets_outline_and_pins_and_refuses_a_surprise():
    plan = {"partition_types": {"a": {"hard_cores": [
        {"inst": "ectl_q1", "module": "m_q1", "outline_um": [243.648, 172.8], "pins_file": "pins/old.json"},
        {"inst": "other", "module": "m_q10", "outline_um": [216.0, 172.8], "pins_file": "pins/x.json"}]}}}
    d = {"applies_to": "every partition type hard core with module m_q1 (8 entries)",
         "set": {"outline_um": [285.12, 172.8], "pins_file": "cores/new.json"},
         "was": {"outline_um": [243.648, 172.8], "pins_file": "pins/old.json"}}
    assert R.apply_core_delta(plan, d) == 1
    c = plan["partition_types"]["a"]["hard_cores"]
    assert c[0]["outline_um"] == [285.12, 172.8] and c[0]["pins_file"] == "cores/new.json" and c[1]["outline_um"][0] == 216.0
    assert R.apply_core_delta(plan, d) == 1                    # idempotent
    c[0]["outline_um"] = [250.0, 172.8]
    with pytest.raises(SystemExit):
        R.apply_core_delta(plan, d)
    with pytest.raises(SystemExit):
        R.apply_core_delta({"partition_types": {}}, d)
