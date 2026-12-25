"""DLY-SEAT-CHECK (12-16, kv3_pv_v6 KV-PV6-SEATCHK): ot_dly_site::validate judges every table seat against the block before the
spread, names the blocker and the overlap in um, and `run place` carries the same detail.  Mock odb objects in tclsh.
Real case: seat (2125.062, 558.090) DLLx1 0.810 x 0.270 under the LOCKED TAP_TAPCELL_ROW_2051_2_187560 (x 2125.656..2125.764).
    python3 -m pytest -q tools/die_plan/test_dly_latch_sites_seats.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).with_name("dly_latch_sites.tcl")
pytestmark = pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")

# dbu 1000; one row at y=558090 and one at 562680 (270 high, 54 sites), core wide enough for both seats
MOCK = r"""
proc mk {id args} { set ::o($id) $args
  proc ::$id {op args} [string map [list @ID $id] {
    set d $::o(@ID)
    if {[dict exists $d $op]} { return [dict get $d $op] }
    error "mock @ID: no $op"
  }]
}
proc rect {id x0 y0 x1 y1} { mk $id xMin $x0 yMin $y0 xMax $x1 yMax $y1 }
proc master {id name w h {blk 0}} { mk $id getName $name getWidth $w getHeight $h isBlock $blk }
proc inst {id name m x y w h status} {
  rect ${id}_r $x $y [expr {$x+$w}] [expr {$y+$h}]
  mk $id getName $name getMaster $m getBBox ${id}_r getPlacementStatus $status
  lappend ::insts $id
}
set ::insts {}
master mLAT DLLx1_ASAP7_75t_R 810 270
master mTAP TAPCELL_ASAP7_75t_R 108 270
master mDFF DFFHQNx1_ASAP7_75t_R 1000 270
master mRAM RAMBLK 50000 50000 1
mk site getWidth 54 getHeight 270
foreach {id y} {row1 558090 row2 562680 row3 700000} {
  rect ${id}_r 0 $y 3000000 [expr {$y+270}]
  mk $id getBBox ${id}_r getSite site getOrient R0
}
rect corer 0 0 3000000 3000000
proc ::fakeblock {op args} {
  switch $op {
    getDbUnitsPerMicron {return 1000}
    getRows {return {row1 row2 row3}}
    getInsts {return $::insts}
    getBlockages {return $::blockages}
    getCoreArea {return corer}
    findInst { foreach i $::insts { if {[$i getName] eq [lindex $args 0]} {return $i} }; return NULL }
  }
}
set ::blockages {}
namespace eval ord {}
proc ::ord::get_db_block {} {return ::fakeblock}
proc ::ord::get_db {} {return ::fakedb}
proc ::fakedb {op args} { return NULL }
"""

LAT1 = "u_bound.u_fl_pd4_ram_pdram_3_16_sg1/q$_DLATCH_N_"
LAT2 = "u_bound.u_fl_pd4_ram_pdram_3_17_sg1/q$_DLATCH_N_"


def table(*seats):
    return "".join(f"{n}\tDLLx1_ASAP7_75t_R\tsrc\tdst\tclk_t4\tclk_t9\t{x}\t{y}\n" for n, x, y in seats)


def go(tmp_path, body, seats, proc="validate"):
    t = tmp_path / "t.tcl"
    tsv = tmp_path / "t.tsv"
    tsv.write_text(table(*seats))
    call = f"ot_dly_site::validate {{{tsv}}}" if proc == "validate" else f"ot_dly_site::run place {{{tsv}}}"
    t.write_text(MOCK + f"source {{{TCL}}}\n"
                 + "inst l1 {%s} mLAT 2125062 558090 810 270 PLACED\n" % LAT1
                 + "inst l2 {%s} mLAT 2129760 562680 810 270 PLACED\n" % LAT2
                 + body + f"\nset rc [catch {{{call}}} msg]\nputs \"RC=$rc\"\nputs $msg\n")
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert "RC=" in r.stdout, r.stdout + r.stderr
    return r.stdout


TAP = "inst tap {TAP_TAPCELL_ROW_2051_2_187560} mTAP 2125656 558090 108 270 LOCKED\n"
IST = "inst ist {u_bound.u_ist_o_pvw__u_ctl_cmd_p_2/q[81]$_DFF_P_} mDFF 2129760 562680 1000 270 FIRM\n"
CLEAN_SEATS = [(LAT1, "2125.062", "558.090"), (LAT2, "2129.760", "562.680")]


def test_clean_table_has_no_findings(tmp_path):
    out = go(tmp_path, "", CLEAN_SEATS)
    assert "RC=0" in out and "2 of 2 seats judged" in out and "0 problem(s)" in out


def test_tapcell_overlap_reports_real_numbers(tmp_path):
    out = go(tmp_path, TAP, CLEAN_SEATS)
    assert "RC=1" in out
    assert "TAP_TAPCELL_ROW_2051_2_187560 (TAPCELL_ASAP7_75t_R)" in out
    assert "x 2125.656..2125.764 um (0.108 um)" in out
    assert "y 558.090..558.360 um (0.270 um)" in out
    assert LAT1 in out and "2125062 558090" in out
    assert "nothing moved" in out


def test_firm_seat_overlap_and_all_offenders_listed(tmp_path):
    """Both real offenders are reported in one die: the tapcell seat and the FIRM istations seat."""
    out = go(tmp_path, TAP + IST, CLEAN_SEATS)
    assert "RC=1" in out and "2 seat problem(s)" in out
    assert "u_ist_o_pvw__u_ctl_cmd_p_2/q[81]$_DFF_P_ (DFFHQNx1_ASAP7_75t_R)" in out
    assert "FIRM instance" in out and "LOCKED instance" in out
    assert LAT1 in out and LAT2 in out


def test_macro_and_hard_blockage_overlap(tmp_path):
    macro = "inst ram {u_bound.ram0} mRAM 2125500 558000 50000 50000 PLACED\n"
    out = go(tmp_path, macro, CLEAN_SEATS[:1])
    assert "RC=1" in out and "PLACED macro u_bound.ram0 (RAMBLK)" in out
    blk = ("rect br 2125100 558000 2125300 558500\nmk bl isSoft 0 getBBox br\nset ::blockages {bl}\n")
    out = go(tmp_path, blk, CLEAN_SEATS[:1])
    assert "RC=1" in out and "hard blockage, overlap x 2125.100..2125.300 um (0.200 um)" in out
    soft = "rect br 2125100 558000 2125300 558500\nmk bl isSoft 1 getBBox br\nset ::blockages {bl}\n"
    assert "RC=0" in go(tmp_path, soft, CLEAN_SEATS[:1])


def test_seat_overlapping_another_seat(tmp_path):
    seats = [(LAT1, "2125.062", "558.090"), (LAT2, "2125.116", "558.090")]
    out = go(tmp_path, "", seats)
    assert "RC=1" in out and f"peer seat {LAT1}" in out and "x 2125.116..2125.872 um (0.756 um)" in out


def test_off_grid_and_outside_rows(tmp_path):
    out = go(tmp_path, "", [(LAT1, "2125.063", "558.090")])
    assert "RC=1" in out and "off-grid or ambiguous row" in out
    out = go(tmp_path, "", [(LAT1, "2125.062", "558.360")])
    assert "RC=1" in out and "outside legal rows" in out


def test_validate_does_not_mutate_and_skips_unknown_instances(tmp_path):
    out = go(tmp_path, TAP,
             [(LAT1, "2125.062", "558.090"), ("u_bound.u_fl_gone/q$_DLATCH_N_", "1.000", "558.090")])
    assert "1 skipped" in out and "TAP_TAPCELL" in out


def test_run_place_message_carries_blocker_and_overlap(tmp_path):
    """The old end-of-3_5 die named only the seat; now it names blocker and overlap (fails on main: no 'blocked by')."""
    body = TAP + (
        "proc ::ot_dly_site::cell {block name pattern} {return [$block findInst $name]}\n"
        "proc ::ot_dly_site::restore_master {i m} {return 0}\n"
        "proc ::ot_dly_site::check_data {a b c} {}\n"
    )
    out = go(tmp_path, body, CLEAN_SEATS[:1], proc="run")
    assert "RC=1" in out
    assert "occupied or blocked row for " + LAT1 + " at 2125062 558090" in out
    assert "blocked by LOCKED instance TAP_TAPCELL_ROW_2051_2_187560 (TAPCELL_ASAP7_75t_R), overlap x 2125.656..2125.764 um (0.108 um)" in out
