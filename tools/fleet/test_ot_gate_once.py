"""FLEET-OPS-R5 11-29: ot-gate-once single-flight on a gate key (local flock + cross-host holder look)."""
import json
import os
import stat
import subprocess
import sys
import time
from importlib.machinery import SourceFileLoader
from pathlib import Path

HERE = Path(__file__).resolve().parent
GO = HERE / "ot-gate-once"
M = SourceFileLoader("ot_gate_once", str(GO)).load_module()


def env(tmp, **kw):
    e = dict(os.environ, OT_GATE_ONCE_DIR=str(tmp / "local"), OT_GATE_ONCE_REMOTE_DIR=str(tmp / "remote"), OT_GATE_ONCE_HOSTS="", OT_LANE="LANE-X")
    e.update(kw)
    return e


def run(args, e, **kw):
    return subprocess.run([sys.executable, str(GO)] + args, env=e, capture_output=True, text=True, **kw)


def start(args, e):
    return subprocess.Popen([sys.executable, str(GO)] + args, env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def wait_holder(d, n=1, t=10):
    end = time.time() + t
    while time.time() < end:
        if len(list(Path(d).glob("*.holder"))) >= n:
            return
        time.sleep(0.05)
    raise AssertionError("no holder")


def test_runs_cmd_returns_rc_and_cleans_holder(tmp_path):
    e = env(tmp_path)
    r = run(["K1", "--", "sh", "-c", "exit 3"], e)
    assert r.returncode == 3
    assert list((tmp_path / "local").glob("*.holder")) == []
    assert run(["K1", "--", "true"], e).returncode == 0


def test_local_duplicate_refused_75_and_other_key_runs(tmp_path):
    e = env(tmp_path)
    p = start(["K2", "--", "sleep", "30"], e)
    try:
        wait_holder(tmp_path / "local")
        r = run(["K2", "--", "true"], e)
        assert r.returncode == 75
        assert r.stdout.startswith("GATE-ONCE DUP key=K2 held by ") and f"pid={p.pid}" in r.stdout and "lane=LANE-X" in r.stdout
        assert run(["K3", "--", "true"], e).returncode == 0
    finally:
        p.terminate(); p.wait()
    assert run(["K2", "--", "true"], e).returncode == 0


def test_wait_runs_after_holder_exits(tmp_path):
    e = env(tmp_path)
    p = start(["K4", "--", "sleep", "1.5"], e)
    wait_holder(tmp_path / "local")
    r = run(["K4", "--wait", "30", "--", "true"], e)
    assert r.returncode == 0
    p.wait()
    p2 = start(["K5", "--", "sleep", "30"], e)
    try:
        wait_holder(tmp_path / "local", 1)
        t = time.time()
        r = run(["K5", "--wait", "1", "--", "true"], e)
        assert r.returncode == 75 and time.time() - t < 10
    finally:
        p2.terminate(); p2.wait()


def fake_ssh(tmp):
    s = tmp / "fakessh"
    s.write_text('#!/bin/bash\nwhile [ "${1:0:1}" = - ]; do case "$1" in -o) shift 2;; *) shift;; esac; done\nh=$1; shift\n[ "$h" = deadhost ] && { sleep 60; exit 255; }\nexec bash -c "$*"\n')
    s.chmod(s.stat().st_mode | stat.S_IEXEC)
    return str(s)


def test_cross_host_live_holder_refuses_stale_and_dead_hosts_ignored(tmp_path):
    ss = fake_ssh(tmp_path)
    eh = env(tmp_path, OT_GATE_ONCE_DIR=str(tmp_path / "remote"))                # the "other host" holds K6 in its dir
    p = start(["K6", "--", "sleep", "30"], eh)
    try:
        wait_holder(tmp_path / "remote")
        e = env(tmp_path, OT_GATE_ONCE_HOSTS="deadhost h2", OT_GATE_ONCE_SSH=ss)
        t = time.time()
        r = run(["K6", "--", "true"], e)
        assert r.returncode == 75 and "GATE-ONCE DUP key=K6" in r.stdout and f"pid={p.pid}" in r.stdout
        assert run(["K7", "--", "true"], e).returncode == 0                       # other key: the dead host never blocks past the budget
    finally:
        p.terminate(); p.wait()
    # stale holder: file left behind by a dead pid is ignored
    h = M.khash("K8")
    (tmp_path / "remote").mkdir(exist_ok=True)
    (tmp_path / "remote" / f"{h}.holder").write_text(json.dumps({"key": "K8", "host": "x", "pid": 2 ** 22 + 12345, "lane": "L", "start": 1.0, "cmd": "c"}) + "\n")
    e = env(tmp_path, OT_GATE_ONCE_HOSTS="h2", OT_GATE_ONCE_SSH=ss)
    assert run(["K8", "--", "true"], e).returncode == 0


def test_key_from_argv(tmp_path):
    plan = tmp_path / "plan.json"; plan.write_text("{}")
    tree = tmp_path / "t"; tree.mkdir()
    k = M.key_from_argv(["python3", "-I", "x/plan_gate_pre.py", "check", "--tree", str(tree), f"--plan={plan}", "--quiet"])
    import hashlib
    assert k == f"plan:{hashlib.sha256(b'{}').hexdigest()}|tree:{tree.resolve()}|gate:plan_gate_pre.py"
    k2 = M.key_from_argv(["python3", "row_gate.py", "gate", "--die", "kv", "--src", str(tree), "--base", str(plan), "--out", "o"])
    assert k2.startswith("die:kv|src:") and "|base:" in k2 and k2.endswith("|gate:row_gate.py")
    assert M.key_from_argv(["python3", "x.py", "--out", "o"]) is None
    e = env(tmp_path)
    assert run(["--print-key", "--", "python3", "row_gate.py", "--die", "kv"], e).stdout.strip() == "die:kv|gate:row_gate.py"
    assert run(["--key-from-argv", "--", "python3", "x.py"], e).returncode == 2
    # two gates with the same die+tree+plan collide
    a = start(["--key-from-argv", "--", "python3", "-c", "import time;time.sleep(30)", "--die", "kv", "--tree", str(tree)], e)
    try:
        wait_holder(tmp_path / "local")
        r = run(["--key-from-argv", "--", "python3", "-c", "pass", "--die", "kv", "--tree", str(tree)], e)
        assert r.returncode == 75
    finally:
        a.terminate(); a.wait()
