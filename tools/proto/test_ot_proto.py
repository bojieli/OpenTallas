"""TOOL-PROTO unit + mutation tests: ot_proto.py parsers / verdict, qor_db.py ingest / correlation / calibration."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_proto  # noqa: E402
import qor_db  # noqa: E402

GRT_LOG = """
[INFO GRT-0096] Final congestion report:
Layer         Resource        Demand        Usage (%)    Max H / Max V / Total Overflow
---------------------------------------------------------------------------------------
M1                   0             0            0.00%             0 /  0 /  0
M2              120000         60000           50.00%             3 /  0 / 17
M3              130000         40000           30.77%             0 /  2 /  5
---------------------------------------------------------------------------------------
Total           250000        100000           40.00%             3 /  2 / 22
[INFO GRT-0018] Total wirelength: 1234 um
"""
SHORT = """
Startpoint: in_a (input port clocked by vclk)
Endpoint: u_r/q_reg[3] (rising edge-triggered flip-flop clocked by clk)
Path Group: vclk
Path Type: min

  -12.50   slack (VIOLATED)

Startpoint: u_s/q_reg[1] (rising edge-triggered flip-flop clocked by clk)
Endpoint: u_r/q_reg[4] (rising edge-triggered flip-flop clocked by clk)
Path Group: clk
Path Type: min

    3.25   slack (MET)
"""
TH = {"street": {"demand_above": 0.75, "pileup_overflow_above": 2.3, "pileup_peak_above": 1.0}, "setup_gate_ps": -42.0, "hold_gate_ps": 0.0, "tap_sinks_max": 5000, "cell_cap": 400000, "rev": "t",
      "default": {"setup_bias_ps": 0.0, "setup_good_ps": 40.0, "setup_bad_ps": 60.0, "hold_good_above": -50.0,
                  "hold_bad_below": -200.0, "overflow_good": 0, "overflow_bad": 5000},
      "die": {"qwen_compute": {"setup_bias_ps": -30.0}}}


def meas(setup=0.0, hold=0.0, ov=0, sinks=100, cells=1000):
    return {"tt": {"setup_wns": setup, "stdcells": cells, "std_area_um2": 10.0, "core_area_um2": 100.0},
            "ff": {"hold_internal_wns": hold}, "ffh": {"hold_std_wns": hold, "hold_repair_error": ""}, "grt": {"overflow": {"total": ov}}, "taps": {"sinks": {"clk": sinks}}}


def test_overflow_parse():
    o = ot_proto.parse_overflow(GRT_LOG)
    assert o["total"] == 22 and o["h"] == 3 and o["v"] == 2 and o["by_layer"]["M2"] == 17 and o["usage_pct"] == 40.0


def test_overflow_header_congestion_form():
    o = ot_proto.parse_overflow(GRT_LOG.replace("Total Overflow", "Total Congestion"))
    assert o["total"] == 22


def test_overflow_last_report_wins():
    o = ot_proto.parse_overflow(GRT_LOG + GRT_LOG.replace("3 /  2 / 22", "0 /  0 /  0"))
    assert o["total"] == 0


def test_overflow_absent():
    assert ot_proto.parse_overflow("no table here") is None


def test_short_parse_kinds():
    p = ot_proto.parse_short(SHORT)
    assert p[0][1] == "port" and p[0][3] == -12.5 and p[1][1] == "reg" and p[1][3] == 3.25


def test_steps_parse():
    s = ot_proto.parse_steps("OT_PROTO_STEP cts rc=0 s=120\nOT_PROTO_STEP grt rc=1 s=7\n")
    assert s == {"cts": {"rc": 0, "s": 120}, "grt": {"rc": 1, "s": 7}}


def test_repair_parse():
    r = ot_proto.parse_repair("OT_TT_SETUP_REPAIR before TT setup wns -100.00 tns -5.00\nOT_REPAIR_STALL x\nOT_TT_SETUP_REPAIR after TT setup wns -20.50 tns -1.00\n")
    assert r["first"]["wns"] == -100.0 and r["last"]["wns"] == -20.5 and r["stop"] == "OT_REPAIR_STALL"


@pytest.mark.parametrize("setup,exp", [(10.0, "GOOD"), (-2.0, "GOOD"), (-2.01, "UNSURE"), (-101.9, "UNSURE"), (-102.1, "BAD")])
def test_setup_band(setup, exp):
    assert ot_proto.verdict(meas(setup=setup), TH, "s81")["checks"]["setup"]["verdict"] == exp


def test_die_bias_applies():
    # qwen_compute bias -30: proto +10 predicts -20 sign-off -> inside the band
    assert ot_proto.verdict(meas(setup=10.0), TH, "qwen_compute")["checks"]["setup"]["verdict"] == "UNSURE"
    assert ot_proto.verdict(meas(setup=10.0), TH, "s81")["checks"]["setup"]["verdict"] == "GOOD"


@pytest.mark.parametrize("hold,exp", [(0.0, "GOOD"), (-4.0, "GOOD"), (-12.0, "UNSURE"), (-26.0, "BAD")])  # ffh residual vs -5 / -25
def test_hold_thresholds(hold, exp):
    assert ot_proto.verdict(meas(hold=hold), TH, "s81")["checks"]["hold"]["verdict"] == exp


@pytest.mark.parametrize("ov,exp", [(0, "GOOD"), (10, "UNSURE"), (5001, "BAD")])
def test_overflow_verdict(ov, exp):
    assert ot_proto.verdict(meas(ov=ov), TH, "s81")["checks"]["overflow"]["verdict"] == exp


def test_overall_combines_blocking_only():
    v = ot_proto.verdict(meas(sinks=9000, cells=500000), TH, "s81")
    assert v["overall"] == "GOOD"  # tap load and cell cap are advisory
    assert v["checks"]["tap_load"]["verdict"] == "BAD" and v["checks"]["cell_cap"]["verdict"] == "BAD"
    assert ot_proto.verdict(meas(setup=-500.0), TH, "s81")["overall"] == "BAD"
    assert ot_proto.verdict(meas(setup=-60.0), TH, "s81")["overall"] == "UNSURE"


def test_missing_number_is_unsure_not_good():
    m = meas()
    m["tt"]["setup_wns"] = None
    assert ot_proto.verdict(m, TH, "s81")["checks"]["setup"]["verdict"] == "UNSURE"


def test_cell_waiver():
    m = meas(cells=500000)
    m["cell_waiver"] = "r703"
    assert ot_proto.verdict(m, TH, "s81")["checks"]["cell_cap"]["verdict"] == "GOOD"


def test_container_script_place_runs_kit_cts_and_never_writes_kit():
    s = ot_proto.container_script("dp_x", "place", 4, 900, None, 30, True)
    assert "do-cts SKIP_CTS_REPAIR_TIMING=1" in s and "tapbal_grt.tcl" in s and "OT_TT_SETUP_RC=grt" in s
    assert "OT_REPAIR_MAX_S=900" in s
    s2 = ot_proto.container_script("dp_x", "cts", 4, 900, "/otrc/x.tcl", 30, False)
    assert "do-cts" not in s2 and "OT_PROTO_RC=/otrc/x.tcl" in s2 and "tapbal" not in s2


def test_kit_identity_from_paths():
    k = "/srv/s/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/plan1/items/sle_fe_v3/gen/sle_fe_v3"
    assert ot_proto.kit_die(k) == "qwen_compute" and ot_proto.kit_type(k, "dp_sle_fe_v3") == "sle_fe_v3"
    assert ot_proto.kit_die("/srv/s/claude/autopilot/closed/s81_head/hd_st_m__6d/kit") == "s81_head"
    assert ot_proto.kit_type("/srv/s/claude/autopilot/closed/s81_head/hd_st_m__6d/kit") == "hd_st_m__6d"


def test_default_mem():
    assert ot_proto.default_mem_gb(0) == 24 and ot_proto.default_mem_gb(50 * 2**30) == 200


# ------------------------------------------------------------ qor_db
def test_log_tail():
    t = "foo\nElapsed time: 1:02:03.50[h:]min:sec. CPU time: user 1 sys 2 (99%). Peak memory: 2048KB.\n"
    assert qor_db.parse_log_tail(t) == {"runtime_s": 3723.5, "peak_mem_mb": 2.0}
    assert qor_db.parse_log_tail("Elapsed time: 0:12.00[h:]min:sec. Peak memory: 1024KB.")["runtime_s"] == 12.0


def test_orfs_metrics_map():
    m = qor_db.orfs_metrics({"cts__timing__setup__ws": 1.5, "cts__timing__hold__ws": -2.0, "cts__design__instance__count__stdcell": 10,
                             "cts__flow__warnings__count:STA-1": 3, "x": "y"})
    assert m == {"orfs_setup_wns": 1.5, "orfs_hold_wns": -2.0, "stdcells": 10}


def _kit(tmp, name, die, verdict, setup, hold, drc=0, gate_setup=None, gate_hold="PASS"):
    k = tmp / "runs" / die / "kit-wave" / die / "plan" / "items" / name / "gen" / name
    (k / "signoff").mkdir(parents=True)
    (k / "run" / "results" / "asap7" / ("dp_" + name) / "base").mkdir(parents=True)
    lg = k / "run" / "logs" / "asap7" / ("dp_" + name) / "base"
    lg.mkdir(parents=True)
    (lg / "4_1_cts.json").write_text(json.dumps({"cts__timing__setup__ws": 5.0}))
    (lg / "4_1_cts.log").write_text("Elapsed time: 0:30.00[h:]min:sec. Peak memory: 4096KB.\n")
    gs = gate_setup or ("PASS" if setup >= -42 else "FAIL")
    (k / "signoff" / "signoff.json").write_text(json.dumps({
        "verdict": verdict, "checks": {"setup_tt": {"wns_ps": setup, "tns_ps": min(0, setup)}, "hold_ff": {"wns_ps": hold}},
        "internal_hold": {"wns_ps": hold}, "route": {"drc": drc},
        "profile_gates": {"drc": "PASS" if drc == 0 else "FAIL", "setup_tt": gs, "hold_ff": gate_hold}}))
    return k


def _proto(tmp, kit, die, name, overall, setup, hold, ov=0):
    o = tmp / ("p_" + name)
    o.mkdir()
    (o / "proto.json").write_text(json.dumps({
        "overall": overall, "meta": {"kit": str(kit), "die": die, "type": name, "host": "h"}, "wall_s": 100,
        "measured": {"tt": {"setup_wns": setup}, "ff": {"hold_internal_wns": hold}, "grt": {"overflow": {"total": ov}}},
        "checks": {"setup": {"verdict": overall}}}))
    return o / "proto.json"


def test_qor_roundtrip_and_agreement(tmp_path):
    db = str(tmp_path / "q.sqlite")
    data = [("a", "SIGNED", 10.0, 0.0, "GOOD", 30.0), ("b", "NOT SIGNED", -200.0, 0.0, "BAD", -180.0),
            ("c", "SIGNED", -30.0, 0.0, "UNSURE", -10.0), ("d", "SIGNED", 5.0, 0.0, "BAD", -150.0)]
    for n, v, s, h, pv, ps in data:
        k = _kit(tmp_path, n, "s81", v, s, h)
        assert qor_db.ingest_kit(db, str(k), host="h") >= 2
        qor_db.ingest_proto(db, str(_proto(tmp_path, os.path.realpath(k), "s81", n, pv, ps, -5.0)))
    rows = qor_db.corr_rows(qor_db.pairs(qor_db.connect(db)))
    sm = qor_db.summary(rows)
    assert sm["n"] == 4 and sm["agree"] == 2 and sm["unsure"] == 1 and sm["signed_called_bad"] == ["d"]
    assert sm["setup_delta_ps"]["n"] == 4
    st = dict(qor_db.connect(db).execute("SELECT stage, runtime_s FROM qor WHERE type='a' AND kind='kit'").fetchall())
    assert st["4_1_cts"] == 30.0


def _row(t, ps, ph, gates, sv, ov=0.0, die="s81", d=None):
    return {"die": die, "type": t, "family": t, "p_setup": ps, "p_hold_int": None, "p_hold_rep": ph, "p_overflow": ov, "gates": gates,
            "signoff": sv, "gate_signoff": qor_db.gate_label(gates), "d_setup": d}


def test_calibrate_uses_pass_and_fail_rows():
    rows = [_row("a", 33.0, 2.0, "PASS/PASS/PASS", "SIGNED"), _row("b", 150.0, 10.0, "PASS/PASS/PASS", "SIGNED"),
            _row("c", -90.0, 5.0, "PASS/FAIL/PASS", "NOT SIGNED"), _row("d", 100.0, -40.0, "PASS/PASS/FAIL", "NOT SIGNED", ov=3.0),
            _row("e", 60.0, 1.0, "PASS/FAIL/PASS", "NOT SIGNED")]   # a setup failure ABOVE a signed type
    th = qor_db.calibrate(rows, TH)
    d = th["default"]
    assert d["setup_good_ps"] == 70.0 + 42.0          # GOOD above the highest failure (60 + 10), not at min PASS - 10
    assert d["setup_bad_ps"] == 25.0                  # BAD below min(gate, min PASS) - 25 = -67
    assert d["hold_rep_good_above"] == -4.0 and d["hold_rep_bad_below"] == -25.0 and d["overflow_good"] == 3
    j = qor_db.rejudge(rows, th)
    assert [r["proto"] for r in j] == ["UNSURE", "GOOD", "BAD", "BAD", "UNSURE"]
    assert not any(r["proto"] == "BAD" and r["signoff"] == "SIGNED" for r in j)


def test_calibrate_signed_below_gate_widens_bad_band():
    rows = [_row("a", -50.0, 0.0, "PASS/PASS/PASS", "SIGNED"), _row("c", -90.0, 0.0, "PASS/FAIL/PASS", "NOT SIGNED")]
    th = qor_db.calibrate(rows, TH)
    assert th["default"]["setup_bad_ps"] == 33.0          # BAD only below -75 = lowest signed -50 - 25
    assert qor_db.rejudge(rows, th)[0]["proto"] != "BAD"


def test_calibrate_restarts_from_r0():
    th1 = qor_db.calibrate([_row("a", 33.0, 2.0, "PASS/PASS/PASS", "SIGNED")], TH)
    th2 = qor_db.calibrate([], th1)
    assert th2["default"] == TH["default"]


def test_loo_by_family_excludes_clones(monkeypatch):
    rows = [_row("a", 33.0, 2.0, "PASS/PASS/PASS", "SIGNED"), _row("b", 150.0, 10.0, "PASS/PASS/PASS", "SIGNED"),
            _row("c", -90.0, 0.0, "PASS/FAIL/PASS", "NOT SIGNED")]
    rows[1]["family"] = "a"                          # b is a clone of a
    seen = []
    real = qor_db.calibrate
    monkeypatch.setattr(qor_db, "calibrate", lambda train, base: (seen.append(sorted(r["type"] for r in train)), real(train, base))[1])
    qor_db.loo(rows, TH)
    assert seen == [["c"], ["c"], ["a", "b"]]
    assert qor_db.family("kv_cland_w257_ew_aee53_synth0") == "kv_cland" and qor_db.family("slice_station__t17") == "slice_station"


def test_gate_label():
    assert qor_db.gate_label("PASS/PASS/PASS") == "SIGNED" and qor_db.gate_label("FAIL/PASS/PASS") == "NOT SIGNED"
    assert qor_db.gate_label("None/None/None") is None


def test_mutation_agree_unsure_is_not_agreement():
    # mutation guard: an UNSURE verdict must never count as agreement either way
    assert not qor_db.agree("UNSURE", "SIGNED") and not qor_db.agree("UNSURE", "NOT SIGNED")
    assert qor_db.agree("GOOD", "SIGNED") and qor_db.agree("BAD", "NOT SIGNED") and not qor_db.agree("GOOD", "NOT SIGNED")


def test_qor_merge(tmp_path):
    a, b, c = (str(tmp_path / x) for x in ("a.sqlite", "b.sqlite", "c.sqlite"))
    for db, n in ((a, "x"), (b, "y")):
        k = _kit(tmp_path / n, n, "s81", "SIGNED", 1.0, 0.0)
        qor_db.ingest_kit(db, str(k), host="h")
    qor_db.merge(c, [a, b])
    assert sorted(r[0] for r in qor_db.connect(c).execute("SELECT type FROM runs")) == ["x", "y"]


def test_launch_argv_goes_through_ot_run():
    v = ot_proto.launch_argv("/k", "/o", 24, ["--from", "cts"], me="/t/ot_proto.py")
    assert v[2].endswith("tools/fleet/ot-run") and v[v.index("--dir") + 1] == "/k" and v[v.index("--mem") + 1] == "24"
    assert v[v.index("--") + 1:] == ["python3", "-I", "/t/ot_proto.py", "run", "--kit", "/k", "--out", "/o", "--from", "cts"]


END = """min_delay/hold group asynchronous

                                     Required  Actual
Endpoint                               Delay   Delay   Slack
------------------------------------------------------------
u_ft/eq$_DFF_PN0_/RESETN (DFFASRHQNx1_ASAP7_75t_R)  337.31  373.21   -35.90 (VIOLATED)

min_delay/hold group path delay

Endpoint                               Delay   Delay   Slack
------------------------------------------------------------
u_c/y[48]$_DFF_P_/D (DFFHQNx1_ASAP7_75t_R)   12.94   64.93   51.99 (MET)
u_c/y[49]$_DFF_P_/D (DFFHQNx1_ASAP7_75t_R)   12.94   4.93   -8.01 (VIOLATED)
out_port   12.94   14.93   2.00 (MET)
"""


def test_parse_end_groups_and_summary():
    g = ot_proto.parse_end(END)
    assert set(g) == {"asynchronous", "path delay"} and len(g["path delay"]) == 3
    s = ot_proto.end_summary(g)
    assert s == {"wns": -8.01, "nviol": 1, "async_wns": -35.9}


import street_model  # noqa: E402


@pytest.mark.parametrize("m,cls", [
    ({"chan_v_max": 0.65, "col_v_max": 1.55, "chan_h_max": 0.40, "col_h_max": 1.82}, "PILEUP"),      # slw_su_l1: GRT 0
    ({"chan_v_max": 0.27, "col_v_max": 1.00, "chan_h_max": 0.09, "col_h_max": 1.90}, "PILEUP"),      # sle_fw_v1: GRT 0
    ({"chan_v_max": 0.51, "col_v_max": 2.69, "chan_h_max": 0.48, "col_h_max": 1.30}, "PILEUP-OVF"),  # sle_su_l1: GRT 58
    ({"chan_v_max": 0.80, "col_v_max": 0.90, "chan_h_max": 0.10, "col_h_max": 0.5}, "DEMAND"),
    ({"street_v_max": 0.80, "col_v_max": 0.90, "street_h_max": 0.10, "col_h_max": 0.5}, "DEMAND"),   # r1 record (no chan_*)
    ({"chan_v_max": 0.20, "col_v_max": 0.90, "chan_h_max": 0.10, "col_h_max": 0.5}, "OK")])
def test_street_classes_calibration_set(m, cls):
    assert street_model.classify(m, TH["street"])[0] == cls


def test_street_check_in_verdict_is_advisory():
    m = meas()
    m["street"] = {"street_v_max": 0.34, "chan_v_max": 0.51, "col_v_max": 2.69, "street_h_max": 0.12, "col_h_max": 1.30, "col_v_at": [610, 512]}
    v = ot_proto.verdict(m, TH, "s81")
    assert v["checks"]["street"]["class"] == "PILEUP-OVF" and v["checks"]["street"]["verdict"] == "BAD" and v["overall"] == "GOOD"


def test_cut_profile_street_vs_peak():
    np = pytest.importorskip("numpy")

    class G:
        CUT_STEP = 5.0
        DEMAND_WIN = 10.0
        TRACK_DERATE = 1.0
    # 100 nets all crossing y=50 inside one 2 um lane at x 10..12, on a 100 um wide die with 1 track/um
    bx = np.array([[10.0, 0.0, 12.0, 100.0]] * 100)
    prof = street_model.cut_profile(bx, [], {}, [("M3", 1.0)], (0.0, 0.0, 100.0, 100.0), "V", G)
    r = [p for p in prof if p["cut"] == 52.5][0]
    assert r["street_avg"] == 1.0 and r["peak"] == 10.0 and r["narrow"] == 1.0 and r["chan_avg"] == 1.0


def test_repaired_hold_decides_when_present():
    m = meas()
    m["ff"]["hold_internal_wns"] = -150.0           # pre-repair: deep, not predictive alone
    m["ffh"] = {"hold_internal_wns": 3.0, "hold_std_wns": 0.0, "hold_std_nviol": 0, "hold_repair_cells": 120}
    v = ot_proto.verdict(m, TH, "s81")["checks"]["hold"]
    assert v["verdict"] == "GOOD" and v["repaired_std_ps"] == 0.0 and v["basis"].startswith("FF all paths under the sign-off STD")
    m["ffh"]["hold_std_wns"] = -40.0
    assert ot_proto.verdict(m, TH, "s81")["checks"]["hold"]["verdict"] == "BAD"


def test_container_runs_ffh_bounded():
    s = ot_proto.container_script("dp_x", "cts", 4, 900, None, 30, False, hold_s=600)
    assert "OT_PROTO_MODE=ffh" in s and "timeout 600 openroad" in s and s.index("OT_PROTO_MODE=ffh") < s.index("\nwait")


def test_hold_unsure_without_residual_or_on_repair_error():
    m = meas()
    m.pop("ffh")
    assert ot_proto.verdict(m, TH, "s81")["checks"]["hold"]["verdict"] == "UNSURE"
    m = meas()
    m["ffh"]["hold_repair_error"] = "RSZ-0060"
    assert ot_proto.verdict(m, TH, "s81")["checks"]["hold"]["verdict"] == "UNSURE"


def test_setup_bad_softened_when_repair_stopped():
    m = meas(setup=-700.0)
    assert ot_proto.verdict(m, TH, "s81")["checks"]["setup"]["verdict"] == "BAD"
    m["repair"] = {"stop": "OT_REPAIR_WALLCAP"}
    assert ot_proto.verdict(m, TH, "s81")["checks"]["setup"]["verdict"] == "UNSURE"


def test_parse_end_counts_rounded_violator():
    g = ot_proto.parse_end("min_delay/hold group path delay\nu/D (X)   1.00   1.00   -0.00 (VIOLATED)\n")
    assert ot_proto.end_summary(g)["nviol"] == 1


def test_hold_env_reads_kit(tmp_path):
    (tmp_path / "config.mk").write_text("export HOLD_SLACK_MARGIN = 15\n")
    (tmp_path / "sdc_lint.json").write_text('{"hold_in_min_ps": -30, "hold_out_min_ps": -5, "tap_window_ps": 2}')
    assert ot_proto.hold_env(str(tmp_path)) == "OT_PROTO_HOLD_IN_MIN=-30 OT_PROTO_HOLD_OUT_MIN=-3 "    # margin 0 = the gate
