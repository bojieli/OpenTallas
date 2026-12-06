"""Attach read-only extracted tap measurements to the existing corner sessions."""
import sys
from pathlib import Path

path = Path(sys.argv[1])
program = path.read_text()
before = 'so CK_ERRORS $so_ck_err\nso DONE 1\nexit\n'
assert program.count(before) == 1, "Unrecognized corner program"
witness = r"""
# The original STA checks are complete. Measure local taps from the very same
# routed database and loaded SPEF, after zeroing source latency for these rows.
set ::env(OT_TAP_REPORT_ONLY) 1
if {[file isfile /work/core_latency.txt]} { set ::env(OT_CORE_LAT) /work/core_latency.txt }
if {[catch {source /work/tap_balance.tcl} tap_error]} {
  puts "SVCRT_TAP_ERROR $tap_error"
} else {
  set tap_block [ord::get_db_block]
  foreach tap [$tap_block getBTerms] {
    set name [$tap getName]
    if {![regexp {^clk(_t[0-9]+|_c[0-9]+)?$} $name]} { continue }
    set box [$tap getBBox]
    puts "SVCRT_TAP_SITE $name [$box xMin] [$box yMin] [$box xMax] [$box yMax]"
  }
  puts "SVCRT_TAP_DONE [$tap_block getDbUnitsPerMicron]"
}
"""
path.write_text(program.replace(before, witness + before))
