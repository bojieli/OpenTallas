"""PORT-HOLD-PAD 12-25 (cts_post.tcl, OT_PORT_HOLD_PAD): the block runs under tclsh on a small mock of OpenDB / OpenSTA."""
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = (Path(__file__).resolve().parent / "cts_post.tcl").read_text()
BLOCK = SRC[SRC.index("if {[info exists ::env(OT_PORT_HOLD_PAD)]"):]

MOCK = r'''
set ::cells {}; set ::dnet n_port
proc estimate_parasitics {args} {}
proc get_ports {p} { return $p }
proc find_timing_paths {args} { return [list [lindex $args 1]] }
proc get_full_name {x} { return $x }
proc get_property {o k} {
  if {$k eq "endpoint"} { return u_r/D }
  set n [llength $::cells]
  return [expr {$o eq "min" ? -45.0 + 20.0 * $n : $::su0 - 20.0 * $n}]
}
namespace eval ord { proc get_db_block {} { return blk }; proc get_db {} { return db } }
namespace eval odb {}
proc odb::dbInst_create {b m n} { lappend ::cells $n; proc ::$n {op args} "pad $n \$op {*}\$args"; return $n }
proc odb::dbNet_create {b n} { proc ::$n {op args} { return 0 }; return $n }
proc pad {n op args} { if {$op eq "findITerm"} { set t "$n.[lindex $args 0]"; proc ::$t {op args} "if {\$op eq {connect}} { set ::conn($t) \[lindex \$args 0\] }"; return $t } }
proc db {op args} { return $::master }
proc blk {op args} { set a [lindex $args 0]; if {$op eq "findBTerm"} { return [expr {$a eq "start_i" ? "bt" : "NULL"}] }
  if {$a eq "u_r"} { return u_r }; return [expr {$a in $::cells ? $a : "NULL"}] }
proc u_r {op args} { if {$op eq "getLocation"} { return {10 20} }; return dpin }
proc dpin {op args} { switch $op { getNet { return $::dnet } getInst { return u_r } connect { set ::dnet [lindex $args 0] } } }
proc n_port {op args} { return 0 }
'''


def _run(ports, su0=400.0, master="hb4"):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    env = f"set ::env(OT_PORT_HOLD_PAD) {{{ports}}}\n" if ports is not None else "unset -nocomplain ::env(OT_PORT_HOLD_PAD)\n"
    body = (MOCK + f"set ::su0 {su0}\nset ::master {master}\n" + env + BLOCK
            + '\nputs "CELLS [llength $::cells] DNET $::dnet"\nforeach k [lsort [array names ::conn]] { puts "CONN $k $::conn($k)" }\n')
    return subprocess.run(["tclsh"], input=body, text=True, capture_output=True)


def test_off_changes_nothing():
    r = _run(None)
    assert r.returncode == 0 and "CELLS 0 DNET n_port" in r.stdout and "OT_PORT_HOLD_PAD" not in r.stdout, r.stdout + r.stderr


def test_pads_until_margin_as_one_chain():
    r = _run("start_i no_such")
    out = r.stdout
    assert r.returncode == 0 and "OT_PORT_HOLD_PAD no_such: no such port" in out, out + r.stderr
    assert "start_i: 4 HB4 cells, hold -45.0 -> 35.0 (wanted 30.0), setup 320.0" in out and "WARN" not in out, out
    assert "CONN ot_php_start_i_0.A n_port" in out and "CELLS 4 DNET ot_php_n_start_i_3" in out, out
    for i in range(1, 4):
        assert f"CONN ot_php_start_i_{i}.A ot_php_n_start_i_{i - 1}" in out, out


def test_low_setup_is_reported_and_missing_master_is_an_error():
    assert "OT_PORT_HOLD_PAD WARN start_i: setup under 100.0" in _run("start_i", su0=150.0).stdout
    r = _run("start_i", master="NULL")
    assert "no HB4 master" in r.stdout + r.stderr
