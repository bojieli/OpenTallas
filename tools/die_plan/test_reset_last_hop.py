"""RESET-LAST-HOP 12-25 (S81-LEAF): the check of the last reset hop in S81 leaf kits.  The Tcl runs in plain tclsh against a small stand-in for the placed database."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = HERE / "reset_last_hop.tcl"
sys.path.insert(0, str(HERE))
needs_tcl = pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")

# objects are commands: inst NAME master seq|buf|tie|core x y {pin net ...}; an output pin is Q / QN / Y / H
FAKE = r"""
namespace eval ord {proc get_db_block {} {return blk}}
set ::insts {}
proc blk {m} {switch $m {getDbUnitsPerMicron {return 1000} getInsts {return $::insts}}}
proc net {n m} {switch $m {getId {return $n} getName {return $n} getSigType {return [expr {$n eq "VSS" ? "GROUND" : "SIGNAL"}]}
  getITerms {return [expr {[info exists ::on($n)] ? $::on($n) : {}}]} getBTerms {return [expr {[string match port* $n] ? "bt" : {}}]}}}
proc inst {name kind x y pins {placed 1}} {
  lappend ::insts I:$name
  interp alias {} I:$name {} inst_m $name $kind $x $y $placed [dict keys $pins]
  interp alias {} M:$name {} master_m $kind
  foreach {p n} $pins {interp alias {} T:$name/$p {} term_m $name $p $n $x $y; interp alias {} P:$name/$p {} pin_m $p
    if {$n ne "NULL"} {lappend ::on($n) T:$name/$p; interp alias {} N:$n {} net $n}}
}
proc inst_m {name kind x y placed pins m args} {switch $m {getName {return $name} getMaster {return M:$name} isPlaced {return $placed}
  getITerms {set r {}; foreach p $pins {lappend r T:$name/$p}; return $r} findITerm {return [expr {[lindex $args 0] in $pins ? "T:$name/[lindex $args 0]" : "NULL"}]}}}
proc master_m {kind m} {switch $m {isBlock {return [expr {$kind eq "core"}]} isSequential {return [expr {$kind eq "seq"}]}}}
proc pin_m {p m} {return $p}
proc out {p} {expr {$p in {Q QN Y H}}}
proc term_m {name p n x y m} {switch $m {getMTerm {return P:$name/$p} getInst {return I:$name} getNet {return [expr {$n eq "NULL" ? "NULL" : "N:$n"}]}
  isOutputSignal {return [out $p]} isInputSignal {return [expr {![out $p]}]} getBBox {interp alias {} B:$x:$y {} box $x $y; return B:$x:$y}}}
proc box {x y m} {switch $m {xMin - xMax {return [expr {$x*1000}]} yMin - yMax {return [expr {$y*1000}]}}}
"""
SRC = "inst s0 seq 0 0 {D port_r CLK c Q sync}\ninst cp1 seq 0 0 {D sync CLK c Q r1}\ninst cp2 seq 500 0 {D sync CLK c Q r2}\ninst b1 buf 100 0 {A r1 Y r1b}\n"


def run(design, env=None, mark=None):
    with tempfile.TemporaryDirectory() as d:          # a script FILE: tclsh reading stdin goes on after an error, OpenROAD and tclsh with a file do not
        f = Path(d) / "t.tcl"
        (Path(d) / "DO_NOT_COUNT").write_text(mark) if mark is not None else None
        f.write_text(FAKE + design + f"\nset ot_rst_hop_kit {{{d}}}\nsource {{{TCL}}}\nputs CLOCK-TREE-BEGINS\n")
        r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", **(env or {})}, timeout=60)
        run.mark = (Path(d) / "DO_NOT_COUNT").read_text() if mark is not None else None
    assert ("CLOCK-TREE-BEGINS" in r.stdout) == (r.returncode == 0), r.stderr
    return r.stdout + r.stderr


def stopped(out):
    return "CLOCK-TREE-BEGINS" not in out


@needs_tcl
def test_near_registers_pass_and_the_line_says_what_was_not_checked():
    out = run(SRC + "inst a seq 200 50 {D x CLK c RESETN r1b SETN VSS Q q1}\n")
    assert not stopped(out) and "RESET-LAST-HOP PASS" in out and "judged 1 of 2 async pins, longest 250.0 um" in out and "copy to copy NOT checked" in out


@needs_tcl
def test_a_register_moved_away_stops_and_names_both_ends_and_the_nearer_copy():
    out = run(SRC + "inst a seq 200 50 {D x CLK c RESETN r1b Q q1}\ninst far seq 420 0 {D x CLK c RESETN r1 Q q2}\ninst b seq 510 0 {D x CLK c RESETN r2 Q q3}\n")
    assert stopped(out) and "over 1," in out and "RESET-LAST-HOP STOP" in out
    assert "OVER 420.0 um copy cp1 (0.00 0.00) -> far/RESETN (420.00 0.00) nearest other copy of the stage: cp2 80.0 um" in out


@needs_tcl
@pytest.mark.parametrize("feed", ["inst s0 seq 0 0 {D port_r CLK c Q sync}\n", "inst s0 core 0 0 {Q sync}\n", "PORT"])
def test_the_nearest_of_several_copies_is_named_whatever_feeds_the_stage(feed):
    d = ("" if feed == "PORT" else feed) + "inst cp1 seq 0 0 {D sync CLK c Q r1}\ninst cpa seq 900 0 {D sync CLK c Q r2}\ninst cpb seq 460 0 {D sync CLK c Q r3}\ninst cpc seq 700 0 {D sync CLK c Q r4}\ninst x seq 410 0 {D elsewhere CLK c Q r5}\n"
    d = d.replace("sync", "port_r") if feed == "PORT" else d
    d += "".join(f"inst l{i} seq {x} 0 {{D d CLK c RESETN r{i} Q o{i}}}\n" for i, x in ((1, 420), (2, 900), (3, 460), (4, 700), (5, 410)))
    out = run(d)
    assert stopped(out) and "-> l1/RESETN (420.00 0.00) nearest other copy of the stage: cpb 40.0 um" in out


@needs_tcl
def test_every_hop_over_the_limit_is_listed():
    out = run(SRC + "".join(f"inst f{i} seq {400 + i} 0 {{D x CLK c RESETN r1 Q o{i}}}\n" for i in range(60)))
    assert out.count("RESET-LAST-HOP OVER") == 60 and stopped(out)


@needs_tcl
@pytest.mark.parametrize("design", ["", "inst a seq 1 1 {D x CLK c RESETN port_r Q q}\n", "inst a seq 1 1 {D x CLK c SETN VSS Q q}\n",
                                    "inst t tie 0 0 {H hi}\ninst a seq 1 1 {D x CLK c SETN hi Q q}\n", "inst k core 0 0 {RESETN r1 Q z}\n"])
def test_nothing_judged_is_a_stop(design):
    out = run(design)
    assert stopped(out) and "NOTHING-JUDGED" in out and "no pass" in out


@needs_tcl
@pytest.mark.parametrize("bad", ["inst g buf 5 5 {A r1 B r2 Y g1}\ninst u seq 6 6 {D x CLK c RESETN g1 Q q}\n", "inst u seq 6 6 {D x CLK c RESETN nodriver Q q}\n", "inst u seq 6 6 {D x CLK c RESETN NULL Q q}\n",
                                 "inst k core 0 0 {Q kr}\ninst u seq 6 6 {D x CLK c RESETN kr Q q}\n", "inst u seq 6 6 {D x CLK c RESETN r1 Q q} 0\n"])
def test_a_pin_without_a_judgeable_driver_stops_although_others_pass(bad):
    out = run(SRC + "inst a seq 20 5 {D x CLK c RESETN r1 Q q1}\n" + bad)
    assert stopped(out) and "judged 1 of 2" in out and "not judged: " in out


@needs_tcl
def test_limit_can_be_tighter_and_a_looser_one_is_marked():
    d = SRC + "inst a seq 200 50 {D x CLK c RESETN r1b Q q1}\ninst far seq 420 0 {D x CLK c RESETN r1 Q q2}\n"
    assert "LOOSER" not in run(d, {"OT_RST_HOP_UM": "200"}) and "over 2," in run(d, {"OT_RST_HOP_UM": "200"})
    out = run(d, {"OT_RST_HOP_UM": "500"})
    assert not stopped(out) and "LOOSER than the hard limit of 300 um" in out and "PASS limit 500 um" in out


@needs_tcl
def test_only_a_marked_trial_goes_on_and_the_mark_gets_a_line():
    d = SRC + "inst far seq 420 0 {D x CLK c RESETN r1 Q q2}\n"
    out = run(d, {"OT_RST_HOP_MODE": "report"})
    assert stopped(out) and "no DO_NOT_COUNT file" in out
    out = run(d, {"OT_RST_HOP_MODE": "report"}, mark="never export: routability trial of LANE\n")
    assert not stopped(out) and "NOT stopped" in out
    assert run.mark.startswith("never export: routability trial of LANE\n") and "went on past the stop" in run.mark
    assert stopped(run(d, mark="never export: routability trial of LANE\n"))               # the mark alone opens nothing


@needs_tcl
def test_the_row_entry_that_cures_it_is_named():
    s = "inst s0 seq 0 0 {D port_r CLK c Q sync}\ninst {u_bound.u_rr.r\\[3\\]$_DFF_P_} seq 0 0 {D sync CLK c Q r1}\ninst {u_bound.u_rr.r\\[3\\]__rs2$_DFF_P_} seq 500 0 {D sync CLK c Q r2}\n"
    s += "inst n1 seq 10 0 {D x CLK c RESETN r1 Q z1}\ninst n2 seq 500 10 {D x CLK c RESETN r2 Q z2}\n"          # both copies drive something
    out = run(s + "inst {u_bound.u_a.q$_DFF_PN0_} seq 420 0 {D x CLK c RESETN r1 Q q}\n")
    assert "CURE u_a.q 420.0 um: relay_split row flop u_rr.r[3]: list sink u_a.q under clone u_rr.r[3]__rs2" in out and stopped(out)
    out = run(s + "inst {u_bound.u_a.q$_DFF_PN0_} seq 180 0 {D x CLK c RESETN r2 Q q}\n")
    assert "list sink u_a.q under no clone (the flop itself drives it)" in out
    out = run(s + "inst {u_bound.u_a.q$_DFF_PN0_} seq 1000 40 {D x CLK c RESETN r2 Q q}\n")
    assert "relay_split row flop u_rr.r[3]: a new clone u_rr.r[3]__rs<n> with sink u_a.q, and relay_sites u_rr.r[3]__rs<n> near (1000.0, 40.0)" in out


def test_only_leaf_kits_get_it_and_it_is_the_last_step_before_the_clock_tree(tmp_path):
    import gen_phys as G
    for tn in ("ot_s81sl_leaf__t5", "ot_s81sl_leaf__t40__cl86ea32b3", "ot_s81sl_kv_leaf__t2"):
        k = tmp_path / tn
        k.mkdir()
        hook = G.reset_last_hop_hook(tn, k)
        assert hook.rstrip().endswith("source /work/reset_last_hop.tcl") and "catch" not in hook and (k / "reset_last_hop.tcl").read_bytes() == TCL.read_bytes()
    k = tmp_path / "other"
    k.mkdir()
    for tn in ("slice_station__t8", "hd_tile", "dsdv_slice_c1x_C__t9", "ot_s81sl_leafx"):
        assert G.reset_last_hop_hook(tn, k) == "" and not list(k.iterdir())
    src = (HERE / "gen_phys.py").read_text()
    assert re.search(r'\(kd / "pre_cts\.tcl"\)\.write_text\(hc_hook \+[^)]*?\+ rst_hook[\s\S]{0,120}\+ pce_hook \+ lh_hook\)', src.replace("clock_phase_tcl(P, tn, before_cts=True)", "clk"))
