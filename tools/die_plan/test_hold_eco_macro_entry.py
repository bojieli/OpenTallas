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
set bincap 0; set binc [dict create]; set binmax 0; set bindbu 1000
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


def test_wire_window_is_opt_in_and_can_follow_entry_search():
    assert 'ot_hei_wire_window' not in eco.drv_tcl(macro_entry_search=True)
    driver = eco.drv_tcl(20, True, True, True)
    assert driver.count('set ::ot_hei_wire_window 1') == 1
    assert driver.index('set ::ot_hei_wire_window 1') < driver.index('source /ro/')


def test_wire_window_rejects_stale_shapes_and_clips_segments():
    assert run_tcl("""
set orig {netA {{M6 -500 2 100 6} {M7 2 -500 6 100} {via 0 0 6 8}}}
foreach changed {{netB {{M6 -500 2 100 6} {M7 2 -500 6 100} {via 0 0 6 8}}}
                 {netA {{M6 -500 2 110 6} {M7 2 -500 6 100} {via 0 0 6 8}}}
                 {netA {{M6 -500 2 100 6} {M7 2 -500 6 100}}} {}} {
    puts [llength [ot_hei_wire_anchors $orig $changed 0 0 20]]
}
puts [lsort [ot_hei_wire_anchors $orig $orig 0 0 20]]
set off {netA {{M6 21 0 50 2} {M7 0 0 4 4} {M3 5 5 5 20} {via 1 0 3 6}}}
puts [llength [ot_hei_wire_anchors $off $off 0 0 20]]
set stub {netA {{M5 -2 2 12 6}}}
puts [lsort -integer -index 0 [ot_hei_wire_anchors $stub $stub 0 0 20]]
""") == ["0"] * 4 + ["{20 -16 4} {20 16 4} {20 4 -16} {20 4 16}", "0", "{4 0 4} {14 10 4}"]


def test_wire_window_requires_complete_chain_with_bounded_length():
    assert run_tcl("""
puts [ot_hei_window_fits 0 0 {{2 0 R0} {6 0 R0}} 2 4 8]
puts [ot_hei_window_fits 0 0 {{2 0 R0}} 2 4 8]
puts [ot_hei_window_fits 0 0 {{2 0 R0} {-6 0 R0}} 2 4 8]
puts [ot_hei_window_fits 0 0 {{7 0 R0}} 1 4 8]
""") == ["1", "0", "0", "0"]


def test_wire_window_rejects_terminal_changes_and_never_splits_the_chain():
    assert run_tcl("""
set orig {data {{M6 -50 -2 50 2}} {{ff Q} {core D}}}
set changed {data {{M6 -50 -2 50 2}} {{newff Q} {core D}}}
puts [llength [ot_hei_wire_anchors $orig $changed 0 0 20]]
# Both windows have one site available. The blocked middle cannot be used.
set rows {{0 0 100 R0 10}}
set occ {0 {{10 90}}}
set mw 10; set guard 0
set bincap 0; set binc [dict create]; set binmax 0; set bindbu 1000
set a [ot_hei_choose 5 0 15 2]
set b [ot_hei_choose 95 0 15 2]
puts [ot_hei_window_fits 5 0 $a 2 $mw 15]
puts [ot_hei_window_fits 95 0 $b 2 $mw 15]
puts [ot_hei_window_fits 5 0 [concat $a $b] 2 $mw 15]
puts $occ
""") == ["0", "0", "0", "0", "0 {{10 90}}"]
