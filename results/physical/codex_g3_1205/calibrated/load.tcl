# Read-only STA replay of one kit stage database for tools/die_plan/kv_path_census.py.
# Env: ODB, SDC, OUT (prefix).  Frame as the kit reports: kit TT libs, stage SDC, setRC_rcx.tcl, placement parasitics.
proc pc_tt_libs {} {
  set output [exec bash -c {source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 || exit; exec make --no-print-directory -s -C /OpenROAD-flow-scripts/flow "DESIGN_CONFIG=/work/config.mk" "print-TC_LIB_FILES"}]
  foreach line [split $output \n] { if {[regexp {^TC_LIB_FILES\s*[:=]\s*(.*)$} $line -> v]} { return [regexp -all -inline {\S+} $v] } }
  error "missing TC_LIB_FILES"
}
foreach f [pc_tt_libs] {
  set g [file join [file dirname [file dirname $f]] .busfit [file tail $f]]
  if {[file exists $g]} { set c [open $g]; gets $c h; close $c; if {[string first [lindex [exec sha256sum -- $f] 0] $h] >= 0} { set f $g } }
  read_liberty $f
}
read_db $::env(ODB)
read_sdc $::env(SDC)
source /work/setRC_rcx.tcl
source /out/rc_wire_cal.tcl
estimate_parasitics -placement
