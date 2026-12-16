"""STALE-CLASSIFIER 12-16: kits bound to a 12-07 rt snapshot (KIT_RT_BIND) or relaunched by hand keep a failfast_rules.py copy older than
7b1ac74ebf7 (12-08).  That copy reads the clock-only 'Total 0 / 0 / 0' table that ends the log of an ITERATION stop and records total 0 ->
NOT-CONGESTED for 20k-140k overflow (S81 dsdv_slice_c1x_C__t1/t5/t8, dsdv_slice_kv512_C__t1, svc_hi_dsdv_svc_pvso_entry__t1_rs,
svc_lo_dsdv_svc_rs__t4, 12-13..12-16; current rules class them OVER-MACRO / DIE-WIDE).  Readers never pass such a class on.
    python3 -m pytest -q tools/die_plan/test_cong_stale_classifier.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "physical/common_flow"))
sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
sys.path.insert(0, str(HERE))
import failfast_rules as R  # noqa: E402
from test_cong_class import kit, rpt  # noqa: E402

STALE_LINE = ("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=dsdv_slice_c1x_C__t8 rule=ITER_OVERFLOW overflow=47229 "
              "hot=(400,300)-(443,343)um share=12%% cong_class=%s fix=%s; iteration 10 overflow 47229; NEXT-ITERATION record "
              "NEXT_ITERATION.json (OVERFLOW-STOP)")


def test_cong_stale_names_classes_these_rules_cannot_give():
    assert "7b1ac74ebf7" in R.cong_stale(47229, "NOT-CONGESTED")
    assert R.cong_stale("1443", "FLOW-SETTING")
    assert R.cong_stale(999, "NOT-CONGESTED") is None
    assert R.cong_stale(47229, "OVER-MACRO") is None and R.cong_stale(47229, "LOCAL-DENSITY") is None
    assert R.cong_stale(None, "NOT-CONGESTED") is None


def test_these_rules_never_give_a_low_class_to_a_large_iteration_stop(tmp_path):
    # the stale copy's input: an iteration stop whose log ends in a clock-only final table (Total 0 / 0 / 0)
    k = kit(tmp_path, total=7)
    lg, rp = k / "run/logs/asap7/dp_kv3_pv_v9/base", k / "run/reports/asap7/dp_kv3_pv_v9/base"
    log = lg / "5_1_grt.log"
    log.write_text(log.read_text().replace("3 / 3 / 7", "0 / 0 / 0").replace("0 /  3 / 7", "0 /  0 / 0"))
    (rp / "congestion-10.rpt").write_text(rpt([(430, 780)]).replace("congestion:10", "congestion:47229"))
    (rp / "congestion.rpt").write_text("")
    line = R.ovf_judge(str(k), env={"OT_GRT_ABORT_ITER": "10", "OT_GRT_ABORT_ITER_OVF": "20000"}, settle_s=0)
    rec = json.loads((k / R.NEXT_NAME).read_text())
    assert rec["overflow"] == 47229 and rec["cong"]["total"] == 47229, line
    assert rec["cong_class"] not in R.CONG_LOW_ONLY and not R.cong_stale(rec["overflow"], rec["cong_class"])


def test_stale_class_is_not_passed_on_by_the_table_or_the_wave(tmp_path):
    import autopilot as AP
    import kit_wave as KW
    out = tmp_path / "NEXT-ITERATION.tsv"
    assert AP.record_next_iteration(dict(host="epyc7", path="/k", lane="S81-SVC", id="j9"), STALE_LINE % ("NOT-CONGESTED", "none"), out)
    row = out.read_text().splitlines()[1].split("\t")
    assert row[3] == "47229" and row[-2:] == ["STALE-CLASSIFIER", "reclass(kit:NOT-CONGESTED)"]
    assert KW.cong_fix_env({"reason": STALE_LINE % ("NOT-CONGESTED", "none")}) == ("STALE-CLASSIFIER", {})
    assert R.CONG_FIX["STALE-CLASSIFIER"]["fix"] == "reclass" and R.CONG_FIX["STALE-CLASSIFIER"]["gen_env"] == {}


def test_real_classes_and_small_stops_are_passed_on_unchanged(tmp_path):
    import autopilot as AP
    import kit_wave as KW
    out = tmp_path / "NEXT-ITERATION.tsv"
    AP.record_next_iteration(dict(host="epyc7", path="/k", id="j9"), STALE_LINE % ("OVER-MACRO", "widen-channel"), out)
    assert out.read_text().splitlines()[1].split("\t")[-2:] == ["OVER-MACRO", "widen-channel"]
    small = (STALE_LINE % ("NOT-CONGESTED", "none")).replace("overflow=47229", "overflow=800")
    out2 = tmp_path / "NEXT-ITERATION2.tsv"
    AP.record_next_iteration(dict(host="epyc7", path="/k", id="j9"), small, out2)
    assert out2.read_text().splitlines()[1].split("\t")[-2:] == ["NOT-CONGESTED", "none"]
    assert KW.cong_fix_env({"reason": small}) == ("NOT-CONGESTED", {})
