"""COORD 12-23 (svc_hi pvso_entry__t1): the leaf-repeat step of the GRT stage died with GRT-0228 usage=65535 / EST-0104 nine hours after the global route passed its
gate.  grt183_make.sh now sources the step through ot_clr_guarded_source: design saved before it; on GRT-0228 / EST-0104 / EST-0165 the process only writes a marker and
re-raises (real OpenROAD refuses read_db into a populated session: ORD-0047, PR-REVIEW container test; the mock below refuses as well), and the wrapper re-runs the stage
ONCE in a fresh process from the saved design with the leaf-repeat step and the global route skipped.  Tcl exercised under tclsh; the wrapper resume with a fake make."""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from test_clk_leaf_repeat_default import CLR, WRAP, run_wrap, wrap_kit

TCLSH = shutil.which("tclsh")
pytestmark = pytest.mark.skipif(not TCLSH, reason="no tclsh")


def guard_tcl(tmp_path, step_body, cfg="", env=None):
    w, s = wrap_kit(tmp_path, cfg)
    assert run_wrap(w, s, env).returncode == 0
    res = tmp_path / "results"
    res.mkdir()
    (w / "step.tcl").write_text(step_body)
    drv = tmp_path / "drv.tcl"
    drv.write_text('set ::env(RESULTS_DIR) %s\nproc write_db {f} {set h [open $f w]; puts $h odb; close $h; puts "WRITE_DB $f"}\n'
                   'proc estimate_parasitics {args} {puts "EST $args"}\n'
                   'proc read_db {f} {puts "READ_DB $f"; error "ORD-0047 You cannot load a new db file as the db is already populated"}\n'
                   'source %s/clr_guard.tcl\nset rc [catch {ot_clr_guarded_source %s/step.tcl} e]\nputs "RC=$rc E=$e"\n' % (res, w, w))
    r = subprocess.run([TCLSH, str(drv)], capture_output=True, text=True, timeout=30)
    return r, res, w, s


@pytest.mark.parametrize("err", ["GRT-0228", "EST-0104", "EST-0165"])
def test_a_failed_step_leaves_a_marker_and_raises_the_original_error(tmp_path, err):
    r, res, _, _ = guard_tcl(tmp_path, 'error "%s inconsistent"\n' % err)
    assert r.returncode == 0, r.stderr
    assert "RC=1 E=%s inconsistent" % err in r.stdout, r.stdout                     # the stage ends with the step's own error (no in-process continue)
    assert "READ_DB" not in r.stdout and "EST -placement" not in r.stdout           # nothing is reloaded or estimated in the populated session (ORD-0047)
    assert (res / "5_1_grt.pre_clk_repeat.odb").is_file()                           # the design with its guides before the step is kept for the fresh process
    pend = json.loads((res / "5_1_grt.clr_guard.pending.json").read_text())
    assert err in pend["error"] and pend["saved_design"].endswith("5_1_grt.pre_clk_repeat.odb")
    assert not (res / "5_1_grt.clr_guard.json").exists()                            # written only after the fresh process succeeded


def test_an_error_text_with_quotes_and_newlines_gives_valid_json(tmp_path):
    r, res, _, _ = guard_tcl(tmp_path, 'error "GRT-0228 bad \\"edge\\" (1, 2)\\nsecond line\\tTAB"\n')
    pend = json.loads((res / "5_1_grt.clr_guard.pending.json").read_text())
    assert "GRT-0228" in pend["error"] and "second line" in pend["error"]


def test_a_failed_step_without_a_saved_design_just_raises(tmp_path):
    w, s = wrap_kit(tmp_path)
    assert run_wrap(w, s).returncode == 0
    (w / "step.tcl").write_text('error "GRT-0228 x"\n')
    drv = tmp_path / "d.tcl"
    drv.write_text('set ::env(RESULTS_DIR) /nonexistent/x\nsource %s/clr_guard.tcl\nputs "RC=[catch {ot_clr_guarded_source %s/step.tcl} e] E=$e"\n' % (w, w))
    r = subprocess.run([TCLSH, str(drv)], capture_output=True, text=True, timeout=30)
    assert "RC=1 E=GRT-0228 x" in r.stdout and "no saved design" in r.stdout and not Path("/nonexistent/x").exists()


def test_other_errors_still_stop_the_stage(tmp_path):
    r, res, _, _ = guard_tcl(tmp_path, 'error "DPL-0033 no site"\n')
    assert "RC=1 E=DPL-0033 no site" in r.stdout and not (res / "5_1_grt.clr_guard.json").exists() and not (res / "5_1_grt.clr_guard.pending.json").exists()


def test_a_good_step_leaves_no_saved_copy_and_no_record(tmp_path):
    r, res, _, _ = guard_tcl(tmp_path, 'puts STEP_RAN\n')
    assert "STEP_RAN" in r.stdout and "RC=0" in r.stdout
    assert not (res / "5_1_grt.pre_clk_repeat.odb").exists() and not (res / "5_1_grt.clr_guard.json").exists()


def test_the_step_runs_at_global_level(tmp_path):
    r, _, _, _ = guard_tcl(tmp_path, 'set ::seen_global 1\nputs "G=[info exists ::seen_global]"\n')
    assert "G=1" in r.stdout


def test_opt_out_keeps_the_plain_hook(tmp_path):
    for cfg, env in (("export OT_GRT_CLR_GUARD = 0\n", None), ("", {"OT_GRT_CLR_GUARD": "0"})):
        d = tmp_path / ("a" if cfg else "b")
        d.mkdir()
        w, s = wrap_kit(d, cfg)
        assert run_wrap(w, s, env).returncode == 0
        g = (s / "global_route.tcl").read_text()
        assert "source /work/clk_leaf_repeat_default.tcl; unset -nocomplain ::ot_clr_stage" in g and "ot_clr_guarded_source" not in g
        assert not (w / "clr_guard.tcl").exists()


def test_a_save_failure_does_not_stop_the_step(tmp_path):
    w, s = wrap_kit(tmp_path)
    assert run_wrap(w, s).returncode == 0
    drv = tmp_path / "d.tcl"
    (w / "step.tcl").write_text("puts STEP_RAN\n")
    drv.write_text('set ::env(RESULTS_DIR) /nonexistent/x\nproc estimate_parasitics {args} {}\nsource %s/clr_guard.tcl\nputs "RC=[catch {ot_clr_guarded_source %s/step.tcl}]"\n' % (w, w))
    r = subprocess.run([TCLSH, str(drv)], capture_output=True, text=True, timeout=30)
    assert "could not be saved" in r.stdout and "STEP_RAN" in r.stdout and "RC=0" in r.stdout


GRT_FULL = """load_design 4_cts.odb 4_cts.sdc
proc global_route_helper { } {
  source_step_tcl PRE GLOBAL_ROUTE
  if { ![do_global_route $res_aware $use_cugr] } {
    return
  }
  log_cmd estimate_parasitics -global_routing
  repair_design_helper
}
"""


def resume_kit(tmp_path, cfg="", second_rc=0):
    """a fake container: grt183_make.sh runs a fake make that fails once with the clr marker and the saved design, and succeeds the second time"""
    w, s = wrap_kit(tmp_path, cfg)
    (s / "global_route.tcl").write_text(GRT_FULL.replace("  log_cmd estimate_parasitics -global_routing",
                                                         "  log_cmd estimate_parasitics -global_routing"))
    (w / "grt183_resume.tcl").write_text("# fake\n")
    res = w / "run" / "results" / "asap7" / "d" / "base"
    logs = w / "run" / "logs" / "asap7" / "d" / "base"
    res.mkdir(parents=True)
    logs.mkdir(parents=True)
    (res / "4_cts.odb").write_text("cts")
    (logs / "5_1_grt.log").write_text("log\n")
    fake = tmp_path / "fake_make.sh"
    fake.write_text("""#!/bin/bash
R=%s
n=$(cat %s/n 2>/dev/null || echo 0); echo $((n+1)) > %s/n
cp %s/global_route.tcl %s/seen_$((n+1)).tcl
if [ $n = 0 ]; then
  echo pre > $R/5_1_grt.pre_clk_repeat.odb
  echo '{"error": "GRT-0228 injected"}' > $R/5_1_grt.clr_guard.pending.json
  exit 1
fi
[ %d = 0 ] || exit %d
echo odb > $R/5_1_grt.odb; echo g > $R/route.guide; exit 0
""" % (res, tmp_path, tmp_path, s, tmp_path, second_rc, second_rc))
    fake.chmod(0o755)
    return w, s, res, fake


def run_resume(w, s, fake, env=None):
    e = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(s), OT_GRT_STALL_RESUME="0", **(env or {}))
    return subprocess.run(["bash", str(WRAP), str(fake)], env=e, capture_output=True, text=True, timeout=120)


def test_the_wrapper_resumes_once_in_a_fresh_process_from_the_saved_design(tmp_path):
    w, s, res, fake = resume_kit(tmp_path)
    p = run_resume(w, s, fake)
    assert p.returncode == 0, p.stdout + p.stderr
    first, second = (tmp_path / "seen_1.tcl").read_text(), (tmp_path / "seen_2.tcl").read_text()
    assert "load_design 4_cts.odb 4_cts.sdc" in first and "ot_clr_guarded_source" in first
    assert "load_design 5_1_grt.pre_clk_repeat.odb 4_cts.sdc" in second and "load_design 4_cts.odb" not in second     # the saved design, not CTS
    assert "if { 0 } {" in second and "do_global_route" not in second                                          # the global route is not repeated
    assert "OT_CLK_LEAF_REPEAT grt" not in second and "ot_clr_guarded_source" not in second and "leaf-repeat step SKIPPED" in second
    assert (tmp_path / "n").read_text().strip() == "2"                                                        # exactly one re-run
    rec = json.loads((res / "5_1_grt.clr_guard.json").read_text())                                           # written after the success, original error kept
    assert rec["leaf_repeat"] == "skipped" and "GRT-0228 injected" in rec["error"] and rec["global_route_repeated"] is False
    assert not (res / "5_1_grt.clr_guard.pending.json").exists() and not (res / "5_1_grt.pre_clk_repeat.odb").exists()
    assert "LEAF REPEAT SKIPPED" in p.stdout


def test_a_failing_fresh_process_keeps_its_rc_and_writes_no_record(tmp_path):
    w, s, res, fake = resume_kit(tmp_path, second_rc=7)
    p = run_resume(w, s, fake)
    assert p.returncode == 7, p.stdout + p.stderr
    assert not (res / "5_1_grt.clr_guard.json").exists() and (res / "5_1_grt.pre_clk_repeat.odb").exists()


def test_opt_out_never_resumes(tmp_path):
    w, s, res, fake = resume_kit(tmp_path, cfg="export OT_GRT_CLR_GUARD = 0\n")
    p = run_resume(w, s, fake)
    assert p.returncode == 1 and (tmp_path / "n").read_text().strip() == "1"


def test_a_script_copy_without_the_expected_lines_is_not_resumed(tmp_path):
    w, s, res, fake = resume_kit(tmp_path)
    g = (s / "global_route.tcl").read_text()
    (s / "global_route.tcl").write_text(g.replace("if { ![do_global_route $res_aware $use_cugr] } {", "if { ![some_other_route] } {"))
    p = run_resume(w, s, fake)
    assert p.returncode == 1 and (tmp_path / "n").read_text().strip() == "1" and "resume not possible" in p.stdout
