"""tap_link_final.tcl / link_delay.tcl (QC-REBUILD-B 12-25): short register links on one tap, a stop on what is left, one delay cell per
very short link.  The netlist tests need docker + openroad/orfs:asap7lock.  python3 -m pytest -q tools/die_plan/test_tap_link_final.py"""
import ast
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FF = "DFFHQNx1_ASAP7_75t_R"


def exports(t):
    """tap_link_exports out of gen_phys.py without importing the generator."""
    tree = ast.parse((HERE / "gen_phys.py").read_text())
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "tap_link_exports")
    ns = {}
    exec(compile(ast.Module([fn], []), "gen_phys", "exec"), ns)
    return ns["tap_link_exports"](t)


def test_exports_default_off():
    assert exports({}) == [] and exports({"clock": {"tap_pair_affinity": {}}}) == []


def test_exports_on():
    got = exports({"clock": {"tap_link_final": {"radius_um": 400, "max_links": 20}, "link_delay": {}}})
    assert got == ["export OT_TAP_LINK_FINAL = 1", "export OT_TAP_LINK_RADIUS_UM = 400", "export OT_TAP_LINK_MAX = 20",
                   "export OT_LINK_DELAY = 1"]


@pytest.mark.parametrize("bad", [{"tap_link_final": True}, {"tap_link_final": {"cap": 1}}, {"link_delay": {"um": True}}])
def test_exports_reject(bad):
    with pytest.raises(ValueError):
        exports({"clock": bad})


def test_shipped_and_hooked_last():
    g, c = (HERE / "gen_phys.py").read_text(), (HERE / "clock_taps.tcl").read_text()
    assert '"tap_link_final.tcl", "link_delay.tcl"' in g and "cfg += tap_link_exports(t)" in g
    i = [c.index(s) for s in ("tap_relay_cohort.tcl]", "tap_link_final.tcl]", "link_delay.tcl]", "# every tap that got NO sink")]
    assert i == sorted(i)


# r -> INV -> RESETN of g 10 um apart (a reset link gets its cell too); a -> b 10 um apart on two taps, b -> INV -> c on one tap, far -> f2 300 um apart (never a short link)
NET = f"""module t(input wire clk_a, input wire clk_b, input wire d);
  wire qa, qb, nb, qc, qf, qr, nr;
  {FF} a (.CLK(clk_a), .D(d), .QN(qa));
  {FF} b (.CLK(clk_b), .D(qa), .QN(qb));
  INVx2_ASAP7_75t_R i (.A(qb), .Y(nb));
  {FF} c (.CLK(clk_b), .D(nb), .QN(qc));
  {FF} f (.CLK(clk_b), .D(qc), .QN(qf));
  {FF} f2 (.CLK(clk_a), .D(qf), .QN());
  {FF} r (.CLK(clk_a), .D(d), .QN(qr));
  INVx2_ASAP7_75t_R ir (.A(qr), .Y(nr));
  DFFASRHQNx1_ASAP7_75t_R g (.CLK(clk_a), .D(d), .QN(), .RESETN(nr), .SETN(d));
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
foreach {n x} {a 10 b 20 i 25 c 30 f 330 f2 630 r 500 ir 505 g 510} { set i [$blk findInst $n]; $i setLocation [expr {$x*$u}] [expr {100*$u}]; $i setPlacementStatus PLACED }
set ct_taps [list [list clk_a [$blk findNet clk_a] [expr {10*$u}] [expr {100*$u}]] [list clk_b [$blk findNet clk_b] [expr {30*$u}] [expr {100*$u}]]]
if {[catch {source /w/tap_link_final.tcl; source /w/link_delay.tcl} e]} { puts "STOP $e" }
foreach i [$blk getInsts] {
  set d {}; set c {}
  foreach it [$i getITerms] {
    set p [[$it getMTerm] getName]
    if {$p in {D A RESETN}} { foreach o [[$it getNet] getITerms] { if {[$o isOutputSignal]} { set d [[$o getInst] getName] } } }
    if {$p eq "RESETN"} { set c "reset" }
    if {$p eq "CLK" && $c ne "reset"} { set c [[$it getNet] getName] }
  }
  puts "CHK [$i getName] <- $d $c"
}
"""


def replay(env, a="a"):
    if not shutil.which("docker"):
        pytest.skip("no docker")
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "t.v").write_text(NET.replace(" a (", f" \\{a} ("))
        (Path(d) / "t.tcl").write_text(TCL.replace("{a 10 b", f"{{{a} 10 b"))
        for f in ("tap_link_final.tcl", "link_delay.tcl", "tap_pair_plan.tcl"):
            shutil.copy(HERE / f, d)
        cmd = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /w/t.tcl; chmod -R a+rwX /w"
        r = subprocess.run(["docker", "run", "--rm", "--memory=4g", "--memory-swap=4g", *sum((["-e", f"{k}={v}"] for k, v in env.items()), []),
                            "-v", f"{d}:/w", "openroad/orfs:asap7lock", "bash", "-lc", cmd], capture_output=True, text=True, timeout=600)
        if r.returncode and "Unable to find image" in r.stderr:
            pytest.skip("image missing")
        return r.stdout, dict(ln[4:].split(" <- ") for ln in r.stdout.splitlines() if ln.startswith("CHK "))


def test_link_moves_to_one_tap_and_gets_cells():
    out, chk = replay({})
    assert "across taps 1 -> 0" in out and "OT_LINK_DELAY cells 3 " in out, out[-3000:]
    assert chk["a"].split()[-1] == chk["b"].split()[-1] == chk["c"].split()[-1], chk
    assert chk["b"].startswith("ot_linkhb_") and chk["c"].startswith("ot_linkhb_"), chk
    assert chk["g"].startswith("ot_linkhb_"), chk
    assert chk["f"].startswith("c ") and chk["f2"] == "f clk_a", chk        # 300 um links: no cell, no move


def test_stop_when_links_stay_across_taps():
    out, chk = replay({"OT_TAP_LINK_RADIUS_UM": 1, "OT_TAP_LINK_MAX": 0})        # no tap within reach: nothing can move
    assert "STOP OT_TAP_LINK 1 short register links across taps, limit 0" in out, out[-3000:]
    assert chk["b"] == "a clk_b", chk


def test_reset_registers_stay():
    out, chk = replay({}, a="u_rsync_t3.a")        # a register of a tap's reset synchronizer never changes its tap
    assert "fixed 1 links 2 " in out and "clock pins moved 0" in out, out[-3000:]
    assert chk["u_rsync_t3.a"].split()[-1] == "clk_a" and chk["b"].split()[-1] == "clk_b", chk


def test_tap_load_cap():
    """clk_a holds 4 clock pins, clk_b 3: a move is possible with a cap of 4, not with 3"""
    out, chk = replay({"OT_TAP_LINK_CAP": 3, "OT_TAP_LINK_GROUP": 3, "OT_TAP_LINK_MAX": 0})
    assert "STOP OT_TAP_LINK 1 short register links across taps, limit 0" in out and "clock pins moved 0" in out, out[-3000:]
    out, chk = replay({"OT_TAP_LINK_CAP": 4, "OT_TAP_LINK_GROUP": 3, "OT_TAP_LINK_MAX": 0})
    assert "across taps 1 -> 0" in out and "biggest tap 4," in out, out[-3000:]


@pytest.mark.parametrize("env", ["OT_TAP_CHAIN_AFFINITY", "OT_TAP_RELAY_COHORT", "OT_PINREG_TAPS"])
def test_refused_with_group_owning_passes(env):
    out, chk = replay({env: "1"})
    assert f"STOP OT_TAP_LINK cannot run together with {env}" in out and chk["a"].endswith("clk_a"), out[-3000:]
