"""P8 (R86 12-19): the stop record's `overflow` is the router's GRT-9130 / final-table total; a stock image prints no GRT-9130 line, so its `overflow` is a congestion-REPORT
sum, and a report at its marker cap holds a sample (S81-SVC-OWNER row_t7: 20,000 markers, sum 63,152, router 4,289,077).  Such a record says where the number came from
(`overflow_total_source`), is flagged `overflow_lower_bound`, its class is NOT judged on the sample (UNMEASURED, fix measure) and its markers are called a sample.
    python3 -m pytest -q tools/die_plan/test_ovf_total_source.py"""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_grt_overflow_abort as A  # noqa: E402

R = A.R


def stock_kit(tmp_path, n_markers, per=3):
    """a stock image kit: no GRT-9130 line, only congestion-10.rpt with N markers of overflow PER each"""
    return A.kit(tmp_path, ["[INFO GRT-0102] Start extra iteration 10/10"], reports={"congestion-10.rpt": A.rpt([(per, float(i % 400), float(i // 400)) for i in range(n_markers)])})


def record(k):
    return json.loads((k / "NEXT_ITERATION.json").read_text())


def hv_rpt(n_h, n_v, per=3):
    """a report with N_H horizontal and N_V vertical markers of overflow PER each"""
    def one(kind, i):
        return ("violation type: %s congestion\n\tsrcs: net:u.a[%d]\n\tcomment: capacity:20 usage:%d congestion:%d\n\tbbox = (%s, %s) - (%s, %s) on Layer M3\n"
                % (kind, i, 20 + per, per, float(i % 400), float(i // 400), float(i % 400) + 1, float(i // 400) + 1))
    return "".join(one("Horizontal", i) for i in range(n_h)) + "".join(one("Vertical", i) for i in range(n_v))


def stock_kit_text(tmp_path, text):
    return A.kit(tmp_path, ["[INFO GRT-0102] Start extra iteration 10/10"], reports={"congestion-10.rpt": text})


def test_a_capped_report_sum_is_a_lower_bound_and_says_so_in_the_evidence(tmp_path):
    k = stock_kit(tmp_path, R.REPORT_MARKER_CAP, per=3)                 # 20,000 markers x 3 = 60,000: above the 20,000 stop threshold, far below the router's real total
    line = R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    assert line and "ITER_OVERFLOW" in line
    rec = record(k)
    assert rec["overflow_lower_bound"] is True and "LOWER BOUND" in rec["overflow_total_source"] and "no GRT-9130 line" in rec["overflow_total_source"]
    assert "a sample of %d congestion markers" % R.REPORT_MARKER_CAP in rec["cong"]["evidence"] and "is a LOWER BOUND, not the router's total" in rec["cong"]["evidence"]


def test_a_report_capped_in_one_direction_only_is_a_lower_bound(tmp_path):
    """review of #399: the real S81-SVC-OWNER congestion-10_pvso_entry__t2_m11.rpt has 12,071 markers (H 10,000 + V 2,071): far below the combined cap, H at its own cap"""
    k = stock_kit_text(tmp_path, hv_rpt(R.REPORT_DIR_MARKER_CAP, 2071, per=3))
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    rec = record(k)
    assert rec["overflow_lower_bound"] is True and "LOWER BOUND" in rec["overflow_total_source"]
    assert "AT THE PER-DIRECTION MARKER CAP (H)" in rec["cong"]["evidence"] and "a sample of 12071 congestion markers" in rec["cong"]["evidence"]


def test_a_report_just_under_both_caps_is_not_a_lower_bound(tmp_path):
    k = stock_kit_text(tmp_path, hv_rpt(R.REPORT_DIR_MARKER_CAP - 1, R.REPORT_DIR_MARKER_CAP - 1, per=2))      # 19,998 markers, each direction one under its cap, sum 39,996 > 20,000
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    rec = record(k)
    assert rec["overflow_lower_bound"] is False and rec["overflow_total_source"] == "congestion report sum"


def test_report_capped_is_the_combined_cap_or_either_direction():
    assert R.report_capped(hv_rpt(R.REPORT_DIR_MARKER_CAP, 0)) and R.report_capped(hv_rpt(0, R.REPORT_DIR_MARKER_CAP))
    assert not R.report_capped(hv_rpt(R.REPORT_DIR_MARKER_CAP - 1, R.REPORT_DIR_MARKER_CAP - 1))


def test_the_combined_cap_alone_also_marks_a_report_capped():
    """no direction at its own cap, the combined count exactly at the combined cap (H 9,999 + V 9,999 + 2 of unknown direction) is capped; one marker fewer is not"""
    def unk(n):
        return "".join("violation type: Mystery congestion\n\tsrcs: net:u.a[%d]\n\tcomment: capacity:20 usage:23 congestion:3\n\tbbox = (1.0, 1.0) - (2.0, 2.0) on Layer M3\n" % i for i in range(n))
    base = hv_rpt(R.REPORT_DIR_MARKER_CAP - 1, R.REPORT_DIR_MARKER_CAP - 1)
    assert R.report_capped(base + unk(2)) and not R.report_capped(base + unk(1))


def test_the_class_and_its_fix_are_what_they_were_before_the_flag(tmp_path):
    """review of #399 (b): P8 only ADDS the two fields and an evidence line; a capped stock-image stop is classified and gets its gen_env exactly as an unflagged one"""
    k = stock_kit(tmp_path, R.REPORT_MARKER_CAP, per=3)
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    rec = record(k)
    assert rec["overflow_lower_bound"] is True
    d = dict(rec, overflow_lower_bound=False)                                                        # the same decision without the flag
    plain = R.cong_classify(R.cong_features(str(k), decision=d))
    assert (rec["cong_class"], rec["fix"], rec["cong"]["gen_env"]) == (plain["class"], plain["fix"], plain["gen_env"])
    assert rec["cong_class"] != "UNMEASURED" and rec["cong"]["measured"]["total_read"] == rec["overflow"]


def test_an_uncapped_report_sum_is_labelled_a_report_sum_not_a_lower_bound(tmp_path):
    k = stock_kit(tmp_path, 10, per=3000)                                 # 10 markers x 3000 = 30,000 > 20,000
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    rec = record(k)
    assert rec["overflow_total_source"] == "congestion report sum" and rec["overflow_lower_bound"] is False
    assert rec["cong_class"] != "UNMEASURED" or "refused to judge" not in rec["cong"]["evidence"]
    assert "a sample of" not in rec["cong"]["evidence"]


def test_a_grt_9130_iteration_total_is_the_router_total(tmp_path):
    k = A.kit(tmp_path, [A.it(10, 90000, of=20)], name="5_1_grt.tmp.log")
    assert "rule=ITER_OVERFLOW" in R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    rec = record(k)
    assert rec["overflow"] == 90000 and rec["overflow_total_source"] == "GRT-9130 iteration line" and rec["overflow_lower_bound"] is False
    assert rec["cong"]["measured"]["total_read"] == 90000                 # judged: the router's number is a total


def test_a_final_table_total_is_the_router_total(tmp_path):
    k = A.kit(tmp_path, [A.total(5000)], name="5_1_grt.log")
    assert "FINAL_OVERFLOW" in R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    rec = record(k)
    assert rec["overflow"] == 5000 and rec["overflow_total_source"] == "final GRT table" and rec["overflow_lower_bound"] is False


# ---------------------------------------------------------------- OVF-OWN-NUMBER 12-25 (S81-SLICE core E: router 16,608 at iteration 10, report sum 37,869, limit 20,000)
def own_kit(tmp_path, last, report=True, lines=None):
    log = lines if lines is not None else [f"[INFO GRT-9130] OT congestion iteration {n}/30: 2D overflow {v} (H 1 V {v}) max 5 on 9 edges, delta -1."
                                           for n, v in ((5, 97000), (8, 85324), (9, 79010), (10, last))]
    return A.kit(tmp_path, log, reports={"congestion-10.rpt": A.rpt([(3, float(i % 400), float(i // 400)) for i in range(12623)])} if report else {})


def test_the_routers_own_number_decides_and_the_report_does_not_stand_in(tmp_path):
    assert R.ovf_work(str(own_kit(tmp_path / "a", 16608)), 0.0, env={}, settle_s=0) is None
    d = R.ovf_work(str(own_kit(tmp_path / "b", 20001)), 0.0, env={}, settle_s=0)
    assert d["rule"] == "ITER_OVERFLOW" and d["overflow"] == 20001 and d["overflow_total_source"] == "GRT-9130 iteration line"


def test_the_same_report_still_stops_an_image_without_the_line(tmp_path):
    d = R.ovf_work(str(own_kit(tmp_path, 0, lines=["[INFO GRT-0102] Start extra iteration 10/10"])), 0.0, env={}, settle_s=0)
    assert d["rule"] == "ITER_OVERFLOW" and d["overflow"] == 37869 and d["overflow_total_source"].startswith("congestion report sum")


def test_the_not_falling_rule_uses_the_routers_number(tmp_path):
    it = "[INFO GRT-9130] OT congestion iteration %d/30: 2D overflow %d (H 1 V 1) max 5 on 9 edges, delta -1."
    d = R.ovf_work(str(own_kit(tmp_path, 0, lines=[it % (5, 9000), it % (10, 8900)])), 0.0, env={}, settle_s=0)
    assert d["rule"] == "NOT_FALLING" and d["overflow"] == 8900


def test_a_closed_signal_route_inside_the_limit_is_not_judged_on_its_report(tmp_path):
    it = "[INFO GRT-9130] OT congestion iteration %d/10: 2D overflow %d (H 1 V 1) max 5 on 9 edges, delta -1."
    log = [it % (9, 16000), it % (10, 700), A.total(700)]
    assert R.ovf_work(str(own_kit(tmp_path / "a", 0, lines=log)), 0.0, env={}, settle_s=0) is None
    d = R.ovf_work(str(own_kit(tmp_path / "b", 0, lines=[A.total(700)])), 0.0, env={}, settle_s=0)         # an image without the lines: the report still stands in
    assert d["overflow"] == 37869
