import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fleet"))
import noprog_watchdog as N  # noqa: E402
import ot_kill_ledger as KL  # noqa: E402

SIL = "no new non-iteration log line for 6.5 h"


def row(**kw):
    return dict({"verdict": "NO-PROGRESS", "why": SIL, "cores_now": 0.9, "quiet_h": 6.5}, **kw)


def test_column_grt_46_of_50_is_not_stopped():
    rounds = [(30, 16), (35, 11), (40, 21), (45, 11)]
    r = row(grt_loop=True, grt_falling=N.grt_falling(rounds), grt_resid=N.grt_resid_range(rounds))
    assert N.silent_busy_spare(r)
    assert N.silent_busy_spare(dict(r, quiet_h=40))                       # the loop is bounded: no silence limit
    assert N.silent_busy_spare(dict(r, verdict=N.GRT_STUCK, why="GRT overflow flat/rising"))


def test_silent_and_computing_is_spared_up_to_the_limit_only():
    assert N.silent_busy_spare(row())
    assert not N.silent_busy_spare(row(quiet_h=12.5))
    assert not N.silent_busy_spare(row(cores_now=0.0))
    assert not N.silent_busy_spare(row(why="drt_violations best 20 vs 20 before window: < 2 % in 6 h"))
    assert not N.silent_busy_spare(row(grt_loop=True, cores_now=0.0, grt_resid=True))


def test_silent_stop_is_not_a_design_verdict():
    assert N.stop_kind(row(cores_now=0.0, why="no new grt_overflow row in 6 h (cpu idle: hung)")) == "hang"
    assert N.stop_kind(row(why="drt_violations best 20 vs 20 before window: < 2 % in 6 h")) == "design"


def test_ledger_takes_the_given_class(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_STOP_CLS", "hang")
    rec = KL.record(why="hang: no new grt_overflow row", echo=False, path=str(tmp_path / "l.jsonl"))
    assert rec["cls"] == "hang"


def test_one_row_in_the_window_is_not_a_flat_series():
    now, H = 1e9, 3600
    res = {"name": "drt_violations", "series": [(50, 162774.0)], "growth_idx": 99, "n": 100}
    v, why, _ = N.judge(res, [(now - 20 * H, 0), (now - 5 * H, 50), (now - H, 100)], now, exact=True)
    assert v == "PROGRESS", why
