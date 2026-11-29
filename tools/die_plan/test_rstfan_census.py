"""C-RSTFAN-COPY-UNSEATED: rstfan_census reports RING-RSTFAN-1 copies (report-only, no false green)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rstfan_census as RC  # noqa: E402

# HEAD W13s hd_lep0N_w (855.36 x 1408.32): ring reset relay of coll_i0 on D rst_rl_271 (E edge), its RSTFAN copy drives
# cland_start_raw -> the two FSTART face flops on the W face (coll_o1 y 862..1067, coll_o2 y 342..547).
RTL = """module ot_test_lepw (input clk);
    wire rst_rl_270, rst_rl_271, rst_rl_195, rst_rl_238;
    ot_dp_rrelay u_rrl_271 (.clk(clk), .d(rst_rl_270), .q(rst_rl_271));  // raw wire tap None depth 6 @ (851.0, 1127.4)
    ot_dp_rrelay u_rrl_195 (.clk(clk), .d(rst_rl_194), .q(rst_rl_195));  // raw wire tap None depth 6 @ (17.3, 444.6)
    ot_dp_rrelay u_rrl_238 (.clk(clk), .d(rst_rl_237), .q(rst_rl_238));  // raw wire tap None depth 6 @ (25.9, 884.5)
    wire cland_start_d, cland_start_raw;
    ot_dp_landing_relay u_cland_fstart_coll_o1 (.clk(clk), .rst_raw_n(cland_start_raw), .d(a1), .q(cland_fstart_out_coll_o1));
    ot_dp_landing_relay u_cland_fstart_coll_o2 (.clk(clk), .rst_raw_n(cland_start_raw), .d(a2), .q(cland_fstart_out_coll_o2));
    ot_dp_rrelay u_cland_rst_coll_i0 (.clk(clk), .d(rst_rl_271), .q(cland_reset_coll_i0));
    wire cland_rfan_coll_i0_1;
    (* keep = "true" *) ot_dp_rrelay u_cland_rfan_coll_i0_1 (.clk(clk), .d(rst_rl_271), .q(cland_rfan_coll_i0_1));  // RING-RSTFAN-1 same-cycle copy of u_cland_rst_coll_i0 for its far loads
    assign cland_start_raw = cland_rfan_coll_i0_1;
endmodule
"""


NEAR1, NEAR2 = (950.0, 960.0), (645.0, 655.0)   # in-reach variant: one site can serve D (10, 800) and both faces


def _type(o1=(1145.0, 1155.0), o2=(444.0, 454.0), **kw):
    t = {"module": "ot_test_lepw", "outline_um": [855.36, 1408.32],
         "buses": [{"name": "cland_fstart_out_coll_o1", "face": "W", "window_um": list(o1)},
                   {"name": "cland_fstart_out_coll_o2", "face": "W", "window_um": list(o2)}]}
    t.update(kw)
    return t


def _run(tmp_path, t, rtl=RTL):
    (tmp_path / "w.sv").write_text(rtl)
    return RC.census({"partition_types": {"hd_lep0N_w": t}}, tmp_path, reach=300.0)


def test_one_site_bound_is_half_the_l1_diameter():
    assert RC.one_site_bound([(0, 0), (100, 0)]) == 50.0
    assert RC.one_site_bound([(0, 0), (100, 100)]) == 100.0
    assert RC.one_site_bound([(0, 0), (100, 0), (0, 100)]) == 100.0
    assert RC.one_site_bound([(5, 5)]) == 0.0


def test_lep0N_w_geometry_is_fail_no_single_site(tmp_path):
    rep = _run(tmp_path, _type())
    v = rep["types"]["hd_lep0N_w"]
    (r,) = v["copies"]
    assert r["instance"] == "u_cland_rfan_coll_i0_1" and r["d"] == "rst_rl_271" and r["d_site"] == [851.0, 1127.4]
    assert sorted(x["inst"] for x in r["loads"]) == ["u_cland_fstart_coll_o1", "u_cland_fstart_coll_o2"]
    assert r["bound_um"] > 300 and r["status"] == "FAIL"
    assert v["status"] == "FAIL" and v["n_unseated"] == 1 and v["n_over_reach"] == 1
    assert rep["summary"]["fail_types"] == ["hd_lep0N_w"]


def test_unseated_in_reach_copy_is_unknown_never_pass(tmp_path):
    rtl = RTL.replace("depth 6 @ (851.0, 1127.4)", "depth 6 @ (10.0, 800.0)")
    rep = _run(tmp_path, _type(NEAR1, NEAR2), rtl)
    (r,) = rep["types"]["hd_lep0N_w"]["copies"]
    assert r["bound_um"] <= 300 and r["seat"] is None
    assert r["status"] == "UNKNOWN" and "UNSEATED" in r["why"]


def test_seated_copy_pass_and_fail_by_legs(tmp_path):
    rtl = RTL.replace("depth 6 @ (851.0, 1127.4)", "depth 6 @ (10.0, 800.0)")
    ok = _run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1/q": [20.0, 800.0]}), rtl)
    (r,) = ok["types"]["hd_lep0N_w"]["copies"]
    assert r["status"] == "PASS" and r["d_leg_um"] == 10.0 and r["load_leg_um"] == 175.0
    bad = _run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1/q": [400.0, 800.0]}), rtl)
    (r,) = bad["types"]["hd_lep0N_w"]["copies"]
    assert r["status"] == "FAIL" and r["why"] == "seated with a leg over reach"


def test_unresolved_load_is_unknown(tmp_path):
    rtl = RTL.replace("assign cland_start_raw = cland_rfan_coll_i0_1;",
                      "assign cland_start_raw = cland_rfan_coll_i0_1;\n    ot_x u_mystery (.rst_n(cland_rfan_coll_i0_1));")
    rtl = rtl.replace("depth 6 @ (851.0, 1127.4)", "depth 6 @ (10.0, 800.0)")
    rep = _run(tmp_path, _type(NEAR1, NEAR2, relay_sites={"u_cland_rfan_coll_i0_1/q": [20.0, 800.0]}), rtl)
    (r,) = rep["types"]["hd_lep0N_w"]["copies"]
    assert r["unresolved_loads"] == ["u_mystery"] and r["status"] == "UNKNOWN"


def test_no_copy_type_passes_and_missing_rtl_is_unknown(tmp_path):
    (tmp_path / "a.sv").write_text("module ot_plain (input clk);\nendmodule\n")
    rep = RC.census({"partition_types": {"a": {"module": "ot_plain"}, "b": {"module": "ot_absent"}}}, tmp_path, reach=300.0)
    assert rep["types"]["a"]["status"] == "PASS" and rep["types"]["a"]["n_copies"] == 0
    assert rep["types"]["b"]["status"] == "UNKNOWN"
    assert rep["summary"]["unknown_types"] == ["b"]


def test_cli_is_report_only(tmp_path, capsys):
    (tmp_path / "w.sv").write_text(RTL)
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"hd_lep0N_w": _type()}}))
    out = tmp_path / "r.json"
    assert RC.main([str(plan), str(tmp_path), "--reach", "300", "--json", str(out)]) == 0
    assert "RSTFAN FAIL" in capsys.readouterr().out
    assert json.loads(out.read_text())["summary"]["over_reach"] == 1


def test_rst_reach_construct_rtl_dir_hook_is_report_only(tmp_path, monkeypatch, capsys):
    import rst_reach_construct as RRC
    (tmp_path / "w.sv").write_text(RTL)
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {"hd_lep0N_w": _type()}}))
    monkeypatch.setattr(RRC, "census", lambda raw, path, tree, only: {})
    monkeypatch.setattr(RRC, "summarize", lambda c: {"types": 0})
    out = tmp_path / "c.json"
    assert RRC.main(["census", str(plan), "--rtl-dir", str(tmp_path), "--json", str(out)]) == 0
    doc = json.loads(out.read_text())
    assert doc["rstfan"]["summary"]["fail_types"] == ["hd_lep0N_w"]
    assert "RSTFAN_CENSUS" in capsys.readouterr().out
    out2 = tmp_path / "c2.json"
    assert RRC.main(["census", str(plan), "--json", str(out2)]) == 0
    assert "rstfan" not in json.loads(out2.read_text())


def test_alias_driver_is_not_an_unknown_read(tmp_path):
    rtl = RTL.replace("depth 6 @ (851.0, 1127.4)", "depth 6 @ (10.0, 800.0)")
    rep = _run(tmp_path, _type(NEAR1, NEAR2), rtl)
    (r,) = rep["types"]["hd_lep0N_w"]["copies"]
    assert r["unknown_reads"] == 0 and r["unresolved_loads"] == []


def test_best_site_attains_the_bound():
    pts = [(10.0, 800.0), (0.0, 955.0), (0.0, 650.0), (300.0, 700.0)]
    c = RC.one_site_centre(pts)
    assert max(abs(c[0] - p[0]) + abs(c[1] - p[1]) for p in pts) <= RC.one_site_bound(pts) + 1e-6
