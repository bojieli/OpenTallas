"""Tests of explicit, polarity-preserving pre-CTS return-branch trials."""
from pathlib import Path
import shutil
import subprocess

import pytest

SCRIPT = Path(__file__).with_name("return_branch.tcl")
pytestmark = pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")


def run(body):
    source = f"source {{{SCRIPT}}}\n" + """
set path {{wire10 BUF 0 0 3 1}}
for {set j 11} {$j <= 16} {incr j} {
    lappend path [list wire$j BUF 1000 [expr {($j-10)*200000}] 1 1]
}
lappend path {fork BUF 0 1650000 8 0} {neg INV 0 1600000 1 0} {tap BUF 12000 5000 2 1}
""" + body
    result = subprocess.run(["tclsh"], input=source, capture_output=True, timeout=10, text=True)
    assert result.returncode == 0 and not result.stderr, result.stderr
    return result.stdout.strip()


def test_opt_in_no_odb_access_on_source():
    assert run("") == ""


def test_inverter_parity_and_exact_deletion_set():
    assert run("puts [return_branch::select $path 1000]") == (
        "wire10 tap 1 3 {wire11 wire12 wire13 wire14 wire15 wire16} "
        "{0 0} {fork 0 1650000} {12000 5000}"
    )
    assert run("""
lset path 7 1 INV
puts [lindex [return_branch::select $path 1000] 2]
""") == "0"


@pytest.mark.parametrize("change", [
    "lset path 0 5 0",           # protected tail
    "lset path 0 4 11",          # too many final loads
    "lset path 5 5 0",           # protected intermediate
    "lset path 3 4 2",           # an earlier fork must not be removed
    "lset path 7 4 1",           # disconnect would orphan the fork
    "lset path 7 3 1199999",     # no long return
    "lset path 9 2 150000",      # no nearby ancestor
    "lset path 9 4 6",           # already loaded
    "lset path 9 1 INV",         # no buffer tap
])
def test_unsafe_or_unprofitable_return(change):
    assert run(change + "\nputs [llength [return_branch::select $path 1000]]") == "0"


def test_stale_input_fails_before_edit():
    result = run("""
namespace eval ord {proc get_db_block {} {return b}; proc get_db {} {return db}}
proc db {args} {return inv}
proc return_branch::candidate {b n} {return [select $::path 1000]}
set old [return_branch::select $path 1000]
lset path 9 2 12001
puts [catch {return_branch::apply [list $old]} message]
puts $message
""")
    assert result == "1\nreturn_branch: stale or invalid review at wire10"


def test_independent_driver_or_polarity_mismatch_fails():
    result = run("""
proc b {op name} {return $name}
proc return_branch::output {i} {return $i}
proc return_branch::key {net} {return {reg QN 1}}
foreach signature {{reg QN 1} {reg QN 0} {reg Q 1} {other QN 1} {}} {
    puts [catch {return_branch::verify b [dict create wire10 $signature]}]
}
""")
    assert result.splitlines() == ["0", "1", "1", "1", "1"]


@pytest.mark.parametrize("sig, clocked, name, pins, expected", [
    ("SIGNAL", 0, "A", "in out", "out"),
    ("SIGNAL", 0, "A", "in", "NULL"),
    ("SIGNAL", 0, "A", "in out out", "NULL"),
    ("CLOCK", 0, "A", "in out", "NULL"),
    ("SIGNAL", 1, "A", "in out", "NULL"),
    ("SIGNAL", 0, "RESETN", "in out", "NULL"),
])
def test_rejects_control_nets_and_ambiguous_drivers(sig, clocked, name, pins, expected):
    assert run(f"""
proc net {{op}} {{
    switch $op {{
        getSigType {{return {sig}}}
        getITerms {{return {{{pins}}}}}
        getBTerms {{return {{}}}}
        default {{return 0}}
    }}
}}
proc in {{op}} {{
    switch $op {{
        getIoType {{return INPUT}}
        getMTerm {{return in}}
        getName {{return {name}}}
        isClocked {{return {clocked}}}
    }}
}}
proc out {{op}} {{return OUTPUT}}
puts [return_branch::driver net]
""") == expected


def test_disconnected_tail_is_skipped():
    assert run("""
proc b {op name} {return wire7}
proc wire7 {op args} {if {$op eq "getMaster"} {return m}; return y}
proc m {op} {return BUFx2_ASAP7_75t_R}
proc y {op} {return NULL}
puts [llength [return_branch::candidate b wire7]]
""") == "0"


def test_control_beyond_first_repeater_and_cycles():
    assert run("""
proc net {id op} {
    switch $op {
        getId {return $id}
        getSigType {return SIGNAL}
        getITerms {return [list out pin$id]}
        getBTerms {return {}}
        default {return 0}
    }
}
proc out {op} {return OUTPUT}
proc pin {id op} {
    switch $op {
        getIoType {return INPUT}
        getInst {return i$id}
        getMTerm {return pin$id}
        getName {return $::names($id)}
        isClocked {return 0}
    }
}
proc cell {id op args} {
    switch $op {
        getMaster {return i$id}
        getName {return $::masters($id)}
        findITerm {return i$id}
        getNet {return $::outputs($id)}
    }
}
foreach id {0 1 2} {
    interp alias {} n$id {} net $id
    interp alias {} pin$id {} pin $id
    interp alias {} i$id {} cell $id
    set names($id) A
}
array set outputs {0 n1 1 n2 2 n1}
array set masters {1 BUFx2_ASAP7_75t_SL 2 DFFASRHQNx1_ASAP7_75t_R}
foreach names(2) {D CK RESETN SETN} {puts [return_branch::data_tree i0]}
set names(2) A
foreach masters(2) {HB1x1_ASAP7_75t_R CKINVDCx1_ASAP7_75t_R INVx1_ASAP7_75t_R} {
    puts [return_branch::data_tree i0]
}
""").splitlines() == ["1", "0", "0", "0", "0", "0", "0"]


def test_apply_inverts_tail_and_repairs_only_tap_and_tail():
    assert run("""
namespace eval ord {proc get_db_block {} {return b}; proc get_db {} {return db}}
proc db {args} {return inv}
proc b {op name} {return $name}
proc return_branch::candidate {b n} {return [select $::path 1000]}
proc return_branch::key {net} {
    if {$net eq "tapnet"} {return {reg QN 0}}
    if {$net ne "tailnet"} {error "unexpected net"}
    return [list reg QN [expr {($::input eq "forknet") ^ $::invert}]]
}
proc wire10 {op args} {
    if {$op eq "swapMaster"} {
        set ::invert [expr {$args eq "inv"}]
        return $::invert
    }
    return tail$args
}
proc tap {op pin} {return tap$pin}
proc tailA {op args} {
    if {$op eq "disconnect"} {set ::input NULL}
    if {$op eq "connect" && $::input eq "NULL"} {set ::input [lindex $args 0]}
}
proc tailY {op} {return tailnet}
proc tapY {op} {return tapnet}
proc ls_remove {b names} {puts $names; return [llength $names]}
proc ls_repair {b pins} {puts $pins; return [llength $pins]}
set input forknet
set invert 0
set review [list [return_branch::select $path 1000]]
puts [return_branch::apply $review]
puts [list $input $invert]
""").splitlines() == [
        "wire11 wire12 wire13 wire14 wire15 wire16",
        "tailY tapY",
        "RETURN_BRANCH tails 1 removed 6 repair_scope 2",
        "wire10 {reg QN 1}",
        "tapnet 1",
    ]


def test_single_tail_requires_nearby_tap_and_nonempty_load():
    assert run("""
foreach pair {{0 12000} {1 12000} {1 95000} {2 95000}} {
    lassign $pair loads x
    lset path 0 4 $loads
    lset path 9 2 $x
    puts [llength [return_branch::select $path 1000]]
}
""").splitlines() == ["0", "8", "0", "8"]


def test_single_load_tail_only_scanned_on_explicit_input():
    assert run("""
namespace eval ord {proc get_db_block {} {return b}}
proc b {op} {return wire10}
proc wire10 {op} {return wire10}
proc return_branch::candidate {b n single} {
    if {!$single} {return {}}
    lset ::path 0 4 1
    return [select $::path 1000]
}
puts [llength [return_branch::propose]]
puts [llength [return_branch::propose {wire10}]]
""").splitlines() == ["0", "1"]
