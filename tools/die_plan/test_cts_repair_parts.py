"""cts_repair_parts.tcl: the clock step's repair ends when it brings nothing more; run in tclsh with stubs of OpenROAD's commands."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCLSH = shutil.which("tclsh")
need = pytest.mark.skipif(not TCLSH, reason="tclsh")

STUB = """
namespace eval sta {}
set ::i 0
set ::seq {SEQ}
set ::iters {ITERS}
proc now {} { return [lindex $::seq [expr {min($::i, [llength $::seq]-1)}]] }
proc sta::total_negative_slack {m} { return [lindex [now] [expr {$m eq "-max" ? 0 : 2}]] }
proc sta::endpoint_violation_count {m} { return [lindex [now] [expr {$m eq "max" ? 1 : 3}]] }
proc tee {opt var body} { upvar 1 $var v; set ::buf ""; set r [eval $body]; set v $::buf; return $r }
proc repair_timing_helper {args} {
  set cap [lindex $args end]
  set own [lindex $::iters [expr {min($::i, [llength $::iters]-1)}]]
  incr ::i
  puts "CALL $args"
  append ::buf "   Iter   | Removed |   WNS\\n        0 | 0 | -1.0\\n     [expr {min($cap,$own)}]* |       2 |  -2924.086\\n    final |  2 | -1\\n"
  return done$::i
}
"""


def run(seq, iters="9999", env=None, args="-setup"):
    prog = STUB.replace("SEQ", seq).replace("ITERS", iters) + (HERE / "cts_repair_parts.tcl").read_text() + f"\nputs \"RESULT [repair_timing_helper {args}]\"\n"
    r = subprocess.run([TCLSH], input=prog, capture_output=True, text=True, env=dict(os.environ, **(env or {})))
    assert r.returncode == 0 and "RESULT done" in r.stdout, r.stdout + r.stderr
    return r.stdout


@need
def test_a_repair_without_progress_ends_after_the_first_part():
    """svc_lo rst19: -14979780 -> -14977217 ps, 83,877 ends all the time"""
    out = run("{-14979780 83877 0 0} {-14977217 83877 0 0}")
    assert out.count("CALL") == 1 and "-max_iterations 200" in out and "STALLED" in out and "about 200 iterations" in out


@need
@pytest.mark.parametrize("seq", ["{-1000 500 0 0} {-900 500 0 0} {-800 500 0 0} {-799 500 0 0}",      # total slack gets better
                                 "{-1000 500 0 0} {-1000 400 0 0} {-1000 300 0 0} {-1000 299 0 0}"])   # number of failing ends gets smaller
def test_progress_in_either_number_goes_on(seq):
    out = run(seq)
    assert out.count("CALL") == 3 and "about 600 iterations" in out


@need
def test_a_repair_that_ends_by_itself_is_not_called_again():
    out = run("{-1000 500 0 0} {-100 50 0 0}", iters="130")
    assert out.count("CALL") == 1 and "ended by itself" in out and "RESULT done1" in out


@need
def test_a_worse_result_is_no_progress():
    assert run("{-1000 500 0 0} {-1100 600 0 0}").count("CALL") == 1


@need
def test_hold_counts_only_when_it_is_repaired():
    seq = "{-1000 500 -1000 90} {-1000 500 -500 40} {-1000 500 -499 40}"
    assert run(seq, args="-setup").count("CALL") == 1
    assert run(seq, args="").count("CALL") == 2
    assert run(seq, args="-hold").count("CALL") == 2


@need
def test_the_iteration_cap_stays():
    seq = " ".join("{-%d 500 0 0}" % (100000 * 0.9 ** k) for k in range(40))
    out = run(seq, env={"OT_MAX_ITERATIONS": "500"})
    assert [x.split()[-1] for x in out.splitlines() if x.startswith("CALL")] == ["200", "200", "100"] and "limit of 500" in out


@need
def test_off_is_one_run_as_before():
    out = run("{-1000 500 0 0} {-1000 500 0 0}", env={"OT_CTS_REPAIR_STALL_ITERS": "0"})
    assert out.count("CALL") == 1 and "-max_buffer_percent 100 -max_iterations 4000" in out and "PARTS" not in out


def test_the_kit_takes_the_file_beside_the_generator():
    """hold_cap.tcl came from the plan's source tree and was an old copy there: the limit it has had since December never reached the kits"""
    s = (HERE / "gen_phys.py").read_text()
    assert 'Path(__file__).with_name("cts_repair_parts.tcl"), kd / "cts_repair_parts.tcl"' in s and 'hc_hook = "source /work/cts_repair_parts.tcl\\n"' in s
    assert "hold_cap.tcl" not in s
