"""TOOL-RESET T2b: rst_removal.tcl (POST_CTS scoped removal repair) on the rst_tree mock netlist.

STA model: a RESETN pin's removal slack = base + the delay of every HB cell between it and the first non-HB driver; its
recovery slack = rbase - the same delay.  u_rr.rst0..29 (net nb1) start at removal -60 (two cells needed), rst30..59 and
v.reg* are met; u_rr.rst0 has only 25 ps recovery (no room above the 20 ps floor).
"""
import re
import subprocess
from pathlib import Path

import pytest

import test_rst_tree as T

HERE = Path(__file__).resolve().parent
HOOK = HERE / "rst_removal.tcl"

STA = r'''
namespace eval sta {}
foreach m {HB1xp67_ASAP7_75t_R HB2xp67_ASAP7_75t_R HB3xp67_ASAP7_75t_R} {set ::MPINS($m) {A in Y out}; interp alias {} M_$m {} masterp $m}
array set ::HBD {HB1xp67_ASAP7_75t_R 12 HB2xp67_ASAP7_75t_R 20 HB3xp67_ASAP7_75t_R 28 HB4xp67_ASAP7_75t_R 37}
proc detailed_placement {args} {incr ::DPL}
set ::DPL 0
proc sta::redirect_string_begin {} {set ::RS ""}
proc sta::redirect_string_end {} {return $::RS}
proc hbdelay {t} {
  set d 0; set n [$t getNet]
  for {set k 0} {$k < 20 && $n ne "NULL"} {incr k} {
    set drv {}; foreach x [$n getITerms] {if {[$x isOutputSignal]} {set drv [$x getInst]}}
    if {$drv eq {}} break
    set m [[$drv getMaster] getName]
    if {![info exists ::HBD($m)]} break
    incr d $::HBD($m); set n [[$drv findITerm A] getNet]
  }
  return $d
}
proc base {i} {
  set nm [$i getName]
  if {[regexp {^u_rr\.rst([0-9]+)$} $nm -> k] && $k < 30} {return -60}
  return 50
}
proc rbase {i} {if {[$i getName] eq "u_rr.rst0"} {return 25}; return 200}
proc report_checks {args} {
  set dl [lindex $args [expr {[lsearch $args -path_delay]+1}]]
  set sm 1e9; set k [lsearch $args -slack_max]; if {$k >= 0} {set sm [lindex $args [expr {$k+1}]]}
  append ::RS "$dl group asynchronous\n\nEndpoint  Delay Delay Slack\n-----\n"
  foreach i $::INSTS {
    if {[[$i getMaster] getName] ne "DFFASRHQNx1_ASAP7_75t_R"} continue
    set t [$i findITerm RESETN]
    if {[$t getNet] eq "NULL"} continue
    set d [hbdelay $t]
    set s [expr {$dl eq "min" ? [base $i] + $d : [rbase $i] - $d}]
    if {$s < $sm} {append ::RS "[$i getName]/RESETN (DFFASRHQNx1_ASAP7_75t_R)  1.00  2.00  [format %.2f $s] ([expr {$s < 0 ? {VIOLATED} : {MET}}])\n"}
  }
}
'''

CHECK = r'''
set bad {}
foreach i $::INSTS {
  if {[[$i getMaster] getName] ne "DFFASRHQNx1_ASAP7_75t_R"} continue
  set t [$i findITerm RESETN]; set d [hbdelay $t]
  set rm [expr {[base $i] + $d}]; set rc [expr {[rbase $i] - $d}]
  if {[$i getName] eq "u_rr.rst0"} {if {$d != 0} {lappend bad "no-room pin padded"}; continue}
  if {$rm < 5} {lappend bad "[$i getName] removal $rm"}
  if {$d > 0 && $rc < 20} {lappend bad "[$i getName] recovery $rc"}
}
# function: every RESETN still reaches its original driver through buffers only
foreach i $::INSTS {
  if {![string match u_rr.rst* [$i getName]]} continue
  set n [[$i findITerm RESETN] getNet]
  for {set k 0} {$k < 20} {incr k} {
    set drv {}; foreach x [$n getITerms] {if {[$x isOutputSignal]} {set drv [$x getInst]}}
    if {$drv eq {} || ![string match otrmv_* [$drv getName]]} break
    set n [[$drv findITerm A] getNet]
  }
  if {$n ne $::NBYN(net_b1) && $n ne $::NBYN(net_b2)} {lappend bad "[$i getName] RESETN reaches [$n getName]"}
}
set nc 0; foreach i $::INSTS {if {[string match otrmv_* [$i getName]]} {incr nc}}
puts "CELLS $nc DPL $::DPL BAD [llength $bad]"
foreach b [lrange $bad 0 10] {puts "  $b"}
'''


def run(tmp_path, hook=HOOK, extra=""):
    body = STA + f"set ::env(OT_RST_REMOVAL) 1\n{extra}source {hook}\n" + CHECK
    f = tmp_path / "r.tcl"
    f.write_text(T.MOCK + body)
    r = subprocess.run([T.TCLSH, str(f)], capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


def ok(rc, out):
    m = re.search(r"CELLS (\d+) DPL (\d+) BAD (\d+)", out)
    return rc == 0 and m is not None and m[3] == "0" and int(m[1]) > 0 and m[2] == "1"


def test_removal_closed_within_recovery_room(tmp_path):
    rc, out = run(tmp_path)
    assert ok(rc, out), out
    assert "norecovery 1" in out and "after violators 1 " in out, out


def test_mock_nets_named_as_expected(tmp_path):
    rc, out = run(tmp_path, extra="puts \"NB [info exists ::NBYN(net_b1)] [info exists ::NBYN(net_b2)]\"\n")
    assert "NB 1 1" in out, out


def test_off_by_default(tmp_path):
    body = STA + f"source {HOOK}\n" + CHECK
    f = tmp_path / "r.tcl"
    f.write_text(T.MOCK + body)
    r = subprocess.run([T.TCLSH, str(f)], capture_output=True, text=True, timeout=120)
    assert "CELLS 0 DPL 0" in r.stdout, r.stdout + r.stderr


MUTANTS = {
    "no_floor": ("foreach p $pins {if {[lindex $p 2] - $floor < $mind}", "foreach p $pins {if {0}"),
    "one_iter": ("set iters [env OT_RST_REMOVAL_ITERS 4]", "set iters 1"),
    "no_rewire": ("foreach p $pins {set t [lindex $p 0]; $t disconnect; $t connect $nw}", ""),
    "no_dpl": ("if {[catch {detailed_placement} err]}", "if {0}"),
    "first_cell": ("   if {$d >= $need} break", "   break"),
}


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_mutants_are_caught(tmp_path, name):
    a, b = MUTANTS[name]
    src = HOOK.read_text()
    assert src.count(a) == 1, name
    m = tmp_path / "mut.tcl"
    m.write_text(src.replace(a, b))
    rc, out = run(tmp_path, hook=m)
    assert not ok(rc, out), f"mutant {name} survived:\n{out}"
