"""KV-CTSCRASH 11-30: hll_strip (hop_latch_leaf.tcl) must hand remove_buffers one instance name per argument and never call it with
names that resolve to nothing: OpenROAD removes EVERY buffer of the design for an empty instance list (EST-0104 at CTS on kv3_pv,
kv3_io_ft_v1).  Runs in plain tclsh with a mock that copies that behaviour.
    python3 -m pytest -q tools/die_plan/test_hop_latch_strip.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).resolve().parent / "hop_latch_leaf.tcl"

MOCK = r'''
set ::design {b1 b2 b3 other1 other2}
set ::calls {}
proc blk {m args} { switch $m { getInsts { return $::design } findInst { return [lindex $args 0] } } }
namespace eval ord { proc get_db_block {} { return blk } }
# OpenSTA get_cells: each element of the pattern list is one name; an element that is itself a list matches nothing
proc get_cells {args} {
  set out {}
  foreach p [lindex $args end] { set n [string map {\\ {}} $p]; if {$n in $::design} { lappend out $n } }
  return $out
}
# OpenROAD remove_buffers: rsz::remove_buffers_cmd [get_cells $args]; an empty list removes all buffers
set ::est_fresh 0
proc estimate_parasitics {args} { set ::est_fresh 1; lappend ::calls est }
# the resizer refuses to remove buffers on parasitics older than the netlist edits that preceded it (the re-hang, the latch moves)
proc remove_buffers {args} {
  if {!$::est_fresh} { error "\[ERROR EST-0104\] inconsistent parasitics state" }
  lappend ::calls $args
  set c [get_cells $args]
  if {![llength $c]} { set c $::design }
  foreach i $c { set ::design [lsearch -all -inline -not -exact $::design $i] }
}
'''


def run(script):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    src = TCL.read_text()
    body = src[src.index("proc hll_strip {"):src.index("proc hop_latch_leaf")]
    r = subprocess.run(["tclsh"], input=MOCK + body + script, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip().split("\n")


def test_only_the_named_repeaters_are_removed():
    out = run("proc hll_repeaters {li} { return {b1 b2 b3} }\nputs [hll_strip t {L}]\nputs $::design\nputs [llength [lindex $::calls 1]]\n")
    assert out[-3:] == ["3", "other1 other2", "3"]


def test_unresolved_name_skips_the_strip():
    out = run("proc hll_repeaters {li} { return {b1 nosuch} }\nputs [hll_strip t {L}]\nputs $::design\nputs [llength $::calls]\n")
    assert "WARN" in out[0]
    assert out[-3:] == ["0", "b1 b2 b3 other1 other2", "0"]


def test_opt_out():
    out = run("proc hll_repeaters {li} { return {b1} }\nset ::env(OT_HOP_LATCH_STRIP) 0\nputs [hll_strip t {L}]\nputs [llength $::calls]\n")
    assert out == ["0", "0"]


def test_parasitics_are_re_estimated_before_the_removal():
    """EST-0104-STALE: remove_buffers on a netlist edited since the last estimate is an error in the resizer"""
    out = run("proc hll_repeaters {li} { return {b1 b2} }\nputs [hll_strip t {L}]\nputs $::calls\n")
    assert out[-2] == "2" and out[-1].split()[0] == "est"
    src = TCL.read_text()
    body = src[src.index("proc hll_strip {"):src.index("proc hop_latch_leaf")]
    assert body.index("estimate_parasitics -placement") < body.index("remove_buffers {*}$insts")
