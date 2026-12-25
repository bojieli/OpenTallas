"""HOLDFLOW-1203: a one-row hold repair table is not a measurement of no progress; only an idle CPU makes it hung."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import noprog_watchdog as W  # noqa: E402

H = 3600.0
HDR = ("Iteration | Resized | Buffers | Cloned Gates |   Area   |   WNS   |   TNS   | Endpoint\n"
       "--------------------------------------------------------------------------------------\n")
ROW0 = "        0 |       0 |       0 |            0 |    +0.0% | -98.807 | -52237.539 | u_a/D\n"


def judge(text, age_h):
    res = W.extract("other", "[INFO RSZ-0046] Found 12344 endpoints with hold violations.\n" + HDR + text)
    now = 1_000_000.0
    anchors = [(now - age_h * H, 0), (now - age_h * H + 600, res["n"])]
    return res, W.judge(res, anchors, now, window=2 * H, exact=True, zero_needs_growth=True)


def test_one_row_pass_is_not_no_progress():
    # kv3_pv_v1e 12-03: one iteration-0 row, 2.6 h into a pass that finishes in 8,697 s
    for age in (2.2, 2.6, 6.0):
        res, (v, why, _) = judge(ROW0, age)
        assert res["name"] == "repair_TNS" and len(res["series"]) == 1
        assert v == W.ONE_ROW and v not in W.BAD_VERDICTS and why.startswith(W.ONE_ROW_WHY), (v, why)
        assert not W.hold_stall_evidence("pregrt_ff_hold", res, v, why)


def test_one_row_idle_cpu_is_hung():
    row = {"verdict": W.ONE_ROW, "why": W.ONE_ROW_WHY + "repair_TNS row", "cores_now": 0.0, "log_age_h": 2.5}
    assert "hung" in W.one_row_hung(row, 2 * H)
    assert not W.one_row_hung(dict(row, cores_now=0.99), 2 * H)
    assert not W.one_row_hung(dict(row, cores_now=None), 2 * H)
    assert not W.one_row_hung(dict(row, log_age_h=0.5), 2 * H)
    assert not W.one_row_hung(dict(row, why="empty log"), 2 * H)


def test_two_flat_rows_still_judged():
    flat = ROW0 + ROW0.replace("        0 |", "       10 |")
    _, (v, why, _) = judge(flat, 5.0)
    assert v == "NO-PROGRESS", why


def test_new_pass_table_younger_than_window_is_not_judged():
    # with -verbose a new pass prints rows 0, 10 within seconds in an old step: no window of that table exists yet
    res = {"name": "repair_TNS", "series": [(6, 36704.0), (9, 36600.0)], "growth_idx": 9, "n": 10}
    now = 1_000_000.0
    anchors = [(now - 5 * H, 0), (now - 600, 5), (now - 60, 10)]
    v, why, _ = W.judge(res, anchors, now, window=2 * H, exact=True, zero_needs_growth=True)
    assert v == "YOUNG", (v, why)


def test_pregrt_repair_prints_progress_rows():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))
    import pregrt_ff_hold as P
    assert "repair_timing -hold -hold_margin $margin {*}[pg_h2_args] -max_buffer_percent 100 -verbose" in P.TAIL
    assert "repair_timing -hold -hold_margin $margin {*}[pg_h2_args] -max_buffer_percent $pct -verbose" in P.TAIL
