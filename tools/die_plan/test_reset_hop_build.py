"""RESET-HOP-BUILD: the planner (reset_hop_build.py) on small netlists, and the Tcl (dump, planner call, apply) in plain tclsh
against a stand-in for the placed database."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_hop_build as H  # noqa: E402

TCL = HERE / "reset_hop_build.tcl"


def F(n, x, y, out="QN", clk="clk"):
    return f"F\t{n}\t{x}\t{y}\t{out}\t{clk}\n"


def D(n, kind, src, x=0, y=0, inv=0):
    return f"D\t{n}\t{kind}\t{src}\t{x}\t{y}\t{inv}\n"


def L(n, load, x, y, kind="async", inv=0, pin="RESETN"):
    return f"L\t{n}\t{load}\t{pin if kind != 'data' else 'D'}\t{x}\t{y}\t{kind}\t{inv}\n"


def final_position(actions, pos):
    """replay the actions: register positions and, for every moved load pin, its driver"""
    drv = {}
    for a in actions:
        if a[0] in ("NEW", "STAGE"):
            pos[a[1]] = a[3]
        elif a[0] == "AT":
            pos[a[1]] = a[2]
        else:
            drv[(a[1], a[2])] = a[3]
    return drv


def test_far_sinks_get_copies_and_every_hop_is_within_reach():
    sinks = {"a": (100, 0), "b": (500, 0), "c": (0, 520), "d": (550, 20)}
    text = F("root", 0, 0) + D("root", "ff", "cfg", 10, 0) + "".join(L("root", n, *p) for n, p in sinks.items())
    actions, rep = H.solve(text)
    assert rep["over_before"] == 3 and rep["over_after"] == 0 and rep["stages"] == 0 and rep["copies"] >= 1
    pos = {"root": (0, 0)}
    drv = final_position(actions, pos)
    for n, p in sinks.items():
        d = drv.get((n, "RESETN"), "root")
        assert H.l1(pos[d], p) <= 300, (n, d)
        assert H.l1(pos[d], (10, 0)) <= 300                      # the copy's data leg from the source outside the chain


def test_relay_chain_is_respread_bottom_up_without_new_latency():
    # a -> b -> c -> async pin 800 um away: three movable registers cover it, no stage
    text = F("a", 0, 0) + D("a", "ff", "src", 0, 0) + F("b", 10, 0) + D("b", "ff", "a", 0, 0) + F("c", 20, 0) \
        + D("c", "ff", "b", 10, 0) + L("a", "b", 10, 0, "data") + L("b", "c", 20, 0, "data") + L("c", "s", 800, 0)
    _actions, rep = H.solve(text)
    assert rep["over_after"] == 0 and rep["need_stages"] == [] and rep["stages"] == 0 and rep["added_reset_cycles"] == 0


def test_port_fed_source_short_of_depth_is_reported_then_staged():
    text = F("cap", 0, 0) + D("cap", "port", "rst_i", 0, 0) + F("pad", 100, 0) + D("pad", "ff", "cap", 0, 0) \
        + L("cap", "pad", 100, 0, "data") + L("pad", "s", 1100, 0)
    _a, rep = H.solve(text)
    assert rep["over_after"] > 0 and rep["need_stages"][0]["stages"] >= 2 and rep["stages"] == 0
    actions, rep = H.solve(text, add_stages=True)
    assert rep["over_after"] == 0 and rep["stages"] == rep["added_reset_cycles"] >= 2
    assert sum(a[0] == "STAGE" for a in actions) == rep["stages"]
    assert not any(a[0] == "NEW" and a[2] == "cap" for a in actions)          # the capture register is never copied


def test_copies_are_limited_in_loads_and_use_the_nearest_clock_tap():
    text = F("root", 0, 0, clk="clk_t1") + F("other", 300, 300, clk="clk_t9") + D("root", "ff", "cfg") \
        + "".join(L("root", f"s{i}", 250 + i % 3, 250) for i in range(70))
    actions, rep = H.solve(text, max_loads=32)
    new = [a for a in actions if a[0] == "NEW"]
    # 70 sinks, 32 a copy: the unloaded register itself moves to the first group, two copies take the rest
    moved = [a for a in actions if a[0] == "AT"]
    assert len(moved) == 1 and len(new) == 2 and all(a[-1] == "clk_t9" for a in new + moved) and rep["over_after"] == 0


# a stand-in for the database: instances, their pins and nets; only what reset_hop_build.tcl calls
FAKE = r"""
namespace eval ord {proc get_db_block {} {return blk}}
namespace eval odb {
  proc dbInst_create {b master name} { newinst $name $master 0 0 ; return I:$name }
  proc dbNet_create {b name} { newnet $name; return N:$name }
}
set ::insts {}; set ::env(RESULTS_DIR) $::dir
array set ::at {}; array set ::conn {}; array set ::master {}
proc pins {master} { switch -glob $master { HARD* {return {rst_n}} DFF* {return {D CLK RESETN QN}} INV* {return {A Y}} SINK* {return {RESETN CLK}} } }
proc blk {m args} { switch $m { getDbUnitsPerMicron {return 1000} getInsts {return $::insts} findInst {return I:[lindex $args 0]}
  findNet {return N:[lindex $args 0]} getBlockages {return {}} getDb {return thedb} } }
proc thedb {m} {return lib}
proc lib {m args} { switch $m { getLibs {return lib} findMaster {return MASTER:[lindex $args 0]} } }
proc newnet {n} { if {![llength [info commands N:$n]]} { interp alias {} N:$n {} net_m $n } }
proc net_m {n m} { switch $m { getName {return $n} getSigType {return SIGNAL} getBTerms {return {}}
  getITerms { set r {}; foreach k [lsort [array names ::conn]] { if {$::conn($k) eq $n} { lappend r T:$k } }; return $r } } }
proc newinst {name master x y} {
  regsub {^MASTER:} $master {} master
  if {[regexp {^M:(.*)} $master -> of]} { set master $::master($of) }
  lappend ::insts I:$name; set ::master($name) $master; set ::at($name) [list $x $y]
  interp alias {} I:$name {} inst_m $name
  interp alias {} M:$name {} master_m $master
  foreach p [pins $master] { interp alias {} T:$name/$p {} term_m $name $p; interp alias {} P:$name/$p {} mterm_m $p }
}
proc master_m {master m} { switch $m { getName {return $master} isSequential {return [expr {![string match INV* $master]}]} isBlock {return [string match HARD* $master]}
  getWidth - getHeight {return 0} } }
proc inst_m {name m args} { switch $m { getName {return $name} getMaster {return M:$name} getPlacementStatus {return PLACED}
  getITerms { set r {}; foreach p [pins $::master($name)] { lappend r T:$name/$p }; return $r }
  findITerm {return T:$name/[lindex $args 0]} getBBox { interp alias {} B:$name {} box_m $name; return B:$name }
  setLocation { set ::at($name) [list [expr {[lindex $args 0]/1000.0}] [expr {[lindex $args 1]/1000.0}]] } setPlacementStatus {} } }
proc box_m {name m} { lassign $::at($name) x y; switch $m { xMin - xMax {return [expr {$x*1000}]} yMin - yMax {return [expr {$y*1000}]} } }
proc mterm_m {p m} { switch $m { getName {return $p} getSigType {return [expr {$p eq "CLK" ? "CLOCK" : "SIGNAL"}]} } }
proc term_m {name p m args} {
  set out [expr {$p in {QN Y}}]
  switch $m { getInst {return I:$name} getMTerm {return P:$name/$p} isOutputSignal {return $out} isInputSignal {return [expr {!$out}]}
    getNet { return [expr {[info exists ::conn($name/$p)] ? "N:$::conn($name/$p)" : "NULL"}] }
    connect { regsub {^N:} [lindex $args 0] {} n; set ::conn($name/$p) $n }
    disconnect { unset -nocomplain ::conn($name/$p) } getAvgXY {return {0 0 0}} } }
proc inst {name master x y conns} { newinst $name $master $x $y; foreach {p n} $conns { newnet $n; set ::conn($name/$p) $n } }
"""


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_tcl_dumps_plans_and_applies_on_the_database(tmp_path):
    design = "\n".join([
        "inst cfg DFFx 10 0 {D d0 CLK clk_t1 QN nc}",
        "inst root DFFx 0 0 {D nc CLK clk_t1 QN q}",
        "inst near SINKx 100 0 {RESETN q}",
        "inst far SINKx 550 0 {RESETN q}",
        "inst core HARDx 0 500 {rst_n q}",
        "set ::ot_hb_noauto 1",
        f"source {{{TCL}}}",
        "puts APPLIED=[ot_reset_hop_build blk 300.0]",
        "puts CORE=$::conn(core/rst_n)",
        "puts FAR=$::conn(far/RESETN) ; puts NEAR=$::conn(near/RESETN)",
        "foreach {k n} [array get ::conn] { if {$n eq $::conn(far/RESETN) && [string match */QN $k]} { set c [lindex [split $k /] 0] } }",
        "puts COPY=$c ; puts AT=$::at($c) ; puts D=$::conn($c/D) ; puts CLK=$::conn($c/CLK)",
    ])
    f = tmp_path / "t.tcl"
    f.write_text(f"set ::dir {{{tmp_path}}}\n" + FAKE + design + "\n")
    r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr
    out = dict(x.split("=", 1) for x in r.stdout.splitlines() if "=" in x and x.split("=")[0].isupper())
    assert out["APPLIED"] == "4" and out["NEAR"] == "q" and out["FAR"] != "q" and out["CORE"] != "q"      # the macro's rst_n is a reset sink
    assert "_rtap_h" in out["COPY"] and out["D"] == "nc" and out["CLK"] == "clk_t1"
    x, y = map(float, out["AT"].split())
    assert abs(550 - x) + abs(y) <= 300 and abs(10 - x) + abs(y) <= 300


def test_leaf_kits_get_the_build_before_the_check(tmp_path):
    import gen_phys as G
    hook = G.reset_last_hop_hook("ot_s81sl_leaf__t47", tmp_path)
    assert 0 <= hook.index("source /work/reset_hop_build.tcl") < hook.index("source /work/reset_last_hop.tcl")
    assert all((tmp_path / f).is_file() for f in ("reset_hop_build.tcl", "reset_hop_build.py", "reset_last_hop.tcl"))
    assert G.reset_last_hop_hook("ot_other__t1", tmp_path) == ""


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_tcl_is_off_by_default(tmp_path):
    f = tmp_path / "t.tcl"
    f.write_text(f"source {{{TCL}}}\nputs DONE\n")          # no database at all: unless asked for, nothing touches it
    r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0 and "DONE" in r.stdout, r.stderr


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_legalisation_that_moves_a_copy_away_is_repaired_in_the_next_round(tmp_path):
    design = "\n".join([
        "inst cfg DFFx 10 0 {D d0 CLK clk_t1 QN nc}",
        "inst root DFFx 0 0 {D nc CLK clk_t1 QN q}",
        "inst near SINKx 100 0 {RESETN q}",
        "inst far SINKx 550 0 {RESETN q}",
        "set ::env(OT_RST_HOP_BUILD) 1",
        "set ::calls 0",
        # the legaliser throws the first copy 80 um away from its sink, once
        "proc detailed_placement {} { if {[incr ::calls] == 1} { foreach n [array names ::at *_rtap_h*] { set ::at($n) {170 0} } } }",
        f"source {{{TCL}}}",
        "puts DRIVER=$::conn(far/RESETN) ; puts CALLS=$::calls",
        "foreach {k n} [array get ::conn] { if {$n eq $::conn(far/RESETN) && [string match */QN $k]} { puts AT=$::at([lindex [split $k /] 0]) } }",
    ])
    f = tmp_path / "t.tcl"
    f.write_text(f"set ::dir {{{tmp_path}}}\n" + FAKE + design + "\n")
    r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr
    out = dict(x.split("=", 1) for x in r.stdout.splitlines() if x.split("=")[0] in ("DRIVER", "CALLS", "AT"))
    x, y = map(float, out["AT"].split())
    assert out["CALLS"] == "2" and abs(550 - x) + abs(y) <= 300 and "RESET-HOP-BUILD settled" in r.stdout


def test_a_stage_left_beside_its_sinks_moves_toward_the_capture_register():
    text = F("cap", 0, 0) + D("cap", "port", "rst_i", 0, 0) + F("st0", 500, 0) + D("st0", "ff", "cap", 0, 0) \
        + F("st1", 520, 0) + D("st1", "ff", "st0", 500, 0) + L("cap", "st0", 500, 0, "data") + L("st0", "st1", 520, 0, "data") \
        + L("st1", "s", 700, 0)
    actions, rep = H.solve(text)
    assert rep["over_before"] == 1 and rep["over_after"] == 0 and rep["stages"] == 0
    assert any(a[0] == "AT" and a[1] == "st0" and a[2][0] <= 300 for a in actions)


def test_plan_rows_are_dropped_and_depth_added(tmp_path):
    import json
    import reset_hop_rows as R
    plan = dict(partition_types={"ot_s81sl_leaf__a": dict(relay_split=[dict(flop="f", clones=[])], relay_sites={"f__rs1": [1, 2], "keep": [3, 4]}),
                                 "ot_s81sl_leaf__b": dict(relay_split=[dict(flop="g", clones=[])])})
    p, o = tmp_path / "p.json", tmp_path / "o.json"
    p.write_text(json.dumps(plan))
    assert R.main([str(p), str(o), "--types", "ot_s81sl_leaf__a", "--depth", "ot_s81sl_leaf__a:lpad_leafdn_i0:d:594:3"]) == 0
    got = json.loads(o.read_text())["partition_types"]
    a = got["ot_s81sl_leaf__a"]
    assert "relay_split" not in a and a["relay_sites"] == {"keep": [3, 4]} and got["ot_s81sl_leaf__b"] == plan["partition_types"]["ot_s81sl_leaf__b"]
    assert a["relay_depth"][0]["D"] == 3 and a["relay_depth"][0]["bits"] == [594, 594]
    with pytest.raises(ValueError):
        R.apply(plan, ["ot_other__t"])


def test_a_seat_inside_a_macro_is_moved_out_and_the_group_split_when_needed():
    # one register, two sinks on either side of a macro that covers the point between them: a seat in the macro would be
    # thrown out by the legaliser to the same side every round
    text = F("root", 750, 0) + D("root", "ff", "cfg", 750, 0) + L("root", "a", 320, 0) + L("root", "b", 700, 0) \
        + "B\t540\t-200\t600\t200\n"
    actions, rep = H.solve(text)
    assert rep["over_after"] == 0
    seats = [a[3] if a[0] == "NEW" else a[2] for a in actions if a[0] in ("NEW", "AT")]
    assert seats and not any(540 < p[0] < 600 and -200 < p[1] < 200 for p in seats)
    drv = {(a[1], a[2]): a[3] for a in actions if a[0] == "MOVE"}
    pos = {a[1]: (a[3] if a[0] == "NEW" else a[2]) for a in actions if a[0] in ("NEW", "AT")}
    for n, p in (("a", (320, 0)), ("b", (700, 0))):
        d = drv.get((n, "RESETN"), "root")
        assert H.l1(pos.get(d, (750, 0)), p) <= 300


def _stage_values(out, d_inv, v):
    """replay a staged build on logic values: -> (value at head's data pin before, after)"""
    text = F("cap", 0, 0, out) + D("cap", "port", "rst_i", 0, 0, d_inv) + L("cap", "s", 1400, 0)
    actions, rep = H.solve(text, add_stages=True)
    assert rep["stages"] >= 2
    before = v ^ d_inv
    d_value, inverts = {"cap": before}, int(out == "QN")
    for a in actions:
        if a[0] in ("NEW", "STAGE"):
            d_value[a[1]] = d_value[a[2]]                              # a copy takes the data net the register has now
        elif a[0] == "MOVE" and a[2] == "D":
            d_value[a[1]] = d_value[a[3]] ^ inverts ^ a[4]             # register output, then the inverter the move asks for
    return before, d_value["cap"]


@pytest.mark.parametrize("out", ["Q", "QN"])
@pytest.mark.parametrize("d_inv", [0, 1])              # 1 = the planted case: an inverter between the source and the head
@pytest.mark.parametrize("v", [0, 1])
def test_stages_keep_the_polarity_of_the_reset(out, d_inv, v):
    before, after = _stage_values(out, d_inv, v)
    assert before == after


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_tcl_stages_behind_an_inverter_keep_the_reset_value(tmp_path):
    (tmp_path / "DO_NOT_COUNT").write_text("x")
    design = "\n".join([
        "inst cfg DFFx 0 0 {D d0 CLK clk_t1 QN q0}",
        "inst other DFFx 5 0 {D q0 CLK clk_t1 QN nc}",            # cfg feeds more than the reset: it is a fixed source
        "inst inv0 INVx 10 0 {A q0 Y q0b}",
        "inst root DFFx 20 0 {D q0b CLK clk_t1 QN q}",
        "inst far SINKx 1300 0 {RESETN q}",
        "proc val {n} { foreach k [lsort [array names ::conn]] { if {$::conn($k) ne $n} continue; lassign [split $k /] i p",
        "  if {$p eq \"Y\"} { return [expr {![val $::conn($i/A)]}] } ; if {$p eq \"QN\"} { if {$i eq \"cfg\"} { return 1 } ; return [expr {![val $::conn($i/D)]}] } }",
        "  error \"no driver of $n\" }",
        "puts BEFORE=[val $::conn(far/RESETN)]",
        "set ::ot_hb_noauto 1 ; set ::env(OT_RST_HOP_ADD_STAGES) 1",
        f"set ::ot_rst_hop_kit {{{tmp_path}}}",
        f"source {{{TCL}}}",
        "ot_reset_hop_build blk 300.0",
        "puts AFTER=[val $::conn(far/RESETN)] ; puts STAGES=[llength [array names ::at *_rtap_hs*]]",
    ])
    f = tmp_path / "t.tcl"
    f.write_text(f"set ::dir {{{tmp_path}}}\n" + FAKE + design + "\n")
    r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr
    out = dict(x.split("=", 1) for x in r.stdout.splitlines() if x.split("=")[0] in ("BEFORE", "AFTER", "STAGES"))
    assert int(out["STAGES"]) >= 2 and out["AFTER"] == out["BEFORE"]
