"""Exercise HB4 supply checks in the production Tcl against synthetic pins."""
from pathlib import Path
import subprocess

import pytest


def exercise(change="", bind=""):
    src = Path(__file__).parent / "post_route_drv" / "hold_eco_internal_insert.tcl"
    script = src.read_text().split("proc ot_hei_run")[0] + """
array set data {}
proc db {obj method args} {
    global data
    if {$method eq "setSpecial"} {set data($obj,isSpecial) 1; return}
    return $data($obj,$method[join $args])
}
foreach x {blk master peer new VDD VSS POWER GROUND peerVDD peerVSS newVDD newVSS} {
    interp alias {} $x {} db $x
}
set data(blk,getInsts) peer
set data(master,getType) CORE
set data(master,getMTerms) {POWER GROUND}
foreach t {POWER GROUND} n {VDD VSS} {
    set data(blk,findNet$n) $n
    set data($t,getName) $n
    set data($t,getSigType) $t
    set data($n,getSigType) $t
    set data($n,isSpecial) 1
    foreach i {peer new} {
        set data($i,getMaster) master
        set data($i,getName) $i
        set data($i,findITerm$n) $i$n
        set data($i$n,getNet) $n
        set data($i$n,getMTerm) $t
        set data($i$n,isSpecial) [expr {$i eq "peer"}]
    }
}
""" + change + """
if {[catch {
    set rails [ot_hei_special_rails blk master]
""" + bind + """
    ot_hei_mark_supplies new $rails
} err]} {puts $err}
puts "$data(newVDD,isSpecial) $data(newVSS,isSpecial)"
"""
    run = subprocess.run(["tclsh"], input=script, text=True, capture_output=True, check=True)
    assert not run.stderr
    return run.stdout.splitlines()


def test_both_pins_marked():
    assert exercise() == ["1 1"]


@pytest.mark.parametrize("change", [
    "set data(blk,getInsts) {}",
    "set data(master,getType) BLOCK",
    "set data(master,getMTerms) POWER",
    "set data(master,getMTerms) {POWER POWER GROUND}",
    "set data(blk,findNetVDD) NULL",
    "set data(VDD,getSigType) GROUND",
    "set data(VSS,isSpecial) 0",
    "set data(peerVSS,getNet) VDD",
    "set data(peerVDD,isSpecial) 0",
    "set data(peerVSS,getMTerm) POWER",
])
def test_unproven_peer(change):
    msg, flags = exercise(change)
    assert msg.startswith("OT_HEI ") and flags == "0 0"


@pytest.mark.parametrize("bind", [
    "set data(newVDD,getNet) VSS",
    "set data(newVSS,getNet) NULL",
    "set data(newVSS,getMTerm) POWER",
    "set data(new,findITermVDD) NULL",
])
def test_wrong_hb4_connections_do_not_partially_mark(bind):
    msg, flags = exercise(bind=bind)
    assert msg.startswith("OT_HEI wrong ") and flags == "0 0"


@pytest.mark.parametrize("kind", ["CORE", "CORE_SPACER", "CORE_WELLTAP", "CORE_ANTENNACELL"])
@pytest.mark.parametrize("defect", [
    "set data(extra,getMTerms) {POWER GROUND ALT}",
    "set data(extra,getMTerms) {POWER ALT}",
    "set data(extra,getMTerms) {POWER}",
    "set data(auxVSS,isSpecial) 0",
    "set data(auxVDD,getNet) VSS",
])
def test_additional_core_supply_domain(kind, defect):
    peer = """
foreach x {extra aux auxVDD auxVSS ALT} {interp alias {} $x {} db $x}
set data(blk,getInsts) {peer aux}
set data(aux,getName) aux
set data(aux,getMaster) extra
set data(extra,getMTerms) {POWER GROUND}
set data(ALT,getName) VDDA
set data(ALT,getSigType) POWER
foreach name {VDD VSS} {
    set data(aux,findITerm$name) aux$name
    foreach key {getMTerm getNet isSpecial} {set data(aux$name,$key) $data(peer$name,$key)}
}
""" + f"set data(extra,getType) {kind}\n"
    assert exercise(peer) == ["1 1"]
    msg, flags = exercise(peer + defect)
    assert "core supply peer aux" in msg and flags == "0 0"


def test_insert_branches_are_opt_in():
    source = (Path(__file__).parent / "post_route_drv" / "hold_eco_internal_insert.tcl").read_text()
    run = source.split("proc ot_hei_run {} {")[1]
    assert "[info exists ::ot_hei_special_pg] && $::ot_hei_special_pg" in run
    assert run.index("ot_hei_special_rails") < run.index("unset_dont_use")
    mark = "if {$special_pg} { ot_hei_mark_supplies $ni $rails }"
    assert run.index("odb::dbInst_create") < run.index(mark) < run.index("insert_buffer -buffer_cell")
    assert run.rindex(mark) > run.index("insert_buffer -buffer_cell")
    assert run.count(mark) == 2
