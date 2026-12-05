"""kv_relay_insert.tcl (KV-PC-HUB 12-05): blanket relay per <= L um on registered long links.
src flop (FIRM 100,100) -> BUF -> INV -> BUF (single fanout repeaters, parked on the way) -> sink flop (FIRM 1300,1000): d = 2100 um,
L = 405  =>  n = 5 relay flops on the straight line at j*d/6; the old repeaters left without a load are pruned; the odd inverter count makes the last relay
an inverting flop (QN); a second sink on the shared stem (snk3) keeps rp1; a second link whose distance is <= L is left alone; a multi-fanout repeater root is not removed.
Needs docker + openroad/orfs:asap7lock (skipped otherwise).   python3 -m pytest -q tools/die_plan/test_kv_relay_insert.py"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FF, BUF, INV = "DFFHQNx1_ASAP7_75t_R", "BUFx2_ASAP7_75t_R", "INVx1_ASAP7_75t_R"

NETLIST = f"""module t(input wire clk, input wire a, output wire y);
  wire s, b1, i1, b2, s2, b3, t2;
  {FF} src (.CLK(clk), .D(a), .QN(s));
  {BUF} rp1 (.A(s), .Y(b1));
  {INV} rp2 (.A(b1), .Y(i1));
  {BUF} rp3 (.A(i1), .Y(b2));
  {FF} snk (.CLK(clk), .D(b2), .QN(y));
  {FF} src2 (.CLK(clk), .D(a), .QN(s2));
  {FF} snk2 (.CLK(clk), .D(s2), .QN());
  {FF} snk3 (.CLK(clk), .D(b1), .QN());
endmodule
"""

TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
read_verilog /w/t.v
link_design t
initialize_floorplan -die_area "0 0 1500 1200" -core_area "5 5 1495 1195" -site asap7sc7p5t
set blk [ord::get_db_block]
set u [$blk getDbUnitsPerMicron]
proc at {n x y st} { global blk u; set i [$blk findInst $n]; $i setLocation [expr {$x*$u}] [expr {$y*$u}]; $i setPlacementStatus $st }
at src 100 100 FIRM; at snk 1300 1000 FIRM; at rp1 150 150 PLACED; at rp2 600 500 PLACED; at rp3 1000 800 PLACED
at snk3 160 160 FIRM; at src2 100 1000 FIRM; at snk2 300 1000 FIRM
source /w/kv_relay_insert.tcl
lassign [ot_kvr_insert $blk 405 all {^src} 60] nl nr
puts "RES links $nl relays $nr"
foreach i [$blk getInsts] {
  set n [$i getName]
  if {[string match kvr_* $n]} {
    set b [$i getBBox]
    puts "REL $n [expr {[$b xMin]/double($u)}] [expr {[$b yMin]/double($u)}] [[$i getMaster] getName]"
  }
  if {[string match rp* $n]} { puts "LEFT $n" }
}
# connectivity: walk back from snk/D to src through relays only
set it [[$blk findInst snk] findITerm D]
set path {}
while {1} {
  set net [$it getNet]; set drv ""
  foreach x [$net getITerms] { if {[$x isOutputSignal]} { set drv $x } }
  set inst [$drv getInst]; lappend path [$inst getName]
  if {[$inst getName] eq "src"} break
  set it [$inst findITerm D]
}
puts "WALK [join $path { }]"
"""


def test_blanket_relay_chain():
    if not shutil.which("docker"):
        pytest.skip("no docker")
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "t.v").write_text(NETLIST)
        (Path(d) / "t.tcl").write_text(TCL)
        shutil.copy(HERE / "kv_relay_insert.tcl", d)
        cmd = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /w/t.tcl; chmod -R a+rwX /w"
        r = subprocess.run(["docker", "run", "--rm", "--memory=4g", "--memory-swap=4g", "-v", f"{d}:/w",
                            "openroad/orfs:asap7lock", "bash", "-lc", cmd], capture_output=True, text=True, timeout=600)
        if r.returncode and "Unable to find image" in r.stderr:
            pytest.skip("image missing")
        out = r.stdout
        assert "RES links 1 relays 5" in out, out[-3000:]
        assert re.findall(r"LEFT (\S+)", out) == ["rp1"], "unloaded repeaters pruned, the shared stem kept"
        rel = re.findall(r"REL (\S+) ([0-9.]+) ([0-9.]+) (\S+)", out)
        assert len(rel) == 5
        for name, x, y, m in rel:
            j = int(re.search(r"_r(\d+)$", name).group(1))
            ex, ey = 100 + 1200 * j / 6, 100 + 900 * j / 6
            assert abs(float(x) - ex) < 5 and abs(float(y) - ey) < 5, (name, x, y)
            assert (m == FF) == (j == 5), (name, m)          # odd inverter count: only the last relay inverts
        assert re.search(r"WALK (kvr\S+ ){5}src", out), out[-1500:]
