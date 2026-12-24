"""GEN-LINT-JOIN 12-24 (COORD): OT_GEN_LINT_JOIN=grt lets synth/floorplan/place start on a kit whose gen_lint is still running (LINT_PENDING); the verdict is joined
before the pre-grt hold / global route; FAIL (or a missing / stale / hash-less / dead verdict) ends the run with the FAIL_PREFLOOR marker.  Real RUN_KIT lines in bash."""
import json
import sys
import threading
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_run_kit_lint_join_1224 as J  # noqa: E402
import rtl_lint  # noqa: E402

REAL = Path(rtl_lint.__file__).resolve()
WRAP = f"""import sys, runpy
if any(a in sys.argv for a in ('--gen-lint-state', '--rtl-hash')):
    runpy.run_path({str(REAL)!r}, run_name='__main__')
raise SystemExit(0)
"""
FLOW = r"if [ \$rc = 0 ]; then touch flow_ran; make 0.5; rc=\$?; fi; "
LONG = r"if [ \$rc = 0 ]; then touch flow_ran; make 40; rc=\$?; fi; "


def kit(tmp_path):
    (tmp_path / "rtl").mkdir(exist_ok=True)
    (tmp_path / "rtl" / "a.sv").write_text("module a; endmodule\n")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = a\nexport VERILOG_FILES = /work/rtl/a.sv\n")
    return rtl_lint.rtl_hash(tmp_path)


def pending(tmp_path, h, state="queued", beat=None):
    (tmp_path / "LINT_PENDING").write_text(json.dumps(dict(state=state, rtl_hash=h, marked=time.time(), beat=time.time() if beat is None else beat)))


def verdict(tmp_path, h, v="PASS"):
    d = dict(verdict=v, issues=[] if v == "PASS" else ["x"])
    if h:
        d["rtl_hash"] = h
    (tmp_path / "gen_lint.json").write_text(json.dumps(d))
    (tmp_path / "LINT_PENDING").unlink(missing_ok=True)


def go(tmp_path, flow=FLOW, gl="grt", **kw):
    return J.run(tmp_path, WRAP, flow, mode="", gl=gl, **kw)


def later(sec, fn):
    t = threading.Timer(sec, fn)
    t.start()
    return t


def test_a_verdict_that_is_already_there_lets_the_flow_reach_global_route(tmp_path):
    h = kit(tmp_path)
    verdict(tmp_path, h)
    r, _ = go(tmp_path)
    assert r.returncode == 0 and (tmp_path / "grt_gate").exists() and J.marker(tmp_path) == ""


def test_the_flow_starts_while_the_lint_is_pending_and_waits_for_pass_at_the_join(tmp_path):
    h = kit(tmp_path)
    pending(tmp_path, h)
    t = later(2.0, lambda: verdict(tmp_path, h))
    r, took = go(tmp_path)
    t.join()
    assert (tmp_path / "flow_ran").exists() and r.returncode == 0 and took >= 2 and (tmp_path / "grt_gate").exists()


def test_a_late_fail_is_caught_at_the_join_and_nothing_routes(tmp_path):
    h = kit(tmp_path)
    pending(tmp_path, h, "running")
    t = later(2.0, lambda: verdict(tmp_path, h, "FAIL"))
    r, _ = go(tmp_path, J.FLOW_SHORT)
    t.join()
    assert r.returncode == 8 and "FAIL_PREFLOOR gen_lint (FAIL or NOT RUN)" in J.marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists()


def test_an_early_fail_stops_the_running_flow_at_once(tmp_path):
    h = kit(tmp_path)
    pending(tmp_path, h, "running")
    t = later(1.0, lambda: verdict(tmp_path, h, "FAIL"))
    r, took = go(tmp_path, LONG)
    t.join()
    assert r.returncode == 8 and took < 30 and "gen_lint" in J.marker(tmp_path)
    assert not (tmp_path / "grt_gate").exists()


@pytest.mark.parametrize("what", ["nothing", "other_rtl", "no_hash", "dead", "pending_other_rtl"])
def test_a_missing_stale_hashless_or_dead_verdict_is_fail_and_the_flow_never_starts(tmp_path, what):
    h = kit(tmp_path)
    if what == "other_rtl":
        verdict(tmp_path, "0" * 64)
    elif what == "no_hash":
        verdict(tmp_path, None)
    elif what == "dead":
        pending(tmp_path, h, "running", beat=time.time() - 3600)
    elif what == "pending_other_rtl":
        pending(tmp_path, "1" * 64)
    r, _ = go(tmp_path)
    assert r.returncode == 8 and "FAIL_PREFLOOR gen_lint (FAIL or NOT RUN)" in J.marker(tmp_path)
    assert not (tmp_path / "flow_ran").exists() and not (tmp_path / "grt_gate").exists()


def test_a_failed_verdict_already_there_is_fail(tmp_path):
    h = kit(tmp_path)
    verdict(tmp_path, h, "FAIL")
    r, _ = go(tmp_path)
    assert r.returncode == 8 and not (tmp_path / "flow_ran").exists()


def test_changing_the_rtl_after_the_verdict_is_fail(tmp_path):
    h = kit(tmp_path)
    verdict(tmp_path, h)
    (tmp_path / "rtl" / "a.sv").write_text("module a; wire x; endmodule\n")
    r, _ = go(tmp_path)
    assert r.returncode == 8 and "other RTL" in J.marker(tmp_path)


def test_default_is_unchanged_without_the_option(tmp_path):
    kit(tmp_path)                                                        # no verdict, no marker: nothing is read
    r, _ = go(tmp_path, gl="")
    assert r.returncode == 0 and (tmp_path / "flow_ran").exists() and J.marker(tmp_path) == ""


def test_a_goal_before_grt_still_joins_at_the_end(tmp_path):
    h = kit(tmp_path)
    pending(tmp_path, h, "running")
    t = later(1.5, lambda: verdict(tmp_path, h, "FAIL"))
    r, _ = go(tmp_path, J.FLOW_SHORT, goal="cts")
    t.join()
    assert r.returncode == 8 and "gen_lint" in J.marker(tmp_path)


def test_a_flow_failure_does_not_wait_for_the_pending_lint(tmp_path):
    h = kit(tmp_path)
    pending(tmp_path, h, "running")
    r, took = go(tmp_path, r"if [ \$rc = 0 ]; then false; rc=\$?; fi; ", timeout=50)
    assert r.returncode == 1 and took < 30


def tapkit(tmp_path, knob="OT_TAP_GRT_PRE"):
    kit(tmp_path)
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = a\nexport VERILOG_FILES = /work/rtl/a.sv\nexport %s = 1\n" % knob)
    return rtl_lint.rtl_hash(tmp_path)


@pytest.mark.parametrize("knob", ["OT_TAP_GRT_PRE", "OT_PINREG_PAD"])
def test_a_tap_prepass_kit_joins_the_gen_lint_before_cts(tmp_path, knob):
    """PR-REVIEW-4 on #1081: the pre-CTS join ignored OT_GEN_LINT_JOIN=grt alone; the tap pre-pass is a global route inside cts"""
    h = tapkit(tmp_path, knob)
    pending(tmp_path, h, "running")
    t = later(1.5, lambda: verdict(tmp_path, h, "FAIL"))
    r, _ = go(tmp_path, J.FLOW_SHORT)
    t.join()
    assert r.returncode == 8 and "gen_lint" in J.marker(tmp_path) and not (tmp_path / "cts_ran").exists(), (r.stdout, r.stderr)


def test_a_tap_prepass_kit_waits_for_the_pass_before_cts_and_then_runs_it(tmp_path):
    h = tapkit(tmp_path)
    pending(tmp_path, h)
    t = later(1.5, lambda: verdict(tmp_path, h))
    r, took = go(tmp_path, J.FLOW_SHORT)
    t.join()
    assert r.returncode == 0 and took >= 1.5 and (tmp_path / "cts_ran").exists() and "LINT-JOIN before the CTS step" in r.stdout


def test_the_watcher_terminates_the_running_flow_on_an_early_fail_without_any_timing_bound(tmp_path):
    """not a wall-clock test: the 4 s make step must END ABNORMALLY (flow_rc != 0) because the watcher killed it, then the join reports the FAIL"""
    h = kit(tmp_path)
    pending(tmp_path, h, "running")
    t = later(1.0, lambda: verdict(tmp_path, h, "FAIL"))
    r, _ = go(tmp_path, r"if [ \$rc = 0 ]; then touch flow_ran; make 4; echo \$? > flow_rc; rc=0; fi; ")
    t.join()
    assert r.returncode == 8 and (tmp_path / "flow_ran").exists()
    assert (tmp_path / "flow_rc").read_text().strip() not in ("", "0"), "the flow ran to its end: the kill-on-FAIL watcher did not fire"


def test_the_container_gets_the_join_switches_in_its_environment():
    """the script inside the container reads $OT_GEN_LINT_JOIN / $OT_LINT_JOIN: without -e on the docker run line the join is silently off"""
    import gen_phys
    text = gen_phys.RUN_KIT
    i = text.index('docker run --rm --name "$NAME"')
    stmt = text[i:i + 3000].split("\n\n")[0]
    stmt = stmt[:stmt.index("\n", stmt.index('"$IMG"')) if '"$IMG"' in stmt else 2500]
    assert '-e OT_GEN_LINT_JOIN="$GLJ"' in stmt and "-e OT_LINT_JOIN" in stmt, stmt
