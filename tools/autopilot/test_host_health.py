import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import host_health as HH   # noqa: E402


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_HOST_HEALTH_FILE", str(tmp_path / "hh.json"))
    posts, now = [], [1000.0]
    monkeypatch.setenv("OT_HOST_DOWN_POST_S", "0")          # legacy tests: post at once; the flap tests set 90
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


def test_post_once_per_state_change(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    calls = []
    monkeypatch.setattr(subprocess, "run", _fake(255, calls))
    argv = ["ssh", "epyc12", "true"]
    HH.run(argv)
    assert len(posts) == 1 and posts[0][0] == "HOST-WATCH" and posts[0][1].startswith("HOST-DOWN epyc12 since ") and "Connection timed out" in posts[0][1]
    HH.run(argv); HH.run(argv)                                                  # still down: nothing more
    now[0] += 400; HH.MEM_DOWN.clear(); HH.run(argv)                            # failed retry: nothing more
    HH.MEM_DOWN.clear(); HH.run(argv)
    assert len(posts) == 1
    now[0] += 900; HH.MEM_DOWN.clear()
    monkeypatch.setattr(subprocess, "run", _fake(0, calls))
    HH.run(argv)
    assert len(posts) == 2 and posts[1][1] == "HOST-UP epyc12 after 21 min"
    HH.run(argv); HH.run(argv)
    assert len(posts) == 2


def test_failed_post_is_retried_not_duplicated(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    ok = [False]
    monkeypatch.setattr(HH, "POST_FN", lambda lane, text: posts.append(text) or ok[0])
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    HH.run(["ssh", "h5", "x"]); assert len(posts) == 1
    ok[0] = True
    HH.run(["ssh", "h5", "x"]); assert len(posts) == 2                          # skip path flushes the pending post
    HH.run(["ssh", "h5", "x"]); assert len(posts) == 2


def test_rc255_with_output_is_remote_code(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(subprocess, "run", _fake(255, [], out="partial output"))
    HH.run(["ssh", "h7", "x"], capture_output=True, text=True)
    assert HH.guard_argv(["ssh", "h7", "x"]) is None


def test_flap_under_90s_posts_nothing(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_HOST_DOWN_POST_S", "90")
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    argv = ["ssh", "epyc7", "true"]
    HH.run(argv)
    HH.run(argv)                                                                # skip path: still < 90 s
    now[0] += 1                                                                 # an in-flight probe of another process succeeded a second later
    HH.note_argv(argv, 0, "ok", "")
    assert posts == []
    e = json.loads((tmp_path / "hh.json").read_text())["epyc7"]
    assert e["state"] == "UP" and e["posted"] == "UP"
    HH.run(argv); assert posts == []


def test_down_120s_posts_down_then_up_once(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_HOST_DOWN_POST_S", "90")
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    argv = ["ssh", "epyc7", "true"]
    HH.run(argv); assert posts == []
    now[0] += 120; HH.MEM_DOWN.clear()
    HH.run(argv)                                                                # skip path (within RETRY_S) flushes the due DOWN
    assert [p[1].split()[0] for p in posts] == ["HOST-DOWN"]
    HH.run(argv); assert len(posts) == 1
    now[0] += 301; HH.MEM_DOWN.clear()
    monkeypatch.setattr(subprocess, "run", _fake(0, []))
    HH.run(argv); HH.run(argv)
    assert [p[1].split()[0] for p in posts] == ["HOST-DOWN", "HOST-UP"]


def test_down_posted_by_probe_hosts_without_failing_probe(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_HOST_DOWN_POST_S", "90")
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    HH.run(["ssh", "epyc7", "x"])                                               # not a probe host
    now[0] += 100; HH.MEM_DOWN.clear()
    HH.probe_hosts(hosts=[], runner=lambda *a, **k: None)
    assert len(posts) == 1 and posts[0][1].startswith("HOST-DOWN epyc7")


def test_recovery_after_90s_without_flush_posts_down_then_up(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_HOST_DOWN_POST_S", "90")
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    HH.run(["ssh", "h3", "x"])
    now[0] += 400; HH.MEM_DOWN.clear()
    monkeypatch.setattr(subprocess, "run", _fake(0, []))
    HH.run(["ssh", "h3", "x"])
    assert [p[1].split()[0] for p in posts] == ["HOST-DOWN", "HOST-UP"]


def test_concurrent_flush_two_processes_posts_once(tmp_path, monkeypatch):
    import multiprocessing as mp
    posts, now = _setup(tmp_path, monkeypatch)
    log = tmp_path / "posted.log"
    def slow_post(lane, text):
        time.sleep(0.5)
        with open(log, "a") as f:
            f.write(text + "\n")
        return True
    monkeypatch.setattr(HH, "POST_FN", slow_post)
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    HH.run(["ssh", "h4", "x"])                                                  # DOWN posted (slow) once
    HH.MEM_DOWN.clear(); now[0] += 400
    monkeypatch.setattr(subprocess, "run", _fake(0, []))
    with HH._Book() as b:                                                       # recovery pending, unposted
        b["h4"] = {"state": "UP", "since": now[0], "down_since": 1000.0, "last_err": "", "posted": "DOWN"}
    log.write_text("")
    ctx = mp.get_context("fork")
    ps = [ctx.Process(target=HH._flush, args=("h4",)) for _ in range(3)]
    [p.start() for p in ps]; [p.join() for p in ps]
    assert log.read_text().count("HOST-UP h4") == 1


def test_failed_post_restores_claim(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(HH, "POST_FN", lambda lane, text: False)
    monkeypatch.setattr(subprocess, "run", _fake(255, []))
    HH.run(["ssh", "h6", "x"])
    e = json.loads((tmp_path / "hh.json").read_text())["h6"]
    assert e["posted"] == "UP" and "claim_at" not in e
