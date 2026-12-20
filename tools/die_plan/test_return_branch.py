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
