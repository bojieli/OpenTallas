"""C-RSTFAN-COPY-UNSEATED: rstfan_census reports RING-RSTFAN-1 copies (report-only, no false green)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rstfan_census as RC  # noqa: E402

# HEAD W13s hd_lep0N_w (855.36 x 1408.32): ring reset relay of coll_i0 on D rst_rl_271 (E edge), its RSTFAN copy drives
# cland_start_raw -> the two FSTART face flops on the W face (test windows: coll_o1 y 1145..1155, coll_o2 y 444..454).
RTL = """module ot_test_lepw (input clk);
    wire rst_rl_270, rst_rl_271, rst_rl_195, rst_rl_238;
    ot_dp_rrelay u_rrl_271 (.clk(clk), .d(rst_rl_270), .q(rst_rl_271));  // raw wire tap None depth 6 @ (851.0, 1127.4)
    ot_dp_rrelay u_rrl_195 (.clk(clk), .d(rst_rl_194), .q(rst_rl_195));  // raw wire tap None depth 6 @ (17.3, 444.6)
    wire cland_start_d, cland_start_raw;
    ot_dp_landing_relay u_cland_fstart_coll_o1 (.clk(clk), .rst_raw_n(cland_start_raw), .d(a1), .q(cland_fstart_out_coll_o1));
    ot_dp_landing_relay u_cland_fstart_coll_o2 (.clk(clk), .rst_raw_n(cland_start_raw), .d(a2), .q(cland_fstart_out_coll_o2));
    ot_dp_rrelay u_cland_rst_coll_i0 (.clk(clk), .d(rst_rl_271), .q(cland_reset_coll_i0));
    wire cland_rfan_coll_i0_1;
    (* keep = "true" *) ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1));  // RING-RSTFAN-1 same-cycle copy of u_cland_rst_coll_i0 for its far loads
    assign cland_start_raw = cland_rfan_coll_i0_1;
endmodule
"""
NEAR_D = "depth 6 @ (10.0, 800.0)"
NEAR1, NEAR2 = (950.0, 960.0), (645.0, 655.0)   # in-reach variant: one site can serve D (10, 800) and both faces
GOOD_SEAT = {"u_cland_rfan_coll_i0_1/q": [20.0, 800.0]}


def near(rtl=RTL):
    return rtl.replace("depth 6 @ (851.0, 1127.4)", NEAR_D)


def _type(o1=(1145.0, 1155.0), o2=(444.0, 454.0), **kw):
    t = {"module": "ot_test_lepw", "outline_um": [855.36, 1408.32],
         "buses": [{"name": "cland_fstart_out_coll_o1", "face": "W", "window_um": list(o1)},
                   {"name": "cland_fstart_out_coll_o2", "face": "W", "window_um": list(o2)}]}
    t.update(kw)
    return t


def _run(tmp_path, t, rtl=RTL, reach=300.0):
    (tmp_path / "w.sv").write_text(rtl)
    return RC.census({"partition_types": {"hd_lep0N_w": t}}, tmp_path, reach=reach)


def _row(rep):
    (r,) = rep["types"]["hd_lep0N_w"]["copies"]
    return r


def test_one_site_bound_and_centre():
    assert RC.one_site_bound([(0, 0), (100, 0)]) == 50.0
    assert RC.one_site_bound([(0, 0), (100, 100)]) == 100.0
    assert RC.one_site_bound([(0, 0), (100, 0), (0, 100)]) == 100.0
    assert RC.one_site_bound([(5, 5)]) == 0.0
    pts = [(10.0, 800.0), (0.0, 955.0), (0.0, 650.0), (300.0, 700.0)]
    c = RC.one_site_centre(pts)
    assert max(abs(c[0] - p[0]) + abs(c[1] - p[1]) for p in pts) <= RC.one_site_bound(pts) + 1e-6


def test_lep0N_w_geometry_is_fail_no_single_site(tmp_path):
    rep = _run(tmp_path, _type())
    v = rep["types"]["hd_lep0N_w"]
    r = _row(rep)
    assert r["instance"] == "u_cland_rfan_coll_i0_1" and r["d"] == "rst_rl_271" and r["d_site"] == [851.0, 1127.4]
    assert r["d_relay"] == "u_rrl_271" and r["d_site_source"] == "rtl reset-tree site"
    assert sorted(x["inst"] for x in r["loads"]) == ["u_cland_fstart_coll_o1", "u_cland_fstart_coll_o2"]
    assert r["bound_um"] > 300 and r["status"] == "FAIL"
    assert v["status"] == "FAIL" and v["n_unseated"] == 1 and v["n_over_reach"] == 1
    assert rep["summary"]["fail_types"] == ["hd_lep0N_w"]


def test_unseated_in_reach_copy_is_unknown_never_pass(tmp_path):
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2), near()))
    assert r["bound_um"] <= 300 and r["seat"] is None and r["unknown_reads"] == 0
    assert r["status"] == "UNKNOWN" and "UNSEATED" in r["why"]


def test_seated_copy_pass_and_fail_by_legs(tmp_path):
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites=GOOD_SEAT), near()))
    assert r["status"] == "PASS" and r["d_leg_um"] == 10.0 and r["load_leg_um"] == 175.0 and "plan-level" in r["why"]
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1/q": [400.0, 800.0]}), near()))
    assert r["status"] == "FAIL" and r["why"] == "seated with a leg over reach"
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1.q": [20.0, 800.0]}), near()))
    assert r["status"] == "PASS"       # '.q' separator form


# finding 1: a plan relay_sites seat of the D relay wins over the RTL tree site (reset_tree relay_sites_win)
def test_plan_seat_of_d_relay_overrides_rtl_site(tmp_path):
    seats = dict(GOOD_SEAT, **{"u_rrl_271/q": [840.0, 100.0]})
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites=seats), near()))
    assert r["d_site"] == [840.0, 100.0] and r["d_site_source"].startswith("plan relay_sites")
    assert r["status"] == "FAIL"
    t = _type(NEAR1, NEAR2, relay_sites=seats, reset={"relay_sites_win": False})
    r = _row(_run(tmp_path, t, near()))
    assert r["d_site"] == [10.0, 800.0] and r["status"] == "PASS"


# finding 2: every u_cland_rfan_* instance is enumerated; an unparsable form is UNKNOWN, never a silent PASS
@pytest.mark.parametrize("inst", [
    "ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1[0]));",
    "ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(\\\\rst_rl_271 ), .q(cland_rfan_coll_i0_1));",
    "ot_other u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1));",
    "ot_dp_rrelay u_cland_rfan_coll_i0_1 (clk, rst_rl_271, cland_rfan_coll_i0_1);",
])
def test_unrecognised_copy_form_is_unknown(tmp_path, inst):
    rtl = RTL.replace('(* keep = "true" *) ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1));', inst)
    rep = _run(tmp_path, _type(), rtl)
    r = _row(rep)
    assert r["status"] == "UNKNOWN" and r["why"] == "copy form not recognised"
    assert rep["types"]["hd_lep0N_w"]["status"] == "UNKNOWN"


@pytest.mark.parametrize("inst", [
    "ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .q(cland_rfan_coll_i0_1), .d(rst_rl_271));",
    "ot_dp_rrelay_nl #(.W(1)) u_cland_rfan_coll_i0_1 (\n        .clk(clk),\n        .d (rst_rl_271),\n        .q( cland_rfan_coll_i0_1 ));",
    "/* kept */ (* keep = \"true\" *) ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1));",
])
def test_copy_forms_without_comment_are_parsed(tmp_path, inst):
    rtl = RTL.replace('(* keep = "true" *) ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1));  // RING-RSTFAN-1 same-cycle copy of u_cland_rst_coll_i0 for its far loads', inst)
    r = _row(_run(tmp_path, _type(), rtl))
    assert r["d"] == "rst_rl_271" and r["status"] == "FAIL"


# finding 3: compare unrounded
def test_reach_compare_is_unrounded(tmp_path):
    seat = {"u_cland_rfan_coll_i0_1/q": [10.0, 800.0]}
    rtl = near()
    t = _type((1099.9, 1100.18), NEAR2, relay_sites=seat)   # o1 load at (0, 1100.04): load leg 10 + 300.04
    r = _row(_run(tmp_path, t, rtl, reach=310.0))
    assert r["load_leg_um"] == 310.04 and r["status"] == "FAIL"


# finding 4: malformed seats are UNKNOWN; the rst_reach_construct hook never changes the exit code and keeps --json
@pytest.mark.parametrize("bad", [[20.0], "x", {"x": 1}, [20.0, "y"], [True, 1.0], [1.0, 2.0, 3.0]])
def test_malformed_seat_is_unknown(tmp_path, bad):
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1/q": bad}), near()))
    assert r["status"] == "UNKNOWN" and r["why"].startswith("malformed seat")


def test_rst_reach_construct_hook_errors_are_report_only(tmp_path, monkeypatch, capsys):
    import rst_reach_construct as RRC
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"hd_lep0N_w": _type()}}))
    monkeypatch.setattr(RRC, "census", lambda raw, path, tree, only: {})
    monkeypatch.setattr(RRC, "summarize", lambda c: {"types": 0})
    monkeypatch.setattr(RC, "census", lambda *a, **k: (_ for _ in ()).throw(ValueError("boom")))
    out = tmp_path / "c.json"
    assert RRC.main(["census", str(plan), "--rtl-dir", str(tmp_path), "--json", str(out)]) == 0
    assert json.loads(out.read_text())["rstfan"]["error"].startswith("ValueError")
    assert 'RSTFAN_CENSUS {"error"' in capsys.readouterr().out


# finding 5: the reach comes from the plan, never loosened by the env
def test_reach_from_plan_not_env(tmp_path, monkeypatch):
    import cbc_rules
    monkeypatch.setenv("OT_RESET_HOP_CAP_UM", "5000")
    (tmp_path / "w.sv").write_text(RTL)
    rep = RC.census({"partition_types": {"hd_lep0N_w": _type()}}, tmp_path)
    assert rep["reach_um"] == min(300.0, 405.0) == cbc_rules.RESET_HOP_CAP_UM
    assert rep["reach_source"] == "cbc_rules.RESET_HOP_CAP_UM"
    monkeypatch.setattr(cbc_rules, "plan_reset_hop_cap", lambda plan: 250.0)
    rep = RC.census({"partition_types": {"hd_lep0N_w": _type()}}, tmp_path)
    assert rep["reach_um"] == 250.0 and rep["reach_source"] == "plan reset hop cap"


# finding 6 / 7: only the plan module's body; a missing module is UNKNOWN (no fallback); duplicates recorded
def test_module_body_slice_and_missing_module(tmp_path):
    other = RTL.replace("module ot_test_lepw", "module ot_other_mod")
    (tmp_path / "w.sv").write_text("module ot_test_lepw (input clk);\nendmodule\n" + other)
    rep = RC.census({"partition_types": {"hd_lep0N_w": _type(), "x": {"module": "ot_absent"}}}, tmp_path, reach=300.0)
    assert rep["types"]["hd_lep0N_w"]["status"] == "PASS" and rep["types"]["hd_lep0N_w"]["n_copies"] == 0
    assert rep["types"]["x"]["status"] == "UNKNOWN" and "ot_absent" in rep["types"]["x"]["why"]
    (tmp_path / "dup.sv").write_text(RTL)
    (tmp_path / "w.sv").write_text(RTL)
    rep = RC.census({"partition_types": {"hd_lep0N_w": _type()}}, tmp_path, reach=300.0)
    assert len(rep["types"]["hd_lep0N_w"]["duplicate_modules"]) == 2 and rep["warnings"]


# finding 8: a seat outside the outline is UNKNOWN; best site clamped; --types typo warned
def test_seat_outside_outline_and_clamp(tmp_path):
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1/q": [-5.0, 800.0]}), near()))
    assert r["status"] == "UNKNOWN" and "outside" in r["why"]
    r = _row(_run(tmp_path, _type(), RTL))
    o = [855.36, 1408.32]
    assert 0 <= r["best_site_um"][0] <= o[0] and 0 <= r["best_site_um"][1] <= o[1]
    (tmp_path / "w.sv").write_text(RTL)
    rep = RC.census({"partition_types": {"hd_lep0N_w": _type()}}, tmp_path, types={"hd_lep0N_w", "nope"}, reach=300.0)
    assert rep["warnings"] == ["--types nope: not a plan type"]


# finding 9: only the copy's own statement and an alias's own assign are skipped; other reads are unknown
def test_other_driver_like_statements_are_unknown_reads(tmp_path):
    extra = "\n    assign cland_rfan_coll_i0_1 = other_net;\n    ot_x u_m (.q(cland_rfan_coll_i0_1));"
    rtl = near(RTL.replace("endmodule", extra + "\nendmodule"))
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites=GOOD_SEAT), rtl))
    assert r["unknown_reads"] == 2 and r["status"] == "UNKNOWN"


def test_two_level_alias_chain_and_load_forms(tmp_path):
    rtl = near(RTL.replace("assign cland_start_raw = cland_rfan_coll_i0_1;",
                           "assign mid_raw = cland_rfan_coll_i0_1;\n    assign cland_start_raw = mid_raw;"))
    rtl = rtl.replace("ot_dp_landing_relay u_cland_fstart_coll_o2 (.clk(clk), .rst_raw_n(cland_start_raw),",
                      "(* keep *) ot_dp_landing_relay #(.W(1)) u_cland_fstart_coll_o2 (\n        .clk(clk),\n        .rst_raw_n (cland_start_raw),")
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites=GOOD_SEAT), rtl))
    assert sorted(x["inst"] for x in r["loads"]) == ["u_cland_fstart_coll_o1", "u_cland_fstart_coll_o2"]
    assert r["unknown_reads"] == 0 and r["status"] == "PASS"
    bit = rtl.replace(".rst_raw_n(cland_start_raw), .d(a1)", ".rst_raw_n(cland_start_raw[0]), .d(a1)")
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites=GOOD_SEAT), bit))
    assert r["unknown_reads"] == 1 and r["status"] == "UNKNOWN"


def test_unresolved_load_is_unknown_and_partial_fail_says_so(tmp_path):
    rtl = RTL.replace("assign cland_start_raw = cland_rfan_coll_i0_1;",
                      "assign cland_start_raw = cland_rfan_coll_i0_1;\n    ot_x u_mystery (.rst_n(cland_rfan_coll_i0_1));")
    r = _row(_run(tmp_path, _type(NEAR1, NEAR2, relay_sites=GOOD_SEAT), near(rtl)))
    assert r["unresolved_loads"] == ["u_mystery"] and r["status"] == "UNKNOWN" and r["best_site_partial"]
    r = _row(_run(tmp_path, _type(), rtl))
    assert r["status"] == "FAIL" and "unresolved" in r["why"]


def test_block_comments_are_ignored(tmp_path):
    rtl = RTL.replace("endmodule", "/* ot_dp_rrelay u_cland_rfan_ghost_1 (.clk(clk), .d(x), .q(y)); */\nendmodule")
    rep = _run(tmp_path, _type(), rtl)
    assert [r["instance"] for r in rep["types"]["hd_lep0N_w"]["copies"]] == ["u_cland_rfan_coll_i0_1"]


def test_cli_is_report_only(tmp_path, capsys):
    (tmp_path / "w.sv").write_text(RTL)
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"hd_lep0N_w": _type()}}))
    out = tmp_path / "r.json"
    assert RC.main([str(plan), str(tmp_path), "--reach", "300", "--json", str(out)]) == 0
    assert "RSTFAN FAIL" in capsys.readouterr().out
    assert json.loads(out.read_text())["summary"]["over_reach"] == 1


def test_rst_reach_construct_without_rtl_dir_is_byte_identical(tmp_path, monkeypatch, capsys):
    import rst_reach_construct as RRC
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"hd_lep0N_w": _type()}}))
    (tmp_path / "w.sv").write_text(RTL)
    monkeypatch.setattr(RRC, "census", lambda raw, path, tree, only: {"hd_lep0N_w": {"rstreach": []}})
    monkeypatch.setattr(RRC, "summarize", lambda c: {"types": 1})
    o1, o2 = tmp_path / "a.json", tmp_path / "b.json"
    assert RRC.main(["census", str(plan), "--json", str(o1)]) == 0
    out1 = capsys.readouterr().out
    assert out1 == json.dumps({"types": 1}) + "\n"
    assert o1.read_text() == json.dumps(dict(summary={"types": 1}, types={"hd_lep0N_w": {"rstreach": []}}), indent=1) + "\n"
    assert RRC.main(["census", str(plan), "--rtl-dir", str(tmp_path), "--json", str(o2)]) == 0
    out2 = capsys.readouterr().out
    assert out2.startswith(out1) and "RSTFAN_CENSUS" in out2
    d2 = json.loads(o2.read_text())
    assert d2["rstfan"]["summary"]["fail_types"] == ["hd_lep0N_w"]
    assert {k: v for k, v in d2.items() if k != "rstfan"} == json.loads(o1.read_text())
