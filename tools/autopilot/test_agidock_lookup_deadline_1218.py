"""#309 review follow-up: F1 (the two attempts share one deadline: worst case budget_s + 900 + retry sleep, not twice that) and F2 (the retry really waits AGI_RETRY_S)."""
import json
import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE   # noqa: E402

S = [["a" * 64, 100, []]]
GOOD = json.dumps([["a" * 64, "ok", "/archive/x", 5]])


class R:
    def __init__(self, rc=0, out="", err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


def recorder(*answers):
    calls = []

    def run(cmd, input=None, timeout=None):
        calls.append(timeout)
        a = answers[min(len(calls) - 1, len(answers) - 1)]
        if isinstance(a, Exception):
            raise a
        return a
    run.calls = calls
    return run


def test_the_retry_waits_AGI_RETRY_S_once_and_only_after_a_failure(monkeypatch):
    sleeps = []
    monkeypatch.setattr(AE.time, "sleep", sleeps.append)
    monkeypatch.setattr(AE, "AGI_RETRY_S", 20)
    run = recorder(R(1, "", "boom"), R(0, GOOD))
    assert AE.agidock_lookup(S, runner=run)[0][1] == "ok"
    assert sleeps == [20] and len(run.calls) == 2
    sleeps.clear()
    assert AE.agidock_lookup(S, runner=recorder(R(0, GOOD)))[0][1] == "ok"
    assert sleeps == []                                         # no failure, no wait
    sleeps.clear()
    with pytest.raises(RuntimeError):
        AE.agidock_lookup(S, runner=recorder(R(1, "", "boom")))
    assert sleeps == [20]                                       # one wait between two attempts, none after the second


def test_the_second_attempt_gets_only_what_is_left_of_one_deadline(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(AE.time, "time", lambda: now[0])
    monkeypatch.setattr(AE.time, "sleep", lambda s: now.__setitem__(0, now[0] + s))
    monkeypatch.setattr(AE, "AGI_RETRY_S", 20)

    def run(cmd, input=None, timeout=None):
        run.calls.append(timeout)
        now[0] += 100                                           # the first attempt fails after 100 s
        return R(1, "", "boom")
    run.calls = []
    with pytest.raises(RuntimeError):
        AE.agidock_lookup(S, budget_s=120, runner=run)
    assert run.calls[0] == 120 + AE.AGI_EXTRA_S
    assert len(run.calls) == 2
    assert run.calls[1] <= (120 + AE.AGI_EXTRA_S + 20) - 100 - 20 + 1e-6   # deadline minus time spent minus the sleep
    assert 100 + 20 + run.calls[1] <= 120 + AE.AGI_EXTRA_S + 20 + 1e-6   # elapsed + sleep + second timeout never passes the shared deadline (the old bound was twice that)


def test_a_first_attempt_that_used_the_whole_timeout_is_not_retried(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(AE.time, "time", lambda: now[0])
    monkeypatch.setattr(AE.time, "sleep", lambda s: now.__setitem__(0, now[0] + s))
    monkeypatch.setattr(AE, "AGI_RETRY_S", 20)

    def run(cmd, input=None, timeout=None):
        run.calls.append(timeout)
        now[0] += timeout
        raise subprocess.TimeoutExpired("ssh", timeout)
    run.calls = []
    with pytest.raises(RuntimeError, match="failed twice|TimeoutExpired"):
        AE.agidock_lookup(S, budget_s=120, runner=run)
    assert len(run.calls) == 1                                  # 2060 s worst case is gone: one 1020 s attempt, no second one
