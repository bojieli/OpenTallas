"""C-RST-RECOVERY-FP (KV-INT-R3 / KV-SPLIT 11-29): physical/common_flow/fp_recovery_off.tcl turns recovery/removal checks
off ONLY inside the floorplan-stage repair_timing_helper call and the "floorplan final" report_metrics call, and restores
the previous value right after (also on error).  tclsh with mocks that record the variable they see."""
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
set ::rm_seen {}
proc report_metrics {stage when {include_erc true} {include_clock_skew true}} {
  lappend ::rm_seen [list $::sta_recovery_removal_checks_enabled $stage $when $include_erc $include_clock_skew]
  if {$when eq "boom"} { error "report failed" }
  return reported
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


def test_floorplan_final_report_metrics_off_and_restored_other_reports_unchanged(tmp_path):
    r = run_tcl(tmp_path, '''
set ::sta_recovery_removal_checks_enabled 1
source HOOK
source HOOK
set rv [report_metrics 2 "floorplan final" false false]
puts "RV $rv AFTER $::sta_recovery_removal_checks_enabled"
report_metrics 3 "global place"
set rc [catch {report_metrics 2 boom} msg]
puts "RC $rc MSG $msg AFTER2 $::sta_recovery_removal_checks_enabled"
puts "SEEN $::rm_seen"
''')
    assert r.returncode == 0, r.stderr
    assert "RV reported AFTER 1" in r.stdout and "RC 1 MSG report failed AFTER2 1" in r.stdout
    assert "SEEN {0 2 {floorplan final} false false} {1 3 {global place} true true} {1 2 boom true true}" in r.stdout
    assert r.stdout.count("floorplan final report_metrics: recovery/removal checks off for this call (was 1") == 1


def test_report_metrics_untouched_when_not_enabled(tmp_path):
    import os
    env = {k: v for k, v in os.environ.items() if k != "OT_FP_RECOVERY_OFF"}
    r = run_tcl(tmp_path, '''
set ::sta_recovery_removal_checks_enabled 1
source HOOK
report_metrics 2 "floorplan final" false false
puts "SEEN $::rm_seen PROCS [info procs ot_fprec_*]"
''', env=env)
    assert r.returncode == 0 and "SEEN {1 2 {floorplan final} false false} PROCS " in r.stdout
    assert "ot_fprec" not in r.stdout.split("PROCS", 1)[1]
