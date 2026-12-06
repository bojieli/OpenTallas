# XTAP2 12-05 (opt-in OT_CORE_CK_DELAY=1, written by core_ck_delay.py from the plan row hard_cores[].clk_pin_delay;
# sourced by cts_post.tcl after every clock balance pass, before PG connect). One delay cell between the clock pin of every
# instance of the listed hard-core master and its clock net. Measured on S81 col_h9_r1 pv0bab1162 (placement RC, healed
# abutted seam, HB2xp67 on both ot_v41_bf_col3_c/clk): seam FF hold 374 violating ends / -17.99 ps -> 0 / +12.2, hold into
# col3_c +16.4 / +24.9, TT setup WNS unchanged. Netlist logic, flops and cycles unchanged.
if {![info exists ::env(OT_CORE_CK_DELAY)] || $::env(OT_CORE_CK_DELAY) ne "1"} { return }
proc ot_core_ck_delay {tsv} {
  set blk [ord::get_db_block]; set db [ord::get_db]
  set f [open $tsv r]; set lines [split [string trim [read $f]] "\n"]; close $f
  set new {}; set k 0
  foreach line $lines {
    lassign [split $line "\t"] module pin cell count
    set master [$db findMaster $cell]
    if {$master eq "NULL" || $master eq ""} { error "OT_CORE_CK_DELAY no master $cell" }
    set pins {}
    foreach i [$blk getInsts] {
      if {[[$i getMaster] getName] ne $module} continue
      set it [$i findITerm $pin]
      if {$it eq "NULL" || $it eq "" || [$it getNet] eq "NULL" || [$it getNet] eq ""} { error "OT_CORE_CK_DELAY [$i getName]/$pin unconnected" }
      lappend pins $it
    }
    if {[llength $pins] != $count} { error "OT_CORE_CK_DELAY $module: found [llength $pins] instances, plan says $count" }
    foreach it $pins {
      incr k
      set old [$it getNet]
      set b [odb::dbInst_create $blk $master ot_core_ckdly$k]; $b setSourceType TIMING
      set net [odb::dbNet_create $blk ot_core_ckdly${k}_n]; $net setSigType CLOCK
      set bb [$it getBBox]; $b setLocation [$bb xMin] [$bb yMin]; $b setPlacementStatus PLACED
      foreach t [$b getITerms] {
        if {[$t getSigType] in {POWER GROUND}} continue
        if {[$t isInputSignal]} { $t connect $old } elseif {[$t isOutputSignal]} { $t connect $net }
      }
      $it disconnect; $it connect $net
      lappend new $b
      puts "OT_CORE_CK_DELAY [[$it getInst] getName]/$pin cell $cell on [$old getName]"
    }
  }
  # only the new cells may move in the legalisation
  set lock {}; set mine [dict create]
  foreach b $new { dict set mine [$b getName] 1 }
  foreach i [$blk getInsts] {
    if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $mine [$i getName]]} { $i setPlacementStatus FIRM; lappend lock $i }
  }
  set rc [catch {detailed_placement; check_placement -verbose} e]
  foreach i $lock { $i setPlacementStatus PLACED }
  if {$rc} { error "OT_CORE_CK_DELAY legalisation: $e" }
  foreach b $new { $b setDoNotTouch 1 }
  estimate_parasitics -placement
  puts "OT_CORE_CK_DELAY DONE cells [llength $new]"
}
ot_core_ck_delay [file join [file dirname [file normalize [info script]]] core_ck_delay.tsv]
