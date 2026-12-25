"""s81_t16_rrl_ck_pad.tcl on a real OpenROAD database: six reset-relay state flops get 7/6/6/4/3/3 capture-clock
buffers in series from their original clock net (29 in all, dont-touch), data pins unchanged, a second source adds
nothing, the stock pre-GRT hook is sourced.  Failing control: a database missing one flop stops with an error.
"""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
IMAGE = "openroad/orfs:asap7lock"
PADS = {80: 7, 73: 6, 103: 6, 253: 4, 32: 3, 110: 3}


def _have_image():
    return bool(shutil.which("docker")) and subprocess.run(
        ["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0


pytestmark = pytest.mark.skipif(not _have_image(), reason="ORFS image not on this host")

TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef [lindex [glob $P/lef/asap7_tech_1x_*.lef] 0]
read_lef [lindex [glob $P/lef/asap7sc7p5t_*_R_1x_*.lef] 0]
foreach g {INVBUF SIMPLE SEQ} {read_liberty [lindex [glob $P/lib/NLDM/asap7sc7p5t_${g}_RVT_TT_nldm_*.lib*] 0]}
read_verilog /t/top.v
link_design top
initialize_floorplan -die_area {0 0 40 40} -core_area {0 0 40 40} -site asap7sc7p5t
add_global_connection -net VDD -pin_pattern {^VDD$} -power
add_global_connection -net VSS -pin_pattern {^VSS$} -ground
set blk [ord::get_db_block]
set master [[ord::get_db] findMaster DFFHQNx1_ASAP7_75t_R]
set clk [$blk findNet clk]
set n 0
foreach id $::env(IDS) {
  set i [odb::dbInst_create $blk $master "u_bound.u_rrl_${id}/state\$_DFF_P_"]
  $i setLocation [expr {2000 + 5000*$n}] [expr {2160 + 5400*$n}]
  $i setPlacementStatus PLACED
  [$i findITerm CLK] connect $clk
  [$i findITerm D] connect [$blk findNet a]
  incr n
}
source /t/s81_t16_rrl_ck_pad.tcl
source /t/s81_t16_rrl_ck_pad.tcl
foreach id $::env(IDS) {
  set i [$blk findInst "u_bound.u_rrl_${id}/state\$_DFF_P_"]
  set net [[$i findITerm CLK] getNet]
  set k 0; set dt 1
  while {[$net getName] ne "clk"} {
    set d ""
    foreach t [$net getITerms] {if {[$t isOutputSignal]} {set d [$t getInst]}}
    if {![$d isDoNotTouch] || [llength [$net getITerms]] != 2} {set dt 0}
    set net [[$d findITerm A] getNet]
    incr k
  }
  puts "CHAIN $id $k $dt [[[$i findITerm D] getNet] getName]"
}
set added 0
foreach i [$blk getInsts] {if {[string match reset_local_pad_* [$i getName]]} {incr added}}
puts "ADDED $added"
"""


def run(ids):
    with tempfile.TemporaryDirectory() as d:
        t = Path(d)
        os.chmod(t, 0o755)
        shutil.copy(HERE / "s81_t16_rrl_ck_pad.tcl", t)
        (t / "grt_pre_nonport.tcl").write_text("puts STUB_PRE_SOURCED\n")
        (t / "top.v").write_text("module top(input clk, input a);\nendmodule\n")
        (t / "t.tcl").write_text(TCL)
        return subprocess.run(["docker", "run", "--rm", "--network", "none", "-e", "IDS=" + " ".join(map(str, ids)),
                               "-v", f"{t}:/t:ro", IMAGE, "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad",
                               "-no_init", "-exit", "/t/t.tcl"], capture_output=True, text=True, timeout=600)


def test_pads_in_series_once_and_stock_hook_sourced():
    r = run(PADS)
    out = r.stdout
    assert r.returncode == 0, out[-3000:] + r.stderr[-1000:]
    chains = {int(l.split()[1]): l.split()[2:] for l in out.splitlines() if l.startswith("CHAIN ")}
    assert chains == {i: [str(n), "1", "a"] for i, n in PADS.items()}, chains
    assert "ADDED 29" in out and "OT_RRL_CK_PAD added 29" in out and "OT_RRL_CK_PAD added 0" in out
    assert out.count("STUB_PRE_SOURCED") == 2


def test_failing_control_missing_flop_is_an_error():
    r = run([i for i in PADS if i != 253])
    assert r.returncode != 0 or "OT_RRL_CK_PAD: missing" in r.stdout + r.stderr
    assert "OT_RRL_CK_PAD: missing u_bound.u_rrl_253" in r.stdout + r.stderr
    assert "ADDED 29" not in r.stdout
