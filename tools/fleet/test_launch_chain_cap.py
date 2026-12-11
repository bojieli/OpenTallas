"""launch_chain_cap.sh: guard kept, every launch gets its own never-overwritten log, rc kept, go.sh args replaced (FLEET-OPS-R5 12-11)."""
import os, shutil, subprocess, stat
from pathlib import Path

SH = Path(__file__).with_name("launch_chain_cap.sh")


def mk(tmp, go_body="echo hello-out; echo hello-err >&2; exit 3\n", lint_rc=0):
    d = tmp / "chain"
    d.mkdir()
    (d / "exchain_x.py").write_text("# stub\n")
    (d / "go.sh").write_text("#!/bin/bash\n" + go_body)
    lint = tmp / "lint.py"
    lint.write_text("import sys\nsys.exit(%d)\n" % lint_rc)
    env = dict(os.environ, CHAIN_LINT=str(lint))
    return d, env


def run(d, env, *extra):
    return subprocess.run(["bash", str(SH), str(d), *extra], env=env, capture_output=True, text=True)


def test_wrapper_logs_each_launch_and_keeps_rc(tmp_path):
    d, env = mk(tmp_path)
    r = run(d, env)
    assert r.returncode == 0 and "guard OK" in r.stdout
    cap = d / "go_cap.sh"
    assert cap.exists() and os.access(cap, os.X_OK)
    r1 = subprocess.run([str(cap), "a1"], capture_output=True, text=True)
    r2 = subprocess.run([str(cap), "a2"], capture_output=True, text=True)
    assert r1.returncode == 3 and r2.returncode == 3
    assert "hello-out" in r1.stdout and "hello-err" in r1.stdout
    logs = sorted((d / "out/logs").glob("chain.*.out"))
    assert len(logs) == 2, logs
    t = [p.read_text() for p in logs]
    assert all("hello-out" in x and "hello-err" in x and "chain exit rc=3" in x for x in t)
    assert any("args: a1" in x for x in t) and any("args: a2" in x for x in t)


def test_command_args_go_sh_replaced_and_exec(tmp_path):
    d, env = mk(tmp_path, go_body="echo ran-go\n")
    # a command that prints its args: echo is a real exec target
    r = run(d, env, "echo", str(d / "go.sh"), "x")
    assert r.returncode == 0
    assert str(d / "go_cap.sh") in r.stdout and "go.sh x" not in r.stdout.replace("go_cap.sh", "")


def test_stop_switch_refused_unless_allowed(tmp_path):
    d, env = mk(tmp_path, go_body="export EX_STOP_AFTER=pre\n")
    r = run(d, env)
    assert r.returncode == 2 and "stop switch" in r.stderr
    assert not (d / "go_cap.sh").exists()
    r = run(d, dict(env, ALLOW_SWITCH="1"))
    assert r.returncode == 0 and (d / "go_cap.sh").exists()


def test_lint_failure_stops_everything(tmp_path):
    d, env = mk(tmp_path, lint_rc=1)
    r = run(d, env)
    assert r.returncode != 0 and not (d / "go_cap.sh").exists()
