# LSG-BG 2026-12-24: start/join the LEC guidance emitter as a detached yosys process (see ot_lec_synth_guidance.tcl).
# ot_synth_canon.tcl: `ot_lsgbg_start` before the flow's synth.tcl, `ot_lsgbg_join` after the netlist canonicaliser.
# Never fails synthesis: any problem leaves no jsonl and one OT_LEC_SYNTH_GUIDANCE line in the log.
# The emitter reads 1_1_yosys_canonicalize.rtlil (what synth reads), so 1_2_yosys.v does not depend on it.
# MEMORY: the emitter is a second yosys beside synthesis and counts against the kit/container memory (kv_leaf__t2 peaked at
# 56.7 GB RSS inline).  No `ulimit -v` (virtual size says nothing about real use and would kill an emitter that only maps
# address space).  Instead the emitter starts with oom_score_adj 1000, so when the container (cgroup) or the host runs out of
# real memory the kernel kills the EMITTER first and synthesis survives; the join then logs the dead emitter visibly.  Chosen
# over an RSS watcher because it needs no polling loop and no second process.  Plus: not started at all when MemAvailable is
# below OT_LSG_MIN_AVAIL_GB (default 16): one log line.
set ::ot_lsgbg_pid ""
proc ot_lsgbg_mem_avail_gb {} {
  if {[catch {open /proc/meminfo} fh]} { return 1e9 }
  set t [read $fh]; close $fh
  if {[regexp {MemAvailable:\s+(\d+) kB} $t -> kb]} { return [expr {$kb / 1048576.0}] }
  return 1e9
}
proc ot_lsgbg_start {} {
  if {![info exists ::env(RESULTS_DIR)]} { return }
  set R $::env(RESULTS_DIR)
  # first of all: no stale file from an earlier run survives any path below (GUIDANCE=0, INLINE, missing inputs, ...)
  set inline [expr {[info exists ::env(OT_LSG_INLINE)] && $::env(OT_LSG_INLINE) eq "1"}]
  if {!$inline} { file delete -force [file join $R lec_guidance_synth.jsonl] [file join $R lec_guidance_synth.jsonl.tmp] }
  file delete -force [file join $R ot_lec_synth_guidance.done]
  if {[info exists ::env(OT_LEC_SYNTH_GUIDANCE)] && $::env(OT_LEC_SYNTH_GUIDANCE) eq "0"} {
    file delete -force [file join $R lec_guidance_synth.jsonl] [file join $R lec_guidance_synth.jsonl.tmp] [file join $R ot_lsg_input.rtlil]
    return
  }
  if {$inline} { return }
  set d [file dirname [file normalize [info script]]]
  set tcl [file join $d ot_lec_synth_guidance.tcl]
  set rtlil [file join $R 1_1_yosys_canonicalize.rtlil]
  if {[file isfile [file join $R ot_lsg_input.rtlil]]} { set rtlil [file join $R ot_lsg_input.rtlil] }
  foreach f [list $tcl [file join $d ot_lec_synth_guidance.py] $rtlil] {
    if {![file isfile $f]} { file delete -force [file join $R ot_lsg_input.rtlil]; puts "OT_LEC_SYNTH_GUIDANCE: not started, $f is missing (no records for this run)"; return }
  }
  set min [expr {[info exists ::env(OT_LSG_MIN_AVAIL_GB)] ? $::env(OT_LSG_MIN_AVAIL_GB) : 16}]
  set avail [ot_lsgbg_mem_avail_gb]
  if {$avail < $min} {
    file delete -force [file join $R ot_lsg_input.rtlil]
    puts "OT_LEC_SYNTH_GUIDANCE: not started, MemAvailable [format %.1f $avail] GB < $min GB (no records for this run)"
    return
  }
  set y [expr {[info exists ::env(YOSYS_EXE)] && $::env(YOSYS_EXE) ne "" ? $::env(YOSYS_EXE) : "yosys"}]
  set log [file join $R ot_lec_synth_guidance.log]
  if {[catch {exec env OT_LSG_CHILD=1 sh -c "{ echo 1000 > /proc/self/oom_score_adj; } 2>/dev/null; exec \"\$0\" -q -c \"\$1\"" $y $tcl > $log 2>@1 &} pid]} {
    puts "OT_LEC_SYNTH_GUIDANCE: not started ($pid)"
    return
  }
  set ::ot_lsgbg_pid $pid
  puts "OT_LEC_SYNTH_GUIDANCE: started in the background (pid $pid, oom_score_adj 1000: the first to die when memory runs out), log $log"
}
proc ot_lsgbg_join {} {
  if {$::ot_lsgbg_pid eq ""} { return }
  set R $::env(RESULTS_DIR)
  set done [file join $R ot_lec_synth_guidance.done]
  while {![file exists $done] && [file isdirectory /proc/$::ot_lsgbg_pid] && ![ot_lsgbg_zombie $::ot_lsgbg_pid]} { after 5000 }
  if {[file exists $done]} {
    set fh [open $done]; puts [string trim [read $fh]]; close $fh
    file delete -force $done [file join $R ot_lsg_input.rtlil]
  } else {
    file delete -force [file join $R lec_guidance_synth.jsonl] [file join $R lec_guidance_synth.jsonl.tmp]
    file delete -force [file join $R ot_lsg_input.rtlil]
    puts "OT_LEC_SYNTH_GUIDANCE: WARNING background emitter ended without a result (killed or out of memory; see ot_lec_synth_guidance.log); no records for this run"
  }
}
proc ot_lsgbg_zombie {pid} {
  if {[catch {open /proc/$pid/stat} fh]} { return 1 }
  set s [read $fh]; close $fh
  return [expr {[lindex [split [string range $s [expr {[string last ")" $s] + 2}] end] " "] 0] eq "Z"}]
}
