"""PIN-ENTRY-RECOUNT 12-25: the delay buffers of a reset / START entry are still in the path after hold repair and after detailed route."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402
import pin_entry_delay as D  # noqa: E402

N = 5
PLAN = dict(reset=dict(pin_entry_delay=dict(cell=D.CELL, reset=N, start=0)))
CFG = "export POST_CTS_TCL = /work/cts_post.tcl\n"


def test_hooks_run_after_the_kits_own_and_no_key_writes_nothing(tmp_path):
    (tmp_path / "config.mk").write_text(CFG)
    assert D.install_recount(tmp_path, "t", dict(reset={}), G._last_hook) == [] and [p.name for p in tmp_path.iterdir()] == ["config.mk"]
    t = dict(reset=dict(pin_entry_delay=dict(cell=D.CELL, reset=N, start=7)))
    D.install_recount(tmp_path, "t", t, G._last_hook)
    cfg = (tmp_path / "config.mk").read_text().splitlines()
    for var, f, when in D.RECOUNT_HOOKS:
        assert G._last_hook(cfg, var) == "/work/" + f
        body = (tmp_path / f).read_text()
        assert f"ot_pin_entry_recount u_rst_in {N} {{{when}}}" in body and f"ot_pin_entry_recount u_run_in 7 {{{when}}}" in body
    assert (tmp_path / "pin_entry_recount_cts.tcl").read_text().index("source /work/cts_post.tcl") < (tmp_path / "pin_entry_recount_cts.tcl").read_text().index("ot_pin_entry_recount")


def test_the_generator_calls_it_after_the_other_hooks():
    s = (HERE / "gen_phys.py").read_text()
    assert s.index("pin_entry_delay.install_recount(kd, tn, t, _last_hook)") > s.index("    install_pad_keepout(kd, tn, t)")


VLOG = "module top(input wire clk, input wire rst, output wire y);\n  ot_dp_rrelay_delay u_rst_in (.clk(clk), .d(rst), .q(y));\nendmodule\n" \
       "module ot_dp_rrelay_delay(input wire clk, input wire d, output wire q);\n  wire " + ", ".join(f"p{k}" for k in range(N + 1)) + ";\n  assign p0 = d;\n" + \
       "".join(f"  BUFx4_ASAP7_75t_R \\g_delay[{k}].u_delay (.A({'d' if k == 0 else f'p{k}'}), .Y(p{k + 1}));\n" for k in range(N)) + \
       f"  DFFHQNx1_ASAP7_75t_R q_r (.CLK(clk), .D(p{N}), .QN(q));\nendmodule\n"
TCL = r"""
set P /OpenROAD-flow-scripts/flow/platforms/asap7
foreach l {asap7_tech_1x_201209.lef asap7sc7p5t_28_R_1x_220121a.lef} { read_lef $P/lef/$l }
foreach l [glob $P/lib/NLDM/*INVBUF_RVT_TT*.lib* $P/lib/NLDM/*SEQ_RVT_TT*.lib*] { read_liberty $l }
read_verilog /work/t.v
link_design top @HIER@
set blk [ord::get_db_block]
proc ff {k} { global blk; foreach i [$blk getInsts] { if {[string match "*g_delay*$k*u_delay" [$i getName]]} { return $i } } }
source /work/pin_entry_recount.tcl
@BREAK@
if {[catch {ot_pin_entry_recount u_rst_in 5 {after test}} e]} { puts "CAUGHT $e" }
exit
"""
BREAKS = {
    "untouched": ("", "all 5 delay buffers in the path, 0 added between them"),
    "one removed": ("set i [ff 2]; set a [[$i findITerm A] getNet]; set y [[$i findITerm Y] getNet]; foreach t [$y getITerms] { if {[$t getIoType] eq {INPUT}} { $t disconnect; $t connect $a } }; odb::dbInst_destroy $i",
                    "4 of 5 delay buffers are left"),
    # still in the database, no longer in the path: a count of the names alone would pass
    "bypassed": ("set a [[[ff 2] findITerm A] getNet]; set t [[ff 3] findITerm A]; $t disconnect; $t connect $a", "stage 1 stands where stage 2 belongs"),
    "resized": ("[ff 3] swapMaster [[ord::get_db] findMaster BUFx12f_ASAP7_75t_R]", "stage 3 is now BUFx12f_ASAP7_75t_R"),
    "buffer added": ("set t [[ff 3] findITerm A]; set o [$t getNet]; set n [odb::dbNet_create $blk nn]; set b [odb::dbInst_create $blk [[ord::get_db] findMaster HB1xp67_ASAP7_75t_R] hold1]; "
                     "[$b findITerm A] connect $o; [$b findITerm Y] connect $n; $t disconnect; $t connect $n", "all 5 delay buffers in the path, 1 added between them"),
    "path cut": ("[[ff 3] findITerm A] disconnect", "stage 2 is not in the path"),
    "inverter pair": ("set t [[ff 3] findITerm A]; set o [$t getNet]; set n [odb::dbNet_create $blk nn]; set b [odb::dbInst_create $blk [[ord::get_db] findMaster INVx1_ASAP7_75t_R] inv1]; "
                      "[$b findITerm A] connect $o; [$b findITerm Y] connect $n; $t disconnect; $t connect $n", "stage 2 is not in the path to the register (inv1 INVx1_ASAP7_75t_R)"),
}


@pytest.mark.skipif(shutil.which("docker") is None, reason="needs the OpenROAD image")
@pytest.mark.parametrize("hier", ["", "-hier"])
@pytest.mark.parametrize("name", list(BREAKS))
def test_the_chain_is_read_from_the_nets(tmp_path, name, hier):
    brk, want = BREAKS[name]
    (tmp_path / "t.v").write_text(VLOG)
    (tmp_path / "pin_entry_recount.tcl").write_text(D.RECOUNT_TCL)
    (tmp_path / "r.tcl").write_text(TCL.replace("@BREAK@", brk).replace("@HIER@", hier))
    r = subprocess.run(["docker", "run", "--rm", "--memory=4g", "--network", "none", "-v", f"{tmp_path}:/work", "openroad/orfs:asap7lock", "bash", "-c",
                        "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit /work/r.tcl"], capture_output=True, text=True)
    out = r.stdout + r.stderr
    line = [ln for ln in out.splitlines() if "PIN_ENTRY_RECOUNT" in ln]
    assert len(line) == 1 and want in line[0] and line[0].startswith("CAUGHT") == ("FAIL" in line[0]), out[-2500:]


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="needs tclsh")
def test_a_finished_route_is_not_lost(tmp_path):
    (tmp_path / "config.mk").write_text("")
    D.install_recount(tmp_path, "t", PLAN, G._last_hook)
    for f, stops in (("pin_entry_recount_cts.tcl", True), ("pin_entry_recount_drt.tcl", False)):
        body = (tmp_path / f).read_text().replace("source /work/pin_entry_recount.tcl", "proc ot_pin_entry_recount {a b c} { error {PIN_ENTRY_RECOUNT FAIL x} }")
        (tmp_path / "x.tcl").write_text(body + "puts GOES_ON\n")
        r = subprocess.run(["tclsh", str(tmp_path / "x.tcl")], capture_output=True, text=True)
        assert (r.returncode != 0) == stops and "PIN_ENTRY_RECOUNT FAIL x" in r.stdout + r.stderr and ("GOES_ON" in r.stdout) != stops
