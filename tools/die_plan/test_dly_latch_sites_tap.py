"""DLY-TAP-INVARIANT (12-16, kv3_pv_v6): `ot_dly_site::run phase` asserts what the flow guarantees instead of the table's clk_t<N>
literals (a stale record per tap grid):
  latch tap == launch flop tap; launch and capture each on a real clk_t<N> tap port (not NOCLK, not the undistributed clock net);
  the table literal stays a HARD check only for a tap the plan pins (OT_TAP_GROUP_FIXED) and is an ADVISORY line elsewhere.
Mock odb in tclsh.
    python3 -m pytest -q tools/die_plan/test_dly_latch_sites_tap.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).with_name("dly_latch_sites.tcl")
pytestmark = pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")

MOCK = r"""
proc mk {id args} { set ::o($id) $args
  proc ::$id {op args} [string map [list @ID $id] {
    set d $::o(@ID)
    if {[dict exists $d $op]} { return [dict get $d $op] }
    error "mock @ID: no $op"
  }]
}
proc net {id} { mk $id getName $id }
proc flop {id name master netname} {
  mk ${id}_pin getNet $netname
  mk $id getName $name getMaster ${id}_m getLocation {2125062 558090} getPlacementStatus FIRM findITerm ${id}_pin
  mk ${id}_m getName $master
  lappend ::insts $id
}
set ::insts {}
foreach n {tapA tapB tapC rootnet} { net $n }
mk bA getNet tapA getName clk_t4
mk bB getNet tapB getName clk_t9
mk bC getNet tapC getName clk_t7
mk bRoot getNet rootnet getName clk
proc ::fakeblock {op args} {
  switch $op {
    getDbUnitsPerMicron {return 1000}
    getBTerms {return {bA bB bC bRoot}}
    findInst { foreach i $::insts { if {[$i getName] eq [lindex $args 0]} {return $i} }; return NULL }
    findBTerm { switch [lindex $args 0] { clk_t4 {return bA} clk_t9 {return bB} clk_t7 {return bC} }; return NULL }
  }
}
namespace eval ord {}
proc ::ord::get_db_block {} {return ::fakeblock}
proc ::ord::get_db {} {return ::fakedb}
"""

LAT = "u_bound.u_fl_pd4_ram_pdram_3_107_sg1/q$_DLATCH_N_"
SRC = "u_bound.u_pd4_ram_pdram_3_107_sg0.q$_DFF_P_"
DST = "u_bound.u_pd4_ram_pdram_3_107_sg1.q$_DFF_P_"


def go(tmp_path, lat_net, src_net, dst_net, launch_tap="clk_t4", capture_tap="clk_t26", fixed=None):
    tsv = tmp_path / "t.tsv"
    tsv.write_text(f"{LAT}\tDLLx1_ASAP7_75t_R\t{SRC}\t{DST}\t{launch_tap}\t{capture_tap}\t2125.062\t558.090\n")
    t = tmp_path / "t.tcl"
    env = f"set ::env(OT_TAP_GROUP_FIXED) {{{fixed}}}\n" if fixed else ""
    t.write_text(MOCK + env + f"source {{{TCL}}}\n"
                 f"flop lat {{{LAT}}} DLLx1_ASAP7_75t_R {lat_net}\n"
                 f"flop src {{{SRC}}} DFFHQNx1_ASAP7_75t_R {src_net}\n"
                 f"flop dst {{{DST}}} DFFHQNx1_ASAP7_75t_R {dst_net}\n"
                 "proc ::ot_dly_site::check_data {a b c} {}\n"
                 f"set rc [catch {{ot_dly_site::run phase {{{tsv}}}}} msg]\nputs \"RC=$rc\"\nputs $msg\n")
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert "RC=" in r.stdout, r.stdout + r.stderr
    return r.stdout


def test_stale_literals_pass_with_advisory(tmp_path):
    """The kit's shape: table clk_t4 / clk_t26, built latch+launch on clk_t9 (tapB), capture on clk_t7 (tapC)."""
    out = go(tmp_path, "tapB", "tapB", "tapC")
    assert "RC=0" in out and "phase PASS" in out and "2 table tap literal(s) differ" in out
    assert "advisory: table launch tap clk_t4 but " + SRC + " is on clk_t9" in out
    assert "advisory: table capture tap clk_t26 but " + DST + " is on clk_t7" in out


def test_latch_off_launch_tap_fails_naming_both_nets(tmp_path):
    out = go(tmp_path, "tapC", "tapB", "tapB")
    assert "RC=1" in out
    assert "clock tap changed for " + LAT in out
    assert "expected the tap of its launch " + SRC in out and "(net tapB)" in out and "found net tapC" in out


def test_latch_without_clock_net_fails(tmp_path):
    out = go(tmp_path, "NULL", "tapB", "tapB")
    assert "RC=1" in out and "clock tap changed for " + LAT in out and "found net none" in out


def test_launch_on_undistributed_net_fails(tmp_path):
    out = go(tmp_path, "rootnet", "rootnet", "tapB")
    assert "RC=1" in out and "clock tap changed for " + SRC in out
    assert "its launch on a clk_t<N> tap port, found net rootnet" in out


def test_capture_off_tap_fails(tmp_path):
    out = go(tmp_path, "tapB", "tapB", "rootnet")
    assert "RC=1" in out and "clock tap changed for " + DST in out and "its capture on a clk_t<N> tap port, found net rootnet" in out
    out = go(tmp_path, "tapB", "tapB", "NULL")
    assert "RC=1" in out and "its capture on a clk_t<N> tap port, found net none" in out


def test_plan_pinned_literal_is_a_hard_check(tmp_path):
    """clk_t4 is pinned by the plan (OT_TAP_GROUP_FIXED): a launch built elsewhere fails with expected and found nets."""
    out = go(tmp_path, "tapB", "tapB", "tapC", fixed="g1:clk_t4,g2:clk_t9")
    assert "RC=1" in out
    assert "clock tap changed for " + SRC + ", expected clk_t4 (net tapA), found net tapB" in out


def test_plan_pinned_literal_matching_is_clean(tmp_path):
    out = go(tmp_path, "tapB", "tapB", "tapC", launch_tap="clk_t9", fixed="g1:clk_t9")
    assert "RC=0" in out and "1 table tap literal(s) differ" in out and "advisory: table launch" not in out
