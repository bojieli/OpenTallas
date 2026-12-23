"""COORD 12-23 (svc_hi pvso_entry__t1): the leaf-repeat step of the GRT stage died with GRT-0228 usage=65535 / EST-0104 nine hours after the global route passed its
gate.  grt183_make.sh now sources the step through ot_clr_guarded_source: design saved before it, GRT-0228 / EST-0104 / EST-0165 -> warning + record + the stage goes on.
Tcl exercised under tclsh with a mocked write_db / estimate_parasitics; the wrapper block is applied to a disposable global_route.tcl as in test_clk_leaf_repeat_default."""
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
                   'proc read_db {f} {if {[info exists ::env(FAIL_READ)]} {error "no such db"}; puts "READ_DB $f"}\n'
                   'proc estimate_parasitics {args} {puts "EST $args"}\n'
                   'source %s/clr_guard.tcl\nset rc [catch {ot_clr_guarded_source %s/step.tcl} e]\nputs "RC=$rc E=$e"\n' % (res, w, w))
    r = subprocess.run([TCLSH, str(drv)], capture_output=True, text=True, timeout=30)
    return r, res, w, s


@pytest.mark.parametrize("err", ["GRT-0228", "EST-0104", "EST-0165"])
def test_a_failed_step_after_the_gate_continues_with_a_record(tmp_path, err):
    r, res, _, _ = guard_tcl(tmp_path, 'error "%s inconsistent"\n' % err)
    assert r.returncode == 0, r.stderr
    assert "RC=0" in r.stdout and "OT_GRT_CLR_GUARD WARNING: the leaf-repeat step failed" in r.stdout and "EST -placement" in r.stdout, r.stdout
    assert "READ_DB" in r.stdout and r.stdout.index("READ_DB") < r.stdout.index("EST -placement")      # the saved database is reloaded before anything goes on
    assert (res / "5_1_grt.pre_clk_repeat.odb").is_file()                       # the design with its guides before the step is kept
    rec = json.loads((res / "5_1_grt.clr_guard.json").read_text())
    assert err in rec["error"] and rec["continued"] is True and rec["saved_design"].endswith("5_1_grt.pre_clk_repeat.odb")


def test_other_errors_still_stop_the_stage(tmp_path):
    r, res, _, _ = guard_tcl(tmp_path, 'error "DPL-0033 no site"\n')
    assert "RC=1 E=DPL-0033 no site" in r.stdout and not (res / "5_1_grt.clr_guard.json").exists()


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


def test_a_failed_reload_of_the_saved_design_stops_the_stage_with_the_steps_error(tmp_path, monkeypatch):
    monkeypatch.setenv("FAIL_READ", "1")
    r, res, _, _ = guard_tcl(tmp_path, 'error "GRT-0228 inconsistent"\n')
    assert "RC=1 E=GRT-0228 inconsistent" in r.stdout and "could not be reloaded" in r.stdout and "EST -placement" not in r.stdout
    assert not (res / "5_1_grt.clr_guard.json").exists()
