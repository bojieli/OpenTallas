# CHECK-ROUTECUT (OWNER 11-29): routing supply-versus-demand check of the placed DB, sourced by the disposable cts.tcl copy
# right before it loads 3_place.odb (physical/common_flow/grt183_make.sh).  Minutes; its own processes, so it adds no memory to CTS.
# OT_ROUTECUT (env or config.mk): report (default: write reports/.../routecut/ and print it, never fail), stop (a FAIL verdict ends
# this kit here, with the cut and the fix named), 0 (skip).  Any error of the check itself is reported and never stops a kit.
set ot_rc_mode report
set ot_rc_cfg [file dirname [info script]]/config.mk
if {[file exists $ot_rc_cfg]} {
  set ot_rc_f [open $ot_rc_cfg]
  if {[regexp -line {^\s*(?:override\s+)?export\s+OT_ROUTECUT\s*[:?]?=\s*(\S+)} [read $ot_rc_f] -> ot_rc_v]} { set ot_rc_mode $ot_rc_v }
  close $ot_rc_f
}
if {[info exists ::env(OT_ROUTECUT)] && $::env(OT_ROUTECUT) ne ""} { set ot_rc_mode $::env(OT_ROUTECUT) }
set ot_rc_py [file dirname [info script]]/routecut.py
if {$ot_rc_mode ne "0" && [file exists $ot_rc_py] && [file exists $::env(RESULTS_DIR)/3_place.odb]} {
  set ot_rc_rc 0
  if {[catch {exec python3 -I $ot_rc_py --odb $::env(RESULTS_DIR)/3_place.odb --out $::env(REPORTS_DIR)/routecut \
                --openroad [info nameofexecutable] --mode $ot_rc_mode --no-png 2>@1} ot_rc_out ot_rc_opts]} {
    set ot_rc_code [dict get $ot_rc_opts -errorcode]
    set ot_rc_rc [expr {[lindex $ot_rc_code 0] eq "CHILDSTATUS" ? [lindex $ot_rc_code 2] : -1}]
  }
  puts $ot_rc_out
  if {$ot_rc_mode eq "stop" && $ot_rc_rc == 3} {
    error "ROUTECUT FAIL: this type cannot route as placed; the cut, its buses and the fix are above and in $::env(REPORTS_DIR)/routecut/routecut.txt"
  } elseif {$ot_rc_rc != 0 && $ot_rc_rc != 3} {
    puts "ROUTECUT: not run (exit $ot_rc_rc); the kit continues"
  }
}
