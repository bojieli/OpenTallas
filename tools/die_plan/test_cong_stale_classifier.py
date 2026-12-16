"""STALE-CLASSIFIER 12-16: kits bound to a 12-07 rt snapshot (KIT_RT_BIND) or relaunched by hand keep a failfast_rules.py copy older than
7b1ac74ebf7 (12-08).  That copy reads the clock-only 'Total 0 / 0 / 0' table that ends the log of an ITERATION stop as the total and
records NOT-CONGESTED (or LOCAL-DENSITY when packed) for 20k-140k overflow (S81 dsdv_slice_c1x_C__t1/t5/t8, dsdv_slice_kv512_C__t1,
svc_hi_dsdv_svc_pvso_entry__t1_rs, svc_lo_dsdv_svc_rs__t4, 12-13..12-16; current rules class them OVER-MACRO / DIE-WIDE).  Readers
never pass such a class on.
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

LINE = ("OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=dsdv_slice_c1x_C__t8 rule=ITER_OVERFLOW overflow=%d "
        "hot=(400,300)-(443,343)um share=12%%%s cong_class=%s fix=%s; iteration 10 overflow %d; NEXT-ITERATION record "
        "NEXT_ITERATION.json (OVERFLOW-STOP)")


def line(cls="NOT-CONGESTED", fix="none", ovf=47229, total=None):
    """a stop line; total None = a kit copy older than cong_total= (all stale copies)"""
    return LINE % (ovf, "" if total is None else " cong_total=%d" % total, cls, fix, ovf)


def stale_iteration_kit(tmp_path):
    """the stale copy's input: an iteration stop whose log ends in a clock-only final table"""
    k = kit(tmp_path, total=7)
    lg, rp = k / "run/logs/asap7/dp_kv3_pv_v9/base", k / "run/reports/asap7/dp_kv3_pv_v9/base"
    log = lg / "5_1_grt.log"
    log.write_text(log.read_text().replace("3 / 3 / 7", "0 / 0 / 0").replace("0 /  3 / 7", "0 /  0 / 0"))
    (rp / "congestion-10.rpt").write_text(rpt([(430, 780)]).replace("congestion:10", "congestion:47229"))
    (rp / "congestion.rpt").write_text("")
    return k


def test_cong_stale_names_classes_these_rules_cannot_give():
    assert "7b1ac74ebf7" in R.cong_stale(47229, "NOT-CONGESTED")
    assert R.cong_stale(47229, "LOCAL-DENSITY", total=0) and R.cong_stale("47229", "OVER-MACRO", total="7")      # any class on a low total
    assert R.cong_stale(999, "NOT-CONGESTED") is None and R.cong_stale(999, "LOCAL-DENSITY", total=0) is None
    assert R.cong_stale(47229, "OVER-MACRO") is None and R.cong_stale(47229, "LOCAL-DENSITY", total=47229) is None
    assert R.cong_stale(None, "NOT-CONGESTED") is None
    assert R.cong_stale(30000, "FLOW-SETTING") is None      # a real config defect (DETAILED_ROUTE_END_ITERATION <= 1) stays visible
    assert R.cong_record_stale({"overflow": 47229, "cong_class": "LOCAL-DENSITY", "cong": {"total": 0}})
    assert R.cong_record_stale({"overflow": 47229, "cong_class": "OVER-MACRO", "cong": {"total": 47229}}) is None


def test_these_rules_class_the_stale_input_on_the_stop_overflow_and_say_so_on_the_line(tmp_path):
    k = stale_iteration_kit(tmp_path)
    ln = R.ovf_judge(str(k), env={"OT_GRT_ABORT_ITER": "10", "OT_GRT_ABORT_ITER_OVF": "20000"}, settle_s=0)
    rec = json.loads((k / R.NEXT_NAME).read_text())
    assert rec["overflow"] == 47229 and rec["cong"]["total"] == 47229 and not R.cong_record_stale(rec), ln
    assert " cong_total=47229 cong_class=%s fix=%s; " % (rec["cong_class"], rec["fix"]) in ln
    assert R.cong_stale_line(ln) == (rec["cong_class"], None)


def test_stale_lines_are_found_with_or_without_cong_total():
    assert R.cong_stale_line(line())[0] == "NOT-CONGESTED" and R.cong_stale_line(line())[1]
    assert R.cong_stale_line(line("LOCAL-DENSITY", "spread-rows", total=0))[1]
    assert R.cong_stale_line(line("LOCAL-DENSITY", "spread-rows"))[1] is None      # an old line without its total cannot be told apart
    # the class and the overflow come from the SAME stop line
    two = line(ovf=800).replace(" cong_class=NOT-CONGESTED fix=none", "") + "\n" + line()
    assert R.cong_stale_line(two)[1]


def test_stale_class_is_not_passed_on_by_the_table_or_the_wave(tmp_path):
    import autopilot as AP
    import kit_wave as KW
    out = tmp_path / "NEXT-ITERATION.tsv"
    assert AP.record_next_iteration(dict(host="epyc7", path="/k", lane="S81-SVC", id="j9"), line(), out)
    row = out.read_text().splitlines()[1].split("\t")
    assert row[3] == "47229" and row[-2:] == ["STALE-CLASSIFIER", "reclass(kit:NOT-CONGESTED)"]
    assert KW.cong_fix_env({"reason": line()}) == ("STALE-CLASSIFIER", {})
    # a packed stale copy's LOCAL-DENSITY carries the wave's sparse-util env: not with a low classifier total
    assert KW.cong_fix_env({"reason": line("LOCAL-DENSITY", "spread-rows", total=0)}) == ("STALE-CLASSIFIER", {})
    assert R.CONG_FIX["STALE-CLASSIFIER"]["fix"] == "reclass" and R.CONG_FIX["STALE-CLASSIFIER"]["gen_env"] == {}


def test_real_classes_and_small_stops_are_passed_on_unchanged(tmp_path):
    import autopilot as AP
    import kit_wave as KW
    out = tmp_path / "NEXT-ITERATION.tsv"
    AP.record_next_iteration(dict(host="epyc7", path="/k", id="j9"), line("OVER-MACRO", "widen-channel", total=47229), out)
    assert out.read_text().splitlines()[1].split("\t")[-2:] == ["OVER-MACRO", "widen-channel"]
    out2 = tmp_path / "NEXT-ITERATION2.tsv"
    AP.record_next_iteration(dict(host="epyc7", path="/k", id="j9"), line(ovf=800), out2)
    assert out2.read_text().splitlines()[1].split("\t")[-2:] == ["NOT-CONGESTED", "none"]
    assert KW.cong_fix_env({"reason": line(ovf=800)}) == ("NOT-CONGESTED", {})
    assert KW.cong_fix_env({"reason": line("LOCAL-DENSITY", "spread-rows", total=47229)}) == ("LOCAL-DENSITY", {"OT_GPL_SPARSE_UTIL": "0"})
