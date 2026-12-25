"""NOPROG round restart / overloaded host (COORD 12-19, S81-DSDV-PREFLOOR): the watchdog cancelled two valid S81 arms.
  1. c1x_t3.dcap020: GRT round 1 ended at iteration 15 = 28,645, dropped the clock NDR (GRT-0273) and restarted its iteration count (round 2
     iteration 5 = 93,023); CANCEL row "overflow 28645 -> 93023, no 2 % fall in 2.0 h; grt rounds 1".  A round restart is a new window.
  2. c1x_t3.m11exoff on the overloaded epyc14: iteration 10 = 34,258, iteration 14 = 34,258 -> "no 2 % fall in 3.5 h".  On a host whose load exceeds its
     cores, wall time is not evidence: the iteration counter must have advanced GRT_FLAT_MIN_ITERS since the flat clock started.
  A real stall (same overflow, the iteration counter running on, an idle host) is still cancelled.
Numbers are those of lanes/posts/S81-DSDV-PREFLOOR.md 12-19 (arms 2 and 3 of the c1x_t3 post, and its 13:40 UTC entry)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw
from test_noprog_grtfall_1124 import NOW, coord, kv_row  # noqa: F401

H = 3600.0


def row(ov, it, load=None, cores=96, age_h=6.0, **k):
    r = kv_row([(5, ov), (10, ov)], age_h=age_h, grt_ovf=ov, grt_iter=it, grt_falling=False, **k)
    if load is not None:
        r.update(host_load=load, host_cores=cores)
    return r


def passes(seq, tmp_path, monkeypatch):
    """seq: [(dt_seconds, row)] through the hub's design_fail_pass with ONE shared state -> (cancelled units, cancel calls)"""
    tmp_path.mkdir(parents=True, exist_ok=True)
    coord(tmp_path, monkeypatch)
    calls, seen = [], {}
    c = lambda u: (calls.append(u), (0, "ok"))[1]
    w = lambda i, why: (calls.append(i), (0, "ok"))[1]
    out = []
    for dt, r in seq:
        out += nw.design_fail_pass([r], seen, NOW + dt, cancel=c, wave_cancel=w)
    return out, calls


def test_round_restart_is_a_new_window_not_a_regression(tmp_path, monkeypatch):
    """28,645 at iteration 15, then 93,023 at iteration 5 of round 2, 2 h after the flat clock started: must NOT cancel"""
    seq = [(0, row(28645, 10)), (1 * H, row(28645, 14)), (1.9 * H, row(28645, 15)), (2.05 * H, row(93023, 5)), (2.1 * H, row(93023, 6))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert out == [] and calls == []


def test_without_the_counter_the_old_behaviour_is_unchanged(tmp_path, monkeypatch):
    """a row from an old host half (no grt_iter) is judged as before: the jump to 93,023 two hours into a flat clock cancels (the artefact the fix removes)"""
    seq = [(0, dict(row(28645, 10), grt_iter=None)), (2.0 * H + 1, dict(row(93023, 5), grt_iter=None))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert len(out) == 1


def test_a_restart_window_can_still_stall(tmp_path, monkeypatch):
    """after the restart the new window runs: flat for DF_FLAT_S from the restart cancels (a new window, not immunity)"""
    t = 2.0 * H + 600
    seq = [(0, row(28645, 15)), (t, row(93023, 5)), (t + nw.DF_FLAT_S + 60, row(93023, 20))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert len(out) == 1


def test_overloaded_host_wall_time_is_not_evidence(tmp_path, monkeypatch):
    """34,258 at iteration 10 and again at iteration 14, 3.5 h later, load 130 on 96 cores: must NOT cancel"""
    seq = [(0, row(34258, 10, load=130)), (3.5 * H, row(34258, 14, load=130))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert out == [] and calls == []


def test_the_same_numbers_on_an_idle_host_are_a_stall(tmp_path, monkeypatch):
    seq = [(0, row(34258, 10, load=20)), (3.5 * H, row(34258, 14, load=20))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert len(out) == 1                                          # the control: load <= cores keeps the rule as it was
    out, calls = passes([(0, row(34258, 10)), (3.5 * H, row(34258, 14))], tmp_path / "b", monkeypatch)
    assert len(out) == 1                                          # unknown load = not overloaded


def test_a_real_stall_on_an_overloaded_host_cancels_once_iterations_advance(tmp_path, monkeypatch):
    seq = [(0, row(34258, 10, load=130)), (3.5 * H, row(34258, 14, load=130)), (4.0 * H, row(34258, 10 + nw.GRT_FLAT_MIN_ITERS, load=130))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert len(out) == 1
    seq = [(0, row(34258, 10, load=130)), (4.0 * H, dict(row(34258, 14, load=130), grt_iter=None))]
    assert passes(seq, tmp_path / "c", monkeypatch)[0] == []        # overloaded and no iteration evidence at all: not judged


def test_host_overloaded_reads_the_row():
    assert nw.host_overloaded({"host_load": 97.0, "host_cores": 96}) and not nw.host_overloaded({"host_load": 96.0, "host_cores": 96})
    assert not nw.host_overloaded({}) and not nw.host_overloaded({"host_load": "x", "host_cores": 4})


def test_the_host_half_puts_the_counter_and_load_on_the_row():
    src = open(os.path.join(os.path.dirname(__file__), "noprog_watchdog.py")).read()
    assert 'row["grt_iter"] = rounds_[-1][0]' in src and 'row["host_load"], row["host_cores"] = round(os.getloadavg()[0], 1), os.cpu_count()' in src


def test_the_same_report_over_time_is_no_evidence_even_on_an_idle_host(tmp_path, monkeypatch):
    """(B) of the S81-DSDV-PREFLOOR report: extra iteration 14 on a slow round, no newer congestion report, 3.5 h: not a stall"""
    seq = [(0, row(34258, 10, load=20)), (3.5 * H, row(34258, 10, load=20))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert out == [] and calls == []


def test_a_repoll_of_the_same_iteration_does_not_reset_the_clock(tmp_path, monkeypatch):
    seq = [(0, row(34258, 10)), (1.0 * H, row(34258, 10)), (2.5 * H, row(34258, 12))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert len(out) == 1


def test_restart_resets_the_window_even_when_the_new_counter_passes_the_old_start(tmp_path, monkeypatch):
    """the flat clock started at iteration 2; round 1 reached 15; round 2 is at iteration 5 (> 2) with the total up: still a new window"""
    seq = [(0, row(28645, 2)), (1.9 * H, row(28645, 15)), (2.05 * H, row(93023, 5))]
    out, calls = passes(seq, tmp_path, monkeypatch)
    assert out == [] and calls == []
