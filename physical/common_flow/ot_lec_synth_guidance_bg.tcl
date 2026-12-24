# LSG-BG 2026-12-24: start/join the LEC guidance emitter as a detached yosys process (see ot_lec_synth_guidance.tcl).
# ot_synth_canon.tcl: `ot_lsgbg_start` before the flow's synth.tcl, `ot_lsgbg_join` after the netlist canonicaliser.
# Never fails synthesis: any problem leaves no jsonl and one OT_LEC_SYNTH_GUIDANCE line in the log.
# The emitter reads 1_1_yosys_canonicalize.rtlil (what synth reads), so 1_2_yosys.v does not depend on it.
set ::ot_lsgbg_pid ""
proc ot_lsgbg_start {} {
  if {[info exists ::env(OT_LEC_SYNTH_GUIDANCE)] && $::env(OT_LEC_SYNTH_GUIDANCE) eq "0"} { return }
  if {[info exists ::env(OT_LSG_INLINE)] && $::env(OT_LSG_INLINE) eq "1"} { return }
  if {![info exists ::env(RESULTS_DIR)]} { return }
  set d [file dirname [file normalize [info script]]]
  set tcl [file join $d ot_lec_synth_guidance.tcl]
  set rtlil [file join $::env(RESULTS_DIR) 1_1_yosys_canonicalize.rtlil]
  if {![file isfile $tcl] || ![file isfile [file join $d ot_lec_synth_guidance.py]] || ![file isfile $rtlil]} { return }
  file delete -force [file join $::env(RESULTS_DIR) lec_guidance_synth.jsonl] [file join $::env(RESULTS_DIR) ot_lec_synth_guidance.done]
  set y [expr {[info exists ::env(YOSYS_EXE)] && $::env(YOSYS_EXE) ne "" ? $::env(YOSYS_EXE) : "yosys"}]
  set log [file join $::env(RESULTS_DIR) ot_lec_synth_guidance.log]
  if {[catch {exec env OT_LSG_CHILD=1 $y -q -c $tcl > $log 2>@1 &} pid]} {
    puts "OT_LEC_SYNTH_GUIDANCE: not started ($pid)"
    return
  }
  set ::ot_lsgbg_pid $pid
  puts "OT_LEC_SYNTH_GUIDANCE: started in the background (pid $pid), log $log"
}
proc ot_lsgbg_join {} {
  if {$::ot_lsgbg_pid eq ""} { return }
  set done [file join $::env(RESULTS_DIR) ot_lec_synth_guidance.done]
  while {![file exists $done] && [file isdirectory /proc/$::ot_lsgbg_pid] && ![ot_lsgbg_zombie $::ot_lsgbg_pid]} { after 5000 }
  if {[file exists $done]} {
    set fh [open $done]; puts [string trim [read $fh]]; close $fh
    file delete -force $done
  } else {
    file delete -force [file join $::env(RESULTS_DIR) lec_guidance_synth.jsonl]
    puts "OT_LEC_SYNTH_GUIDANCE: background emitter ended without a result (see ot_lec_synth_guidance.log)"
  }
}
proc ot_lsgbg_zombie {pid} {
  if {[catch {open /proc/$pid/stat} fh]} { return 1 }
  set s [read $fh]; close $fh
  return [expr {[lindex [split [string range $s [expr {[string last ")" $s] + 2}] end] " "] 0] eq "Z"}]
}
