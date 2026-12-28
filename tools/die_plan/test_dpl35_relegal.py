"""DPL35-RELEGAL (FRK-DPL 12-03, kv3_hub_C): grt183_make.sh adds one detailed_placement to the 3_5 stage only when
check_placement fails after improve_placement / mirroring.
    python3 -m pytest -q tools/die_plan/test_dpl35_relegal.py"""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
WRAP = ROOT / "physical/common_flow/grt183_make.sh"
DP = ('proc do_dpl { } {\n  set dpl_args {-use_diamond_legalizer -max_displacement {2160 1677}}\n  log_cmd optimize_mirroring\n\n'
      '  utl::info FLW 12 "Placement violations [check_placement -verbose]."\n}\n')


def wrap(tmp, cfg=""):
    w, s = tmp / "work", tmp / "scripts"
    w.mkdir()
    s.mkdir()
    (w / "config.mk").write_text(cfg)
    (s / "global_route.tcl").write_text("")
    (s / "detail_place.tcl").write_text(DP)
    e = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(s), OT_GRT183_RESUME="0")
    for _ in range(2):
        p = subprocess.run(["bash", str(WRAP), "true"], env=e, capture_output=True, text=True)
        assert p.returncode == 0, p.stdout + p.stderr
    return (s / "detail_place.tcl").read_text()


def test_patched_once_and_opt_out(tmp_path):
    (tmp_path / "a").mkdir()
    assert wrap(tmp_path / "a").count(";# OT_DPL35_RELEGAL") == 1
    (tmp_path / "b").mkdir()
    assert wrap(tmp_path / "b", "export OT_DPL35_RELEGAL = 0\n") == DP


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("bad,want", [(0, "mirror check report"), (1, "mirror check dpl|-use_diamond_legalizer|-max_displacement|2160 1677 report")])
def test_behaviour(tmp_path, bad, want):
    t = tmp_path / "t.tcl"
    t.write_text("set ::log {}\nset ::bad %d\nnamespace eval utl { proc info {args} {} }\n"
                 "proc check_placement {args} { if {[llength $args]} { lappend ::log report; return } ; lappend ::log check; if {$::bad} { error DPL-0033 } }\n"
                 "proc log_cmd {c args} { if {$c eq \"optimize_mirroring\"} { lappend ::log mirror } else { lappend ::log [join [linsert $args 0 dpl] |] } }\n"
                 % bad + wrap(tmp_path) + "do_dpl\nputs [join $::log { }]\n")
    assert subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1] == want


FULL_CFG = "export OT_DPL_WINDOW_FULL = 1124 2878\n"


def test_capped_kit_escalates_the_retry_to_the_full_window(tmp_path):
    """DPL-WINDOW-CAP 12-16: gen_phys caps DETAIL_PLACEMENT_ARGS at 400 um and writes OT_DPL_WINDOW_FULL beside it;
    the place-stage retry then escalates to the uncapped outline, which is the fallback cts/grt already had."""
    (tmp_path / "a").mkdir()
    out = wrap(tmp_path / "a", FULL_CFG)
    assert out.count(";# OT_DPL35_RELEGAL") == 1
    assert "-max_displacement {1124 2878}" in out and "full window" in out
    # a kit with no OT_DPL_WINDOW_FULL keeps the old retry byte for byte
    (tmp_path / "b").mkdir()
    plain = wrap(tmp_path / "b")
    assert "OT_DPL_WINDOW_FULL" not in plain and "full window" not in plain
    assert "log_cmd detailed_placement {*}$dpl_args } ;# OT_DPL35_RELEGAL" in plain


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_escalated_retry_actually_runs_the_full_window(tmp_path):
    t = tmp_path / "t.tcl"
    t.write_text("set ::log {}\nnamespace eval utl { proc info {args} {} }\n"
                 "proc check_placement {args} { if {[llength $args]} { lappend ::log report; return } ; "
                 "lappend ::log check; error DPL-0033 }\n"
                 "proc log_cmd {c args} { if {$c eq \"optimize_mirroring\"} { lappend ::log mirror } "
                 "else { lappend ::log [join [linsert $args 0 dpl] |] } }\n"
                 + wrap(tmp_path, FULL_CFG) + "do_dpl\nputs [join $::log { }]\n")
    last = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
    assert last == "mirror check dpl|-use_diamond_legalizer|-max_displacement|1124 2878 report"


def test_orfs_hold_mm_still_recognizes_the_escalated_retry(tmp_path):
    """The fail-closed matcher must accept the per-kit window literal and still refuse an unrecognized retry."""
    import runpy

    patch = runpy.run_path(str(ROOT / "tools/orfs_hold_mm.py"))["patch_final_dpl"]
    wrapped = wrap(tmp_path, FULL_CFG)
    scripts = tmp_path / "scripts"
    target = scripts / "detail_place.tcl"
    assert patch(scripts) == "patched"
    merged = target.read_text()
    assert merged.index("OT_FINAL_DPL") < merged.index("OT_DPL35_RELEGAL") < merged.index("Placement violations")
    assert patch(scripts) == "already patched"
    target.write_text(wrapped.replace("one more detailed_placement", "unexpected retry"))
    with pytest.raises(SystemExit, match="unrecognized residual-site retry"):
        patch(scripts)


def test_two_mode_legalization_preserves_residual_retry(tmp_path):
    import runpy

    patch = runpy.run_path(str(ROOT / "tools/orfs_hold_mm.py"))["patch_final_dpl"]
    wrapped = wrap(tmp_path)
    scripts = tmp_path / "scripts"
    target = scripts / "detail_place.tcl"
    assert patch(scripts) == "patched"
    merged = target.read_text()
    assert merged.count(";# OT_DPL35_RELEGAL") == 1
    assert merged.index("OT_FINAL_DPL") < merged.index("OT_DPL35_RELEGAL") < merged.index("Placement violations")
    assert patch(scripts) == "already patched"
    assert target.read_text() == merged

    altered = wrapped.replace('one more detailed_placement', 'unexpected retry')
    target.write_text(altered)
    with pytest.raises(SystemExit, match="unrecognized residual-site retry"):
        patch(scripts)
    assert target.read_text() == altered


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("cfg", ["", FULL_CFG])
def test_stage_call_and_retry_are_both_inside_the_diamond_limit_markers(tmp_path, cfg):
    """DPL-LIMIT-SCOPE 12-27: the wrapper times the legalizer between OT_DPL_LEGALIZE markers; the retry call needs them too."""
    w, s = tmp_path / "work", tmp_path / "scripts"
    w.mkdir()
    s.mkdir()
    (w / "config.mk").write_text(cfg)
    (w / "grt183_resume.tcl").write_text("")
    (s / "global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\n")
    (s / "detail_place.tcl").write_text(DP.replace("  log_cmd optimize_mirroring\n", "  log_cmd detailed_placement {*}$dpl_args\n  log_cmd optimize_mirroring\n"))
    e = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(s))
    for _ in range(2):
        subprocess.run(["bash", str(WRAP), "true"], env=e, check=True, capture_output=True)
    t = tmp_path / "t.tcl"
    t.write_text("set ::n 0\nnamespace eval utl { proc info {args} {} }\n"
                 "proc check_placement {args} { if {![llength $args]} { error DPL-0033 } }\n"
                 "proc log_cmd {c args} { if {$c eq \"detailed_placement\"} { puts CALL } }\n"
                 + (s / "detail_place.tcl").read_text() + "do_dpl\n")
    out = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.splitlines()
    got = [x for x in out if x == "CALL" or x.startswith("OT_DPL_LEGALIZE")]
    assert got == ["OT_DPL_LEGALIZE begin", "CALL", "OT_DPL_LEGALIZE end"] * 2
