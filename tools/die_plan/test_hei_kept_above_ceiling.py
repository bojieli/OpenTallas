"""KEPT-ABOVE-CEILING: a kept wire above the ECO route's ceiling stops the run before the global route, with net, layer and ceiling.

Measured (S81 leaf t74, 12-25): one kept signal wire on M9, kit ceiling M8: SIGSEGV in the detailed route; same cells, nets and options
with the ceiling at M9: routed.  The fresh-run branch of hold_eco_internal_route.tcl is RUN with tclsh from its first line to the first
statement after the check (the PG obstruction count, where the model ends the run)."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROUTE = Path(__file__).resolve().parent / "post_route_drv/hold_eco_internal_route.tcl"
GUARD = "source [file join [file dirname [info script]] eco_drt_guard.tcl]\n"
CALL = "ot_hei_ceiling_check $blk $hei_top "

# ::mw(net) = list of {opcode layer}; net "eco" belongs to the inserted cell and is ripped, the others are kept
MODEL = r"""
array set ::mw {eco {PATH 9 VIA 9} low {PATH 3 TECH_VIA 4 PATH 5} top8 {PATH 8} bare NULL}
if {[info exists ::env(T_KEPT)]} { set ::mw(kept) $::env(T_KEPT) }
proc net {n m} { switch -- $m {
  getWire { return [expr {$::mw($n) eq "NULL" ? "NULL" : "w_$n"}] }
  getName { return $n }  getSigType { return SIGNAL }  getGuides { return {} }  default { error "net method $m" } } }
foreach n [array names ::mw] { interp alias {} n_$n {} net $n }
proc layer {i m} { switch -- $m { getRoutingLevel { return $i } getName { return M$i } default { error "layer method $m" } } }
for {set i 1} {$i <= 9} {incr i} { interp alias {} l_$i {} layer $i }
proc tech {m args} { switch -- $m { getLayers { return {} } findLayer { return l_[string range [lindex $args 0] 1 end] } findRoutingLayer { return l_[lindex $args 0] } default { error "tech method $m" } } }
proc inst {m} { return it }
proc it {m} { switch -- $m { getMTerm { return mt } getNet { return n_eco } default { error "iterm method $m" } } }
proc mt {m} { return SIGNAL }
proc blk {m args} { switch -- $m {
  getNets { return [lmap n [lsort [array names ::mw]] { string cat n_ $n }] }  findInst { return inst }
  getObstructions { puts PAST-CHECK; exit 0 }  default { error "block method $m" } } }
namespace eval odb {
  set k 0
  foreach c {PATH JUNCTION SHORT VWIRE VIA TECH_VIA RECT ITERM END_DECODE} { variable dbWireDecoder_$c [incr k] }
  proc dbWireDecoder {} { return dec }
  proc dbWire_destroy {w} { set ::mw([string range $w 2 end]) NULL }
}
proc dec {m args} { switch -- $m {
  begin { set ::ops $::mw([string range [lindex $args 0] 2 end]) }
  next { if {![llength $::ops]} { return $::odb::dbWireDecoder_END_DECODE }; set ::ops [lassign $::ops c ::cur]; return [set ::odb::dbWireDecoder_$c] }
  getLayer { return l_$::cur }  default { error "decoder method $m" } } }
namespace eval ord { proc get_db_block {} { return blk }; proc get_db_tech {} { return tech } }
foreach cmd {read_liberty read_db set_thread_count set_routing_layers set_global_routing_layer_adjustment} { proc $cmd {args} {} }
"""


def run(tmp_path, kept=None, force=None, route=None):
    if shutil.which("tclsh") is None:
        pytest.skip("tclsh not installed")
    text = ROUTE.read_text() if route is None else route
    assert text.count(GUARD) == 1
    (tmp_path / "out").mkdir(exist_ok=True)
    (tmp_path / "libs").write_text("")
    (tmp_path / "cells").write_text("stage\tk\tname\nx\ty\teco_cell\n")
    (tmp_path / "route.tcl").write_text(text.replace(GUARD, MODEL))
    e = {k: v for k, v in os.environ.items() if not k.startswith(("OT_HEI_", "T_"))}
    e.update(OT_HEI_IN="in.odb", OT_HEI_CELLS="cells", OT_HEI_OUT="out", OT_HEI_LIBS="libs", OT_HEI_MAX_LAYER="M8")
    if kept:
        e["T_KEPT"] = kept
    if force is not None:
        e["OT_HEI_FORCE_TOP"] = force
    # the model has no track grids, so the script starts from its default M8, the kit ceiling of the measured case
    p = subprocess.run(["tclsh", "route.tcl"], cwd=tmp_path, capture_output=True, text=True, env=e)
    return p.returncode, p.stdout, p.stderr


def test_kept_wire_above_the_ceiling_stops_with_net_layer_and_ceiling(tmp_path):
    rc, out, err = run(tmp_path, "PATH 7 VIA 9")
    assert rc != 0 and "PAST-CHECK" not in out
    assert "1 kept wire(s) above the ceiling M8, highest: net kept on M9" in err and "OT_HEI_FORCE_TOP=M9" in err


def test_wires_up_to_the_ceiling_pass_and_the_ripped_net_is_not_judged(tmp_path):
    rc, out, err = run(tmp_path)          # eco (ripped) is on M9, top8 on M8
    assert rc == 0, err
    assert "kept wires: none above the ceiling M8" in out and "PAST-CHECK" in out


def test_ceiling_raised_to_the_wire_passes(tmp_path):
    rc, out, err = run(tmp_path, "PATH 9", force="M9")
    assert rc == 0, err
    assert "none above the ceiling M9" in out


def test_forced_lower_ceiling_only_warns(tmp_path):
    rc, out, err = run(tmp_path, "PATH 9", force="M8")
    assert rc == 0, err
    assert "highest: net kept on M9 (WARNING only" in out and "PAST-CHECK" in out


def test_empty_force_is_not_forced(tmp_path):
    rc, out, err = run(tmp_path, "PATH 9", force="")
    assert rc != 0 and "PAST-CHECK" not in out


def test_the_check_is_what_stops_the_run(tmp_path):
    text = ROUTE.read_text()
    line = [ln for ln in text.splitlines(True) if ln.startswith(CALL)]
    assert len(line) == 1
    rc, out, err = run(tmp_path, "PATH 9", route=text.replace(line[0], ""))
    assert rc == 0 and "PAST-CHECK" in out, err
