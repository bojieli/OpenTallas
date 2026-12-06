"""FLOW-RESUME 12-06: a cached tool failure is never stored and never replayed (LEAF-REG gate attempt 2 replayed attempt 1's ModuleNotFoundError)"""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_action as A  # noqa: E402
import test_ot_action as T  # noqa: E402
from test_ot_action import bare, env, need_strace, sh  # noqa: E402,F401


def test_tool_failure_signatures():
    assert A.tool_failure(b"x\nModuleNotFoundError: No module named 'goal_table'\ny") == "ModuleNotFoundError: No module named 'goal_table'"
    assert A.tool_failure("", "Traceback (most recent call last):\n  File") .startswith("Traceback")
    assert A.tool_failure(b"ROW-GATE NOT-READY why=bind errors 3", b"") == ""
    assert A.tool_failure(None, None) == ""


def test_signatures_agree_with_flow_fail():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    try:
        import flow_fail as F
    except ImportError:
        pytest.skip("tools/autopilot not in this checkout")
    for text in ("ModuleNotFoundError: No module named 'x'", "Traceback (most recent call last):\n  File", "bash: foo: command not found",
                 "OSError: [Errno 30] Read-only file system: '/x'", "Segmentation fault", "OSError: [Errno 28] No space left on device"):
        assert A.tool_failure(text) and F.is_tool_failure(text, 1), text
    for text in ("ROW-GATE NOT-READY why=KEYCLASH a/b", "PLACE-SETUP-STOP", "bind: 3 errors"):
        assert not A.tool_failure(text), text


@need_strace
def test_tool_failure_is_not_stored_and_a_verdict_still_is(env):
    script = "echo log > {w}/gate.log; echo ModuleNotFoundError: No module named goal_table >&2; exit 1"
    w1 = bare(env, "t1")
    p = sh(env, w1, script.format(w=w1), extra=["--cache-rc", "0,1"])
    assert p.returncode == 1 and "OT-ACTION TOOLFAIL" in p.stderr and "STORED" not in p.stderr
    w2 = bare(env, "t2")
    p = sh(env, w2, script.format(w=w2), extra=["--cache-rc", "0,1"])
    assert p.returncode == 1 and "OT-ACTION HIT" not in p.stderr                       # ran again: nothing was replayed


@need_strace
def test_stored_tool_failure_entry_is_not_replayed(env, monkeypatch):
    # an entry written before this rule: store it with the check off, then look it up with the check on
    w1 = bare(env, "o1")
    script = "echo log > {w}/gate.log; echo 'ModuleNotFoundError: No module named goal_table' >&2; exit 1"
    p = sh(env, w1, script.format(w=w1), extra=["--cache-rc", "0,1"], envx={"OT_ACTION_CACHE_TOOLFAIL": "1"})
    if "STORED" not in p.stderr:
        pytest.skip("cannot write a legacy entry in this environment")
    w2 = bare(env, "o2")
    p = sh(env, w2, script.format(w=w2), extra=["--cache-rc", "0,1"])
    assert "OT-ACTION TOOLFAIL-ENTRY" in p.stderr and "OT-ACTION HIT" not in p.stderr and p.returncode == 1
