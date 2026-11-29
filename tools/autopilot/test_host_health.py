import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import host_health as HH   # noqa: E402


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_HOST_HEALTH_FILE", str(tmp_path / "hh.json"))
    posts, now = [], [1000.0]
    HH.reset()
    monkeypatch.setattr(HH, "POST_FN", lambda lane, text: posts.append((lane, text)) or True)
    monkeypatch.setattr(HH, "CLOCK", lambda: now[0])
    return posts, now


def _fake(rc, calls, out="", err="ssh: connect to host epyc10 port 22: Connection timed out"):
    def f(argv, **kw):
        calls.append(list(argv))
        return subprocess.CompletedProcess(argv, rc, out, err if rc == 255 else "")
    return f


def test_host_parse_and_clamp():
    a = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-p", "22", "ubuntu@epyc10", "ls"]
    assert HH.ssh_host(a) == "epyc10"
    assert HH.ssh_host(["timeout", "60", "ssh", "-o", "X=1", "h1", "c"]) == "h1"
    assert HH.ssh_host(["git", "status"]) is None and HH.ssh_host(["ssh", "localhost", "x"]) is None
    c = HH.clamp(a)
    assert "ConnectTimeout=8" in c and "ConnectTimeout=20" not in c and "ServerAliveInterval=5" in c and c[-2:] == ["ubuntu@epyc10", "ls"]


def test_second_call_same_tick_skipped_retry_after_5min_success_marks_up(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    calls = []
    monkeypatch.setattr(subprocess, "run", _fake(255, calls))
    argv = ["ssh", "-o", "ConnectTimeout=15", "epyc10", "true"]
    r1 = HH.run(argv, capture_output=True, text=True)
    assert r1.returncode == 255 and len(calls) == 1
    r2 = HH.run(argv, capture_output=True, text=True)
    assert r2.returncode == 255 and "not checked: rc 255" in r2.stderr and "host epyc10 down" in r2.stderr and len(calls) == 1
    assert HH.guard_argv(["ssh", "epyc11", "x"]) is None                        # other hosts unaffected
    # next tick (new process), 4 min later: still skipped by the file memo
    HH.MEM_DOWN.clear(); now[0] += 240
    assert HH.run(argv, capture_output=True, text=True).returncode == 255 and len(calls) == 1
    # 6 min after the first failure: one retry goes through, and fails again -> skipped again
    HH.MEM_DOWN.clear(); now[0] += 130
    HH.run(argv, capture_output=True, text=True)
    assert len(calls) == 2
    HH.run(argv, capture_output=True, text=True)
    assert len(calls) == 2
    # next window: retry succeeds -> UP, later calls run
    HH.MEM_DOWN.clear(); now[0] += 301
    monkeypatch.setattr(subprocess, "run", _fake(0, calls, out="ok\n"))
    assert HH.run(argv, capture_output=True, text=True).returncode == 0
    assert json.loads((tmp_path / "hh.json").read_text())["epyc10"]["state"] == "UP"
    n = len(calls); HH.run(argv, capture_output=True, text=True); assert len(calls) == n + 1


def test_timeout_counts_as_down(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    def boom(argv, **kw):
        raise subprocess.TimeoutExpired(argv, 20)
    monkeypatch.setattr(subprocess, "run", boom)
    try:
        HH.run(["ssh", "h9", "x"], timeout=20)
    except subprocess.TimeoutExpired:
        pass
    assert HH.guard_argv(["ssh", "h9", "y"]) is not None


def test_rc255_with_output_is_remote_code(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(subprocess, "run", _fake(255, [], out="partial output"))
    HH.run(["ssh", "h7", "x"], capture_output=True, text=True)
    assert HH.guard_argv(["ssh", "h7", "x"]) is None
