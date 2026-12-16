"""DLY-TAP-INVARIANT (12-16, kv3_pv_v6): `ot_dly_site::run phase` asserts that a hop latch hangs on its launch station's tap (the
flow's own invariant, clock_taps.tcl) instead of the table's clk_t<N> literal, which is a stale record per tap grid.  Mock odb in tclsh.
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
foreach n {tapA tapB tapC} { net $n }
mk bA getNet tapA
mk bB getNet tapB
mk bC getNet tapC
mk bnone getNet NULL
proc ::fakeblock {op args} {
  switch $op {
    getDbUnitsPerMicron {return 1000}
    findInst { foreach i $::insts { if {[$i getName] eq [lindex $args 0]} {return $i} }; return NULL }
    findBTerm { set n [lindex $args 0]; if {[info exists ::bt($n)]} {return $::bt($n)}; return NULL }
  }
}
array set ::bt {clk_t4 bA clk_t9 bB clk_t7 bC clk_none bnone}
namespace eval ord {}
proc ::ord::get_db_block {} {return ::fakeblock}
proc ::ord::get_db {} {return ::fakedb}
"""

LAT = "u_bound.u_fl_pd4_ram_pdram_3_107_sg1/q$_DLATCH_N_"
SRC = "u_bound.u_pd4_ram_pdram_3_107_sg0.q$_DFF_P_"
DST = "u_bound.u_pd4_ram_pdram_3_107_sg1.q$_DFF_P_"


def go(tmp_path, lat_net, src_net, dst_net, launch_tap="clk_t4", capture_tap="clk_t9"):
    tsv = tmp_path / "t.tsv"
    tsv.write_text(f"{LAT}\tDLLx1_ASAP7_75t_R\t{SRC}\t{DST}\t{launch_tap}\t{capture_tap}\t2125.062\t558.090\n")
    t = tmp_path / "t.tcl"
    t.write_text(MOCK + f"source {{{TCL}}}\n"
                 f"flop lat {{{LAT}}} DLLx1_ASAP7_75t_R {lat_net}\n"
                 f"flop src {{{SRC}}} DFFHQNx1_ASAP7_75t_R {src_net}\n"
                 f"flop dst {{{DST}}} DFFHQNx1_ASAP7_75t_R {dst_net}\n"
                 "proc ::ot_dly_site::check_data {a b c} {}\n"
                 f"set rc [catch {{ot_dly_site::run phase {{{tsv}}}}} msg]\nputs \"RC=$rc\"\nputs $msg\n")
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert "RC=" in r.stdout, r.stdout + r.stderr
    return r.stdout


def test_latch_on_launch_tap_passes_with_stale_table_literal(tmp_path):
    """The kit's real shape: latch and launch on tapB; the table says clk_t4 for the latch (stale).  Launch/capture literals are
    not part of this unit yet (clk_t9 = tapB for the launch column here, tapB for capture)."""
    out = go(tmp_path, "tapB", "tapB", "tapB", launch_tap="clk_t9", capture_tap="clk_t9")
    assert "RC=0" in out and "phase PASS" in out


def test_latch_off_launch_tap_fails_naming_both_nets(tmp_path):
    out = go(tmp_path, "tapC", "tapB", "tapB", launch_tap="clk_t9", capture_tap="clk_t9")
    assert "RC=1" in out
    assert "clock tap changed for " + LAT in out
    assert "expected the tap of its launch " + SRC in out and "(net tapB)" in out and "found net tapC" in out


def test_latch_without_clock_net_fails(tmp_path):
    out = go(tmp_path, "NULL", "tapB", "tapB", launch_tap="clk_t9", capture_tap="clk_t9")
    assert "RC=1" in out and "clock tap changed for " + LAT in out and "found net none" in out


def test_launch_and_capture_literals_still_checked_and_named(tmp_path):
    """Not yet in this unit's scope: the launch column literal still fails a launch on another tap, with expected and found nets."""
    out = go(tmp_path, "tapB", "tapB", "tapB", launch_tap="clk_t4", capture_tap="clk_t9")
    assert "RC=1" in out and "clock tap changed for " + SRC + ", expected clk_t4 (net tapA), found net tapB" in out
