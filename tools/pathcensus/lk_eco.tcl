# lk_eco.tcl (PATHCENSUS 11-29): before / after of dropping every u_lk_nk_* lockup latch, in memory only (never written):
# loads of Q move to the D net, the latch is deleted, parasitics are re-estimated, the same session is re-timed.
proc eco_read {tag mm} {
  set blk [ord::get_db_block]
  set ends {}
  foreach i [$blk getInsts] {
    if {![[$i getMaster] isBlock]} continue
    set c [get_cells -quiet [string map {\[ \\[ \] \\]} [$i getName]]]
    if {$c eq ""} continue
    foreach p [get_pins -quiet -of_objects $c -filter "direction==input"] {
      if {[regexp {/(n_a|n_b|tap|rst_n)(\[|$)} [get_full_name $p]]} { lappend ends $p }
    }
  }
  set core [find_timing_paths -path_delay $mm -to $ends -group_path_count 100000 -endpoint_path_count 1 -unique_paths_to_endpoint]
  set lim [expr {$mm eq "max" ? -42.0 : 0.0}]
  set n 0; set bad 0; set w 1e9
  foreach pe $core { set s [get_property $pe slack]; incr n; if {$s < $lim} { incr bad }; if {$s < $w} { set w $s } }
  if {$tag eq "after"} {
    foreach pe [lrange $core 0 end] { set s [get_property $pe slack]; if {$s < $lim + 20} { puts [format "ECO pin %s %s %.2f" $mm [get_full_name [get_property $pe endpoint]] $s] } }
  }
  puts [format "ECO %s %s core_pins %d below %.0f: %d worst %.2f design_wns %.2f design_tns %.0f" $tag $mm $n $lim $bad $w \
    [expr {[sta::worst_slack_cmd $mm] * 1e12}] [expr {[sta::total_negative_slack_cmd $mm] * 1e12}]]
}
proc eco_run {} {
  set mm [expr {$::env(OT_CORNER) eq "FF" ? "min" : "max"}]
  eco_read before $mm
  set blk [ord::get_db_block]; set n 0; set skip 0
  set victims {}
  foreach i [$blk getInsts] {
    if {[regexp {(^|[./])u_lk_nk_} [$i getName]] && [regexp {^(DLL|DHL)} [[$i getMaster] getName]]} { lappend victims $i }
  }
  foreach li $victims {
    set d [$li findITerm D]; set q [$li findITerm Q]
    if {$d eq "NULL" || $q eq "NULL"} { incr skip; continue }
    set dn [$d getNet]; set qn [$q getNet]
    if {$dn eq "NULL" || $qn eq "NULL" || [llength [$qn getBTerms]]} { incr skip; continue }
    set loads {}
    foreach it [$qn getITerms] { if {[$it getInst] ne $li} { lappend loads $it } }
    foreach it $loads { $it disconnect; $it connect $dn }
    odb::dbInst_destroy $li
    odb::dbNet_destroy $qn
    incr n
  }
  puts "ECO latches_removed $n skipped $skip"
  if {[info exists ::env(ECO_PADS)] && $::env(ECO_PADS) eq "1"} {
    # also bypass the latch_except_hb4 hold pads (u_hdly_lk_* HB4 cells)
    foreach i [$blk getInsts] { if {[regexp {u_hdly_lk_} [$i getName]] && [$i isDoNotTouch]} { $i setDoNotTouch 0 } }
    foreach nn [$blk getNets] { if {[$nn isDoNotTouch]} { $nn setDoNotTouch 0 } }
    set k 0
    set pads {}
    foreach i [$blk getInsts] { if {[regexp {u_hdly_lk_} [$i getName]]} { lappend pads $i } }
    foreach pi $pads {
      set a [$pi findITerm A]; set y [$pi findITerm Y]
      set an [$a getNet]; set yn [$y getNet]
      set loads {}
      foreach it [$yn getITerms] { if {[$it getInst] ne $pi} { lappend loads $it } }
      foreach it $loads { $it disconnect; $it connect $an }
      odb::dbInst_destroy $pi; odb::dbNet_destroy $yn; incr k
    }
    puts "ECO pads_removed $k"
  }
  estimate_parasitics -placement
  eco_read after $mm
}
