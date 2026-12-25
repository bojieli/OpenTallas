"""KV-AREA-PVTILE side-by-side targets on a small synthetic type: pairs in two rows beside each other with the pin faces towards the
join, the join-face W pair west and E pair east, landing cores off every pin face, nothing overlapping or outside the outline."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvside as R  # noqa: E402


def _core(inst, mod, x, y, w, h, orient="R0"):
    return dict(inst=inst, module=mod, origin_um=[x, y], outline_um=[w, h], orient=orient)


def _type(W=2160.0):
    cores, links = [], {}
    for g, (x, jx) in dict(g1=(51.84, 164.16), g3=(1765.104, 1883.52)).items():
        for i, (y, o, f) in enumerate(((43.2, "R180", "S"), (336.96, "R180", "W"), (1097.28, "R180", "N"), (803.52, "MY", "E"))):
            cores.append(_core(f"{g}_p{i}", "kv3_pv_pair", x, y, 380.16, 190.08, o))
            links[f"{g}_p{i}"] = (f"{g}_j", f)
        cores.append(_core(f"{g}_j", "ot_qwen_tp8_pv_join_t", jx, 604.8, 172.8, 172.8))
    cores.append(_core("cl_join", "kv_cland_w257_ew", 1831.68, 604.8, 41.04, 59.616, "MY"))
    cores.append(_core("cl_face", "kv_cland_w259_ns", 8.64, 241.92, 46.656, 49.68))
    cores.append(_core("cl_pair", "kv_cland_w259_ns", 440.64, 103.68, 46.656, 49.68))
    return dict(outline_um=[W, 1520.64], hard_cores=cores), links


def _apply(t, move, flip):
    out = {}
    for h in t["hard_cores"]:
        o = h.get("orient", "R0")
        out[h["inst"]] = (R._box(h, move.get(h["inst"])), R._orient_after(h, flip), h)
        assert o
    return out


def test_side_by_side():
    t, links = _type()
    move, flip, _ = R.targets(t, links)
    got = _apply(t, move, flip)
    assert move["g1_p1"] == [95.04, 172.8] and move["g1_p0"] == [596.16, 172.8]      # W-face pair west
    assert move["g1_p2"] == [95.04, 1019.52] and move["g1_p3"] == [596.16, 1019.52]  # E-face pair east
    assert move["g1_j"] == [449.28, 604.8] and move["g3_j"] == [1537.92, 604.8]
    assert got["g3_p3"][0][2] == pytest.approx(2064.96)
    assert flip == {"g1_p2": "MX", "g3_p2": "MX"}                                      # upper pairs that faced up
    for i, (box, o, h) in got.items():
        if h["module"] != "kv3_pv_pair":
            continue
        assert R.pin_faces(h, o) == ("N" if box[1] < 604.8 else "S")
    names = list(got)
    for i, a in enumerate(names):
        box, o, h = got[a]
        assert 0 <= box[0] and box[2] <= 2160.0 and 0 <= box[1] and box[3] <= 1520.64, a
        for b in names[i + 1:]:
            assert not R._hit(box, got[b][0]), (a, b)
        if h["module"] == "kv3_pv_pair" or "join" in h["module"]:
            ko = R.keepout(box, R.pin_faces(h, o), side=0.0)
            for b in names:
                if b != a:
                    assert not R._hit(ko, got[b][0]), (a, b)


def test_not_widened():
    t, links = _type(W=1080.0)
    with pytest.raises(SystemExit):
        R.targets(t, links)


def test_groups_without_links():
    t, _ = _type()
    assert [(j["inst"], len(p)) for j, p in R.groups_of(t["hard_cores"])] == [("g1_j", 4), ("g3_j", 4)]


def test_ft_cells_pins_and_windows():
    t, _ = _type()
    t["ft_slots"] = [dict(name="ft0", in_face="S", out_face="N", out_window_um=None, bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[[[51.0, 100.0]]], regs_um=[[51.0, 0.0], [51.0, 100.0]])]
    assert R.clear_ft_cells(t) == 1                       # the cell's right end reached into g1_p0 (x 51.84)
    q = t["ft_slots"][0]["bit_sites_um"][0][0]
    assert q[0] + 1.404 <= 51.84 and t["ft_slots"][0]["regs_um"][1][0] == pytest.approx(q[0])
    raw = dict(partition_types=dict(x=t))
    filled = R.fill_windows(raw, ["x"])
    assert [(k, had) for _n, _i, k, had in filled] == [("in_window_um", False), ("out_window_um", True)]
    t0 = dict(clock=dict(landing_contract=dict(pins=[dict(name="cland_rstart_out", xy_um=[1000.0, 756.0])])))
    t1 = dict(outline_um=[2160.0, 1520.64], hard_cores=[],
              clock=dict(landing_contract=dict(pins=[dict(name="cland_rstart_out", xy_um=[800.0, 700.0])])))
    assert R.restore_collector_pins(t0, t1) == 1 and t1["clock"]["landing_contract"]["pins"][0]["xy_um"] == [1000.0, 756.0]


def test_selpipe_install_refuses(tmp_path):
    f = tmp_path / "x.sv"
    f.write_text("not the drop-in")
    with pytest.raises(SystemExit):
        R.selpipe_install(tmp_path, f)


def _grid(v, step):
    return abs((v - 4.32) / step - round((v - 4.32) / step)) < 1e-3


def test_ft_sites_snap_to_grid_without_overlap():
    t, _ = _type()
    t["ft_slots"] = [dict(name="ft0", bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[[[20.0, 100.0]], [[20.01, 100.02]], [[21.0, 100.0]]])]
    assert R.snap_ft_sites(t) == (3, 3)
    q = [st[0] for st in t["ft_slots"][0]["bit_sites_um"]]
    assert all(_grid(x, 0.054) and _grid(y, 0.27) for x, y in q)
    for i, a in enumerate(q):
        for b in q[i + 1:]:
            assert abs(a[0] - b[0]) >= 1.404 - 1e-6 or abs(a[1] - b[1]) >= 0.27 - 1e-6
    assert R.snap_ft_sites(t) == (0, 3)


def test_pinface_bands_carved_around_landing_bands():
    t, links = _type()
    move, flip, _ = R.targets(t, links)
    for h in t["hard_cores"]:
        h["orient"] = R._orient_after(h, flip)
        h["origin_um"] = move.get(h["inst"], h["origin_um"])
    land = [200.0, 362.0, 230.0, 380.0]                      # on the top (pin) face of g1_p1
    t["clock"] = dict(landing_contract=dict(bands=dict(ft0_i=dict(rect_um=land))))
    bands = R.pinface_bands(t)
    assert bands and all(not R._hit(b[:4], land) for b in bands) and all(b[4] == 35 for b in bands)
    y = [b for b in bands if b[1] == pytest.approx(362.88) and b[0] < 480]
    assert sorted((b[0], b[2]) for b in y) == [(95.04, 199.0), (231.0, 475.2)]


def test_row_emits_no_repeater_bays():
    """die repeater bays are the die's deliverable (die_bays.py, OT_GEN_DIE_BAYS): the row's own M2-M9 keep-outs cost GRT overflow
    and failed the placed-in-rows check on the v12e probe"""
    src = (Path(__file__).resolve().parent / "rows_kv_pvside.py").read_text()
    assert not hasattr(R, "reserve_bays") and "KV-AREA-PVTILE bay" not in src


def test_landing_station_starts_at_its_ring():
    """old behaviour: from_um stayed at the pre-widening point, ~1.5 mm from the landing core"""
    t = dict(hard_cores=[_core("cl_i_x", "kv_cland_w1057_ns", 1978.56, 1404.0, 165.024, 57.024)],
             internal_stations=[dict(conn="bus:i_x", launch="landing ring i_x", from_um=[437.0, 1391.1], to_um=[32.5, 414.4],
                                     regs_um=[[91.7, 1391.04]]),
                                dict(conn="bus:o_y", launch="bus i_y", from_um=[1.0, 2.0], to_um=[3.0, 4.0])])
    assert R.landing_station_sources(t) == [0]
    assert t["internal_stations"][0]["from_um"] == [2061.072, 1403.46]
    assert t["internal_stations"][1]["from_um"] == [1.0, 2.0]
    assert R.landing_station_sources(t) == []


def test_passthrough_stations():
    sv = ("    ot_dp_st #(.W(128)) u_bout_o_v_p (.clk(clk), .rst_n(rst_n), .d(i_a_q[127:0]), .ea(rst_n), .q(o_v_p[127:0]));\n"
          "    ot_dp_st #(.W(128)) u_bout_o_v_p_2 (.clk(clk), .rst_n(rst_n), .d({i_b_q[30:0], i_a_q[96:0]}), .ea(rst_n), .q(x));\n"
          "    ot_dp_st #(.W(8)) u_bout_o_logic (.clk(clk), .rst_n(rst_n), .d(some_net[7:0]), .ea(rst_n), .q(y));\n")
    pt = R.passthrough_outputs(sv)
    assert pt == {"o_v_p": [("i_a", 128)], "o_v_p_2": [("i_a", 97), ("i_b", 31)]}
    t = dict(outline_um=[2160.0, 1520.64], hard_cores=[], internal_stations=[])
    wins = dict(S=[[1670.0, 1690.0, 128, "i_a"], [100.0, 120.0, 31, "i_b"]],
                W=[[760.0, 780.0, 128, "o_v_p"], [40.0, 60.0, 128, "o_v_p_2"]])
    got = R.passthrough_stations(t, wins, pt)
    assert [g[0] for g in got] == ["o_v_p", "o_v_p_2"] and got[0][1] == got[1][1] >= 4          # one family: one depth
    for s in t["internal_stations"]:
        assert R.st_hop(s) <= 405.0 and s["conn"].startswith("bus:o_v_p")
    assert R.passthrough_stations(t, wins, pt) == []


def test_die_sites_leave_the_macros():
    """old behaviour: only die_islands_um was handled; reserved_sites_um rows stayed under macros (32 in kv3_pv_v1n)"""
    core = (100.0, 100.0, 480.0, 290.0)
    row = dict(kind="die_clock_tree", rect_um=[200.0, 150.39, 218.9, 152.55], stack_um=[[200.0, 150.39, 201.566, 151.74]])
    ck = dict(die_islands_um=[[300.0, 200.07, 302.7, 200.88], [10.0, 10.0, 12.7, 10.81]], reserved_sites_um=[row])
    t0 = dict(clock=ck)
    t1 = dict(outline_um=[2160.0, 1520.64], hard_cores=[], clock=dict(die_islands_um=[[0, 0, 1, 1]]))
    moves = R.reseat_die_sites(t0, t1, [core])
    assert [m[0] for m in moves] == ["die_island 0", "reserved 0 die_clock_tree"]
    sites = R.die_sites(t1)
    assert len(sites) == 3 and all(not R._hit(r, core) for _l, r, _x in sites)
    assert t1["clock"]["die_islands_um"][1] == [10.0, 10.0, 12.7, 10.81]
    new = t1["clock"]["reserved_sites_um"][0]
    dx, dy = new["rect_um"][0] - 200.0, new["rect_um"][1] - 150.39
    assert new["stack_um"][0][0] == pytest.approx(200.0 + dx) and new["stack_um"][0][1] == pytest.approx(150.39 + dy)
    assert dx / 0.054 == pytest.approx(round(dx / 0.054)) and dy / 0.27 == pytest.approx(round(dy / 0.27))
    assert t0["clock"]["reserved_sites_um"][0]["rect_um"] == [200.0, 150.39, 218.9, 152.55]


def test_die_obstacles_include_plan_boxes():
    """old behaviour: only the placement box (shifted by the track offset) was an obstacle, so a spot could stay 0.2 um under the
    plan box of a join (kv3_pv_v1n)"""
    t = dict(hard_cores=[_core("j", "ot_qwen_tp8_pv_join_t", 2609.28, 604.8, 172.8, 172.8)],
             contents=[dict(inst="m", origin_um=[10.0, 10.0], outline_um=[5.0, 5.0])])
    ob = R.die_obstacles(t, [[2609.664, 604.8, 2782.464, 777.6]])
    spot = [2606.8, 664.74, 2609.5, 665.55]
    assert not R._hit(spot, ob[0]) and any(R._hit(spot, b) for b in ob) and len(ob) == 3


def _plan_dir(tmp_path):
    import json
    por, repo = tmp_path / "por", tmp_path / "repo"
    (por / "cores").mkdir(parents=True)
    (repo / "lef").mkdir(parents=True)
    t = dict(hard_cores=[dict(inst="p", pins_file="cores/p_pins.json", lef="lef/p.lef")], clock=dict(sink_bins_file="lef/bins.json"))
    raw = dict(partition_types={"kv3_pv_x": t})
    for f in (por / "core_conns.json", por / "cores/p_pins.json", repo / "lef/p.lef", repo / "lef/bins.json"):
        f.write_text("{}")
    (por / "plan.json").write_text(json.dumps(raw))
    return por, repo, raw


def test_inputs_present(tmp_path):
    por, repo, raw = _plan_dir(tmp_path)
    R.require_inputs(por / "plan.json", raw, ["kv3_pv_x"], repo)


def test_bare_dir_fails_and_lists_inputs(tmp_path):
    por, repo, raw = _plan_dir(tmp_path)
    bare = tmp_path / "bare"
    bare.mkdir()
    (bare / "plan.json").write_text((por / "plan.json").read_text())
    with pytest.raises(SystemExit) as e:
        R.main([str(bare / "plan.json"), str(bare / "out.json"), str(bare / "ev.json"), "--repo", str(repo), "--types", "kv3_pv_x",
                "--tools", str(_tools())])
    assert "core_conns" in str(e.value) and "cores/p_pins.json" in str(e.value)
    assert not (bare / "out.json").exists() and not (bare / "plan.json.filled.json").exists()
    import rows_kv_pvlanefix as LF
    with pytest.raises(SystemExit) as e:
        LF.main([str(bare / "plan.json"), str(bare / "out.json"), "--repo", str(repo), "--tools", str(_tools())])
    assert "core_conns" in str(e.value)


def _tools():
    import os
    return os.environ.get("OT_KVS_TOOLS") or Path(__file__).resolve().parent


def test_declare_tap_follow():
    t0 = dict(hard_cores=[dict(inst="p", origin_um=[0, 0])], clock={})
    t1 = dict(hard_cores=[dict(inst="p", origin_um=[0, 0])], clock={})
    assert not R.declare_tap_follow(t0, t1) and "tap_follow_cores" not in t1["clock"]
    t1["hard_cores"][0]["origin_um"] = [100, 0]
    assert R.declare_tap_follow(t0, t1) and t1["clock"]["tap_follow_cores"]


def test_tap_follow_check_rules():
    sys.path.insert(0, str(_tools()))
    import landing_remap as LM
    core = lambda x, y: dict(inst="p", origin_um=[x, y], outline_um=[380.16, 190.08], orient="MY")
    t0 = dict(hard_cores=[core(14.736, 803.52)])
    pins = [dict(name="fclk_out_x", kind="clock", dir="out", xy_um=[1629.0, 1518.0], source_clock_port="clk_t73",
                 source_clock_tap="clk_t73")]
    ck = dict(tap_mode="density", tap_radius_um=200.0, landing_contract=dict(pins=pins), tap_group=dict(fixed_taps=dict(f="clk_t5")))
    t1 = dict(hard_cores=[core(95.04, 1019.52)], clock=ck)
    g0 = {"clk_t5": ((500.0, 500.0), frozenset({(500.0, 500.0)})), "clk_t73": ((178.2, 794.8), frozenset({(178.2, 793.8)}))}
    g1 = {"clk_t8": ((510.0, 500.0), frozenset({(500.0, 500.0)})), "clk_t9": ((1620.0, 1503.0), frozenset({(1.0, 1.0)})),
          "clk_t73": ((178.2, 794.8), frozenset({(2.0, 2.0)}))}
    with pytest.raises(LM.RemapError, match="no declared image"):
        R.tap_follow_check(LM, "t", t0, t1, g0, g1)
    ck["tap_follow_cores"] = True
    assert R.tap_follow_check(LM, "t", t0, t1, g0, g1) == dict(names=1, exports=1, over_reach=0)
    assert pins[0]["source_clock_tap"] == "clk_t73"                      # the check works on a copy
    rows, exports = LM.follow_remap("t", t0, t1, g0, g1)
    assert pins[0]["source_clock_port"] == pins[0]["source_clock_tap"] == "clk_t9"     # export: nearest its own pin
    assert ck["tap_group"]["fixed_taps"]["f"] == "clk_t8" and rows[0]["shared_sinks"] == 1
    ck["tap_group"]["fixed_taps"]["f"] = "clk_t5"
    g1["clk_t8"] = ((510.0, 500.0), frozenset({(3.0, 3.0)}))              # nearest site only: refused
    with pytest.raises(LM.RemapError, match="nearest site only"):
        R.tap_follow_check(LM, "t", t0, t1, g0, g1)


def test_plan_dir_stages_the_input_and_still_fails_when_files_are_missing(tmp_path):
    import json
    por, repo, raw = _plan_dir(tmp_path)
    work = tmp_path / "work"
    work.mkdir()
    (work / "plan.json").write_text(json.dumps(raw))
    staged = Path(R.stage_plan(work / "plan.json", por))
    assert staged.parent == por and json.loads(staged.read_text()) == raw
    R.require_inputs(staged, raw, ["kv3_pv_x"], repo)
    assert R.stage_plan(por / "plan.json", por) == str(por / "plan.json")
    empty = tmp_path / "empty"
    empty.mkdir()
    import rows_kv_pvlanefix as LF
    for call in (lambda: R.main([str(work / "plan.json"), str(work / "o.json"), str(work / "e.json"), "--repo", str(repo), "--types",
                                 "kv3_pv_x", "--tools", str(_tools()), "--plan-dir", str(empty)]),
                 lambda: LF.main([str(work / "plan.json"), str(work / "o.json"), "--repo", str(repo), "--tools", str(_tools()),
                                  "--plan-dir", str(empty)])):
        with pytest.raises(SystemExit) as e:
            call()
        assert "core_conns" in str(e.value) and "cores/p_pins.json" in str(e.value)
