"""tests for signoff.py (no docker: parsing, discovery, record checks and the verdict)."""
import json
import sys
import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff  # noqa: E402

GOOD_SDC = """create_clock -name clk -period 833.0000 [get_ports {ck}]
create_clock -name vclk -period 833.0000
set_clock_latency -source 250.0000 [get_clocks vclk]
set_clock_uncertainty 60.0000 -setup [all_clocks]
set_clock_uncertainty 25.0000 -hold [all_clocks]
set_clock_uncertainty -from [get_clocks vclk] -to [get_clocks clk] -setup 30.0000
set_clock_uncertainty -from [get_clocks clk] -to [get_clocks vclk] -setup 30.0000
set_clock_uncertainty -from [get_clocks vclk] -to [get_clocks clk] -hold 12.5000
set_clock_uncertainty -from [get_clocks clk] -to [get_clocks vclk] -hold 12.5000
set non_clk_in [all_inputs -no_clocks]
set_input_delay -max 166.6000 -clock vclk $non_clk_in
set_input_delay -min -40.0000 -clock vclk $non_clk_in
set_output_delay -max 166.6000 -clock vclk [all_outputs]
set_output_delay -min 0.0000 -clock vclk [all_outputs]
set_load 2 [all_outputs]
"""


def test_global_uncertainty_ignores_edge_directed_seam_commands():
    sdc = GOOD_SDC + """set_clock_uncertainty -rise_from [get_clocks vclk] -fall_to [get_clocks clk] -setup 30.0
set_clock_uncertainty -fall_from [get_clocks clk] -rise_to [get_clocks vclk] -hold 12.5
"""
    assert signoff.sdc_uncertainty(sdc) == {"setup": 60.0, "hold": 25.0}


# the pre-4b7b2b3e64 core-kit form: no min output delay (sender hold waived), min input 0
OLD_SDC = GOOD_SDC.replace("set_input_delay -min -40.0000", "set_input_delay -min 0.0000").replace(
    "set_output_delay -min 0.0000 -clock vclk [all_outputs]\n", "").replace(
    "set_output_delay -max 166.6000", "set_output_delay 166.6000")


def session_text(tt_setup=12.0, ss_setup=-150.0, ff_hold=3.0, spread_tt=40.0, slew=0, unconstrained=0, done=True,
                 pair_setup=30.0, pair_hold=25.0, pg_open=0):
    out = {}
    for c, (smax, smin, sp) in dict(ss=(ss_setup, 30.0, 50.0), ff=(150.0, ff_hold, 30.0),
                                    tt=(tt_setup, 10.0, spread_tt)).items():
        L = [f"SO CORNER {c.upper()}", "SO PARASITICS spef", "SO DESIGN blk", "SO CELLS 1000",
             "SO CLOCK_PORTS ck", "SO INPUTS a b", "SO OUTPUTS y", "SO CLOCKS clk vclk", "SO VCLKS vclk",
             "SO PERIOD clk 833", "SO PERIOD vclk 833",
             f"SO PG 2000 {pg_open} " + ("u1/VDD" if pg_open else "-"),
             f"SO SDC_WNS_MAX {smax}", f"SO SDC_WNS_MIN {smin + 5}", "SO SDC_TNS_MAX 0", "SO SDC_TNS_MIN 0",
             "SO SDC_NVIOL_MAX 0", "SO SDC_NVIOL_MIN 0", "SO OVERLAY applied vclk in_min -40 out_min 0",
             f"SO STD_WNS_MAX {smax}", f"SO STD_WNS_MIN {smin}", "SO STD_TNS_MAX 0",
             f"SO STD_TNS_MIN {min(0, smin)}", "SO STD_NVIOL_MAX 0", f"SO STD_NVIOL_MIN {1 if smin < 0 else 0}",
             f"SO SLEW_VIOL {slew}", "SO CAP_VIOL 0", "SO FANOUT_MAX 12 n1", "SO FANOUT_VIOL 0",
             "SO_PATH_BEGIN CHECK_SETUP",
             f"Warning: There are {unconstrained} unconstrained endpoints." if unconstrained else "",
             "SO_PATH_END",
             "SO_CK 1 250.0 clk", f"SO_CK 1 {250.0 + sp} clk", "SO_CK 0 260.0 clk", "SO CK_ERRORS 0",
             "SO OCV5_WNS_MAX -3", "SO OCV5_WNS_MIN -1",
             "SO PAIR_COUNTS regs 3 no_clock_arrival 0 data_pins 3 pairs 2 inter_clock 0", "SO PAIR_METHOD tag",
             f"SO PAIR_max n 2 worst {pair_setup} bounded 0 signed {-pair_setup} launch a capture b crpr 4.0 p99_raw 31 "
             "searched 1 nopath 0 verify 0.010",
             f"SO PAIR_min n 2 worst {pair_hold} bounded 0 signed {pair_hold} launch a capture b crpr 4.0 p99_raw 26 "
             "searched 1 nopath 0 verify 0.020", "SO PAIR_SECONDS 1", "SO PAIR_DONE 1"]
        if done:
            L.append("SO DONE 1")
        out[c] = "\n".join(L)
    return out


def record(**kw):
    rec = dict(name="blk", corners={})
    for c, t in session_text(**{k: v for k, v in kw.items() if k in ("tt_setup", "ss_setup", "ff_hold", "spread_tt", "slew",
                                                                         "unconstrained", "done", "pair_setup", "pair_hold", "pg_open")}).items():
        r = signoff.corner_result(signoff.parse_session(t))
        r.update(corner=c, macro_missing=[])
        rec["corners"][c] = r
    rec["sdc_lint"] = dict(verdict=kw.get("sdc", "PASS"))
    rec["face_guard"] = dict(verdict=kw.get("fg", "PASS"))
    rec["route"] = dict(drc=kw.get("drc", 0), antenna_nets=kw.get("ant", 0), drc_source="t", antenna_source="t")
    # COORD 10-25: a per-corner FF insertion reference is required (ff_ref_missing otherwise)
    # (default: a bound at the session's own pin-flop means, so the clock insertion check is neutral here)
    m = {c: (rec["corners"].get(c, {}).get("insertion_pinflops") or {}).get("mean") for c in ("tt", "ff")}
    rec["policy"] = kw.get("policy", dict(ff_vclk="sdc", insertion_bound=dict(
        tt=m["tt"] if m["tt"] is not None else 250.0, ff=(m["ff"] if m["ff"] is not None else 202.5) - 1.0, tol=40.0)))
    return rec


def test_parse_session_values():
    r = signoff.corner_result(signoff.parse_session(session_text()["tt"]))
    assert r["done"] and r["sdc_wns_max"] == 12.0 and r["std_wns_min"] == 10.0
    assert r["insertion_pinflops"]["spread"] == 40.0 and r["insertion_pinflops"]["n"] == 2
    assert r["insertion_all"]["n"] == 3
    assert r["inputs"] == ["a", "b"] and r["clock_ports"] == ["ck"] and r["vclks"] == ["vclk"]
    assert r["periods"] == {"clk": 833.0, "vclk": 833.0}


def test_signed_when_everything_passes():
    rec = signoff.evaluate(record())
    assert rec["verdict"] == "SIGNED", rec["reasons"]
    # SS is information only (owner 2026-10-24): a deeply negative SS setup never blocks
    assert rec["checks"]["ss"]["verdict"] == "REPORT" and rec["checks"]["ss"]["setup_wns_ps"] == -150.0


def test_tt_setup_fail():
    rec = signoff.evaluate(record(tt_setup=-0.5))
    assert rec["verdict"] == "NOT SIGNED" and any(r.startswith("setup_tt: FAIL") for r in rec["reasons"])


def test_ss_drv_is_information_only():
    rec = record()
    rec["corners"]["ss"]["slew_viol"] = 40.0
    assert signoff.evaluate(rec)["verdict"] == "SIGNED"


def test_default_corners_are_tt_ff():
    assert signoff.CORNERS == ("tt", "ff") and "ss" not in signoff.BLOCKING


def test_ff_hold_uses_standard_overlay():
    rec = signoff.evaluate(record(ff_hold=-2.0))
    h = rec["checks"]["hold_ff"]
    assert h["verdict"] == "FAIL" and h["wns_ps"] == -2.0 and h["sdc_wns_ps"] == 3.0


def test_ff_hold_missing_overlay_is_not_run():
    for overlay in (None, "", "skipped vclks 0", "skipped vclks 2"):
        for slack in (12.0, -2.0):
            rec = record(ff_hold=slack)
            rec["corners"]["ff"]["overlay"] = overlay
            rec = signoff.evaluate(rec)
            h = rec["checks"]["hold_ff"]
            assert h["verdict"] == "NOT RUN"
            assert h["wns_ps"] == slack  # retain the diagnostic raw-SDC result
            assert "overlay was not applied" in h["reason"]
            assert rec["verdict"] == "NOT SIGNED"


def test_spread_over_80_is_information_only():
    rec = signoff.evaluate(record(spread_tt=85.4))
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    assert rec["checks"]["clock"]["spread_info_only"]


def test_related_pair_skew_over_target_is_info_and_missing_blocks():
    rec = signoff.evaluate(record(pair_setup=85.4))         # COORD 10-31 08:05, OWNER 12.25/12.28
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    assert rec["checks"]["clock"]["pair_skew_info_only"] and not rec["checks"]["clock"]["problems"]
    assert any("TT setup related pair skew 85.4 ps > 80 (a -> b)" in p for p in rec["checks"]["clock"]["pair_skew_info"])
    rec = record()
    del rec["corners"]["ff"]["pair_skew"]
    assert signoff.evaluate(rec)["checks"]["clock"]["verdict"] == "FAIL"
    rec = record()
    rec["corners"]["tt"]["pair_skew"]["done"] = False
    assert signoff.evaluate(rec)["checks"]["clock"]["verdict"] == "FAIL"


def test_pair_skew_parsed_from_session():
    ps = record()["corners"]["ff"]["pair_skew"]
    assert ps["done"] and ps["counts"]["pairs"] == 2
    h = ps["checks"]["min"]
    assert h["worst_abs_ps"] == 25.0 and h["worst_signed_ps"] == 25.0 and h["worst_crpr_ps"] == 4.0
    assert h["worst_launch"] == "a" and h["worst_capture"] == "b" and not h["bounded"]
    assert ps["checks"]["max"]["worst_signed_ps"] == -30.0


def test_pair_skew_at_target_silent_and_hold_side_reported_at_ff():
    assert not signoff.evaluate(record(pair_hold=80.0))["checks"]["clock"]["pair_skew_info"]
    rec = signoff.evaluate(record(pair_hold=80.5))
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    assert any(p.startswith("FF hold related pair skew 80.5") for p in rec["checks"]["clock"]["pair_skew_info"])


def test_pair_skew_verify_mismatch_blocks():
    rec = record()
    rec["corners"]["tt"]["pair_skew"]["checks"]["min"]["verify_ps"] = 3.0
    rec = signoff.evaluate(rec)
    assert rec["checks"]["clock"]["verdict"] == "FAIL"
    assert any("cross-check" in p for p in rec["checks"]["clock"]["problems"])


def test_session_measures_pairs_before_source_latency_zeroing():
    t = signoff.session_tcl("tt", [], "/base/6_final.spef")
    assert t.index("ot_ps_measure") < t.index("set_clock_latency -source 0")
    assert t.index("unset_timing_derate") < t.index("ot_ps_measure")
    assert t.count("read_sdc /sdc/golden.sdc") == 1
    assert "@PAIR" not in t and "proc ot_ps_measure" in t


def test_insertion_target():
    rec = signoff.evaluate(record(), insertion_target=250.0)
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    rec = signoff.evaluate(record(), insertion_target=150.0)   # OWNER 11-03 19:12: window = information for die STA
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    assert any("pin-flop insertion" in p for p in rec["checks"]["clock"]["insertion_band_info"])


def test_drv_unconstrained_drc_antenna():
    assert signoff.evaluate(record(slew=3))["checks"]["drv"]["verdict"] == "FAIL"
    assert signoff.evaluate(record(unconstrained=7))["checks"]["unconstrained"]["verdict"] == "FAIL"
    assert signoff.evaluate(record(drc=1))["checks"]["drc"]["verdict"] == "FAIL"
    assert signoff.evaluate(record(ant=2))["checks"]["antenna"]["verdict"] == "FAIL"
    assert signoff.evaluate(record(drc=None))["checks"]["drc"]["verdict"] == "NOT RUN"


def test_not_run_is_not_signed():
    rec = signoff.evaluate(record(done=False))
    assert rec["verdict"] == "NOT SIGNED" and "setup_tt: NOT RUN" in rec["reasons"]
    rec = signoff.evaluate(record(fg="NOT RUN"))
    assert rec["verdict"] == "NOT SIGNED"


def test_check_setup_counts():
    t = ("Warning: There are 12 unconstrained endpoints.\nWarning: There is 1 register/latch pin with no clock.\n"
         "Warning: There are 2 combinational loops in the design.")
    c = signoff.check_setup_counts(t)
    assert c["unconstrained"] == 12 and c["unclocked"] == 1 and c["loops"] == 2


def test_large_check_setup_keeps_warning_headers_and_exclusions():
    # QC slw_su_l0: each verbose list by itself can exceed the 20,000-character path tail.
    report = ("SO_PATH_BEGIN CHECK_SETUP\n"
              "Warning: There are 2709 unclocked register/latch pins.\n"
              + "".join(f"  reg_{i}/CLK\n" for i in range(2709))
              + "Warning: There are 3885 unconstrained endpoints.\n"
              + "".join(f"  out_{i}\n" for i in range(3885))
              + "SO_PATH_END\nSO_PATH_BEGIN DRV\n" + "x" * 22000 + "\nSO_PATH_END\n")
    parsed = signoff.parse_session(report)
    counts = signoff.corner_result(parsed)["check_setup"]
    assert counts["unclocked"] == 2709
    assert counts["unconstrained"] == 3885
    assert len(parsed["blocks"]["DRV"]) == 20000
    # The declared port is at the beginning of the list. Count it only once.
    counts = signoff.check_setup_counts(parsed["blocks"]["CHECK_SETUP"], ["out_0"], ["out_0", "out_1"])
    assert counts["unconstrained"] == 3883
    assert counts["ft_die_timed"] == counts["static_strap_endpoints"] == 1


def test_check_setup_current_singular_unclocked_warning():
    assert signoff.check_setup_counts("Warning: There is 1 unclocked register/latch pin.")["unclocked"] == 1


def test_session_tcl_spef_vs_rcx_and_no_verdict_derate():
    t = signoff.session_tcl("ss", ["/ml0/m_ss.lib"], spef="/x/6_final.spef")
    assert "read_spef /base/6_final.spef" in t and "ot_lib_load SS /out/libraries.json" in t
    assert "foreach l [glob" not in t and "read_liberty /ml0/m_ss.lib" not in t
    # the derate comes after the verdict numbers and is removed before the clock measurement
    assert t.index("so_timing STD") < t.index("set_timing_derate -late 1.05") < t.index("unset_timing_derate")
    t = signoff.session_tcl("ff", [], spef=None)
    assert "extract_parasitics -ext_model_file" in t and "rcx_patterns.rules" in t


def _kit(tmp, sdc_text):
    kit = tmp / "kit"
    base = kit / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    for n in ("6_final.odb", "6_final.spef", "6_final.sdc", "1_synth.v"):
        (base / n).write_text("x")
    (kit / "constraint.sdc").write_text(sdc_text)
    (kit / "config.mk").write_text("export ADDITIONAL_LIBS = /work/views/m/m_tt.lib\n")
    (kit / "views" / "m").mkdir(parents=True)
    for c in ("tt", "ss"):
        (kit / "views" / "m" / f"m_{c}.lib").write_text("x")
    lg = kit / "run" / "logs" / "asap7" / "dp_x" / "base"
    lg.mkdir(parents=True)
    (lg / "5_2_route.json").write_text(json.dumps({"detailedroute__route__drc_errors": 0,
                                                   "detailedroute__antenna__violating__nets": 3}))
    return kit, base


def test_discover_and_route_counts(tmp_path):
    kit, base = _kit(tmp_path, GOOD_SDC)
    assert signoff.find_base(kit / "run") == base
    d = signoff.discover(base)
    assert d["kit"] == str(kit) and d["sdc_source"] == "kit" and d["spef"] and d["synth"].endswith("1_synth.v")
    rc = signoff.route_counts(d)
    assert rc["drc"] == 0 and rc["antenna_nets"] == 3


def test_macro_libs_per_corner(tmp_path):
    kit, _ = _kit(tmp_path, GOOD_SDC)
    libs, miss = signoff.macro_libs(str(kit), "ss")
    assert libs and libs[0].endswith("m_ss.lib") and not miss
    libs, miss = signoff.macro_libs(str(kit), "ff")
    assert not libs and miss == ["m_tt.lib (ff)"]


def test_sdc_lint_derived_mode(tmp_path):
    ports = dict(clock_ports=["ck"], inputs=["a"], outputs=["y"])
    kit, base = _kit(tmp_path, GOOD_SDC)
    r = signoff.run_sdc_lint(signoff.discover(base), ports)
    assert r["verdict"] == "PASS", r["errors"]
    kit2, base2 = _kit(tmp_path / "old", OLD_SDC)
    r = signoff.run_sdc_lint(signoff.discover(base2), ports)
    assert r["verdict"] == "FAIL"
    assert any("min output delay" in e for e in r["errors"]) and any("min input delay" in e for e in r["errors"])


def test_macro_lib_missing_blocks():
    rec = record()
    rec["corners"]["ff"]["macro_missing"] = ["m_tt.lib (ff)"]
    rec = signoff.evaluate(rec)
    assert rec["verdict"] == "NOT SIGNED" and rec["checks"]["macro_libs"]["verdict"] == "FAIL"


def test_paper_screen_tt_rule():
    import signoff_inventory
    import signoff_summary
    v = dict(ss_ps=17.77, setup_corner="tt", ss_sensitivity_ps=-295.16)
    assert signoff_inventory.tt_setup(v) == 17.77           # metrics.ss_ps holds the TT slack of an option-B verdict
    assert signoff_inventory.ss_info(v) == -295.16
    assert signoff_inventory.tt_setup(dict(ss_ps=5.0, setup_corner="ss")) is None
    rec = dict(cl_status="CLOSED", cl_tt_setup_ps=17.77, cl_ss_info_ps=-295.16, cl_setup_corner="tt", cl_ff_ps=6.59,
               cl_drc=0, spread_tt_ps=67.5, spread_ff_ps=59.6)
    assert signoff_summary.paper_screen(rec)["verdict"] == "PASS"     # SS never gates
    rec.update(spread_tt_ps=85.4)
    assert signoff_summary.paper_screen(rec)["verdict"] == "FAIL"
    rec.update(spread_tt_ps=50.0, cl_tt_setup_ps=-1.0)
    p = signoff_summary.paper_screen(rec)
    assert p["verdict"] == "FAIL" and p["problems"][0] == "recorded TT setup -1.00 ps"
    rec.update(cl_tt_setup_ps=None, cl_setup_corner="ss")
    assert signoff_summary.paper_screen(rec)["verdict"] == "INCOMPLETE"


def test_route_goal_kit_uses_5_route_with_rcx(tmp_path):
    base = tmp_path / "run" / "results" / "asap7" / "dp_y" / "base"
    base.mkdir(parents=True)
    (base / "5_route.odb").write_text("x")
    (base / "6_final.spef").write_text("stale")          # a SPEF without its 6_final.odb is not used
    assert signoff.find_base(tmp_path / "run") == base
    d = signoff.discover(base, sdc=str(base / "6_final.spef"))
    assert d["odb"].endswith("5_route.odb") and d["spef"] is None
    t = signoff.session_tcl("tt", [], d["spef"], odb="5_route.odb")
    assert "read_db /base/5_route.odb" in t and "extract_parasitics" in t


def test_gen_phys_kit_runs_signoff_last():
    import gen_phys
    k = gen_phys.RUN_KIT
    assert "signoff.py\" run --run-dir \"$K/run\"" in k
    assert k.index("generate_abstract") < k.index("signoff.py\" run") < k.rindex("exit $rc")


def test_corner_scoped_macro_libs(tmp_path):
    kit = tmp_path / "kit"; (kit / "macros").mkdir(parents=True)
    (kit / "macros/child_tt.lib").write_text("library(child) {}")
    (kit / "macros/child_ff.lib").write_text("library(child) {}")
    (kit / "config.mk").write_text("export ADDITIONAL_LIBS =\n"
        "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) /work/macros/child_tt.lib\n"
        "export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/child_ff.lib\n")
    for c in ("tt", "ff"):
        libs, missing = signoff.macro_libs(kit, c)
        assert libs == [str(kit / f"macros/child_{c}.lib")] and missing == []
    (kit / "macros/child_ff.lib").unlink()
    assert signoff.macro_libs(kit, "ff")[1]  # missing FF remains blocking


def test_macro_libs_orfs_tc_bc_suffix(tmp_path):
    """S81-CORES-1115: ORFS _tc/_BC macro libs; unscoped ADDITIONAL_LIBS _tc entry is not missing at FF when BC_LIB_FILES has _BC."""
    kit = tmp_path / "kit"; (kit / "macros").mkdir(parents=True)
    (kit / "macros/pk2_tc.lib").write_text("library(a) {}")
    (kit / "macros/pk2_BC.lib").write_text("library(a) {}")
    (kit / "config.mk").write_text("export ADDITIONAL_LIBS = /work/macros/pk2_tc.lib\n"
        "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) /work/macros/pk2_tc.lib\n"
        "export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/pk2_BC.lib\n")
    assert signoff.macro_libs(kit, "tt") == ([str(kit / "macros/pk2_tc.lib")], [])
    assert signoff.macro_libs(kit, "ff") == ([str(kit / "macros/pk2_BC.lib")], [])
    (kit / "macros/pk2_BC.lib").unlink()
    assert signoff.macro_libs(kit, "ff")[1]  # a really missing FF lib stays blocking


def test_corner_scoped_generic_lib_name(tmp_path):
    (tmp_path / "ff").mkdir(); (tmp_path / "ff/core.lib").write_text("library(c) {}")
    (tmp_path / "config.mk").write_text("export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/ff/core.lib\n")
    assert signoff.macro_libs(tmp_path, "ff") == ([str(tmp_path / "ff/core.lib")], [])


def test_hard_core_latency_contract(tmp_path):
    """COORD 10-24: a hard-core kit (typed core.json clock_contract) publishes its insertion; others keep the target."""
    import json as _j
    import signoff as _S
    kit = tmp_path / "kit"
    kit.mkdir()
    assert _S.hard_core_latency_contract(dict(kit=str(kit))) is None
    (kit / "boundary_guard_context.json").write_text(_j.dumps(dict(
        schema="opentallas.core_boundary_guard_context.v1", source_core_json="core.json", clock_ports=["ck"],
        unused_clock_ports=[], reset_ports=[], data_pin_exemptions=[])))
    (kit / "core.json").write_text(_j.dumps(dict(boundary_role={"ck": "clk"})))
    assert _S.hard_core_latency_contract(dict(kit=str(kit))) is None
    (kit / "core.json").write_text(_j.dumps(dict(boundary_role={"ck": "clk"}, clock_contract=dict(
        kind="hard_core_latency", parent="tap_balance early tap"))))
    assert _S.hard_core_latency_contract(dict(kit=str(kit)))["kind"] == "hard_core_latency"
    (kit / "core.json").write_text(_j.dumps(dict(clock_contract=dict(kind="anything_else"))))
    assert _S.hard_core_latency_contract(dict(kit=str(kit))) is None


def test_summary_line_shows_pair_skew_and_spread_info():
    line = signoff.summary_line(signoff.evaluate(record(pair_setup=41.0, pair_hold=22.0)))
    assert "pair skew TT/FF 41.0/41.0" in line and "spread info" in line
    rec = record()
    del rec["corners"]["tt"]["pair_skew"]
    assert "pair skew TT/FF nan/30.0" in signoff.summary_line(signoff.evaluate(rec))


def test_pair_skew_registers_without_clock_arrival_block():
    rec = record()
    assert rec["corners"]["tt"]["pair_skew"]["method"] == "tag"
    rec["corners"]["ff"]["pair_skew"]["counts"]["no_clock_arrival"] = 2
    rec = signoff.evaluate(rec)
    assert rec["checks"]["clock"]["verdict"] == "FAIL"
    assert any("FF: 2 registers without a unique propagated clock arrival" in p for p in rec["checks"]["clock"]["problems"])


def test_ff_vclk_optin_keeps_raw_and_shared_io_contract():
    default = signoff.session_tcl('ff', [], True)
    enabled = signoff.session_tcl('ff', [], True, ff_vclk='pin-flop-mean')
    tt = signoff.session_tcl('tt', [], True, ff_vclk='pin-flop-mean')
    assert 'so FF_VCLK applied' not in default
    assert 'so FF_VCLK applied' not in tt
    assert enabled.index('so_timing SDC') < enabled.index('so FF_VCLK applied') < enabled.index('so_timing STD')
    assert 'set_clock_latency -source $so_ff_mean [lindex $so_vclk 0]' in enabled
    assert 'set_input_delay -min [expr {-40}]' in enabled
    assert 'set_output_delay -min 0' in enabled
    assert 'set_clock_uncertainty' not in signoff.FF_VCLK_TCL
    assert 'set_input_delay' not in signoff.FF_VCLK_TCL
    assert 'set_output_delay' not in signoff.FF_VCLK_TCL
    assert '$so_ff_bad == 0' in enabled
    assert 'set so_reference_ok 0' in enabled


def test_ff_vclk_reference_excludes_forwarded_boundary_regs():
    # FLOW-30 11-04: the mean is over clk; forwarded-clock regs in the boundary set must not turn it NOT RUN or move it.
    t = signoff.FF_VCLK_TCL
    assert '[dict size $so_ff_clocks] > 1 && [dict exists $so_ff_clocks clk] && $so_ff_clk_n > 0' in t
    assert 'set so_ff_clocks [dict create clk 1]' in t
    assert '$so_ff_bad == 0 && [dict size $so_ff_clocks] == 1' in t      # no clk among them: still unavailable
    assert 'set_clock_uncertainty' not in t


def test_ff_vclk_missing_measurement_blocks_optimistic_mutant():
    # A checker mutant could retain a positive STD slack after dropping the
    # measurement.  It must remain NOT RUN even with every other gate clean.
    for reference in (None, 'unavailable mode pin_flop_mean samples 0 missing 1'):
        rec = record()
        rec['policy'] = {'ff_vclk': 'pin-flop-mean'}
        rec['corners']['ff']['ff_vclk_reference'] = reference
        signoff.evaluate(rec)
        assert rec['checks']['hold_ff']['verdict'] == 'NOT RUN'
        assert rec['verdict'] == 'NOT SIGNED'
    rec = record()
    rec['policy'] = {'ff_vclk': 'pin-flop-mean'}
    rec['corners']['ff']['ff_vclk_reference'] = 'applied mode pin_flop_mean clock vclk latency_ps 193.28 samples 457 missing 0'
    signoff.evaluate(rec)
    assert rec['checks']['hold_ff']['verdict'] == 'PASS'


def test_ff_vclk_cli_requires_measured_contract():
    import pytest
    with pytest.raises(SystemExit) as e:
        signoff.main(['run', '--base', '/unused', '--out', '/unused', '--ff-vclk', 'pin-flop-mean'])
    assert e.value.code == 2


def test_ff_ref_missing_without_ff_reference():
    """COORD 10-25 (HBM argmax la1/s2f2): ff_vclk sdc without a per-corner FF bound never signs FF hold off."""
    rec = signoff.evaluate(record(policy=dict(ff_vclk="sdc")))
    h = rec["checks"]["hold_ff"]
    assert h["verdict"] == "FAIL" and h["reason"].startswith("FAIL_SIGNOFF ff_ref_missing")
    assert rec["verdict"] == "NOT SIGNED" and any("ff_ref_missing" in r for r in rec["reasons"])


def test_ff_ref_equal_to_tt_with_far_ff_mean_fails():
    rec = record(policy=dict(ff_vclk="sdc", insertion_bound=dict(tt=250.0, ff=250.0, tol=40.0)))
    mean = rec["corners"]["ff"]["insertion_pinflops"]["mean"]
    rec["policy"]["insertion_bound"].update(tt=mean + 10.5, ff=mean + 10.5)
    h = signoff.evaluate(rec)["checks"]["hold_ff"]
    assert h["verdict"] == "FAIL" and "equals the TT value" in h["reason"]
    rec = record(policy=dict(ff_vclk="sdc", insertion_bound=dict(tt=mean + 9.5, ff=mean + 9.5, tol=40.0)))
    assert signoff.evaluate(rec)["checks"]["hold_ff"]["verdict"] == "PASS"


def test_bound_ff_core_contract():
    """FLOW-FIX 10-25: a hard-core kit with a declared FF insertion times FF hold against it (bound-ff), no rebind."""
    rec = record(policy=dict(ff_vclk="bound-ff", ff_vclk_bound_ps=198.4))
    rec["corners"]["ff"]["ff_vclk_reference"] = "applied mode bound_ff clock vclk latency_ps 198.400000"
    h = signoff.evaluate(rec)["checks"]["hold_ff"]
    assert h["verdict"] == "PASS" and not h.get("reason")
    rec = record(policy=dict(ff_vclk="bound-ff"))           # declared value missing -> fail closed
    rec["corners"]["ff"]["ff_vclk_reference"] = "applied mode bound_ff clock vclk latency_ps 198.400000"
    assert signoff.evaluate(rec)["checks"]["hold_ff"]["reason"].startswith("FAIL_SIGNOFF ff_ref_missing")
    rec = record(policy=dict(ff_vclk="bound-ff", ff_vclk_bound_ps=198.4))   # bound not applied in the session
    rec["corners"]["ff"]["ff_vclk_reference"] = "unavailable mode bound_ff vclks 2"
    assert signoff.evaluate(rec)["checks"]["hold_ff"]["verdict"] == "NOT RUN"


def test_bound_ff_session_tcl():
    t = signoff.session_tcl("ff", [], None, ff_vclk="bound-ff", ff_bound_ps=198.4)
    assert "set_clock_latency -source 198.400000" in t and "mode bound_ff" in t
    assert "mode bound_ff" not in signoff.session_tcl("tt", [], None, ff_vclk="bound-ff", ff_bound_ps=198.4)
    with pytest.raises(ValueError):
        signoff.session_tcl("ff", [], None, ff_vclk="bound-ff")


def test_ff_bound_ps_cli_requires_bound_ff_and_contract():
    for extra in (['--ff-bound-ps', '198.4'], ['--ff-bound-ps', '198.4', '--ff-vclk', 'bound-ff']):
        with pytest.raises(SystemExit) as e:
            signoff.main(['run', '--base', '/unused', '--out', '/unused'] + extra)
        assert e.value.code == 2


def test_pg_census_is_report_only():
    # FLOW 10-26 census; COORD 12-03: open or unmeasured supply terms are recorded, never a reason
    rec = signoff.evaluate(record())
    assert rec["checks"]["pg"]["verdict"] == "PASS" and rec["checks"]["pg"]["pg_terms"] == 2000
    rec = signoff.evaluate(record(pg_open=216))
    assert rec["verdict"] == "SIGNED" and not rec["reasons"]
    c = rec["checks"]["pg"]
    assert (c["verdict"], c["finding_verdict"], c["open_terms"], c["first"]) == ("REPORT", "FAIL", 216, "u1/VDD")
    rec = record()
    for c in rec["corners"].values():
        c["pg_open"] = c["pg_terms"] = None              # older session text without the census
    rec = signoff.evaluate(rec)
    assert rec["verdict"] == "SIGNED" and rec["checks"]["pg"]["finding_verdict"] == "NOT RUN"


def test_pg_census_in_session_after_read_db():
    t = signoff.session_tcl("tt", [], spef=True)
    assert t.index("read_db /base/") < t.index("so PG $so_pg_terms $so_pg_open $so_pg_first") < t.index("read_spef")
    assert "getMTerms" in t and "{POWER GROUND}" in t


def test_ft_char_uses_launch_relative_path_point_delays():
    t = signoff.ft_char_tcl({"arcs": [{"source": "ft_ck_i", "sink": "ft_ck_o"}]})
    assert "[get_property [lindex $so_ft_points 0] arrival]" in t
    assert "[get_property [lindex $so_ft_points end] arrival]" in t
    assert "expr {$so_ft_capture - $so_ft_launch}" in t
    assert "foreach so_ft_to {-rise_to -fall_to}" in t
    assert "so_ps [get_property" not in t
    assert 'puts "SO_FT_ARC ft_ck_i ft_ck_o $so_ft_v(min) $so_ft_v(max)"' in t


def test_explicit_ff_bound_reaches_die_plan_session(tmp_path, monkeypatch, capsys):
    """The public CLI must pass an explicit bound through the non-core branch."""
    kit = tmp_path / 'kit'
    kit.mkdir()
    (kit / 'constraint.sdc').write_text(GOOD_SDC)
    ctx = kit / 'sdc_lint.json'
    ctx.write_text(json.dumps(dict(insertion_ps=250, insertion_ff_ps=202.5)))
    monkeypatch.setattr(signoff, 'find_base', lambda _: kit)
    monkeypatch.setattr(signoff, 'discover', lambda *a, **kw: dict(
        sdc=str(kit / 'constraint.sdc'), sdc_lint_ctx=str(ctx), design='blk'))
    monkeypatch.setattr(signoff, 'require_signoff_bundle', lambda: None)
    monkeypatch.setattr(signoff, 'hard_core_latency_contract', lambda _: False)
    monkeypatch.setattr(signoff, '_git_head', lambda: 'test')
    seen = {}
    def corner(c, disc, *args):
        seen[c] = disc.get('ff_bound_ps')
        # Exercise the real FF template, where the missing value used to crash.
        signoff.session_tcl(c, [], None, ff_vclk='bound-ff', ff_bound_ps=disc.get('ff_bound_ps'))
        return {}
    monkeypatch.setattr(signoff, 'run_corner', corner)
    assert signoff.main(['run', '--run-dir', str(kit), '--out', str(tmp_path / 'out'),
                         '--ff-vclk', 'bound-ff', '--ff-bound-ps', '198.4',
                         '--ff-vclk-contract', 'test@sha', '--dry']) == 0
    assert seen == {'tt': 198.4, 'ff': 198.4}


# ---- target-relative pair skew (COORD 2026-10-28 21:33 rule 2: arrival minus planned target) ----
def _with_targets(text, setup, hold, launch="u_eA2", capture="r1"):
    return text + "\n" + "\n".join([
        "SO PAIR_TARGETS pins 5 unmatched 0",
        f"SO PAIR_TGT_max n 2 worst {setup} bounded 0 signed {-setup} launch {launch} capture {capture} crpr 0.0 "
        "p99_raw 20 searched 3 nopath 0 verify 0.000",
        f"SO PAIR_TGT_min n 2 worst {hold} bounded 0 signed {hold} launch {capture} capture {launch} crpr 0.0 "
        "p99_raw 10 searched 3 nopath 0 verify 0.000"])


def _record_with_targets(raw, tgt):
    rec = record(pair_setup=raw, pair_hold=raw)
    for c, t in session_text(pair_setup=raw, pair_hold=raw).items():
        r = signoff.corner_result(signoff.parse_session(_with_targets(t, tgt, tgt)))
        r.update(corner=c, macro_missing=[])
        rec["corners"][c] = r
    return rec


def test_pair_targets_gate_reads_target_relative():
    rec = _record_with_targets(raw=309.75, tgt=20.0)
    ps = rec["corners"]["tt"]["pair_skew"]
    assert ps["basis"] == "target_relative" and ps["targets"] == {"pins": 5.0, "unmatched": 0.0}
    assert ps["checks"]["max"]["worst_abs_ps"] == 20.0 and ps["checks_pin_arrival"]["max"]["worst_abs_ps"] == 309.75
    assert signoff.evaluate(rec)["checks"]["clock"]["verdict"] == "PASS"
    rec = signoff.evaluate(_record_with_targets(raw=20.0, tgt=90.0))
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    assert any(p.startswith("TT setup related pair skew 90.0") for p in rec["checks"]["clock"]["pair_skew_info"])


def test_pair_without_targets_record_unchanged():
    ps = record()["corners"]["tt"]["pair_skew"]
    assert "basis" not in ps and "checks_pin_arrival" not in ps and "targets" not in ps


def test_session_pair_targets_opt_in_and_default_unchanged():
    base = signoff.session_tcl("tt", [], "/base/6_final.spef")
    assert base == signoff.session_tcl("tt", [], "/base/6_final.spef", pair_targets=False)
    assert "ot_ps_load_targets /sdc" not in base and "PAIR_TGT" not in base and "@PAIR" not in base
    assert "unset ::ot_ps_lib_only\not_ps_zero_unc\n" in base
    t = signoff.session_tcl("tt", [], "/base/6_final.spef", pair_targets=True)
    assert t.index("ot_ps_load_targets /sdc/pair_targets.txt") < t.index("set so_pm [ot_ps_measure")
    assert t.index("so PAIR_TGT_$dly") < t.index("so PAIR_DONE 1") and "@PAIR" not in t


def test_pair_target_file_only_for_mean_contract_kits(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    disc = dict(kit=str(kit))
    head = signoff.PAIR_TARGET_HEADER + " tap (TT; corner/source basis in JSON)\n"
    (kit / "core_latency.txt").write_text(head + "u_core.u_eA0 ft_mstrap_i 255.24 grid\n")
    (kit / "core_latency_ff.txt").write_text(head.replace("TT", "FF") + "u_core.u_eA0 ft_mstrap_i 208.27 grid\n")
    (kit / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert signoff.pair_target_file(disc, "tt") is None            # no early core taps planned (no OT_CORE_LAT)
    (kit / "config.mk").write_text("export OT_CORE_LAT = /work/core_latency.txt\n")
    assert signoff.pair_target_file(disc, "tt") == kit / "core_latency.txt"
    assert signoff.pair_target_file(disc, "ff") == kit / "core_latency_ff.txt"
    assert signoff.pair_target_file(disc, "ss") is None
    assert signoff.pair_target_file(dict(kit=None), "tt") is None
    (kit / "core_latency.txt").write_text("# inst pin ETM_MAX_BOUND_ps tap (legacy diagnostic, NOT a mean/SIGNED contract)\n"
                                          "u_core.u_eA0 ft_mstrap_i 300 grid\n")
    assert signoff.pair_target_file(disc, "tt") is None            # legacy bound is not a planned target


def test_explicit_native_pdk_libs_are_not_macros(tmp_path):
    native = "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_INVBUF_LVT_{}_nldm_220122.lib.gz"
    (tmp_path / "config.mk").write_text(
        "export TC_LIB_FILES = " + native.format("TT") + "\n"
        "export BC_LIB_FILES = " + native.format("FF") + "\n")
    for corner in ("tt", "ff"):
        assert signoff.macro_libs(tmp_path, corner) == ([], [])
    # A wrong corner, unrelated external macro or lookalike path still blocks.
    for bad in (native.format("TT"), "/external/child_ff.lib",
                native.format("FF").replace("/NLDM/", "/other/")):
        (tmp_path / "config.mk").write_text("export BC_LIB_FILES = " + bad + "\n")
        assert signoff.macro_libs(tmp_path, "ff")[1]


def test_shared_native_tt_and_scoped_native_ff_with_macro(tmp_path):
    native = "/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_INVBUF_LVT_{}_nldm_220122.lib.gz"
    (tmp_path / "child_tt.lib").write_text("library(child) {}")
    (tmp_path / "child_ff.lib").write_text("library(child) {}")
    (tmp_path / "config.mk").write_text(
        "export ADDITIONAL_LIBS = /work/child_tt.lib " + native.format("TT") + "\n"
        "export TC_LIB_FILES = " + native.format("TT") + "\n"
        "export BC_LIB_FILES = " + native.format("FF") + "\n")
    assert signoff.macro_libs(tmp_path, "ff") == ([str(tmp_path / "child_ff.lib")], [])


def test_final_routed_signoff_requires_matching_odb_and_spef(tmp_path):
    from signoff import final_routed_inputs

    odb = tmp_path / "6_final.odb"
    spef = tmp_path / "6_final.spef"
    odb.touch()
    assert not final_routed_inputs({"odb": str(odb), "spef": str(spef)})
    spef.touch()
    assert final_routed_inputs({"odb": str(odb), "spef": str(spef)})
    probe = tmp_path / "5_route.odb"
    probe.touch()
    assert not final_routed_inputs({"odb": str(probe), "spef": str(spef)})
    assert not final_routed_inputs({"odb": str(odb), "spef": None})
    other = tmp_path / "other"
    other.mkdir()
    (other / spef.name).touch()
    assert not final_routed_inputs({"odb": str(odb), "spef": str(other / spef.name)})


@pytest.mark.parametrize("corner", ["tt", "ff"])
def test_session_rejects_missing_functional_liberty(tmp_path, corner):
    """Exercise the generated Tcl against a minimal ODB and Liberty interface."""
    import shutil
    import subprocess

    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("tclsh unavailable")
    session = signoff.session_tcl(corner, [], spef=True)
    start, stop = session.index("proc so_check_model"), session.index("so PG $so_pg_terms")
    assert session.index("read_db /base/") < start < stop < session.index("read_spef")
    mocks = r"""
namespace eval ord {proc get_db_block {} {return block}}
proc block {op} {return $::instances}
proc get_lib_cells {quiet pattern} {
    if {$quiet ne "-quiet"} {error "expected quiet query"}
    incr ::queries($pattern)
    if {$pattern eq "*/BUF_ASAP7_75t_R"} {return linked}
    return {}
}
proc mock {name type pins op} {
    switch $op {
        getName {return $name}
        getType {return $type}
        getMTerms {return {}}
        getMaster {return $name}
        getITerms {return $pins}
        default {error "unexpected $op"}
    }
}
proc pin {name sig dir net op} {
    switch $op {
        getMTerm {return $name}
        getSigType {return $sig}
        getIoType {return $dir}
        getNet {return $net}
        default {error "unexpected $op"}
    }
}
foreach {p sig dir net} {
    a SIGNAL INPUT n1 y SIGNAL OUTPUT n2 ck CLOCK INPUT n3
    vss GROUND INPUT g vdd POWER INPUT p open SIGNAL OUTPUT NULL
} {interp alias {} $p {} pin $p $sig $dir $net}
foreach {inst master type pins} {
    good BUF_ASAP7_75t_R CORE {a y}
    filler FILL_ASAP7_75t_L CORE_SPACER {vss vdd}
    decap DECAP_ASAP7_75t_SL CORE {vss vdd}
    spare BUF_ASAP7_75t_L CORE {a open vss vdd}
    macro memory BLOCK {a y}
    bad BUF_ASAP7_75t_L CORE {a y}
    clock BUF_ASAP7_75t_SL CORE {ck y}
} {
    interp alias {} $inst {} mock $master $type $pins
    interp alias {} $master {} mock $master $type {}
}
set instances {good good filler decap spare macro}
"""
    script = tmp_path / "guard.tcl"
    for inst, vt in [("", None), ("bad", "L"), ("clock", "SL")]:
        script.write_text(mocks + f"\nlappend instances {inst}\n" + session[start:stop]
                          + '\nif {$queries(*/BUF_ASAP7_75t_R) != 1} {error "uncached"}\n')
        proc = subprocess.run([tclsh, str(script)], capture_output=True, text=True)
        if not inst:
            assert proc.returncode == 0, proc.stderr
        else:
            assert proc.returncode != 0
            assert f"OT_TIMING_LIBS {corner.upper()}: missing Liberty cell BUF_ASAP7_75t_{vt}" in proc.stderr


# ---- COORD 12-22 (SIGN-QC-SLW slw_st_a_v2__clf4365a62): an instance without a liberty cell must never be timed as nothing
def link_rec(tt=None, ff=None):
    """record() whose corners carry LINK census lines: tt/ff = (instances, logical, linked, empty, unlinked, unlinked_masters, empty_masters) or None (no census, fresh run)"""
    rec = record()
    for c, v in (("tt", tt), ("ff", ff)):
        if v is None:
            rec["corners"][c]["link"] = None                    # what run_corner stores for a fresh session without the census
            continue
        txt = session_text()[c] + "\n" + "\n".join((f"SO LINK {v[0]} {v[1]} {v[2]} {v[3]} {v[4]}", f"SO LINK_UNLINKED {' '.join(v[5])}", f"SO LINK_EMPTY {' '.join(v[6])}"))
        rec["corners"][c] = dict(signoff.corner_result(signoff.parse_session(txt)), corner=c, macro_missing=[])
    return rec


OK_LINK = (5000, 4000, 4000, 0, 0, [], [])


def test_link_census_parsed():
    r = signoff.corner_result(signoff.parse_session(session_text()["tt"] + "\nSO LINK 9 8 6 1 1\nSO LINK_UNLINKED m_bt2:4:u_r0\nSO LINK_EMPTY ot_sram_x:1:u_s"))
    assert r["link"] == dict(instances=9.0, logical=8.0, linked=6.0, allowed_empty=1.0, unlinked=1.0, unlinked_masters=["m_bt2:4:u_r0"], allowed_empty_masters=["ot_sram_x:1:u_s"])


def test_instance_without_liberty_cell_is_not_signed_with_names_and_count():
    rec = signoff.evaluate(link_rec((5000, 4000, 3996, 0, 4, ["sta_region_bt2:4:u_bound.u_u_r0"], []), OK_LINK))
    assert rec["verdict"] == "NOT SIGNED" and rec["checks"]["unlinked_instances"]["verdict"] == "FAIL"
    assert any("unlinked_instances" in r and "4 instance(s) without a liberty cell" in r and "sta_region_bt2:4:u_bound.u_u_r0" in r and "TT" in r for r in rec["reasons"])


def test_ff_corner_alone_is_enough():
    rec = signoff.evaluate(link_rec(OK_LINK, (5000, 4000, 3999, 0, 1, ["m_bt2:1:u"], [])))
    assert rec["verdict"] == "NOT SIGNED" and rec["checks"]["unlinked_instances"]["unlinked_count"] == {"ff": 1.0}


EMPTY = (5000, 4000, 3990, 10, 0, [], ["ot_sram_a:6:u1", "ot_rom_b:4:u2"])


def empty_rec(declared=None, mem=None, monkeypatch=None, tmp=None):
    """COORD 12-24 (option 2): an empty master is allowed only when the unit declares the exact master AND no liberty file for it exists"""
    rec = link_rec(EMPTY, OK_LINK)
    if declared:
        rec["link_allow_empty"] = dict(pattern=declared, declared_by_unit=True)
    else:
        rec["link_allow_empty"] = dict(pattern=signoff.SO_ALLOW_EMPTY, declared_by_unit=False)
    return rec


def with_kit(rec, tmp_path):
    kit = tmp_path / "kit0"
    kit.mkdir(exist_ok=True)
    rec["inputs"] = dict(rec.get("inputs") or {}, kit=str(kit))
    return rec


def test_empty_master_on_the_default_pattern_alone_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = signoff.evaluate(empty_rec())
    c = rec["checks"]["unlinked_instances"]
    assert rec["verdict"] == "NOT SIGNED" and c["verdict"] == "FAIL" and "not declared" in " ".join(rec["reasons"])


def test_undeclared_master_is_refused_when_the_declaration_names_another(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = signoff.evaluate(with_kit(empty_rec(declared="ot_sram_a"), tmp_path))          # ot_rom_b is not named
    assert rec["verdict"] == "NOT SIGNED" and "ot_rom_b" in " ".join(rec["reasons"]) and "ot_sram_a:" not in " ".join(rec["reasons"])


def test_declared_with_a_lib_available_is_refused_as_not_loaded(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    (tmp_path / "ot_sram_a").mkdir()
    (tmp_path / "ot_sram_a" / "ot_sram_a_tt.lib").write_text("library(x){}")
    rec = signoff.evaluate(with_kit(empty_rec(declared="ot_sram_a|ot_rom_b"), tmp_path))
    assert rec["verdict"] == "NOT SIGNED" and "lib available, not loaded" in " ".join(rec["reasons"])
    assert "ot_rom_b: lib" not in " ".join(rec["reasons"])


def test_declared_with_a_kit_macros_lib_is_refused_too(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path / "none")
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    (kit / "macros" / "ot_rom_b_tt.lib.gz").write_text("x")
    rec = empty_rec(declared="ot_sram_a|ot_rom_b")
    rec["inputs"] = dict(rec.get("inputs") or {}, kit=str(kit))
    rec = signoff.evaluate(rec)
    assert rec["verdict"] == "NOT SIGNED" and "ot_rom_b" in " ".join(rec["reasons"]) and "lib available" in " ".join(rec["reasons"])


def test_declared_without_a_lib_is_signed_and_says_which_paths_are_not_timed(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = signoff.evaluate(with_kit(empty_rec(declared="ot_sram_a|ot_rom_b"), tmp_path))
    c = rec["checks"]["unlinked_instances"]
    assert rec["verdict"] == "SIGNED" and c["verdict"] == "PASS" and c["allowed_empty_masters"] == {"tt": ["ot_sram_a:6:u1", "ot_rom_b:4:u2"]}
    assert rec["verdict_text"] == "SIGNED, paths of ot_rom_b, ot_sram_a not timed" and c["paths_not_timed"] == ["ot_rom_b", "ot_sram_a"]


def test_a_prefix_declaration_does_not_name_the_exact_master(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = signoff.evaluate(empty_rec(declared="ot_"))           # a prefix is not the exact master name
    assert rec["verdict"] == "NOT SIGNED"


def test_a_pattern_that_the_unit_did_not_declare_does_not_count_even_when_it_matches(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = empty_rec()
    rec["link_allow_empty"] = dict(pattern="ot_sram_a|ot_rom_b", declared_by_unit=False)
    assert signoff.evaluate(rec)["verdict"] == "NOT SIGNED"


def test_fresh_session_without_the_census_fails_closed():
    rec = signoff.evaluate(link_rec(None, OK_LINK))
    assert rec["verdict"] == "NOT SIGNED" and "no LINK census" in " ".join(rec["reasons"])


def test_record_of_an_older_tool_without_the_key_is_not_judged():
    rec = signoff.evaluate(record())
    assert "unlinked_instances" not in rec["checks"] and rec["verdict"] == "SIGNED"


def test_all_linked_passes_and_reports_counts():
    c = signoff.evaluate(link_rec(OK_LINK, OK_LINK))["checks"]["unlinked_instances"]
    assert c["verdict"] == "PASS" and c["by_corner"]["tt"]["instances"] == 5000 and c["by_corner"]["tt"]["linked"] == 4000


def test_session_tcl_carries_the_census_and_the_allow_empty_regex():
    t = signoff.session_tcl("tt", [], "x.spef")
    assert "so LINK $so_link_total" in t and "get_lib_cells -quiet */$name" in t and "ot_(sram|rom)_" in t and "@ALLOW_EMPTY@" not in t
    assert "my_empty_" in signoff.session_tcl("tt", [], "x.spef", allow_empty="my_empty_")


def test_library_files_and_sdc_record(tmp_path):
    d = tmp_path / "tt"; d.mkdir()
    (d / "libraries.json").write_text(json.dumps({"libraries": [{"path": "/w/a.lib", "sha256": "ab" * 32}]}))
    sdc = tmp_path / "g.sdc"; sdc.write_text("create_clock\n")
    assert signoff.library_files_record(tmp_path, {"tt": {}, "ff": {}}) == {"tt": [{"path": "/w/a.lib", "sha256": "ab" * 32}], "ff": None}
    r = signoff.sdc_file_record({"sdc": str(sdc)})
    assert r["size"] == 13 and len(r["sha256"]) == 64 and signoff.sdc_file_record({}) is None


def test_fresh_corner_without_a_census_gets_the_marker_and_old_log_does_not():
    assert signoff.corner_result(signoff.parse_session(session_text()["tt"]), fresh=True)["link"] is None
    assert "link" not in signoff.corner_result(signoff.parse_session(session_text()["tt"]))


def test_run_paths_use_the_fresh_marker_and_record_the_library_and_sdc_files():
    import inspect
    assert "fresh=True" in inspect.getsource(signoff.run_corner)
    src = inspect.getsource(signoff)
    assert 'rec["library_files"] = library_files_record(' in src and 'rec["sdc_file"] = sdc_file_record(disc)' in src


def test_braced_tcl_master_names_are_made_plain():
    r = signoff.corner_result(signoff.parse_session(session_text()["tt"] + "\nSO LINK 9 8 6 1 1\nSO LINK_UNLINKED \nSO LINK_EMPTY {ot_sram_x:4:u.g_btb\\[0\\].u_m}"))
    assert r["link"]["allowed_empty_masters"] == ["ot_sram_x:4:u.g_btb[0].u_m"] and r["link"]["unlinked_masters"] == []


def test_slw_st_a_v2_control_lines_from_the_real_session_refuse():
    """the LINK lines the session printed on slw_st_a_v2__clf4365a62 (sobase_orig, db ee9bc57c97b7, epyc14 12-22): bt2 x4 has no liberty cell"""
    lines = ("SO LINK 2354469 159960 159952 4 4\nSO LINK_UNLINKED sta_region_nb0_h15_n9_s11_bt2:4:u_bound.u_u_r0\n"
             "SO LINK_EMPTY {ot_sram_1r1w_128x256_m1_r2c2:4:u_bound.u_u_btab.u_bt.u_core.g_btb\\[0\\].u_m}")
    rec = record()
    for c in ("tt", "ff"):
        rec["corners"][c] = dict(signoff.corner_result(signoff.parse_session(session_text()[c] + "\n" + lines)), corner=c, macro_missing=[])
    rec = signoff.evaluate(rec)
    assert rec["verdict"] == "NOT SIGNED"
    why = [r for r in rec["reasons"] if r.startswith("unlinked_instances")][0]
    assert "TT: 4 instance(s)" in why and "FF: 4 instance(s)" in why and "sta_region_nb0_h15_n9_s11_bt2:4:u_bound.u_u_r0" in why
    assert rec["checks"]["unlinked_instances"]["allowed_empty_masters"]["tt"] == ["ot_sram_1r1w_128x256_m1_r2c2:4:u_bound.u_u_btab.u_bt.u_core.g_btb[0].u_m"]


def test_blackbox_masters_are_parsed_and_listed_apart_never_blocking():
    r = signoff.corner_result(signoff.parse_session(session_text()["tt"] + "\nSO LINK 9 8 8 0 0\nSO LINK_UNLINKED \nSO LINK_EMPTY \nSO LINK_BBOX 3 tie_a:2:u1 tie_b:1:u2"))
    assert r["link"]["blackbox"] == 3 and r["link"]["blackbox_masters"] == ["tie_a:2:u1", "tie_b:1:u2"] and r["link"]["unlinked"] == 0
    rec = record()
    rec["corners"]["tt"] = dict(r, corner="tt", macro_missing=[])
    rec["corners"]["ff"] = dict(r, corner="ff", macro_missing=[])
    ch = signoff.evaluate(rec)["checks"]["unlinked_instances"]
    assert ch["verdict"] == "PASS" and ch["blackbox_count"] == {"tt": 3, "ff": 3} and ch["blackbox_masters"]["tt"] == ["tie_a:2:u1", "tie_b:1:u2"]


def test_session_tcl_counts_arcless_liberty_cells_apart():
    t = signoff.SESSION_TCL
    assert "[$l timing_arc_sets]" in t and "return bbox" in t and "so LINK_BBOX $so_l_bbox" in t


def test_sdc_lint_mode_names_the_insertion_source(tmp_path, monkeypatch):
    """#897 follow-up: a kit whose TT insertion was read from the SDC says so in the mode text and the record field; 'record' stays silent"""
    import sdc_lint
    monkeypatch.setattr(sdc_lint, "lint", lambda text, **ctx: [])
    sdc = tmp_path / "constraint.sdc"
    sdc.write_text("create_clock -name clk -period 833\n")
    ctx = dict(period_ps=833.0, insertion_ps=250.0, insertion_tol_ps=40.0, clock_ports=["ck"], inputs=[], outputs=[])
    out = {}
    for src in ("post-route SDC", "record"):
        c = tmp_path / ("ctx_%s.json" % src.split()[0])
        c.write_text(json.dumps(dict(ctx, insertion_ps_source=src)))
        out[src] = signoff.run_sdc_lint(dict(sdc=str(sdc), sdc_lint_ctx=str(c), sdc_source="kit"), dict(clock_ports=["ck"], inputs=[], outputs=[]))
    assert "NOT INDEPENDENT" in out["post-route SDC"]["mode"] and out["post-route SDC"]["insertion_ps_source"] == "post-route SDC"
    assert "NOT INDEPENDENT" not in out["record"]["mode"] and out["record"]["insertion_ps_source"] == "record"


def _run_link_class(master, loaded, arcs=3, sig=True):
    """run the real so_link_class proc of SESSION_TCL under tclsh with a fake master / liberty lookup (SIGN-KV 12-24)"""
    import subprocess
    import shutil
    if not shutil.which("tclsh"):
        import pytest
        pytest.skip("no tclsh")
    t = signoff.SESSION_TCL
    i = t.index("proc so_link_class {m} {")
    j = t.index("foreach so_i [[ord::get_db_block] getInsts]")
    proc = t[i:j].replace("@ALLOW_EMPTY@", signoff.SO_ALLOW_EMPTY)
    script = (
        "proc MT {args} {return mt}\nproc mt {args} {if {[lindex $args 0] eq \"getSigType\"} {return %s}}\n"
        "proc M {args} {switch -- [lindex $args 0] {getMTerms {return mt} getName {return %s}}}\n"
        "proc LC {args} {return [lrepeat %d x]}\nproc get_lib_cells {args} {return %s}\n"
        "%s\nputs [so_link_class M]\n") % ("SIGNAL" if sig else "POWER", master, arcs, "LC" if loaded else "{}", proc)
    script = script.replace("proc LC {args} {return [lrepeat %d x]}" % arcs, "proc LC {args} {return [lrepeat %d x]}" % arcs)
    # a lib cell object answers timing_arc_sets with `arcs` entries
    script = "proc LC {args} {return [lrepeat %d x]}\n" % arcs + script
    out = subprocess.run(["tclsh"], input=script, capture_output=True, text=True, timeout=30)
    return out.stdout.strip() + out.stderr.strip()


def test_so_link_class_a_loaded_sram_is_linked_whatever_its_name():
    assert _run_link_class("ot_sram_1r1w_32x128_m1", loaded=True).endswith("linked")


def test_so_link_class_an_sram_without_a_liberty_cell_is_empty_and_another_master_unlinked():
    assert _run_link_class("ot_sram_1r1w_32x128_m1", loaded=False).endswith("empty")
    assert _run_link_class("sta_region_nb0_bt2", loaded=False).endswith("unlinked")


def test_macro_libs_of_an_explicit_library_config_without_a_kit(tmp_path):
    """SIGN-KV 12-24: --library-config with a macro lib gave macro_libs [] and the SRAM was timed empty"""
    d = tmp_path / "libcfg"; (d / "macros").mkdir(parents=True)
    (d / "macros/ot_sram_x_tt.lib").write_text("library(ot_sram_x) {}")
    (d / "config.mk").write_text("export ADDITIONAL_LIBS = /work/macros/ot_sram_x_tt.lib\n")
    libs, miss = signoff.macro_libs(None, "tt", config=str(d / "config.mk"))
    assert libs == [str(d / "macros/ot_sram_x_tt.lib")] and miss == []
    assert signoff.macro_libs(None, "tt") == ([], [])                       # no kit, no config: unchanged
    (d / "macros/ot_sram_x_tt.lib").unlink()
    assert signoff.macro_libs(None, "tt", config=str(d / "config.mk"))[1]    # a named lib that is missing blocks


def test_macro_libs_sha_records_every_lib_in_both_modes(tmp_path):
    import hashlib
    f = tmp_path / "a.lib"; f.write_bytes(b"library(a){}")
    r = signoff.macro_libs_sha([str(f), str(tmp_path / "gone.lib")])
    assert r == {str(f): hashlib.sha256(b"library(a){}").hexdigest(), str(tmp_path / "gone.lib"): None}
    import inspect
    assert "macro_libs_sha256=macro_libs_sha(mlibs)" in inspect.getsource(signoff.run_corner)
    assert 'config=disc.get("library_config")' in inspect.getsource(signoff.run_corner)


def test_no_kit_and_no_library_config_cannot_prove_that_no_liberty_exists(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = signoff.evaluate(empty_rec(declared="ot_sram_a|ot_rom_b"))
    assert rec["verdict"] == "NOT SIGNED" and "cannot prove that no liberty exists" in " ".join(rec["reasons"]) and "verdict_text" not in rec


def test_library_config_dir_with_the_lib_is_refused_and_without_it_passes(tmp_path, monkeypatch):
    (tmp_path / "none").mkdir()          # the shared memory-macro directory exists and holds nothing (a missing one refuses, see the 12-24 tests)
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path / "none")
    d = tmp_path / "lib_ing"; (d / "macros").mkdir(parents=True)
    (d / "config.mk").write_text("export ADDITIONAL_LIBS =\n")
    rec = empty_rec(declared="ot_sram_a|ot_rom_b")
    rec["inputs"] = dict(rec.get("inputs") or {}, library_config=str(d / "config.mk"), kit=None)
    assert signoff.evaluate(dict(rec))["verdict"] == "SIGNED"
    (d / "macros" / "ot_sram_a_tt.lib").write_text("x")
    r2 = signoff.evaluate(rec)
    assert r2["verdict"] == "NOT SIGNED" and "lib available, not loaded" in " ".join(r2["reasons"])


@pytest.mark.parametrize("decl", [".*", "ot_.*", "ot_(sram|rom)_", "[a-z_]+", "ot_sram_a|", "ot_(sram_a|rom_b)"])
def test_a_regular_expression_declaration_declares_nothing(tmp_path, monkeypatch, decl):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = signoff.evaluate(with_kit(empty_rec(declared=decl), tmp_path))
    assert rec["verdict"] == "NOT SIGNED" and "not a list of exact master names" in " ".join(rec["reasons"])


def test_a_census_that_counts_empty_masters_but_names_none_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = with_kit(link_rec((5000, 4000, 3990, 10, 0, [], []), OK_LINK), tmp_path)
    rec["link_allow_empty"] = dict(pattern="ot_sram_a", declared_by_unit=True)
    out = signoff.evaluate(rec)
    assert out["verdict"] == "NOT SIGNED" and "names none" in " ".join(out["reasons"])


def test_verdict_text_only_on_a_signed_verdict(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "MEMORY_MACROS_DIR", tmp_path)
    rec = with_kit(empty_rec(declared="ot_sram_a|ot_rom_b"), tmp_path)
    assert signoff.evaluate(dict(rec))["verdict_text"].startswith("SIGNED, paths of")
    bad = with_kit(link_rec((5000, 4000, 3989, 10, 1, ["sta_x:1:u"], ["ot_sram_a:6:u1", "ot_rom_b:4:u2"]), OK_LINK), tmp_path)
    bad["link_allow_empty"] = dict(pattern="ot_sram_a|ot_rom_b", declared_by_unit=True)          # the empties pass, an unlinked master blocks
    out = signoff.evaluate(bad)
    assert out["verdict"] == "NOT SIGNED" and "verdict_text" not in out


def test_the_dot_lib_glob_without_a_corner_suffix_counts_as_a_lib(tmp_path):
    (tmp_path / "ot_sram_a.lib.gz").write_text("x")
    assert Path(signoff.empty_master_lib("ot_sram_a", kit=None, mem_dir=tmp_path)).name == "ot_sram_a.lib.gz"
    assert signoff.empty_master_lib("ot_sram_b", kit=None, mem_dir=tmp_path) is None


def test_the_default_memory_macro_dir_is_the_repo_asap7_memory_macros_v2(monkeypatch):
    import importlib
    monkeypatch.delenv("OT_MEMORY_MACROS_DIR", raising=False)
    mod = importlib.reload(signoff)
    try:
        assert mod.memory_macros_dir() == Path(mod.__file__).resolve().parents[2] / "physical" / "asap7_memory_macros_v2"
    finally:
        importlib.reload(signoff)


# ---- COORD 12-24 (#1129 review): three refusals of an empty master whose liberty may exist -------------------------------------------------------------------
DECL = dict(pattern="ot_sram_a", declared_by_unit=True)


def test_a_liberty_lying_directly_in_the_library_config_directory_refuses(tmp_path):
    mem = tmp_path / "mem"; mem.mkdir()
    cfg_dir = tmp_path / "cfg"; cfg_dir.mkdir()
    (cfg_dir / "config.mk").write_text("")
    (cfg_dir / "ot_sram_a_FF.lib").write_text("x")
    bad, ok = signoff.empty_master_problems(["ot_sram_a:6:u1"], DECL, kit=None, mem_dir=mem, library_config=str(cfg_dir / "config.mk"))
    assert "lib available, not loaded" in bad["ot_sram_a"] and ok == []


def test_a_library_config_path_that_does_not_exist_is_not_a_known_place(tmp_path):
    mem = tmp_path / "mem"; mem.mkdir()
    bad, ok = signoff.empty_master_problems(["ot_sram_a:6:u1"], DECL, kit=None, mem_dir=mem, library_config=str(tmp_path / "nope" / "config.mk"))
    assert "cannot prove that no liberty exists" in bad["ot_sram_a"] and ok == []


def test_a_kit_path_that_does_not_exist_is_not_a_known_place(tmp_path):
    mem = tmp_path / "mem"; mem.mkdir()
    bad, ok = signoff.empty_master_problems(["ot_sram_a:6:u1"], DECL, kit=str(tmp_path / "nokit"), mem_dir=mem, library_config=None)
    assert "cannot prove that no liberty exists" in bad["ot_sram_a"] and ok == []


def test_an_install_without_the_shared_memory_macro_directory_refuses_even_with_a_known_kit(tmp_path):
    kit = tmp_path / "kit"; (kit / "macros").mkdir(parents=True)
    bad, ok = signoff.empty_master_problems(["ot_sram_a:6:u1"], DECL, kit=str(kit), mem_dir=tmp_path / "absent", library_config=None)
    assert "shared memory-macro directory" in bad["ot_sram_a"] and ok == []
    mem = tmp_path / "mem"; mem.mkdir()
    bad, ok = signoff.empty_master_problems(["ot_sram_a:6:u1"], DECL, kit=str(kit), mem_dir=mem, library_config=None)
    assert bad == {} and ok == ["ot_sram_a"]               # the control: the directory present, no liberty anywhere, a real kit -> allowed


def test_the_default_memory_macro_directory_is_part_of_every_rt_payload():
    src = (Path(__file__).resolve().parents[1] / "fleet" / "ot-tools-sync").read_text()
    assert src.count("physical/asap7_memory_macros_v2") >= 2          # the sparse export set and the host copy set


def hb_rec(tt, ff, probe=None):
    """v: an int count, None (no line), or a string (the text after SO HOOK_BLOCKAGES); probe None = marker present when the corner printed anything"""
    rec = record()
    for c, v in (("tt", tt), ("ff", ff)):
        line = "" if v is None else (f"\nSO HOOK_BLOCKAGES {v} {'1,2,3,4' if v else '-'}" if isinstance(v, int) else f"\nSO HOOK_BLOCKAGES {v}")
        res = dict(signoff.corner_result(signoff.parse_session(session_text()[c] + line)), corner=c, macro_missing=[])
        if (v is not None) if probe is None else probe:
            res["hook_blockage_probe"] = True
        rec["corners"][c] = res
    return rec


@pytest.mark.parametrize("n", [1, 2, 3])
def test_one_leftover_blockage_is_enough(n):
    out = signoff.evaluate(hb_rec(0, n))
    assert out["checks"]["hook_blockages"]["verdict"] == "FAIL" and out["verdict"] == "NOT SIGNED"


def test_a_corner_that_asked_for_the_count_and_got_none_or_an_error_is_refused():
    for ff, why in ((None, "no HOOK_BLOCKAGES count"), ("ERROR invalid command name getBlockages", "invalid command name getBlockages")):
        out = signoff.evaluate(hb_rec(0, ff, probe=None if ff else True))
        c = out["checks"]["hook_blockages"]
        assert c["verdict"] == "FAIL" and out["verdict"] == "NOT SIGNED" and why in " ".join(c["problems"]), ff
    assert signoff.parse_session("SO HOOK_BLOCKAGES ERROR boom x")["kv"]["HOOK_BLOCKAGES"] == "ERROR boom x"


def test_an_old_record_without_the_probe_marker_stays_valid_whatever_it_lacks():
    out = signoff.evaluate(hb_rec(None, None, probe=False))
    assert "hook_blockages" not in out["checks"] and out["verdict"] == "SIGNED"


def test_a_hook_blockage_left_in_the_signed_database_fails(tmp_path):
    out = signoff.evaluate(hb_rec(0, 3))
    assert out["checks"]["hook_blockages"]["verdict"] == "FAIL" and out["verdict"] == "NOT SIGNED"
    assert "hook blockage left: 3 placement blockage(s)" in " ".join(out["reasons"]) and "1,2,3,4" in " ".join(out["reasons"])


def test_no_hook_blockage_passes_and_an_older_session_has_no_such_check():
    assert signoff.evaluate(hb_rec(0, 0))["checks"]["hook_blockages"]["verdict"] == "PASS"
    assert "hook_blockages" not in signoff.evaluate(hb_rec(None, None))["checks"]


def test_the_session_counts_only_blockages_named_in_the_hooks_record(tmp_path):
    import shutil
    import subprocess
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("tclsh unavailable")
    session = signoff.session_tcl("tt", [], spef=True)
    start, stop = session.index("# HOOK-BLOCKAGE gate"), session.index("so LINK $so_link_total")
    mock = r"""
proc so {k args} { puts "SO $k [join $args { }]" }
namespace eval ::ord {proc get_db_block {} {return BLK}}
namespace eval ::odb {}
set ::PROP [dict create ot_rowless_boxes "1,2,3,4;5,6,7,8" ot_rowless_fixed "9,9,10,10"]
proc ::odb::dbStringProperty_find {b n} { if {[dict exists $::PROP $n]} { proc ::P_$n {m} "return \[dict get \$::PROP $n\]"; return ::P_$n }; return NULL }
proc bb {n x0 y0 x1 y1} { proc ::$n {m} "switch \$m { xMin {return $x0} yMin {return $y0} xMax {return $x1} yMax {return $y1} }" }
proc bk {n box} { proc ::$n {m} "return $box" }
bb B1 1 2 3 4; bb B2 9 9 10 10; bb B3 1 2 3 5; bk K1 B1; bk K2 B2; bk K3 B3
proc BLK {m} { return {K1 K2 K3} }
"""
    s = tmp_path / "hb.tcl"
    s.write_text(mock + session[start:stop])
    p = subprocess.run([tclsh, str(s)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert "SO HOOK_BLOCKAGES 2 1,2,3,4" in p.stdout            # K1 and K2 are the hook's, K3 (a plan blockage, different box) is not


def test_a_tcl_api_error_is_an_error_not_a_zero(tmp_path):
    import shutil
    import subprocess
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("tclsh unavailable")
    session = signoff.session_tcl("tt", [], spef=True)
    start, stop = session.index("# HOOK-BLOCKAGE gate"), session.index("so LINK $so_link_total")
    mock = r"""
proc so {k args} { puts "SO $k [join $args { }]" }
namespace eval ::ord {proc get_db_block {} {return BLK}}
namespace eval ::odb {}
proc ::odb::dbStringProperty_find {b n} { return NULL }
proc BLK {m} { error "invalid command name \"getBlockages\"" }
"""
    s = tmp_path / "hbe.tcl"
    s.write_text(mock + session[start:stop])
    p = subprocess.run([tclsh, str(s)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert "SO HOOK_BLOCKAGES ERROR" in p.stdout and "SO HOOK_BLOCKAGES 0" not in p.stdout


def test_the_corner_record_carries_the_probe_marker():
    assert 'res["hook_blockage_probe"] = True' in (Path(__file__).with_name("signoff.py")).read_text()


def _run_hook_block_tcl(tmp_path, props, name):
    """run the session script's HOOK-BLOCKAGE block against a mock db whose block properties are `props` (dict; absent key = property not in the db)"""
    import shutil
    import subprocess
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("tclsh unavailable")
    session = signoff.session_tcl("tt", [], spef=True)
    start, stop = session.index("# HOOK-BLOCKAGE gate"), session.index("so LINK $so_link_total")
    pd = " ".join('%s "%s"' % kv for kv in props.items())
    mock = r"""
proc so {k args} { puts "SO $k [join $args { }]" }
namespace eval ::ord {proc get_db_block {} {return BLK}}
namespace eval ::odb {}
set ::PROP [dict create %s]
proc ::odb::dbStringProperty_find {b n} { if {[dict exists $::PROP $n]} { proc ::P_$n {m} "return \[dict get \$::PROP $n\]"; return ::P_$n }; return NULL }
proc bb {n x0 y0 x1 y1} { proc ::$n {m} "switch \$m { xMin {return $x0} yMin {return $y0} xMax {return $x1} yMax {return $y1} }" }
proc bk {n box} { proc ::$n {m} "return $box" }
bb B1 1 2 3 4; bb B2 9 9 10 10; bk K1 B1; bk K2 B2
proc BLK {m} { return {K1 K2} }
""" % pd
    s = tmp_path / name
    s.write_text(mock + session[start:stop])
    p = subprocess.run([tclsh, str(s)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout


def test_a_db_without_the_hook_properties_counts_zero_not_an_error(tmp_path):
    out = _run_hook_block_tcl(tmp_path, {}, "hbn.tcl")           # blockages exist (plan-owned) but no ot_rowless_* property: defined as 0
    assert out.splitlines() == ["SO HOOK_BLOCKAGES 0 -"]
    out = _run_hook_block_tcl(tmp_path, {"ot_rowless_boxes": ""}, "hbe.tcl")    # empty property = the same
    assert out.splitlines() == ["SO HOOK_BLOCKAGES 0 -"]
    out = _run_hook_block_tcl(tmp_path, {"ot_rowless_fixed": "9,9,10,10"}, "hbf.tcl")   # only one of the two properties present still counts
    assert out.splitlines() == ["SO HOOK_BLOCKAGES 1 9,9,10,10"]
    kv = signoff.parse_session("SO HOOK_BLOCKAGES 0 -")
    r = signoff.corner_result(kv)
    assert r["hook_blockages"] == 0 and r["hook_blockage_first"] is None and "hook_blockage_error" not in r


def test_a_db_without_the_properties_is_no_failure_through_evaluate():
    out = signoff.evaluate(hb_rec(0, 0))
    c = out["checks"]["hook_blockages"]
    assert c["verdict"] == "PASS" and not c["problems"] and out["verdict"] == "SIGNED"


def test_an_error_line_fails_the_check_with_its_message():
    msg = "invalid command name getBlockages"
    r = signoff.corner_result(signoff.parse_session("SO HOOK_BLOCKAGES ERROR " + msg))
    assert "hook_blockages" not in r and r["hook_blockage_error"] == msg           # not a count branch
    out = signoff.evaluate(hb_rec(0, "ERROR " + msg, probe=True))
    c = out["checks"]["hook_blockages"]
    assert c["verdict"] == "FAIL" and out["verdict"] == "NOT SIGNED"
    assert c["problems"] == [f"FF: hook blockage count unknown ({msg}): hook blockage not excluded"]
    assert c["by_corner"] == {"tt": 0}
    assert msg in " ".join(out["reasons"])
    r2 = signoff.corner_result(signoff.parse_session("SO HOOK_BLOCKAGES ERROR"))      # an ERROR without text is still no count
    assert "hook_blockages" not in r2 and r2["hook_blockage_error"] == "ERROR"


@pytest.mark.parametrize("line", ["log: SO HOOK_BLOCKAGES 5 1,2,3,4", "XSO HOOK_BLOCKAGES 5 1,2,3,4", "note OT_HOOK_BLOCKAGES 5",
                                  "# SO HOOK_BLOCKAGES 5 -", "SOHOOK_BLOCKAGES 5 -", "SO_HOOK_BLOCKAGES 5 -"])
def test_text_that_merely_contains_the_key_is_not_a_count(line):
    kv = signoff.parse_session("SO HOOK_BLOCKAGES 0 -\n" + line + "\n")["kv"]
    assert kv.get("HOOK_BLOCKAGES") == "0 -"
    r = signoff.corner_result(signoff.parse_session(line + "\n"))
    assert "hook_blockages" not in r and "hook_blockage_error" not in r


def test_a_zero_corner_among_nonzero_corners_still_fails_and_names_only_the_nonzero_ones():
    assert tuple(signoff.CORNERS) == ("tt", "ff")                    # SS is information only: the gating corners are TT and FF
    c = signoff.evaluate(hb_rec(0, 3))["checks"]["hook_blockages"]       # zero corner first
    assert c["verdict"] == "FAIL" and c["by_corner"] == {"tt": 0, "ff": 3}
    assert len(c["problems"]) == 1 and c["problems"][0].startswith("FF: hook blockage left: 3 ")
    c = signoff.evaluate(hb_rec(5, 0))["checks"]["hook_blockages"]       # zero corner last
    assert c["verdict"] == "FAIL" and c["by_corner"] == {"tt": 5, "ff": 0}
    assert len(c["problems"]) == 1 and c["problems"][0].startswith("TT: hook blockage left: 5 ")
    c = signoff.evaluate(hb_rec(2, 3))["checks"]["hook_blockages"]       # both: both listed
    assert [p[:2] for p in c["problems"]] == ["TT", "FF"]
