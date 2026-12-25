"""PORT-HOLD-PAD 12-25 (cts_post.tcl, OT_PORT_HOLD_PAD): the block runs under tclsh on a small mock of OpenDB / OpenSTA."""
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = (Path(__file__).resolve().parent / "cts_post.tcl").read_text()
PG = "uplevel #0 [list source [file join $cp_dir pg_connect.tcl]]\n"
BLOCK = SRC[SRC.index("if {[info exists ::env(OT_PORT_HOLD_PAD)]"):SRC.index(PG)]

MOCK = r'''
set ::cells {}; set ::dnet n_port; set ::legal {}; set ::end u_r/D
proc estimate_parasitics {args} {}
# legalisation moves the new cells off the register and costs ::cost ps of hold once
proc detailed_placement {args} { set ::legal $::cells; incr ::dpl }
proc check_placement {args} { if {$::legal ne $::cells} { error "overlap: [llength $::cells] cells, [llength $::legal] legal" } }
proc get_ports {p} { return $p }
proc find_timing_paths {args} { return [list [lindex $args 1]] }
proc get_full_name {x} { return $x }
proc get_property {o k} {
  if {$k eq "endpoint"} { return $::end }
  set n [llength $::cells]
  return [expr {$o eq "min" ? -45.0 + 20.0 * $n - ($::dpl ? $::cost : 0) : $::su0 - 20.0 * $n}]
}
namespace eval ord { proc get_db_block {} { return blk }; proc get_db {} { return db } }
namespace eval odb {}
proc odb::dbInst_create {b m n} { lappend ::cells $n; proc ::$n {op args} "pad $n \$op {*}\$args"; return $n }
proc odb::dbNet_create {b n} { proc ::$n {op args} { return 0 }; return $n }
proc pad {n op args} { if {$op eq "findITerm"} { set t "$n.[lindex $args 0]"; proc ::$t {op args} "if {\$op eq {connect}} { set ::conn($t) \[lindex \$args 0\] }"; return $t } }
proc db {op args} { return $::master }
proc blk {op args} { set a [lindex $args 0]; if {$op eq "findBTerm"} { return [expr {$a eq "start_i" ? "bt" : "NULL"}] }
  if {$a eq "u_r" || $a eq "u_mac"} { return $a }; return [expr {$a in $::cells ? $a : "NULL"}] }
proc u_r {op args} { if {$op eq "getLocation"} { return {10 20} }; if {$op eq "getMaster"} { return ff }; return dpin }
proc ff {op args} { return 0 }
proc u_mac {op args} { return mac }
proc mac {op args} { return 1 }
proc dpin {op args} { switch $op { getNet { return $::dnet } getInst { return u_r } connect { set ::dnet [lindex $args 0] } } }
proc n_port {op args} { return 0 }
'''


def _run(ports, su0=400.0, master="hb4", cost=0, end="u_r/D", block=BLOCK):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    env = f"set ::env(OT_PORT_HOLD_PAD) {{{ports}}}\n" if ports is not None else "unset -nocomplain ::env(OT_PORT_HOLD_PAD)\n"
    body = (MOCK + f"set ::su0 {su0}\nset ::cost {cost}\nset ::dpl 0\nset ::end {end}\nset ::master {master}\n" + env + block
            + '\nputs "CELLS [llength $::cells] DNET $::dnet LEGAL [llength $::legal]"\nforeach k [lsort [array names ::conn]] { puts "CONN $k $::conn($k)" }\n')
    return subprocess.run(["tclsh"], input=body, text=True, capture_output=True)


def test_off_changes_nothing():
    r = _run(None)
    assert r.returncode == 0 and "CELLS 0 DNET n_port" in r.stdout and "OT_PORT_HOLD_PAD" not in r.stdout, r.stdout + r.stderr


def test_pads_until_margin_as_one_chain():
    r = _run("start_i no_such")
    out = r.stdout
    assert r.returncode == 0 and "OT_PORT_HOLD_PAD no_such: no such port" in out, out + r.stderr
    assert "start_i: 4 HB4 cells legalised in 1 round(s), hold -45.0 -> 35.0 (wanted 30.0), setup 320.0" in out and "WARN" not in out, out
    assert "CONN ot_php_start_i_0.A n_port" in out and "CELLS 4 DNET ot_php_n_start_i_3 LEGAL 4" in out, out
    for i in range(1, 4):
        assert f"CONN ot_php_start_i_{i}.A ot_php_n_start_i_{i - 1}" in out, out


def test_setup_floor_stops_the_loop():
    out = _run("start_i", su0=150.0).stdout
    assert "WARN start_i: one more cell would take setup under 100.0" in out and "CELLS 2 " in out and "setup 110.0" in out, out
    assert "WARN start_i: hold under 30.0" in out, out


def test_margin_lost_in_legalisation_is_topped_up():
    out = _run("start_i", cost=30).stdout
    assert "start_i: 6 HB4 cells legalised in 2 round(s), hold -45.0 -> 45.0" in out and "LEGAL 6" in out and "WARN" not in out, out


def test_other_endpoints_and_24_cells_have_a_message():
    assert "path ends at u_mac/A, not at a register" in _run("start_i", end="u_mac/A").stdout
    assert "path ends at out_o, not at a register" in _run("start_i", end="out_o").stdout
    out = _run("start_i", cost=2000, su0=9999.0).stdout
    assert "24 cells are not enough" in out and "CELLS 24 " in out and "LEGAL 24" in out, out


def test_without_legalisation_the_check_is_red():
    r = _run("start_i", block=BLOCK.replace("detailed_placement; ", ""))
    assert "overlap: 4 cells, 0 legal" in r.stderr and "legalised" not in r.stdout, r.stdout + r.stderr


def _order(src):
    """the block stands after the last clock pass and before the supply connection, and nothing makes cells after the supply check"""
    pad, pg, chk = (src.index(x) for x in ("\n  ot_php_run\n", PG, "ot_pg_require_bound cts_post"))
    clk = max(src.index(x) for x in ("tap_balance.tcl]]", "fwdclk_balance.tcl]]", "core_ck_delay.tcl]]", "rst_removal.tcl]]"))
    return clk < pad < pg < chk and "dbInst_create" not in src[pg:]


def test_block_stands_before_the_supply_connection():
    assert _order(SRC)
    start = SRC.index("# PORT-HOLD-PAD 12-25")
    block = SRC[start:SRC.index(PG)]
    assert not _order(SRC.replace(block, "") + block)      # the place it had in cf05c5ce32af


def test_missing_master_is_an_error():
    r = _run("start_i", master="NULL")
    assert "no HB4 master" in r.stdout + r.stderr
