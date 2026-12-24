"""LINT-JOIN 12-24 (COORD): OT_LINT_JOIN=grt runs rtl_lint beside the flow and joins it before global route.
The tests run the real lines of gen_phys.RUN_KIT in bash, with a fake rtl_lint.py and a fake `make` (a sleep named make)."""
import os
import subprocess
import time

import pytest

import gen_phys

# OWNKILL 12-24: the script text under test contains the kill-on-FAIL watcher; its tests run ONLY inside a private pid namespace and their own session
# (never against the processes of the host), else they are skipped.
NS = ["unshare", "-rpf", "--mount-proc", "--kill-child", "env", "--default-signal=TERM"]


def ns_ok():
    try:
        return subprocess.run(NS + ["true"], capture_output=True, timeout=20).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


NS_OK = ns_ok()

RK = gen_phys.RUN_KIT.splitlines(keepends=True)


def pick(*tokens):
    got = [l for l in RK if any(t in l for t in tokens)]
    assert len(got) == len(tokens), (tokens, len(got))
    return "".join(got)


DEF = pick("ownkill() {", "lintjoin() {", "RLP=; rm -f", "glstate() {", "gljoin() {")
IFJ = pick('\\"\\$OT_LINT_JOIN\\" = grt', "elif [ \\$rc = 0 ]; then python3 -I /work/rtl_lint.py ", "GLW=; GLWP=; GLH=;", 'if [ -z \\"\\$GLH\\"', "elif [ \\$gc = 2 ]; then GLW=1;")
PRE = pick("then lintjoin; rc=\\$?; if [ \\$rc = 0 ]; then gljoin")
TAPJ = pick("LINT-JOIN before the CTS step")
FIN = pick("then lintjoin; lr=\\$?;", "kill \\$GLWP")


def run(tmp_path, lint, flow, mode="grt", goal="grt", rc0=0, timeout=60, gl=""):
    """lint: python body of the fake rtl_lint.py; flow: shell text of the pre-grt steps (inside the double-quoted script)"""
    (tmp_path / "rtl_lint.py").write_text(lint)
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    if not (bindir / "make").exists():        # a script, not a symlink: /bin/sleep is a uutils multicall binary on the fleet and refuses another name
        (bindir / "make").write_text('#!/bin/bash\n/bin/sleep "$@" >/dev/null 2>&1 &\nwait $!\n')
        (bindir / "make").chmod(0o755)
    body = (DEF + IFJ).replace("/work", ".")
    pre = PRE.replace("/work", ".").replace("$GOAL", goal)
    fin = FIN.replace("/work", ".")
    tapj = TAPJ.replace("/work", ".").replace("$GOAL", goal)
    cmd = ('bash -c "rc=%d; OT_LINT_JOIN=%s; OT_GEN_LINT_JOIN=%s; OT_GEN_LINT_POLL_S=0.2; ' % (rc0, mode, gl) + body + flow + tapj + CTS_STEP + pre
           + r'if [ \$rc = 0 ] && [ \"\$RLP\" = \"\" -o -n \"\$RLP\" ]; then echo reached_grt_gate > ./grt_gate; fi; ' + fin + r'exit \$rc"')
    t0 = time.time()
    if not NS_OK:
        pytest.skip("no private pid namespace (unshare -rpf --mount-proc): the kill-on-FAIL watcher is never run on the host")
    r = subprocess.run(NS + ["bash", "-c", cmd], cwd=tmp_path, capture_output=True, text=True, timeout=timeout, start_new_session=True,
                       env={**os.environ, "PATH": f"{bindir}:{os.environ['PATH']}"})
    return r, time.time() - t0


CTS_STEP = r"if [ \$rc = 0 ]; then touch cts_ran; fi; "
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
    assert took < 30, "the 40 s make step must be killed when lint reports FAIL"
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
    # the killed subshell leaves its python child alive until the container ends; it must not hold the test's stdout/stderr pipes open
    r, took = run(tmp_path, "import os, time\nos.close(1)\nos.close(2)\ntime.sleep(60)\nraise SystemExit(0)\n", r"if [ \$rc = 0 ]; then false; rc=\$?; fi; ", timeout=50)
    assert r.returncode == 1 and took < 30


def test_unjoined_default_runs_lint_in_line(tmp_path):
    r, _ = run(tmp_path, "raise SystemExit(1)\n", FLOW_SHORT, mode="")
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists()


HOST = [l for l in RK if "LINT-JOIN 12-24" in l or l.startswith("OT_RTL_LINT_CACHE=") or l.startswith("LINTJ=") or l.startswith("if [ -n \"$LINTJ\" ]")
        or l.startswith("LINTC=(); if") or l.startswith("MEMC=")]


def host(tmp_path, env):
    assert len(HOST) == 7, HOST
    cmd = "K=%s; MEM=${MEM:-16}; mkdir -p $K; " % tmp_path + "".join(HOST) + 'echo "CACHE=$OT_RTL_LINT_CACHE"; echo "MEMC=$MEMC"; echo "N=${#LINTC[@]}"'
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


@pytest.mark.parametrize("knob", ["OT_TAP_GRT_PRE", "OT_PINREG_PAD"])
def test_a_kit_with_the_tap_pre_pass_joins_before_cts(tmp_path, knob):
    """the GRT-RC tap pre-pass is a global route inside the cts step: the join must come before it (PR-REVIEW-4 on #1075)"""
    (tmp_path / "config.mk").write_text(f"export {knob} = 1\n")
    r, _ = run(tmp_path, "import time\ntime.sleep(2)\nraise SystemExit(1)\n", FLOW_SHORT)
    assert r.returncode == 8 and "rtl_lint (FAIL or NOT RUN)" in marker(tmp_path)
    assert not (tmp_path / "cts_ran").exists(), "cts (and its tap pre-pass GRT) must not start before a FAIL is known"


def test_a_kit_without_the_tap_pre_pass_runs_cts_beside_the_lint(tmp_path):
    (tmp_path / "config.mk").write_text("export OT_OTHER = 1\n")
    r, _ = run(tmp_path, "import time\ntime.sleep(2)\nraise SystemExit(1)\n", FLOW_SHORT)
    assert (tmp_path / "cts_ran").exists() and r.returncode == 8


def test_a_bad_gen_lint_join_value_is_refused(tmp_path):
    r = host(tmp_path, {"OT_GEN_LINT_JOIN": "never", "OT_RTL_LINT_CACHE": ""})
    assert r.returncode == 3 and "FAIL_PREFLOOR OT_GEN_LINT_JOIN=never" in (tmp_path / "FAIL_PREFLOOR").read_text()


def test_the_joined_lint_adds_one_gb_to_the_container_cap(tmp_path):
    """measured yosys peak of the lint: 0.09 GB (QC sle_su_l0), 0.46 GB (S81 slice t9ext / t10X, running gen_lint, VmHWM); the cap grows by 1 GB (OT_LINT_JOIN_MEM_GB)"""
    assert "MEMC=16\n" in host(tmp_path, {"OT_RTL_LINT_CACHE": ""}).stdout
    assert "MEMC=17\n" in host(tmp_path, {"OT_LINT_JOIN": "grt", "OT_RTL_LINT_CACHE": ""}).stdout
    assert "MEMC=19\n" in host(tmp_path, {"OT_LINT_JOIN": "grt", "OT_LINT_JOIN_MEM_GB": "3", "OT_RTL_LINT_CACHE": ""}).stdout
    assert "MEMC=16\n" in host(tmp_path, {"OT_LINT_JOIN": "grt", "OT_LINT_JOIN_MEM_GB": "x", "OT_RTL_LINT_CACHE": ""}).stdout      # not a number: the cap is left alone
    assert 'memory="${MEMC}g"' in gen_phys.RUN_KIT
