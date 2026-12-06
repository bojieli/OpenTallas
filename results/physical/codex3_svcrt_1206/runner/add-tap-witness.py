"""Attach read-only extracted tap measurements to the existing corner sessions."""
import os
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
if {[catch {
  source /work/tap_balance.tcl
  set tap_block [ord::get_db_block]
  set sink_file [open /out/svcrt_tap_sinks.tsv.tmp w]
  puts $sink_file "source_port\tsink_pin\tclock\tactive_arrival_ps"
  try {
    foreach tap [$tap_block getBTerms] {
      set name [$tap getName]
      if {![regexp {^clk(_t[0-9]+|_c[0-9]+)?$} $name]} { continue }
      set box [$tap getBBox]
      puts "SVCRT_TAP_SITE $name [$box xMin] [$box yMin] [$box xMax] [$box yMax]"
      set net [$tap getNet]
      if {$net eq "NULL" || $net eq ""} { continue }
      foreach pin_name [lsort -unique [tb_sinks $net]] {
        set pin [get_pins -quiet $pin_name]
        if {[llength $pin] != 1} { error "missing tap sink $pin_name at $name" }
        set arrivals [get_property $pin clocks]
        if {[llength $arrivals] != 1} { error "missing unique tap clock at $pin_name" }
        set clock [lindex $arrivals 0]
        set value [ot_cf_wire $pin $clock]
        if {![string is double -strict $value]} { error "missing extracted tap arrival at $pin_name" }
        puts $sink_file [join [list $name [get_full_name $pin] [get_full_name $clock] [format %.6f $value]] "\t"]
      }
    }
  } finally {
    close $sink_file
  }
  file rename -force /out/svcrt_tap_sinks.tsv.tmp /out/svcrt_tap_sinks.tsv
  puts "SVCRT_TAP_DONE [$tap_block getDbUnitsPerMicron]"
} tap_error]} {
  puts "SVCRT_TAP_ERROR $tap_error"
}
"""
temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
temporary.write_text(program.replace(before, witness + before))
temporary.chmod(path.stat().st_mode & 0o777)
temporary.replace(path)
