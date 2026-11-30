"""reset_chain_hold.tcl (S81-R0HOP 11-30): one tap per reset copy chain and one HB4 delay cell per stage hop.
Needs docker + openroad/orfs:asap7lock for the netlist test.  python3 -m pytest -q tools/die_plan/test_reset_chain_hold.py"""
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


def test_hook_default_on_with_chain_spread_and_shipped():
    c = (HERE / "clock_taps.tcl").read_text()
    assert "reset_chain_hold.tcl" in c and "OT_RESET_CHAIN_SPREAD" in c and 'OT_RESET_CHAIN_HOLD) eq "0"' in c
    assert '"reset_chain_hold.tcl"' in (HERE / "gen_phys.py").read_text()


FF = "DFFHQNx1_ASAP7_75t_R"
NET = f"""module t(input wire clk_a, input wire clk_b, input wire d);
  wire c, s0, s1, q;
  {FF} common (.CLK(clk_a), .D(d), .QN(c));
  {FF} \\u_d14_u_cf_rs_r4_s0/q$_DFF_P_ (.CLK(clk_a), .D(c), .QN(s0));
  {FF} \\u_d14_u_cf_rs_r4_s1/q$_DFF_P_ (.CLK(clk_b), .D(s0), .QN(s1));
  {FF} \\u_d14_u_cf_rs_r4/q$_DFF_P_ (.CLK(clk_b), .D(s1), .QN(q));
  {FF} other (.CLK(clk_a), .D(q), .QN());
endmodule
"""
TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
read_verilog /w/t.v
link_design t
initialize_floorplan -die_area "0 0 800 800" -core_area "5 5 795 795" -site asap7sc7p5t
set blk [ord::get_db_block]
set u [[ord::get_db_tech] getDbUnitsPerMicron]
set y 10
foreach i [$blk getInsts] { $i setLocation [expr {10 * $u}] [expr {$y * $u}]; $i setPlacementStatus PLACED; incr y 60 }
set ct_taps [list [list ta [$blk findNet clk_a] 0 0] [list tb [$blk findNet clk_b] 0 0]]
source /w/reset_chain_hold.tcl
foreach i [$blk getInsts] {
  set d {}; set c {}
  foreach it [$i getITerms] {
    set p [[$it getMTerm] getName]
    if {$p in {D A}} { foreach o [[$it getNet] getITerms] { if {[$o isOutputSignal]} { set d [[$o getInst] getName] } } }
    if {$p eq "CLK"} { set c [[$it getNet] getName] }
  }
  puts "CHK [string map {\\ {}} [$i getName]] <- [string map {\\ {}} $d] $c"
}
"""


def test_chain_gets_delay_cells_and_one_tap():
    if not shutil.which("docker"):
        pytest.skip("no docker")
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "t.v").write_text(NET)
        (Path(d) / "t.tcl").write_text(TCL)
        shutil.copy(HERE / "reset_chain_hold.tcl", d)
        cmd = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /w/t.tcl; chmod -R a+rwX /w"
        r = subprocess.run(["docker", "run", "--rm", "--memory=4g", "--memory-swap=4g", "-v", f"{d}:/w",
                            "openroad/orfs:asap7lock", "bash", "-lc", cmd], capture_output=True, text=True, timeout=600)
        if r.returncode and "Unable to find image" in r.stderr:
            pytest.skip("image missing")
        out = r.stdout
        assert "OT_RESET_CHAIN_HOLD chains 1 delay_cells 2 clock_pins_moved_to_last_stage_tap 1" in out, out[-3000:]
        chk = dict(l[4:].split(" <- ") for l in out.splitlines() if l.startswith("CHK "))
        assert chk["u_d14_u_cf_rs_r4_s1/q$_DFF_P_"].startswith("ot_rschain_hb_0 ") , chk
        assert chk["u_d14_u_cf_rs_r4/q$_DFF_P_"].startswith("ot_rschain_hb_1 "), chk
        assert chk["ot_rschain_hb_0"].startswith("u_d14_u_cf_rs_r4_s0/q$_DFF_P_"), chk
        assert chk["u_d14_u_cf_rs_r4_s0/q$_DFF_P_"] == "common clk_b", chk      # moved to the last stage's tap
        assert chk["common"].endswith("clk_a"), chk
