"""DIE-ADMIT (COORD 12-11): a die job that does not fit waits at most DIE_MAX_WAIT_S, then is admitted with an over-commit log line"""
import importlib.machinery, importlib.util, os, sys


def reconcile():
    ld = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_die", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-heavy-reconcile"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_die", ld))
    argv, sys.argv = sys.argv, ["x"]
    try: ld.exec_module(m)
    finally: sys.argv = argv
    return m


def test_wait_then_admit_with_log(tmp_path):
    m = reconcile(); d = str(tmp_path)
    a, n = m.die_overcommit_admit(111, 128, 54, now=1000.0, d=d, max_wait=600)
    assert a is False and "DIE wait 0 s of max 600" in n            # first refusal stamps the wait
    a, n = m.die_overcommit_admit(111, 128, 70, now=1300.0, d=d, max_wait=600)
    assert a is False and "300" in n
    a, n = m.die_overcommit_admit(111, 128, 90, now=1601.0, d=d, max_wait=600)
    assert a is True and "DIE-ADMIT over-commit: request 128 GB, avail 90 GB, freed 36 GB" in n
    assert "over-commit" in open(os.path.join(d, "die-admit.log")).read()
    assert not os.path.exists(os.path.join(d, "diewait.111"))        # the stamp is gone: the next job starts a fresh wait


def test_zero_means_off_and_clear_resets(tmp_path):
    m = reconcile(); d = str(tmp_path)
    assert m.die_overcommit_admit(5, 64, 10, now=10.0, d=d, max_wait=0) == (False, "")
    m.die_overcommit_admit(6, 64, 10, now=10.0, d=d, max_wait=600)
    m.die_wait_clear(6, d=d)
    a, n = m.die_overcommit_admit(6, 64, 10, now=5000.0, d=d, max_wait=600)
    assert a is False and "wait 0 s" in n


def test_gate_prints_die_admit_for_a_die_job_that_cannot_fit(tmp_path, monkeypatch, capsys):
    m = reconcile(); d = str(tmp_path)
    monkeypatch.setattr(m, "D", d)
    monkeypatch.setenv("OT_HEAVY_PRIO", "die"); monkeypatch.setenv("DIE_MAX_WAIT_S", "1")
    monkeypatch.setattr(m, "meminfo", lambda: (1000.0, 50.0))
    monkeypatch.setattr(m, "sizes", lambda: {}); monkeypatch.setattr(m, "classify", lambda a: "gen")
    monkeypatch.setattr(m, "plan_census", lambda w: (0, [])); monkeypatch.setattr(m, "waiter_pid", lambda start=None: 4242)
    monkeypatch.setattr(m, "running_units_light", lambda: []); monkeypatch.setattr(m, "peak_history", lambda: {})
    monkeypatch.setattr(m, "_reap_completed_thread_charges_locked", lambda: None, raising=False)
    m.gate_locked(128, ["python3", "x"])
    first = capsys.readouterr().out
    assert first.startswith("NO"), first                                   # does not fit: still waits at first
    import time as _t; _t.sleep(1.2)
    m.gate_locked(128, ["python3", "x"])
    out = capsys.readouterr().out
    assert out.startswith("OK 128") and "DIE-ADMIT over-commit: request 128 GB, avail 50 GB" in out, out
