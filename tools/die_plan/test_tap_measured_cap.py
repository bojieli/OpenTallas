"""Run the live tap pass with a small Tcl db interface and controlled arrival statistics."""
import os
import re
from pathlib import Path
import shutil
import subprocess
import pytest


TEXT = Path(__file__).with_name("tap_balance.tcl").read_text()
SRC = (TEXT[TEXT.index("proc tb_line "):TEXT.index("proc tb_hang ")]
       + TEXT[TEXT.index("set tb_guard [expr"):TEXT.index("for {set it 0} {$it < $tb_iters}")])
BASE = r"""
set tb_blk blk
set tb_master buf
set tb_taken 0
set tb_target 450
set tb_tol 10
set tb_win 20
set tb_bnd 450
set tb_conv 0
set tb_raise 0
set tb_prev {}
set tb_slowest 0
set tb_tag ""
set tb_grt 0
set tb_added 0
set tb_cdirect 0
set tb_clat {}
set pins {f1/CLK f2/CLK}
set design demo
set values {104 95 109 2 bt}
proc tb_measure {} {dict create clk_t82 $::values}
proc tb_sinks {net} {return $::pins}
proc blk {op args} {if {$op eq "getName"} {return $::design}; return NULL}
proc bt {op} {if {$op eq "getNet"} {return root}; return box}
proc box {op} {return 100}
proc buf {op} {return 1}
proc root {op} {return {}}
proc tb_begin {} {}
proc tb_end {todo} {}
proc tb_seed_side args {return {10 20}}
namespace eval odb {}
proc odb::dbNet_create {blk name} {proc ::$name {args} {}; return $name}
proc odb::dbInst_create {blk master name} {proc ::$name {args} {}; return $name}
set sig [tb_cap_source clk_t82 $values]
set row "clk_t82:${sig}:104:95:109:2:450:20:513:15:11"
set ::env(OT_TAP_MEASURED_CAP) $row
"""


def run(change="", tail="tb_tap_pass 0", fail=False):
    if not shutil.which("tclsh"):
        pytest.skip("requires Tcl")
    script = SRC + BASE + change + "\n" + tail + '\nputs "FINAL $tb_added"\n'
    result = subprocess.run(["tclsh"], input=script, text=True, capture_output=True)
    if fail:
        assert "OT_TAP_MEASURED_CAP" in result.stderr and "FINAL 0" in result.stdout, result
    else:
        assert not result.stderr, result.stderr
    return result.stdout


def test_cumulative_across_passes():
    assert "FINAL 11" in run(tail="tb_tap_pass 0; tb_tap_pass 1")
    assert "FINAL 14" in run("unset ::env(OT_TAP_MEASURED_CAP)")
    assert "FINAL 14" in run("set tb_grt 1; set tb_tag p")
    assert "FINAL 11" in run("set pins {f2/CLK f1/CLK}")
    assert "FINAL 6" in run("dict set tb_ncap clk_t82 3", "tb_tap_pass 0; tb_tap_pass 1")


@pytest.mark.parametrize("change", [
    "set design other", "set pins {x/CLK f2/CLK}", "set pins {f1/CLK f1/CLK}",
    "set pins {f1/CLK}", "dict set tb_clat f1/CLK 180", "set tb_win 21", "set tb_target 455",
    "set tb_conv 1", "set tb_guard 0", 'set tb_tag g', 'set values {105 95 109 2 bt}',
    'set ::env(OT_TAP_MEASURED_CAP) "$row,$row"', 'set ::env(OT_TAP_MEASURED_CAP) ""',
    *[f"set ::env(OT_TAP_MEASURED_CAP) [string map {{{a} {b}}} $row]"
      for a,b in [("513", "470"),("513", "417"),(":11", ":15"),(":11", ":0"),
                  (":11", ":01"),(":11", ":-2"),("clk_t82", "clk_c82")]],
])
def test_reject_stale_mixed_or_unsafe_before_edit(change):
    run(change, fail=True)


def test_generation(monkeypatch):
    from test_tapbal_grt import _cfg, gen_phys
    knob = "OT_TAP_MEASURED_CAP"
    monkeypatch.delenv(knob, raising=False)
    assert knob not in _cfg(monkeypatch, env="1")
    row = f"clk_t82:{'a' * 64}:104:95:109:426:450:20:513:15:11"
    monkeypatch.setenv(knob, row)
    assert f"export {knob} = {row}" in _cfg(monkeypatch, env="1")
    assert gen_phys.kit_effective_env()[knob] == row


@pytest.mark.skipif(not os.environ.get("OT_TEST_ORFS_IMAGE"), reason="requires ORFS ASAP7 image")
def test_native_tap(tmp_path):
    """Reload the shared three-leaf fixture and time the unmodified siblings and edited trunk."""
    from test_tap_grt_leaf import BUILD, NETLIST, MEASURE
    (tmp_path / "probe.v").write_text(NETLIST.replace("clk", "clk_t82"))
    (tmp_path / "build.tcl").write_text(BUILD)
    script = MEASURE[:MEASURE.index('set tb_grt')] + SRC
    script += TEXT[TEXT.index("proc tb_is_buf "):TEXT.index("proc tb_rise ")]
    script += BASE[:BASE.index('set pins')] + r"""
set tb_blk [ord::get_db_block]
set tb_master [[ord::get_db] findMaster BUFx4_ASAP7_75t_R]
proc tb_begin {} {}
proc tb_end {todo} {}
proc tb_seed_side args {return {1000 5000}}
set bt [$tb_blk findBTerm clk_t82]
set values [list 353 348 361 3 $bt]
proc tb_measure {} {dict create clk_t82 $::values}
set sig [tb_cap_source clk_t82 $values]
if {$::env(ENABLED)} {set ::env(OT_TAP_MEASURED_CAP) "clk_t82:${sig}:353:348:361:3:450:20:505:4:2"}
tb_tap_pass 0
if {$tb_added != ($::env(ENABLED)?2:4)} {error "stage count"}
if {$sig ne [tb_cap_source clk_t82 $values]} {error "changed sibling"}
""" + MEASURE[MEASURE.index("create_clock"):].replace("ports clk", "ports clk_t82")
    (tmp_path / "native.tcl").write_text(script)
    cmd = """
set -eu
or=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
"$or" -threads 1 -exit -no_init -no_splash build.tcl
for CORNER in TT FF; do for ENABLED in 0 1; do
  export CORNER ENABLED
  "$or" -threads 1 -exit -no_init -no_splash native.tcl > "$CORNER$ENABLED.log" 2>&1 ||
    { cat "$CORNER$ENABLED.log"; exit 1; }
done; done
"""
    subprocess.run(["docker", "run", "--rm", "--pull=never", "--network=none", "--cpus=1",
                    "--memory=1g", "--memory-swap=1g", "--user", f"{os.getuid()}:{os.getgid()}",
                    "-v", f"{tmp_path}:/test", "-w", "/test", os.environ["OT_TEST_ORFS_IMAGE"],
                    "bash", "-c", cmd], check=True)
    for corner in ("TT", "FF"):
        for enabled in (0, 1):
            log = (tmp_path / f"{corner}{enabled}.log").read_text()
            slacks = re.findall(r"([-\d.]+)\s+slack \(MET\)", log)
            assert len(slacks) == 4 and min(map(float, slacks)) > 0
            assert log.count("Path Type: min") == log.count("Path Type: max") == 2


def test_guard_undo_restores_budget():
    assert 'FINAL 10' in run(tail="""
proc tb_undo {n c} {incr ::tb_added -[llength [lindex $c 2]]}
tb_tap_pass 0
tb_bound_guard [dict create clk_t82 {450 435 480 2 bt}]
if {$tb_used ne "clk_t82 0"} {error "stale budget"}
tb_tap_pass 1
""")


def test_signature_is_bound_to_port_geometry_and_name():
    run("proc box {op} {return 101}", fail=True)
