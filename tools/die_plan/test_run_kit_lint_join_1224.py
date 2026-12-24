"""LINT-JOIN 12-24 (COORD): OT_LINT_JOIN=grt runs rtl_lint beside the flow and joins it before global route.
The tests run the real lines of gen_phys.RUN_KIT in bash, with a fake rtl_lint.py and a fake `make` (a sleep named make)."""
import os
import subprocess
import time

import pytest

import gen_phys

RK = gen_phys.RUN_KIT.splitlines(keepends=True)


def pick(*tokens):
    got = [l for l in RK if any(t in l for t in tokens)]
    assert len(got) == len(tokens), (tokens, len(got))
    return "".join(got)


DEF = pick("lintjoin() {", "RLP=; rm -f")
IFJ = pick('\\"\\$OT_LINT_JOIN\\" = grt', "elif [ \\$rc = 0 ]; then python3 -I /work/rtl_lint.py ")
PRE = pick("then lintjoin; rc=\\$?; fi; \\")
FIN = pick("then lintjoin; lr=\\$?;")


def run(tmp_path, lint, flow, mode="grt", goal="grt", rc0=0, timeout=60):
    """lint: python body of the fake rtl_lint.py; flow: shell text of the pre-grt steps (inside the double-quoted script)"""
    (tmp_path / "rtl_lint.py").write_text(lint)
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    if not (bindir / "make").exists():
        os.symlink("/bin/sleep", bindir / "make")
    body = (DEF + IFJ).replace("/work", ".")
    pre = PRE.replace("/work", ".").replace("$GOAL", goal)
    fin = FIN.replace("/work", ".")
    cmd = ('bash -c "rc=%d; OT_LINT_JOIN=%s; ' % (rc0, mode) + body + flow + pre
           + r'if [ \$rc = 0 ] && [ \"\$RLP\" = \"\" -o -n \"\$RLP\" ]; then echo reached_grt_gate > ./grt_gate; fi; ' + fin + r'exit \$rc"')
    t0 = time.time()
    r = subprocess.run(["bash", "-c", cmd], cwd=tmp_path, capture_output=True, text=True, timeout=timeout,
                       env={**os.environ, "PATH": f"{bindir}:{os.environ['PATH']}"})
    return r, time.time() - t0


FLOW_SHORT = r"if [ \$rc = 0 ]; then make 0.5; rc=\$?; fi; "
FLOW_LONG = r"if [ \$rc = 0 ]; then make 40; rc=\$?; fi; "


def marker(tmp_path):
    p = tmp_path / "FAIL_PREFLOOR"
    return p.read_text() if p.exists() else ""


def test_join_pass_lets_the_flow_reach_global_route(tmp_path):
    r, _ = run(tmp_path, "raise SystemExit(0)\n", FLOW_SHORT)
    assert r.returncode == 0 and marker(tmp_path) == ""
    assert (tmp_path / "grt_gate").exists() and (tmp_path / "rtl_lint.rc").read_text().strip() == "0"


def test_join_fail_early_stops_the_running_flow_at_once(tmp_path):
    r, took = run(tmp_path, "raise SystemExit(1)\n", FLOW_LONG)
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert took < 20, "the 40 s make step must be killed when lint reports FAIL"
    assert not (tmp_path / "grt_gate").exists()


def test_join_fail_late_is_caught_at_the_join_before_global_route(tmp_path):
    r, took = run(tmp_path, "import time\ntime.sleep(2)\nraise SystemExit(1)\n", FLOW_SHORT)
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists(), "nothing past the join may run after a FAIL"
    assert took >= 2


def test_join_waits_for_a_slow_pass(tmp_path):
    r, took = run(tmp_path, "import time\ntime.sleep(2)\nraise SystemExit(0)\n", FLOW_SHORT)
    assert r.returncode == 0 and took >= 2 and (tmp_path / "grt_gate").exists()


def test_a_lint_crash_by_signal_is_fail_never_pass(tmp_path):
    r, _ = run(tmp_path, "import os, signal\nos.kill(os.getpid(), signal.SIGKILL)\n", FLOW_SHORT)
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists()


def test_a_missing_verdict_at_the_join_is_fail(tmp_path):
    """the lint wrapper dies before it writes the verdict file"""
    r, _ = run(tmp_path, "import os, signal\nos.kill(os.getppid(), signal.SIGKILL)\nimport time\ntime.sleep(5)\n", FLOW_SHORT)
    assert not (tmp_path / "rtl_lint.rc").exists()
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists()


def test_killed_by_host_memory_keeps_its_own_marker(tmp_path):
    r, _ = run(tmp_path, "raise SystemExit(75)\n", FLOW_SHORT)
    assert r.returncode == 8 and "rtl_lint KILLED" in marker(tmp_path)


def test_a_stale_verdict_file_is_not_trusted(tmp_path):
    (tmp_path / "rtl_lint.rc").write_text("0\n")
    r, _ = run(tmp_path, "import time\ntime.sleep(1)\nraise SystemExit(1)\n", FLOW_SHORT)
    assert r.returncode == 8, "a PASS left by an earlier run must not excuse this run"


def test_goal_before_grt_still_joins_at_the_end(tmp_path):
    """no routed step in the goal: the end-of-script join still turns a FAIL into the exit code"""
    r, _ = run(tmp_path, "import time\ntime.sleep(1)\nraise SystemExit(1)\n", FLOW_SHORT, goal="cts")
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)


def test_a_flow_failure_does_not_wait_for_the_lint(tmp_path):
    r, took = run(tmp_path, "import time\ntime.sleep(30)\nraise SystemExit(0)\n", r"if [ \$rc = 0 ]; then false; rc=\$?; fi; ", timeout=25)
    assert r.returncode == 1 and took < 15


def test_unjoined_default_runs_lint_in_line(tmp_path):
    r, _ = run(tmp_path, "raise SystemExit(1)\n", FLOW_SHORT, mode="")
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists()


HOST = [l for l in RK if "LINT-JOIN 12-24" in l or l.startswith("OT_RTL_LINT_CACHE=") or l.startswith("LINTJ=") or l.startswith("if [ -n \"$LINTJ\" ]")
        or l.startswith("LINTC=(); if")]


def host(tmp_path, env):
    assert len(HOST) == 5, HOST
    cmd = "K=%s; mkdir -p $K; " % tmp_path + "".join(HOST) + 'echo "CACHE=$OT_RTL_LINT_CACHE"; echo "N=${#LINTC[@]}"'
    return subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, env={"PATH": os.environ["PATH"], **env})


def test_cache_is_on_by_default_and_empty_turns_it_off(tmp_path):
    assert "CACHE=/srv/opentallas-scratch2/claude/lint-cache" in host(tmp_path, {}).stdout
    r = host(tmp_path, {"OT_RTL_LINT_CACHE": ""})
    assert "CACHE=\n" in r.stdout and "N=0" in r.stdout
    c = tmp_path / "c"
    c.mkdir()
    r = host(tmp_path, {"OT_RTL_LINT_CACHE": str(c)})
    assert f"CACHE={c}" in r.stdout and "N=6" in r.stdout and "LINT-CACHE on" in r.stdout


def test_join_option_is_recorded_and_a_bad_value_refused(tmp_path):
    host(tmp_path, {"OT_LINT_JOIN": "grt", "OT_RTL_LINT_CACHE": ""})
    assert '"OT_LINT_JOIN": "grt"' in (tmp_path / "lint_join.json").read_text()
    host(tmp_path, {"OT_RTL_LINT_CACHE": ""})
    assert not (tmp_path / "lint_join.json").exists()
    r = host(tmp_path, {"OT_LINT_JOIN": "never", "OT_RTL_LINT_CACHE": ""})
    assert r.returncode == 3 and "FAIL_PREFLOOR OT_LINT_JOIN=never" in (tmp_path / "FAIL_PREFLOOR").read_text()
