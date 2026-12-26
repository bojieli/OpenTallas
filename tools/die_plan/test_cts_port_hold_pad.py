"""PORT-HOLD-PAD 12-25 (cts_post.tcl, OT_PORT_HOLD_PAD): the block runs under tclsh on a small mock of OpenDB / OpenSTA."""
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = (Path(__file__).resolve().parent / "cts_post.tcl").read_text()
PG = "uplevel #0 [list source [file join $cp_dir pg_connect.tcl]]\n"
BLOCK = SRC[SRC.index("if {[info exists ::env(OT_PORT_HOLD_PAD)]"):SRC.index(PG)]

MOCK = r'''
set ::cells {}; set ::legal {}; set ::end u_r/D
# pins: name -> net; an instance is the part before the dot.  gate 1: the port also feeds u_g (A), which merges it with n_other in front of u_r, and u_sf
proc net {n} { proc ::$n {op args} "netop $n \$op {*}\$args"; return $n }
proc netop {n op args} { if {$op eq "getITerms"} { set o {}; foreach p [lsort [array names ::conn]] { if {$::conn($p) eq $n} { lappend o $p } }; return $o }; return 0 }
proc pin {p n} { set ::conn($p) $n; proc ::$p {op args} "pinop $p \$op {*}\$args"; return $p }
proc pinop {p op args} {
  lassign [split $p .] i m
  switch $op { getNet { return $::conn($p) } getInst { return $i } getMTerm { proc ::mt_$m {op} "return $m"; return mt_$m }
    isOutputSignal { return [expr {$m in {Y QN}}] } isInputSignal { return [expr {$m ni {Y QN}}] }
    connect { set ::conn($p) [lindex $args 0] } disconnect { set ::conn($p) NULL } }
}
proc inst {i master} { set ::mst($i) $master; proc ::$i {op args} "instop $i \$op {*}\$args"; return $i }
proc instop {i op args} {
  switch $op { getLocation { return {10 20} } getMaster { return $::mst($i) } getName { return $i } findITerm { return $i.[lindex $args 0] }
    getITerms { return [lsort [array names ::conn $i.*]] } default { return 0 } }
}
proc ff {op args} { return 0 }
proc mac {op args} { return 1 }
foreach n {n_port n_other n_g n_ck n_q n_q2} { net $n }
inst u_r ff; pin u_r.CLK n_ck; pin u_r.QN n_q; inst u_mac mac
if {$::gate} { inst u_g ff; pin u_g.A n_port; pin u_g.B n_other; pin u_g.Y n_g; pin u_r.D n_g; inst u_sf ff; pin u_sf.CLK n_ck; pin u_sf.D n_port; pin u_sf.QN n_q2
} else { pin u_r.D n_port }
proc estimate_parasitics {args} {}
# legalisation moves the new cells off the register and costs ::cost ps of hold once
proc detailed_placement {args} { set ::legal $::cells; incr ::dpl }
proc check_placement {args} { if {$::legal ne $::cells} { error "overlap: [llength $::cells] cells, [llength $::legal] legal" } }
proc get_ports {p} { return $p }
proc get_pins {p} { return $p }
proc find_timing_paths {args} { if {[lsearch $args -through] >= 0 && [string match u_sf/* [dict get $args -through]]} { return far }; return [list [lindex $args 1]] }
proc get_full_name {x} { return $x }
proc get_property {o k} {
  if {$k eq "endpoint"} { return $::end }
  if {$o eq "far"} { return 500.0 }
  set n [llength $::cells]
  return [expr {$o eq "min" ? -45.0 + 20.0 * $n - ($::dpl ? $::cost : 0) : $::su0 - 20.0 * $n}]
}
namespace eval ord { proc get_db_block {} { return blk }; proc get_db {} { return db } }
namespace eval odb {}
proc odb::dbInst_create {b m n} { lappend ::cells $n; inst $n ff; pin $n.A NULL; pin $n.Y NULL; return $n }
proc odb::dbNet_create {b n} { return [net $n] }
proc bt {op} { return n_port }
proc db {op args} { return $::master }
proc blk {op args} { set a [lindex $args 0]; if {$op eq "findBTerm"} { return [expr {$a eq "start_i" ? "bt" : "NULL"}] }
  return [expr {[info exists ::mst($a)] ? $a : "NULL"}] }
'''


def _run(ports, su0=400.0, master="hb4", cost=0, end="u_r/D", block=BLOCK, gate=0, front=None):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    env = f"set ::env(OT_PORT_HOLD_PAD) {{{ports}}}\n" if ports is not None else "unset -nocomplain ::env(OT_PORT_HOLD_PAD)\n"
    env += f"set ::env(OT_PORT_HOLD_PAD_BEFORE_GATE) {front}\n" if front is not None else "unset -nocomplain ::env(OT_PORT_HOLD_PAD_BEFORE_GATE)\n"
    body = (f"set ::gate {gate}\n" + MOCK + f"set ::su0 {su0}\nset ::cost {cost}\nset ::dpl 0\nset ::end {end}\nset ::master {master}\n" + env + block
            + '\nputs "CELLS [llength $::cells] DNET $::conn(u_r.D) LEGAL [llength $::legal]"\nforeach k [lsort [array names ::conn]] { puts "CONN $k $::conn($k)" }\n')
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


OLD_PIN = "set it [$inst findITerm [string range $e [expr {$i + 1}] end]]"


def _block_1281():
    """the placing rule of PR 1281: always the register pin, no setting read"""
    line = next(x for x in BLOCK.splitlines() if "OT_PORT_HOLD_PAD_BEFORE_GATE)" in x)
    assert OLD_PIN in line
    return BLOCK.replace(line, OLD_PIN)


def test_pads_stand_before_the_gate_where_another_path_joins():
    r = _run("start_i", gate=1, front=1)
    out = r.stdout
    assert r.returncode == 0 and "start_i: 4 HB4 cells" in out and "WARN" not in out, out + r.stderr
    # the path from n_other through u_g to u_r keeps its two nets, and u_sf stays directly on the port
    assert "CONN u_g.A ot_php_n_start_i_3" in out and "CONN u_g.B n_other" in out and "DNET n_g" in out and "CONN u_sf.D n_port" in out, out


@pytest.mark.parametrize("front", [None, 0, '""'])
@pytest.mark.parametrize("kw", [{}, {"gate": 1}, {"cost": 30}, {"su0": 150.0}, {"end": "u_mac/A"}])
def test_without_the_setting_every_cell_stands_where_it_stood(front, kw):
    r, old = _run("start_i", front=front, **kw), _run("start_i", block=_block_1281(), **kw)
    assert r.returncode == old.returncode == 0 and "CONN " in r.stdout and r.stdout == old.stdout, r.stdout + old.stdout + r.stderr


def test_the_setting_moves_cells_only_where_a_gate_joins():
    assert _run("start_i", front=1).stdout == _run("start_i").stdout
    a, b = _run("start_i", gate=1, front=1).stdout, _run("start_i", gate=1).stdout
    assert a != b and "DNET n_g" in a and "DNET ot_php_n_start_i_3" in b, a + b
