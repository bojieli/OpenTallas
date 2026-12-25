# stage_balance_report.tcl: report-only stage balancer on an existing kit DB (TOOL-STAGEBAL).  Run by
# stage_balance_report.sh through ORFS `make run`; nothing is written back to the kit.
# SB_ODB / SB_SDC: the stage DB (default 3_place.odb / 3_place.sdc).  SB_REMOVE_BUFFERS=1 (default) removes the
# place-stage repair buffers in memory first, so the legs are seen as at the PRE_RESIZE hook (zero-wire slack).
source $::env(SCRIPTS_DIR)/load.tcl
set odb [expr {[info exists ::env(SB_ODB)] ? $::env(SB_ODB) : "3_place.odb"}]
set sdc [expr {[info exists ::env(SB_SDC)] ? $::env(SB_SDC) : "3_place.sdc"}]
load_design $odb $sdc
# SB_CALIB=1: calibration run instead (no balancing): placement parasitics on the repaired DB, then the actual D / Q
# slack of every stage flop -> stage_balance_calib.tsv (C name slack_D slack_Q); stage_balance.py --calib joins it with
# the zero-wire extract of a normal report run and fits the flow's effective ps/um per leg
if {[info exists ::env(SB_CALIB)] && $::env(SB_CALIB) eq "1"} {
  set ::sb_no_run 1
  source $::env(SB_HERE)/stage_balance.tcl
  estimate_parasitics -placement
  set blk [ord::get_db_block]
  set ::sb_dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set re [sb_env OT_STAGEBAL_KIND_RE $::sb_kind_re]
  sb_seed $blk $re
  set fh [open $::env(SB_HERE)/stage_balance_calib.tsv w]
  dict for {nm v} $::sb_grp {
    set i [lindex $v 0]
    set sd ""; set sq ""
    foreach it [$i getITerms] {
      set mt [[$it getMTerm] getName]
      if {$mt eq "D"} { set sd [sb_iterm_slack $it] } elseif {$mt eq "Q" || $mt eq "QN"} { set sq [sb_iterm_slack $it] }
    }
    puts $fh [join [list C $nm $sd $sq] "\t"]
  }
  close $fh
  puts "STAGEBAL calib: [dict size $::sb_grp] stage flops written"
  puts "STAGEBAL_REPORT_DONE"
  exit 0
}
if {![info exists ::env(SB_REMOVE_BUFFERS)] || $::env(SB_REMOVE_BUFFERS) ne "0"} {
  set n0 [sta::network_leaf_instance_count]
  remove_buffers
  puts "STAGEBAL report: remove_buffers [expr {$n0 - [sta::network_leaf_instance_count]}] instances (in memory only)"
}
set ::env(OT_STAGEBAL) report
set ::sb_here $::env(SB_HERE)
source $::env(SB_HERE)/stage_balance.tcl
puts "STAGEBAL_REPORT_DONE"
