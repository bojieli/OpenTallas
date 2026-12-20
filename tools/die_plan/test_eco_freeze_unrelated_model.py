"""STAGE2-FREEZE 12-17 behavioural tests of eco_freeze_unrelated.tcl under plain tclsh against an in-memory model of the ODB wire API
(raw opcode:data streams, nets, iterms, wire destroy/create).  The clk_freeze.tcl procs the freeze calls (ot_clk_wire_ops, _tokens, _types,
ot_clk_encode_wire) are modelled with the SAME contract as the real ones (FIXED re-encode, ASCII-sorted unique type list, token check).
Each scenario asserts the error line / state it guards; every mutant of the guards must turn at least one scenario red (review of PR 179:
text-presence mutants were not enough).  The same kind of scenarios run against real odb in test_eco_freeze_unrelated_odb.py."""
import shutil
import subprocess
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
FZ = DP / "post_route_drv" / "eco_freeze_unrelated.tcl"
pytestmark = pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh unavailable")

MODEL = r'''
namespace eval ord {}
namespace eval odb {}
array set TYPEBITS {NONE 0 COVER 32 FIXED 64 ROUTED 96 NOSHIELD 128}
set ::nn 0
set ::NETS {}
proc ord::get_db_block {} { return blk }
proc blk {m args} {
  switch $m {
    getNets { return $::NETS }
    findNet { foreach n $::NETS { if {$::NAME($n) eq [lindex $args 0]} { return $n } }; return NULL }
    default { error "blk $m" }
  }
}
proc odb::dbWire_destroy {w} { set n $::WOWNER($w); unset -nocomplain ::RAW($n) }
# net NAME RAW ?special? ?iterm ids?: raw = list of opcode:data
proc mknet {name raw {special 0} {its {}}} {
  set n N[incr ::nn]
  set ::NAME($n) $name; set ::SPECIAL($n) $special; set ::ITERMS($n) $its
  if {$raw ne "NONE"} { set ::RAW($n) $raw }
  set ::WOWNER(W$n) $n
  proc $n {m args} [string map [list @N $n] {
    switch $m {
      getName { return $::NAME(@N) }
      isSpecial { return $::SPECIAL(@N) }
      getWire { if {[info exists ::RAW(@N)]} { return W@N } else { return NULL } }
      getITerms { return [lmap i $::ITERMS(@N) { set o IT$i; proc $o {m} [list return $i]; set o }] }
      default { error "net $m" }
    }
  }]
  proc W$n {m args} [string map [list @N $n] {
    set r $::RAW(@N)
    switch $m {
      length { return [llength $r] }
      getOpcode { return [lindex [split [lindex $r [lindex $args 0]] :] 0] }
      getData { return [lindex [split [lindex $r [lindex $args 0]] :] 1] }
    }
  }]
  lappend ::NETS $n
  return $n
}
proc P {type layer} { global TYPEBITS; return $TYPEBITS($type):$layer }
proc isPath {code} { return [expr {$code in {0 1 2 13}}] }
proc ot_clk_wire_ops {net} {
  set ops {}
  foreach r $::RAW($net) {
    lassign [split $r :] op d
    set c [expr {$op & 0x1F}]
    if {[isPath $c]} { lappend ops [list newPath $d FIXED] } elseif {$c == 3} {
      set l [lindex $ops end]; lappend l $d; lset ops end $l
    } elseif {$c == 4} { lappend ops [list addPoint $d] } elseif {$c == 9} { lappend ops [list addITerm $d] } else { error "model op $op" }
  }
  return $ops
}
proc ot_clk_wire_tokens {net} {
  set t {}
  foreach r $::RAW($net) { lassign [split $r :] op d; set c [expr {$op & 0x1F}]; if {[isPath $c]} { set op $c }; lappend t "$op:$d" }
  return $t
}
proc ot_clk_wire_types {net} {
  set t {}
  foreach r $::RAW($net) { lassign [split $r :] op d; if {[isPath [expr {$op & 0x1F}]]} { lappend t [expr {$op & 0xE0}] } }
  return [lsort -unique $t]
}
proc ot_clk_encode_wire {net ops tokens {want_types {64}}} {
  global TYPEBITS
  set r {}
  foreach a $ops {
    switch [lindex $a 0] {
      newPath { lappend r "$TYPEBITS([lindex $a 2]):[lindex $a 1]"; if {[llength $a] > 3} { lappend r "3:[lindex $a 3]" } }
      addPoint { lappend r "4:[lindex $a 1]" }
      addITerm { lappend r "9:[lindex $a 1]" }
    }
  }
  set ::RAW($net) $r
  if {[ot_clk_wire_tokens $net] ne $tokens || [ot_clk_wire_types $net] ne $want_types} { error "OT_CLK_FREEZE FAIL: FIXED encode of $::NAME($net) is not byte-identical to the routed wire" }
}
proc crcs {} { set r {}; foreach n $::NETS { if {[info exists ::RAW($n)]} { lappend r $::NAME($n) [ot_fz_crc [lindex [ot_fz_scan $n] 0]] } }; return $r }
proc net {name} { foreach n $::NETS { if {$::NAME($n) eq $name} { return $n } }; error "no net $name" }
proc sel {args} { set d [dict create]; foreach a $args { dict set d $a [net $a] }; return $d }
proc design {} {
  mknet plain [list [P ROUTED 1] 4:5 4:6 9:1] 0 {1}
  mknet {bus\[3\]} [list [P ROUTED 1] 3:0 4:7 [P NOSHIELD 1] 4:8 9:2] 0 {2}
  mknet {n1*} [list [P ROUTED 1] 4:9 9:3] 0 {3}
  mknet n1 [list [P ROUTED 1] 4:10 9:4] 0 {4}
  mknet n12 [list [P ROUTED 1] 4:11 9:5] 0 {5}
  mknet mixed [list [P ROUTED 1] 4:12 [P NOSHIELD 1] 4:13 [P FIXED 1] 4:14 9:6] 0 {6}
  mknet fixedn [list [P FIXED 1] 4:15 9:7] 0 {7}
  mknet vdd [list [P ROUTED 1] 4:16] 1 {}
  mknet wireless NONE 0 {}
  mknet stalen [list [P ROUTED 1] 4:17 9:99 9:8] 0 {8}
}
proc fail {msg} { puts "SCENARIO-FAIL $msg" }
proc expect_err {script pat} { if {![catch $script m]} { fail "no error, wanted $pat" } elseif {![string match $pat $m]} { fail "error '$m' not '$pat'" } }
'''

SCEN = {}
SCEN["happy"] = r'''
design
set c0 [crcs]
set stale [ot_fz_freeze [sel plain]]
if {$stale ne "stalen"} { fail "stale=$stale" }
foreach nm {n1 n12 mixed fixedn {bus\[3\]} {n1*}} {
  if {[ot_clk_wire_types [net $nm]] ne {64}} { fail "$nm not frozen: [ot_clk_wire_types [net $nm]]" }
}
if {[ot_clk_wire_types [net vdd]] ne {96}} { fail "special net touched" }
if {[ot_clk_wire_types [net plain]] ne {96}} { fail "selected net frozen" }
if {[ot_clk_wire_types [net stalen]] ne {96}} { fail "stale net frozen" }
if {[array size ::fz_crc0] != 6} { fail "frozen count [array size ::fz_crc0]" }
set ::RAW([net plain]) [list [P ROUTED 1] 4:50 4:60 9:1]
ot_fz_thaw
array set a0 $c0
array set a1 [crcs]
foreach nm {n1 n12 mixed fixedn {bus\[3\]} {n1*}} { if {$a0($nm) ne $a1($nm)} { fail "$nm differs after thaw" } }
if {[ot_clk_wire_types [net mixed]] ne [lsort -unique {96 128 64}]} { fail "mixed types not given back" }
puts SCENARIO-DONE
'''
SCEN["moved"] = r'''
design
ot_fz_freeze [sel plain]
set ::RAW([net n1]) [list [P FIXED 1] 4:99 9:4]
expect_err ot_fz_thaw "*changed or lost*"
puts SCENARIO-DONE
'''
SCEN["lost"] = r'''
design
ot_fz_freeze [sel plain]
unset ::RAW([net n12])
expect_err ot_fz_thaw "*changed or lost*"
puts SCENARIO-DONE
'''
SCEN["bad_thaw"] = r'''
design
ot_fz_freeze [sel plain]
set ::fz_types(n1) {NOSHIELD}
expect_err ot_fz_thaw "*do not carry their input wire*"
puts SCENARIO-DONE
'''
SCEN["gained"] = r'''
design
ot_fz_freeze [sel plain]
set ::RAW([net wireless]) [list [P ROUTED 1] 4:1]
expect_err ot_fz_thaw "*wireless nets gained a wire*"
puts SCENARIO-DONE
'''
SCEN["opcodes"] = r'''
design
ot_fz_freeze [sel plain]
if {$::fz_types({bus\[3\]}) ne {ROUTED NOSHIELD}} { fail "rule op counted as a path: $::fz_types({bus\[3\]})" }
if {$::fz_types(mixed) ne {ROUTED NOSHIELD FIXED}} { fail "types $::fz_types(mixed)" }
puts SCENARIO-DONE
'''
SCEN["restore"] = r'''
design
ot_fz_freeze [sel plain]
set f [crcs]
odb::dbWire_destroy W[net n12]
odb::dbWire_destroy W[net mixed]
ot_fz_after_grt /tmp
if {[crcs] ne $f} { fail "restore after GRT did not bring the FIXED wires back" }
ot_fz_thaw
puts SCENARIO-DONE
'''
SCEN["release"] = r'''
design
set ::env(OT_HEI_FZ_DIRTY) release
ot_fz_freeze [sel plain]
odb::dbWire_destroy W[net {n1*}]
ot_fz_after_grt /tmp
if {[info exists ::fz_crc0({n1*})]} { fail "released net still tracked" }
foreach nm {n1 n12 {bus\[3\]}} { if {![info exists ::fz_crc0($nm)]} { fail "glob: $nm dropped from the identity check" } }
ot_fz_thaw
puts SCENARIO-DONE
'''
SCEN["release_cap"] = r'''
design
set ::env(OT_HEI_FZ_DIRTY) release
set ::env(OT_HEI_FZ_MAX_RELEASED) 1
ot_fz_freeze [sel plain]
odb::dbWire_destroy W[net n1]
odb::dbWire_destroy W[net n12]
expect_err {ot_fz_after_grt /tmp} "*released to the router (cap*"
puts SCENARIO-DONE
'''
SCEN["policy"] = r'''
design
ot_fz_freeze [sel plain]
set ::env(OT_HEI_FZ_DIRTY) maybe
expect_err {ot_fz_after_grt /tmp} "*OT_HEI_FZ_DIRTY*"
puts SCENARIO-DONE
'''


def run_all(src):
    """-> list of failures over every scenario with the given eco_freeze_unrelated.tcl source"""
    bad = []
    for name, body in SCEN.items():
        prog = MODEL + "\n" + src + "\n" + body
        r = subprocess.run(["tclsh"], input=prog, text=True, capture_output=True)
        if "SCENARIO-DONE" not in r.stdout or "SCENARIO-FAIL" in r.stdout or r.returncode:
            bad.append("%s: rc %s %s %s" % (name, r.returncode, r.stdout.strip()[-300:], r.stderr.strip()[-300:]))
    return bad


def mutate(src, old, new):
    assert src.count(old) == 1, old
    return src.replace(old, new)


def test_scenarios_pass_on_the_real_source():
    assert run_all(FZ.read_text()) == []


MUTANTS = {
    "moved-error-off": ("if {[llength $moved]} { error", "if {0} { error"),
    "bad-error-off": ("if {[llength $bad]} { error", "if {0} { error"),
    "gained-error-off": ("if {[llength $gained]} { error", "if {0} { error"),
    "old-opcodes": ("if {$c in {0 1 2 13}}", "if {$c in {0 1 2 3}}"),
    "stale-detection-off": ("if {$gone} { lappend stale $nm; continue }", ""),
    "specials-not-skipped": ("    if {[$n isSpecial]} continue\n    set nm [$n getName]\n    if {[dict exists $selected $nm]} continue", "    set nm [$n getName]\n    if {[dict exists $selected $nm]} continue"),
    "release-cap-off": ("if {[llength $released] > $cap} { error", "if {0} { error"),
    "no-restore-after-grt": ("      ot_clk_encode_wire $n $::fz_ops($nm) $::fz_tok($nm)\n      if {[ot_fz_crc", "      if {[ot_fz_crc"),
    "integer-sorted-types": ("[lsort -unique $wt]", "[lsort -unique -integer $wt]"),
    "glob-unset": ("unset -nocomplain ::${a}($nm)", "array unset ::$a $nm"),
    "selected-also-frozen": ("if {[dict exists $selected $nm]} continue\n    set w [$n getWire]", "set w [$n getWire]"),
    "thaw-keeps-fixed": ("set ops [ot_fz_subst_types [ot_clk_wire_ops $n] $want]", "set ops [ot_clk_wire_ops $n]"),
    "moved-check-off": ("if {[ot_fz_crc $raw] ne $::fz_crcF($nm)} { lappend moved $nm; continue }", ""),
    "wireless-check-off": ("lappend gained $nm }", "}"),
    "restore-policy-ignored": ('if {$policy eq "restore"} {', "if {0} {"),
}


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_mutant_goes_red(name):
    old, new = MUTANTS[name]
    assert run_all(mutate(FZ.read_text(), old, new)), "mutant %s stayed green" % name
