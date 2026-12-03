"""unfold_pre_resize.tcl on a real OpenROAD database (asap7 platform of the ORFS image).

Four chains of four buffers: folded (must go, sink reconnected to the driver net), straight (kept), folded with one
dont-touch buffer (kept), folded into a top-level port (kept).  Failing control: with the excess limit raised above the
fold the same check fails, so the check is not vacuous.
"""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
IMAGE = "openroad/orfs:asap7lock"


def _have_image():
    return bool(shutil.which("docker")) and subprocess.run(
        ["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0


pytestmark = pytest.mark.skipif(not _have_image(), reason="ORFS image not on this host")

VERILOG = """module top(input clk, input a, input c, output y0, output y1, output y2, output y3);
  wire q0, q1, q2, q3, g3;
  wire [3:0] n0, n1, n2, n3;
  DFFHQNx1_ASAP7_75t_R f0(.CLK(clk), .D(a), .QN(q0));
  DFFHQNx1_ASAP7_75t_R f1(.CLK(clk), .D(a), .QN(q1));
  DFFHQNx1_ASAP7_75t_R f2(.CLK(clk), .D(a), .QN(q2));
  DFFHQNx1_ASAP7_75t_R f3(.CLK(clk), .D(a), .QN(q3));
""" + "".join(
    f"  BUFx2_ASAP7_75t_R b{c}_{i}(.A({'q%d' % c if i == 0 else 'n%d[%d]' % (c, i - 1)}), "
    f".Y({'y3' if (c, i) == (3, 3) else 'n%d[%d]' % (c, i)}));\n" for c in range(4) for i in range(4)
) + """  AND2x2_ASAP7_75t_R s0(.A(n0[3]), .B(c), .Y(y0));
  AND2x2_ASAP7_75t_R s1(.A(n1[3]), .B(c), .Y(y1));
  AND2x2_ASAP7_75t_R s2(.A(n2[3]), .B(c), .Y(y2));
endmodule
"""

TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7
read_lef [lindex [glob $P/lef/asap7_tech_1x_*.lef] 0]
read_lef [lindex [glob $P/lef/asap7sc7p5t_*_R_1x_*.lef] 0]
foreach g {INVBUF SIMPLE SEQ} {read_liberty [lindex [glob $P/lib/NLDM/asap7sc7p5t_${g}_RVT_TT_nldm_*.lib*] 0]}
read_verilog /t/top.v
link_design top
set blk [ord::get_db_block]
proc put {n x y} { set i [[ord::get_db_block] findInst $n]; $i setLocation [expr {int($x*1000)}] [expr {int($y*1000)}]; $i setPlacementStatus PLACED }
foreach c {0 1 2 3} {
  set y [expr {10 + 20*$c}]
  put f$c 10 $y
  if {$c < 3} {put s$c 60 $y}
  set xs [expr {$c == 1 ? {18 28 38 48} : {400 800 800 400}}]
  set i 0; foreach x $xs {put b${c}_$i $x $y; incr i}
}
set_dont_touch b2_2
source /t/unfold_pre_resize.tcl
foreach c {0 1 2 3} {
  set k 0; for {set i 0} {$i < 4} {incr i} {if {[$blk findInst b${c}_$i] ne "NULL"} {incr k}}
  puts "LEFT $c $k"
}
puts "SINK0 [[[[$blk findInst s0] findITerm A] getNet] getName] DRV0 [[[[$blk findInst f0] findITerm QN] getNet] getName]"
"""


def run(limit=None):
    with tempfile.TemporaryDirectory() as d:
        t = Path(d)
        os.chmod(t, 0o755)
        shutil.copy(HERE / "unfold_pre_resize.tcl", t)
        (t / "top.v").write_text(VERILOG)
        (t / "t.tcl").write_text(TCL)
        env = ["-e", f"OT_UNFOLD_EXCESS_UM={limit}"] if limit is not None else []
        r = subprocess.run(["docker", "run", "--rm", "--network", "none", *env, "-v", f"{t}:/t:ro", IMAGE,
                            "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-exit", "/t/t.tcl"],
                           capture_output=True, text=True, timeout=600)
        assert r.returncode == 0 and "\nError" not in r.stdout, r.stdout[-3000:] + r.stderr[-1000:]
        return r.stdout


def check(out):
    left = {int(l.split()[1]): int(l.split()[2]) for l in out.splitlines() if l.startswith("LEFT ")}
    assert left == {0: 0, 1: 4, 2: 4, 3: 4}, left
    sink = next(l for l in out.splitlines() if l.startswith("SINK0 ")).split()
    assert sink[1] == sink[3], sink
    assert "OT_UNFOLD chains 1 " in out


def test_only_the_free_folded_chain_is_removed_and_reconnected():
    check(run())


def test_failing_control_limit_above_the_fold():
    out = run(limit=100000)
    with pytest.raises(AssertionError):
        check(out)
