"""C-RST-RECOVERY-FP (KV-INT-R3 / KV-SPLIT 11-29): physical/common_flow/fp_recovery_off.tcl turns recovery/removal checks
off ONLY inside the floorplan-stage repair_timing_helper call and restores the previous value right after (also on error).
tclsh with a mock repair_timing_helper that records the variable it sees."""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
HOOK = HERE.parents[1] / "physical" / "common_flow" / "fp_recovery_off.tcl"

MOCK = r'''
set ::seen {}
proc repair_timing_helper {args} {
  lappend ::seen [list $::sta_recovery_removal_checks_enabled $args]
  if {[lsearch $args -boom] >= 0} { error "repair failed" }
  return done
}
'''


def run_tcl(tmp_path, body, env=None):
    import os
    if not shutil.which("tclsh"):
        pytest.skip("tclsh unavailable")
    if env is None:
        env = dict(os.environ, OT_FP_RECOVERY_OFF="1")
    (tmp_path / "t.tcl").write_text(MOCK + body.replace("HOOK", str(HOOK)))
    return subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, env=env)


def test_off_inside_the_call_and_restored_after(tmp_path):
    r = run_tcl(tmp_path, '''
set ::sta_recovery_removal_checks_enabled 1
source HOOK
set rv [repair_timing_helper -setup -skip_last_gasp -sequence "unbuffer,sizeup,swap,vt_swap"]
puts "RV $rv AFTER $::sta_recovery_removal_checks_enabled SEEN $::seen"
''')
    assert r.returncode == 0, r.stderr
    assert "RV done AFTER 1 SEEN {0 {-setup -skip_last_gasp -sequence unbuffer,sizeup,swap,vt_swap}}" in r.stdout
    assert "OT_FP_RECOVERY_OFF floorplan repair_timing: recovery/removal checks off for this call (was 1" in r.stdout


def test_previous_value_kept_when_already_off_and_restored_on_error(tmp_path):
    r = run_tcl(tmp_path, '''
set ::sta_recovery_removal_checks_enabled 0
source HOOK
repair_timing_helper -setup
puts "AFTER0 $::sta_recovery_removal_checks_enabled"
set ::sta_recovery_removal_checks_enabled 1
set rc [catch {repair_timing_helper -boom} msg]
puts "RC $rc MSG $msg AFTER1 $::sta_recovery_removal_checks_enabled SEEN [lmap s $::seen {lindex $s 0}]"
''')
    assert r.returncode == 0, r.stderr
    assert "AFTER0 0" in r.stdout
    assert "RC 1 MSG repair failed AFTER1 1 SEEN 0 0" in r.stdout


def test_unset_variable_defaults_on_and_double_source_wraps_once(tmp_path):
    r = run_tcl(tmp_path, '''
source HOOK
source HOOK
repair_timing_helper -setup
puts "AFTER $::sta_recovery_removal_checks_enabled N [llength $::seen] [lindex $::seen 0 0]"
''')
    assert r.returncode == 0, r.stderr
    assert "AFTER 1 N 1 0" in r.stdout and r.stdout.count("recovery/removal checks off for this call") == 1


def test_default_off_and_no_orfs_proc(tmp_path):
    import os
    env = {k: v for k, v in os.environ.items() if k != "OT_FP_RECOVERY_OFF"}
    r = run_tcl(tmp_path, '''
set ::sta_recovery_removal_checks_enabled 1
source HOOK
repair_timing_helper -setup
puts "SEEN $::seen"
''', env=env)
    assert r.returncode == 0 and "SEEN {1 -setup}" in r.stdout and "not enabled (set OT_FP_RECOVERY_OFF=1)" in r.stdout
    (tmp_path / "bare.tcl").write_text(f"source {HOOK}\nputs [info procs repair_timing_helper]\n")
    r = subprocess.run(["tclsh", str(tmp_path / "bare.tcl")], capture_output=True, text=True, env=dict(os.environ, OT_FP_RECOVERY_OFF="1"))
    assert r.returncode == 0 and "SKIPPED: no repair_timing_helper" in r.stdout
