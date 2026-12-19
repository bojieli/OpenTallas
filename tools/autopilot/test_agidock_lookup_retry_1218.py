"""FLEET-FIX 12-18: one failed AGIdock lookup (rc 1, 12-18 20:15Z) made archived_dbs.txt UNVERIFIED and refused every counted-database delete on epyc8/epyc10; the
reason was cut to 'File "<string>", line'.  The lookup now retries once and its error leads with the exception line."""
import json
import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE   # noqa: E402

S = [["a" * 64, 100, []]]
GOOD = json.dumps([["a" * 64, "ok", "/archive/x", 5]])
TB = 'Traceback (most recent call last):\n  File "<string>", line 40, in <module>\nPermissionError: [Errno 13] cache'


class R:
    def __init__(self, rc=0, out="", err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


@pytest.fixture(autouse=True)
def nosleep(monkeypatch):
    monkeypatch.setattr(AE, "AGI_RETRY_S", 0)


def seq(*answers):
    calls = []

    def run(cmd, input=None, timeout=None):
        calls.append(cmd)
        a = answers[min(len(calls) - 1, len(answers) - 1)]
        if isinstance(a, Exception):
            raise a
        return a
    run.calls = calls
    return run


def test_first_try_ok_no_retry():
    run = seq(R(0, GOOD))
    assert AE.agidock_lookup(S, runner=run)[0][1] == "ok"
    assert len(run.calls) == 1


def test_one_transient_failure_is_retried_and_succeeds():
    run = seq(R(1, "", TB), R(0, GOOD))
    assert AE.agidock_lookup(S, runner=run)[0][1] == "ok"
    assert len(run.calls) == 2


def test_two_failures_raise_with_the_exception_line_first():
    run = seq(R(1, "", TB))
    with pytest.raises(RuntimeError) as e:
        AE.agidock_lookup(S, runner=run)
    m = str(e.value)
    assert len(run.calls) == 2
    assert "failed twice" in m and "PermissionError: [Errno 13] cache" in m
    assert len(m) < 300                    # fits the 300-char UNVERIFIED reason with the cause intact


def test_timeout_and_ssh_oserror_are_retried_too():
    run = seq(subprocess.TimeoutExpired("ssh", 5), OSError("ssh gone"))
    with pytest.raises(RuntimeError) as e:
        AE.agidock_lookup(S, runner=run)
    assert len(run.calls) == 2 and "OSError: ssh gone" in str(e.value)


def test_garbled_stdout_with_rc0_is_retried():
    run = seq(R(0, "not json"), R(0, GOOD))
    assert AE.agidock_lookup(S, runner=run)[0][1] == "ok"


def test_malformed_but_valid_json_is_not_retried():
    run = seq(R(0, json.dumps([["b" * 64, "ok", "/x", 1]])))
    with pytest.raises(RuntimeError, match="malformed"):
        AE.agidock_lookup(S, runner=run)
    assert len(run.calls) == 1


def test_the_unverified_header_carries_the_cause():
    run = seq(R(1, "", TB))
    t = AE.build_guard_archived([], lookup=lambda s: AE.agidock_lookup(s, runner=run), counted={"a" * 64}, now=1000)
    assert t.startswith(AE.ARCHIVED_UNVERIFIED)
    assert "PermissionError" in t
