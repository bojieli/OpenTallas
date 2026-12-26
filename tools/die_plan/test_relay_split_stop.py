"""RELAY-SPLIT-STOP (S81-LEAF, COORD 12-25): a relay_split entry that is not found or not applied stops the kit and names the source and the sink's real
driver.  The real Tcl of the kit runs on a small netlist in memory."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_istations as KI  # noqa: E402
import schema as S  # noqa: E402

pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh")

# a database in memory with the calls the kit makes: instance = {master pins...}, a pin's net is a variable
DB = r"""
proc is_dff_reset {} {}
set nets {}; set insts {}
proc mkinst {name master} {
  global insts; set h "I:$name"; lappend insts $h; set ::M($h) $master; set ::P($h) {}
  if {[string match *DFF* $master]} { set l {{CLK CLOCK 0} {D SIGNAL 0} {RESETN RESET 0} {QN SIGNAL 1} {VDD POWER 0}} } else { set l {{A SIGNAL 0} {Y SIGNAL 1} {VSS GROUND 0}} }
  foreach p $l { lassign $p n t o; set i "T:$name/$n"; lappend ::P($h) $i; set ::T($i) [list $h $n $t $o]; set ::N($i) NULL
    interp alias {} $i {} iterm $i; interp alias {} "MT:$name/$n" {} mterm $i }
  interp alias {} $h {} inst $h
  interp alias {} "MA:$h" {} master $h
  return $h
}
proc master {h m} { return $::M($h) }
proc mterm {i m} { lassign $::T($i) h n t o; if {$m eq "getName"} { return $n }; return $t }
proc iterm {i m args} { lassign $::T($i) h n t o
  switch $m { isOutputSignal { return $o } getMTerm { return "MT:[string range $i 2 end]" } getNet { return $::N($i) } getInst { return $h }
    disconnect { set k [lsearch -exact $::L($::N($i)) $i]; set ::L($::N($i)) [lreplace $::L($::N($i)) $k $k]; set ::N($i) NULL }
    connect { if {$::N($i) ne "NULL"} { iterm $i disconnect }; set ::N($i) [lindex $args 0]; lappend ::L([lindex $args 0]) $i } } }
proc inst {h m args} { switch $m { getName { return [string range $h 2 end] } getMaster { return "MA:$h" } getITerms { return $::P($h) }
    findITerm { return "T:[string range $h 2 end]/[lindex $args 0]" } getLocation { return {0 0} } isFixed - isDoNotTouch { return 0 } default {} } }
proc net {h m} { switch $m { getName { return [string range $h 2 end] } getITerms { return $::L($h) } getBTerms { return $::B($h) } isDoNotTouch { return 0 } } }
proc mknet {n {port {}}} { set h "N:$n"; set ::L($h) {}; set ::B($h) {}; if {$port ne ""} { set ::B($h) "B:$port"; interp alias {} "B:$port" {} bt $port }
  interp alias {} $h {} net $h; return $h }
proc bt {p m} { return $p }
namespace eval odb {
  proc dbInst_create {b ma n} { if {"I:$n" in $::insts} { return NULL }; return [mkinst $n [$ma getName]] }
  proc dbNet_create {b n} { return [mknet $n] }
}
proc blk {m} { return $::insts }
set ff_blk blk
proc wire {net args} { foreach t $args { "T:$t" connect "N:$net" } }
# u_rr.src -> sinks a, b; other -> c through two buffers; d hangs on a port
foreach n {src other a b c d} { mkinst "u_rr.$n\$_DFF_P_" DFFASRHQNx1; }
foreach n {b0 b1} { mkinst $n BUFx2 }
foreach n {q o n0 n1} { mknet $n }; mknet pn rst_in
wire q {u_rr.src$_DFF_P_/QN} {u_rr.a$_DFF_P_/RESETN} {u_rr.b$_DFF_P_/RESETN}
wire o {u_rr.other$_DFF_P_/QN} b0/A
wire n0 b0/Y b1/A
wire n1 b1/Y {u_rr.c$_DFF_P_/RESETN}
wire pn {u_rr.d$_DFF_P_/RESETN}
set is_miss {}
"""


def run(tmp_path, rows, tcl=None, setup=""):
    KI._check_split("t", rows)
    f = tmp_path / "k.tcl"
    f.write_text(DB + setup + (tcl or KI.RELAY_SPLIT_TCL) + KI._split_call(rows) + '\nputs "MOVED [net N:ot_rss_00000_q getITerms]"\nputs DONE\n')
    p = subprocess.run(["tclsh", str(f)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def row(sinks, flop="u_rr.src", **k):
    return {"flop": flop, "clones": [{"name": flop + "__rs1", "sinks": sinks}], **k}


def test_right_row_is_applied(tmp_path):
    rc, out = run(tmp_path, [row(["u_rr.a"])])
    assert rc == 0 and "DONE" in out and "MISS" not in out and "u_rr.a$_DFF_P_/RESETN" in out.split("MOVED")[1]


@pytest.mark.parametrize("sink, driver", [("u_rr.c", "RESETN<-u_rr.other$_DFF_P_ through 2 buffers"), ("u_rr.d", "RESETN<-port rst_in")])
def test_wrong_source_stops_and_names_the_real_driver(tmp_path, sink, driver):
    rc, out = run(tmp_path, [row(["u_rr.a", sink])])
    assert rc and "DONE" not in out and "OT_RELAY_SPLIT_STOP 1 " in out
    ln = [x for x in out.splitlines() if x.startswith("OT_RELAY_SPLIT_MISS")]
    assert len(ln) == 1 and "source u_rr.src entry %s:" % sink in ln[0] and driver in ln[0] and "CLK" not in ln[0]


@pytest.mark.parametrize("r, why", [
    (row(["u_rr.nosuch"]), "entry u_rr.nosuch: sink (copy u_rr.src__rs1) is not in the netlist"),
    (row(["u_rr.a"], "u_rr.gone"), "source u_rr.gone entry u_rr.gone: source register is not in the netlist")])
def test_missing_names_stop(tmp_path, r, why):
    rc, out = run(tmp_path, [r])
    assert rc and why in out and "OT_RELAY_SPLIT_STOP 1 " in out


def test_copy_that_exists_already_stops(tmp_path):
    rc, out = run(tmp_path, [row(["u_rr.a"])], setup="mkinst {u_rr.src__rs1$_DFF_P_} DFFASRHQNx1\n")
    assert rc and "entry u_rr.src__rs1: copy could not be made" in out


def test_source_without_output_stops(tmp_path):
    rc, out = run(tmp_path, [row(["u_rr.a"], "u_rr.a")])
    assert rc and "source register drives no net" in out


def test_one_wrong_row_among_right_ones(tmp_path):
    rc, out = run(tmp_path, [row(["u_rr.a"]), row(["u_rr.b"], "u_rr.other")])
    assert rc and "OT_RELAY_SPLIT_STOP 1 " in out and "source u_rr.other entry u_rr.b" in out and "RESETN<-u_rr.src$_DFF_P_" in out


def test_exception_only_by_name(tmp_path):
    rc, out = run(tmp_path, [row(["u_rr.a", "u_rr.c"], absent_ok=["u_rr.c"], note="c moves with T30")])
    assert rc == 0 and "DONE" in out and "OT_RELAY_SPLIT_ABSENT_OK source u_rr.src entry u_rr.c" in out
    rc, out = run(tmp_path, [row(["u_rr.c", "u_rr.d"], absent_ok=["u_rr.c"], note="x")])
    assert rc and "OT_RELAY_SPLIT_STOP 1 " in out and "MISS source u_rr.src entry u_rr.d" in out
    rc, out = run(tmp_path, [row(["u_rr.a"], absent_ok=["u_rr.a"], note="x"), row(["u_rr.a"], "u_rr.other")])      # another row's exception
    assert rc and "source u_rr.other entry u_rr.a" in out


def test_the_warn_switch_does_not_open_it(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_HOOK_COVERAGE", "warn")
    assert run(tmp_path, [row(["u_rr.c"])])[0]


@pytest.mark.parametrize("bad", [dict(absent_ok=["u_rr.zz"], note="x"), dict(absent_ok=["u_rr.a"]), dict(absent_ok="u_rr.a", note="x")])
def test_exception_needs_a_name_of_the_row_and_a_note(bad):
    with pytest.raises(SystemExit):
        KI._check_split("t", [row(["u_rr.a"], **bad)])


def test_rows_without_an_exception_keep_their_text():
    assert KI._split_call([row(["u_rr.a"])]).startswith("rs_split_all [list ")


def test_schema_knows_the_key():
    p = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_split"]["items"]["properties"]
    disk = json.loads((HERE / "die_plan.schema.json").read_text())["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_split"]["items"]["properties"]
    assert p["absent_ok"] == disk["absent_ok"]


@pytest.mark.parametrize("old", [
    r'; lappend bad \[list \$fk \$fk "source register \[expr.*?\}\]"\]', r'; lappend bad \[list \$fk \$fk "source register drives no net"\]',
    r'; lappend bad \[list \$fk \$ck "copy could not be made \(name in use\?\)"\]', r'; lappend bad \[list \$fk \$sk "sink \(copy.*?unique"\]',
    r'; lappend bad \[list \$fk \$sk "source does not drive.*?\]"\]', r'\n  rs_split_stop \$bad', r'if \{\$n\} \{ error [^\n]*'])
def test_every_part_is_needed(tmp_path, old):
    tcl, n = re.subn(old, "", KI.RELAY_SPLIT_TCL)
    assert n == 1
    cases = [([row(["u_rr.c"])], ""), ([row(["u_rr.nosuch"])], ""), ([row(["u_rr.a"], "u_rr.gone")], ""), ([row(["u_rr.a"], "u_rr.a")], ""),
             ([row(["u_rr.a"])], "mkinst {u_rr.src__rs1$_DFF_P_} DFFASRHQNx1\n")]
    assert not all(run(tmp_path, r, tcl, s)[0] and "STOP" in run(tmp_path, r, tcl, s)[1] for r, s in cases)
