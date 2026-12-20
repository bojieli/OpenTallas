"""Ensure a distant reset stage cannot force the receiving DFF box over its limit."""

import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import schema  # noqa: E402


def test_guard_config(monkeypatch):
    monkeypatch.delenv("OT_TAP_SPAN_UM", raising=False)
    for doc in (schema.SCHEMA, json.loads((HERE / "die_plan.schema.json").read_text())):
        props = doc["properties"]["partition_types"]["additionalProperties"]["properties"]
        assert props["clock"]["properties"]["tap_reset_span_guard"] == {"type": "boolean"}
    cfg = dict(tap_reset_split=True, tap_span_um=300)
    assert not gen_phys.tap_reset_span_exports({"clock": cfg})
    cfg["tap_reset_span_guard"] = True
    assert gen_phys.tap_reset_span_exports({"clock": cfg}) == ["export OT_TAP_RESET_SPAN_GUARD = 1"]
    for bad in (
        dict(tap_reset_split=False),
        dict(tap_span_um=None),
        dict(tap_span_um=float("inf")),
        dict(tap_reset_span_guard=1),
        dict(tap_reset_split_depth=6),
        dict(tap_reset_split_launch=True),
        dict(tap_reset_split_max_taps=10),
    ):
        with pytest.raises(ValueError):
            gen_phys.tap_reset_span_exports({"clock": cfg | bad})


@pytest.mark.skipif(not shutil.which("tclsh"), reason="needs Tcl")
def test_tcl_dff_span_guard(tmp_path):
    guard = (HERE / "tap_reset_affinity.tcl").read_text().rsplit("::ot_tap_rst::run", 1)[0]
    clock = (HERE / "clock_taps.tcl").read_text()
    geom = clock[clock.index("proc ct_span_fits "):clock.index("# CT_SPAN_END")]
    test = tmp_path / "span.tcl"
    test.write_text(geom + guard + """
foreach k [array names ::env OT_TAP_*] {unset ::env($k)}
if {[::ot_tap_rst::span_limit 1000] != 0} {error default}
set ::env(OT_TAP_RESET_SPAN_GUARD) 1
set ::env(OT_TAP_SPAN_UM) 300
if {![catch {::ot_tap_rst::span_limit 1000}]} {error missing-split}
set ::env(OT_TAP_RESET_SPLIT) 1
foreach {k v} {DEPTH 5 MIN 2 MAX_TAPS 8 LAUNCH 1} {
 set ::env(OT_TAP_RESET_SPLIT_$k) $v
 if {![catch {::ot_tap_rst::span_limit 1000}]} {error unsafe-split}
 unset ::env(OT_TAP_RESET_SPLIT_$k)
}
set limit [::ot_tap_rst::span_limit 1000]
if {$limit != 300000} {error wrong-units}
proc dst {op} {return $::members}
proc port {op} {return INPUT}
proc master {op} {dict get {getName DFFHQ isBlock 0} $op}
proc cell {n x y op} {
 switch -- $op {
  getMTerm {return port}
  getMaster {return master}
  getBBox - getInst {return $n}
  xMin - xMax {return $x}
  yMin - yMax {return $y}
  default {error $op}
 }
}
foreach {n x y} {origin 0 0 edge 200000 100000 far 200000 100001 reset 240000 50000} {
 proc $n {op} [format {tailcall cell %s %d %d $op} $n $x $y]
}
set members {origin}
if {![::ot_tap_rst::fits dst edge $limit]} {error rejected-exact-span}
if {[::ot_tap_rst::fits dst far $limit]} {error excessive}
if {![::ot_tap_rst::fits dst reset $limit]} {error legal}
lappend members edge
if {[::ot_tap_rst::fits dst reset $limit]} {error stale-box}
""")
    subprocess.run(["tclsh", test], check=True)


@pytest.mark.skipif(not shutil.which("tclsh"), reason="needs Tcl")
def test_guard_defers_only_excessive_affinity_changes(tmp_path):
    script = (HERE / "tap_reset_affinity.tcl").read_text().rsplit("::ot_tap_rst::run", 1)[0]
    test = tmp_path / "move.tcl"
    test.write_text(script + """
foreach k [array names ::env OT_TAP_*] {unset ::env($k)}
namespace eval ord {
 proc get_db_block {} {return block}
 proc get_db_tech {} {return tech}
}
proc tech {op} {return 1000}
proc block {op args} {
 if {$op eq "getInsts"} {return src}
 if {$op eq "findNet"} {return [lindex $args 0]}
 error $op
}
proc src {op} {dict get {getMaster master getITerms {clock q} getName flop} $op}
proc master {op} {dict get {isBlock 0 getName DFFHQ} $op}
proc clock {op args} {
 switch -- $op {
  getMTerm {return clock}
  getName {return CLK}
  getNet {return $::tap}
  disconnect {set ::tap NULL}
  connect {set ::tap [lindex $args 0]}
  isOutputSignal {return 0}
  default {error $op}
 }
}
proc q {op} {dict get {getMTerm q getName Q getNet rst isOutputSignal 1} $op}
proc cap {op} {dict get {getInst cap getITerms cap getMTerm cap getName CLK getNet dst} $op}
proc orig {op} {return orig}
proc dst {op} {return dst}
set ct_taps {{orig orig} {dst dst}}
proc ::ot_tap_rst::fwd {args} {return {{cap cap} 0}}
proc ::ot_tap_rst::fits {dst inst limit} {return $::fits}
proc run {enabled fits expected} {
 set ::fits $fits
 set ::tap orig
 set ::env(OT_TAP_RESET_SPAN_GUARD) $enabled
 set ::env(OT_TAP_RESET_SPLIT) 1
 set ::env(OT_TAP_SPAN_UM) 300
 ::ot_tap_rst::run
 if {$::tap ne $expected} {error "expected $expected but found $::tap"}
}
run 0 0 dst
run 1 1 dst
run 1 0 orig
""")
    subprocess.run(["tclsh", test], check=True)
