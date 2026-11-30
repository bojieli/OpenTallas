"""tool_ab: arm matrix, comparison rules, verdict and metric parsing (no fleet access)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import collect as C  # noqa: E402
import tool_ab as T  # noqa: E402

SUITE = T.load_suite()
NOISE = SUITE["noise"]


def arm(**stages):
    return {"stages": stages, "run_state": "DONE", "run_tail": "", "kit_sig": None}


def test_suite_arms_share_one_base_per_type_and_respect_die_scope():
    amap, pairs = T.arms(SUITE)
    bases = [a for a in amap if a.endswith("__base")]
    assert len(bases) == len([t for t in SUITE["types"] if not t.get("only")])
    assert {t for t, _, _ in pairs["pad_chain_site"]} == {"qc_station"}
    assert {t for t, _, _ in pairs["ft_lane_mono"]} == {"s81_leaf", "s81_station"}
    assert all(on.endswith("__base") for k, v in pairs.items() if k != "key_resolve" for _, on, _ in v)
    assert amap["s81_leaf__multivt"]["env"] == {"OT_MULTIVT": ""}
    assert {t for t, _, _ in pairs["key_resolve"]} == {"kr_s81_col", "kr_kv_hg", "kr_control"}   # affected types only
    assert not any(a.startswith("kr_") and not a.endswith(("__key_resolve", "__key_resolve_on")) for a in amap)
    dies = {t["die"] for t in SUITE["types"]}
    assert dies == {"s81", "s81_head", "qwen_compute", "qwen_kvsys"}


def test_slack_within_tolerance_or_above_zero_is_not_harm():
    assert T.worse("setup_wns_ps", -110, -100, NOISE) is None            # 10 ps < 15 ps
    assert T.worse("setup_wns_ps", -130, -100, NOISE) == 30
    assert T.worse("setup_wns_ps", 5, 200, NOISE) is None                # both meet timing
    assert T.worse("setup_tns_ps", -20500, -20000, NOISE) is None        # under 10 %
    assert T.worse("overflow", 15080, 4768, NOISE) == 10312
    assert T.worse("nets_over_405um", 8, 0, NOISE) is None


def test_judged_at_latest_common_stage_and_earlier_regression_is_a_note():
    on = arm(place={"setup_wns_ps": -300.0}, cts={"setup_wns_ps": -50.0, "hold_wns_ps": -20.0})
    off = arm(place={"setup_wns_ps": -100.0}, cts={"setup_wns_ps": -52.0, "hold_wns_ps": -21.0})
    st, harm, notes = T.compare_arms(on, off, NOISE)
    assert st == "NO-HARM" and not harm and any("earlier stage" in n for n in notes)
    st, harm, _ = T.compare_arms(off, on, NOISE)                          # the regdup shape: CTS setup -45 -> -547
    assert st == "NO-HARM"
    bad = arm(place=on["stages"]["place"], cts={"setup_wns_ps": -547.0, "hold_wns_ps": -20.0})
    st, harm, _ = T.compare_arms(bad, off, NOISE)
    assert st == "HARM" and "cts setup_wns_ps" in harm[0]


def test_on_arm_stopping_early_is_harm_and_infrastructure_is_incomplete():
    m = {"setup_wns_ps": -10.0}
    assert T.compare_arms(arm(place=m), arm(place=m, cts=m), NOISE)[0] == "HARM"
    dead = dict(arm(place=m), run_state="DEAD")
    assert T.compare_arms(dead, arm(place=m, cts=m), NOISE)[0] == "INCOMPLETE"
    nr = dict(arm(place=m), run_tail="cts FAIL ot-run: NOT RUN")
    assert T.compare_arms(nr, arm(place=m, cts=m), NOISE)[0] == "INCOMPLETE"
    assert T.compare_arms(None, arm(place=m), NOISE)[0] == "INCOMPLETE"


def test_judge_stages_lost_metric_identical_kit_and_mixed_tool_shas():
    m = {"setup_wns_ps": -10.0}
    assert T.compare_arms(arm(cts=m), arm(cts=m), NOISE, ["grt"])[0] == "INCOMPLETE"
    assert T.compare_arms(arm(cts={}), arm(cts=m), NOISE)[0] == "INCOMPLETE"
    assert T.compare_arms(dict(arm(cts=m), kit_sig="a"), dict(arm(cts=m), kit_sig="a"), NOISE)[0] == "NO-EFFECT"
    a = dict(arm(cts=m), tool_files={"x.py": "1", "pre_cts.tcl": "knob-on"}, flow_shas=["cts:aaa"], refreshed=["x.py"])
    b = dict(arm(cts=m), tool_files={"x.py": "2"}, flow_shas=["cts:bbb"])
    assert T.compare_arms(a, b, NOISE)[0] == "INCOMPLETE"
    assert T.compare_arms(a, dict(b, tool_files={"x.py": "1", "pre_cts.tcl": "knob-off"}), NOISE)[0] == "NO-HARM"   # knob hooks may differ


def test_verdict_needs_every_applicable_type(tmp_path):
    run = tmp_path / "r"
    (run / "metrics").mkdir(parents=True)
    (run / "arms.json").write_text(json.dumps({"rt": "abc", "arms": {}}))
    m = arm(grt={"setup_wns_ps": -10.0, "overflow": 0.0})
    amap, _ = T.arms(SUITE, ["multivt"])
    ids = sorted(amap)
    for aid in ids[:-1]:
        (run / "metrics" / f"{aid}.json").write_text(json.dumps(m))
    assert T.verdict(run, SUITE, ["multivt"])["multivt"]["status"] == "INCOMPLETE"
    (run / "metrics" / f"{ids[-1]}.json").write_text(json.dumps(m))
    v = T.verdict(run, SUITE, ["multivt"])["multivt"]
    assert v["status"] == "NO-HARM" and v["knob"] == "OT_MULTIVT"
    assert T.verdict(run, SUITE, ["multivt"], ["s81_leaf"])["multivt"]["status"] == "INCOMPLETE"   # a subset never clears a default
    (run / "metrics" / "head_lep__multivt.json").write_text(json.dumps(arm(grt={"setup_wns_ps": -10.0, "overflow": 0.0})))
    (run / "metrics" / "head_lep__base.json").write_text(json.dumps(arm(grt={"setup_wns_ps": -10.0, "overflow": 9000.0})))
    assert T.verdict(run, SUITE, ["multivt"])["multivt"]["status"] == "HARM"


def test_collect_parses_the_measurement_files_and_grt_overflow(tmp_path):
    k = tmp_path / "kit"
    b = k / "run/results/asap7/d/base"
    lg = k / "run/logs/asap7/d/base"
    for d in (b, lg, k / "tool_ab"):
        d.mkdir(parents=True)
    for f in ("3_place.odb", "4_cts.odb"):
        (b / f).write_text("")
    (k / "tool_ab/place_tt.log").write_text("OT_TT_SETUP_REPAIR measure TT setup wns -107.35 tns -191399.96\n"
                                            "OT_POSTPLACE_WORST start=a end=b hop_um=214.5 path_um=1490.0\n")
    (k / "tool_ab/cts_tt.log").write_text("OT_TT_SETUP_REPAIR measure TT setup wns 2.08 tns 0.00\n")
    (k / "tool_ab/cts_gate_ff.json").write_text(json.dumps({"hold_wns_est_ps": -38.35}))
    (k / "tool_ab/cts_hops.json").write_text(json.dumps({"nets": 5, "max_net_um": 300.0, "nets_over_405um": 0}))
    (lg / "5_1_grt.log").write_text("Total        226766056       24559375           10.83%            18 /  7 / 1011\n")
    (k / "config.mk").write_text(f"export X = {k}/y\n")
    r = C.collect(str(k))
    s = r["stages"]
    assert s["place"] == {"setup_wns_ps": -107.35, "setup_tns_ps": -191399.96, "hop_um": 214.5}
    assert s["cts"]["hold_wns_ps"] == -38.35 and s["cts"]["max_net_um"] == 300.0
    assert s["grt"]["overflow"] == 1011.0
    assert r["kit_sig"] == C.kit_signature(str(k))


def test_launch_dry_uses_one_rt_and_probe_goal(capsys, tmp_path):
    T.launch(tmp_path / "r", SUITE, "abcdef012345", ["multivt"], ["s81_leaf"], dry=True)
    out = capsys.readouterr().out
    assert out.count("--rt abcdef012345") == 2 and "--goal grt --probe-only" in out
    assert "--ab OT_PROBE_THROUGH=1 --ab OT_MULTIVT= " in out
