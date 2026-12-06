"""Keep sinks on one CTS input net individually addressable after site snapping."""
from pathlib import Path
import subprocess


def test_snapped_rck_siblings_have_distinct_sites():
    source = Path(__file__).with_name("rck_star.tcl").read_text()
    placement = source[source.index("  proc rks_place "):source.index("  proc rks_stage ")]
    script = placement + """
set rks_u 1000
set rks_mw 324
set rks_ys {0}
set rks_rows(0) {{0 1080 R0 54}}
proc cell {method args} {
    if {$method eq "setLocation"} {global placed; lappend placed $args}
}
# Equal coordinates, distinct coordinates that round onto one site,
# and a collision at the last site wide enough to hold this master.
foreach x {0.540 0.540 0.545 0.756 0.756} {
    rks_place cell h8 $x 0
}
rks_place cell h9 0.540 0
puts $placed
"""
    result = subprocess.run(["tclsh", "/dev/stdin"], input=script,
                            capture_output=True, text=True, check=True)
    assert result.stdout.strip() == "{540 0} {594 0} {486 0} {756 0} {702 0} {540 0}"
