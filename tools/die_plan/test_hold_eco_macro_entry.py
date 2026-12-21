"""Run the production Tcl geometry and slot search without a design database."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as eco  # noqa: E402


def run_tcl(script):
    source = (HERE / "post_route_drv/hold_eco_internal_insert.tcl").read_text()
    result = subprocess.run(["tclsh"], input=source.split("proc ot_hei_run")[0] + script,
                            text=True, capture_output=True, check=True)
    assert not result.stderr
    return result.stdout.splitlines()


def test_four_edge_crossings_and_rejections():
    assert run_tcl("""
set rect {0 0 200 200}
foreach seg {{-30 99 100 101} {100 99 230 101} {99 -30 101 100} {99 100 101 215}} {
  puts [ot_hei_entry $rect $seg 100 100 20]
}
# Within, outside, tangent, through, too far sideways, square.
foreach seg {{40 99 100 101} {-40 99 -1 101} {-5 99 0 101} {-30 99 230 101} {-30 122 70 124} {-2 98 2 102}} {
  puts [llength [ot_hei_entry $rect $seg 100 100 20]]
}
puts [llength [ot_hei_entry $rect {100 99 230 101} 1 100 20]]
""") == ["100 -20 100", "100 220 100", "100 100 -20", "100 100 215"] + ["0"] * 7


def test_failed_chain_does_not_consume_sites():
    assert run_tcl("""
set rows {{100 0 270 R0 10}}
set occ {100 {{0 210} {250 270}}}
set mw 20
set guard 0
puts [llength [ot_hei_choose 100 100 20 2]]
puts [llength [ot_hei_choose 220 100 20 3]]
puts $occ
puts [ot_hei_choose 220 100 20 2]
""") == ["0", "2", "100 {{0 210} {250 270}}", "{210 100 R0} {230 100 R0}"]


def test_macro_entry_requires_explicit_setting():
    assert eco.drv_tcl() == eco.DRV
    assert "macro_entry_search" not in eco.drv_tcl(20, avoid_frozen_m2=True)
    driver = eco.drv_tcl(20, avoid_frozen_m2=True, macro_entry_search=True)
    source = driver.index("source /ro/hold_eco_internal_insert.tcl")
    for flag in ("avoid_frozen_m2", "macro_entry_search"):
        assert driver.index("set ::ot_hei_" + flag + " 1") < source
