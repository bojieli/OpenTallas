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


def test_a_capped_report_sum_is_a_lower_bound_and_the_class_is_not_judged_on_it(tmp_path):
    k = stock_kit(tmp_path, R.REPORT_MARKER_CAP, per=3)                 # 20,000 markers x 3 = 60,000: above the 20,000 stop threshold, far below the router's real total
    line = R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    assert line and "ITER_OVERFLOW" in line
    rec = record(k)
    assert rec["overflow_lower_bound"] is True and "LOWER BOUND" in rec["overflow_total_source"] and "no GRT-9130 line" in rec["overflow_total_source"]
    assert rec["cong_class"] == "UNMEASURED" and rec["fix"] == "measure"
    assert "refused to judge" in rec["cong"]["evidence"] and "a sample of %d congestion markers" % R.REPORT_MARKER_CAP in rec["cong"]["evidence"]
    assert rec["cong"]["measured"]["total_read"] is None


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
