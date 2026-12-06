"""clk_region_trim.tcl (CLK-REBAL): opt-in guard, spec check, and the private-feed walk on a stub netlist (tclsh)."""
import shutil, subprocess, pathlib, pytest
TCL = pathlib.Path(__file__).with_name("clk_region_trim.tcl")

def run(body):
    if not shutil.which("tclsh"): pytest.skip("no tclsh")
    return subprocess.run(["tclsh"], input=body, capture_output=True, text=True)

def test_noop_without_env():
    r = run("source {%s}\nputs OK\n" % TCL)
    assert r.returncode == 0 and r.stdout.strip() == "OK", r.stderr

def test_bad_count_is_error():
    r = run("namespace eval ord { proc get_db_block {} { return b } }\nset env(OT_CLK_TRIM) root:0\n"
            "if {[catch {source {%s}} m]} { puts $m }\n" % TCL)
    assert "OT_CLK_TRIM_BAD" in r.stdout, r.stdout + r.stderr

def test_inverters_leave_in_pairs():
    body = """source {%s}
namespace eval ord { proc get_db_block {} { return b } }
proc b {args} {}
namespace eval ot_ctrim {}
proc ot_ctrim::private_pads {blk root} { return {i1 i2 i3} }
proc ot_ctrim::isinv {i} { return 1 }
proc ot_ctrim::bypass {blk i} { puts "bypass $i" }
ot_ctrim::run root:3
""" % TCL
    r = run(body)
    assert r.stdout.split("\n")[:2] == ["bypass i1", "bypass i2"] and "removed 2 requested 3" in r.stdout and "bypass i3" not in r.stdout, r.stdout + r.stderr
