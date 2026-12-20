"""GRT-FLOW-FIX 12-16 (R80 P2): the overflow stop at the LAST extra iteration (10/10) waits for GRT's final table (GRT-9131 / GRT-0096, the uncapped total) and
decides on it; a log silent past OT_GRT_ABORT_LAST_WAIT stops as before.  Log lines are in the format of a real patch-71 5_1_grt.log
(CODEX-VISUAL-1212/r5/t67/baseline).  Local, no Docker/OpenROAD.
    python3 -m pytest -q tools/autopilot/test_grt_final_table_wait_1216.py"""
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "physical/common_flow"))
import failfast_rules as R  # noqa: E402

CAPPED, TRUE_TOTAL = 68380, 709605


def it(n, ovf, of=10):
    return ["[INFO GRT-0102] Start extra iteration %d/%d" % (n, of),
            "[INFO GRT-9130] OT congestion iteration %d/%d: 2D overflow %d (H %d V %d) max 11 on 714 edges, delta -398." % (n, of, ovf, ovf // 2, ovf - ovf // 2)]


def tail(total):
    return ["[INFO GRT-9131] OT layer overflow after layer assignment: total %d :: M2 ovf 133 edges 123 max 3 use 22.4%%" % total,
            "[INFO GRT-0199] Via filling finished.",
            "[INFO GRT-9131] OT layer overflow final: total %d :: M2 ovf 133 edges 123 max 3 use 22.4%%" % total,
            "[INFO GRT-0096] Final congestion report:",
            "Layer         Resource        Demand        Usage (%)    Max H / Max V / Total Congestion",
            "---------------------------------------------------------------------------------------",
            "M6                   0             0            0.00%             9 /  0 / 4072",
            "---------------------------------------------------------------------------------------",
            "Total        251374795       34983838           13.92%%            28 / 10 / %d" % total,
            ""]


def kit(tmp_path, lines, age=5.0, config=None, sub="k"):
    tmp_path = tmp_path / sub
    tmp_path.mkdir()
    lg = tmp_path / "run" / "logs" / "asap7" / "u" / "base"
    lg.mkdir(parents=True)
    (tmp_path / "run" / "reports" / "asap7" / "u" / "base").mkdir(parents=True)
    log = lg / "5_1_grt.tmp.log"
    log.write_text("\n".join(lines) + "\n")
    t = time.time() - age
    os.utime(log, (t, t))
    if config is not None:
        (tmp_path / "config.mk").write_text(config)
    return str(tmp_path)


def loop(last, ovf=CAPPED):
    out = []
    for n in range(1, last + 1):
        out += it(n, ovf if n == last else ovf * 2)
    return out


def test_stop_at_the_last_iteration_waits_for_the_final_table(tmp_path):
    assert R.ovf_work(kit(tmp_path, loop(10)), 0.0) is None


def test_the_final_table_decides_on_the_uncapped_total(tmp_path):
    d = R.ovf_work(kit(tmp_path, loop(10) + tail(TRUE_TOTAL)), 0.0)
    assert d and d["rule"] == "FINAL_OVERFLOW" and d["overflow"] == TRUE_TOTAL and d["iteration"] is None, d


def test_a_final_total_under_the_limit_does_not_stop(tmp_path):
    assert R.ovf_work(kit(tmp_path, loop(10) + tail(500)), 0.0) is None


def test_a_silent_log_without_the_table_stops_on_the_iteration_rule(tmp_path):
    d = R.ovf_work(kit(tmp_path, loop(10), age=1200), 0.0)
    assert d and d["rule"] == "ITER_OVERFLOW" and d["overflow"] == CAPPED and d["iteration"] == 10, d


def test_wait_is_configurable_and_zero_is_the_old_immediate_stop(tmp_path):
    d = R.ovf_work(kit(tmp_path, loop(10), config="export OT_GRT_ABORT_LAST_WAIT = 0\n"), 0.0)
    assert d and d["rule"] == "ITER_OVERFLOW", d
    d = R.ovf_work(kit(tmp_path, loop(10), age=100, config="export OT_GRT_ABORT_LAST_WAIT = 60\n", sub="b"), 0.0)
    assert d and d["rule"] == "ITER_OVERFLOW", d


def test_a_stop_before_the_last_iteration_is_immediate(tmp_path):
    k = kit(tmp_path, loop(9, ovf=CAPPED) + [], config="export OT_GRT_ABORT_ITER = 9\n")
    # iteration 9 of 10: not the last extra iteration
    d = R.ovf_work(k, 0.0)
    assert d and d["rule"] == "ITER_OVERFLOW" and d["iteration"] == 9, d


def test_not_falling_at_the_last_iteration_also_waits(tmp_path):
    lines = []
    for n, v in zip(range(1, 11), (9000, 9000, 9000, 9000, 9000, 9000, 9000, 9000, 9000, 9000)):
        lines += it(n, v)
    k = kit(tmp_path, lines)
    assert R.ovf_work(k, 0.0) is None
    d = R.ovf_work(kit(tmp_path, lines, age=1200, sub="x"), 0.0)
    assert d and d["rule"] == "NOT_FALLING", d


def test_helper_detects_the_last_iteration_only_before_the_table():
    assert R.ovf_last_iteration(loop(10))
    assert not R.ovf_last_iteration(loop(9))
    assert not R.ovf_last_iteration(loop(10) + tail(5))
    assert not R.ovf_last_iteration(it(3, 5, of=30))


def test_the_capped_congestion_report_does_not_stop_while_waiting_for_the_table(tmp_path):
    k = kit(tmp_path, loop(10))
    rpt = Path(k) / "run" / "reports" / "asap7" / "u" / "base" / "congestion-10.rpt"
    rpt.write_text("".join("violation type: Horizontal congestion\n\tsrcs: net:a\n\tcomment: capacity:20 usage:21 congestion:1\n"
                           "\tbbox = (1.0, 2.0) - (1.5, 2.5) on Layer M6\n" for _ in range(R.REPORT_MARKER_CAP)))
    t = time.time() - 300
    os.utime(rpt, (t, t))
    assert R.ovf_work(k, 0.0) is None
