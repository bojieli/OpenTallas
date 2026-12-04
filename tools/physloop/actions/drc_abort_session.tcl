# Detail-route session of the DRC-ROUTER-ABORT adapter (drc_abort.py): runs on a COPY of the GRT-stage DB, DRT only (no
# liberty: detailed_route does not read timing).  The hard clip is lane TOOL-DRT0255's reproducer recipe (its mode H), with the
# window taken from the abort's routeBox.  env: DA_ODB DA_OUT DA_BOX("x0 y0 x1 y1" dbu) DA_CLIP_HALF(dbu, 0 = full DB)
# DA_KEEPOUT("layer x0 y0 x1 y1;..." dbu, added routing blockages) DA_THREADS DA_END_ITER
proc env_or {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
set ::t0 [clock seconds]
proc say {args} { puts "DRCABORT [expr {[clock seconds]-$::t0}]s [join $args]"; flush stdout }
set out $::env(DA_OUT)
set_thread_count [env_or DA_THREADS 8]
read_db $::env(DA_ODB)
set b [ord::get_db_block]
set tech [ord::get_db_tech]
set half [env_or DA_CLIP_HALF 0]
if {$half > 0} {
  lassign $::env(DA_BOX) bx0 by0 bx1 by1
  set wx0 [expr {$bx0-$half}]; set wx1 [expr {$bx1+$half}]; set wy0 [expr {$by0-$half}]; set wy1 [expr {$by1+$half}]
  set kept 0; set dead {}
  foreach n [$b getNets] {
    if {[$n getSigType] in {POWER GROUND} || [$n isSpecial]} continue
    set hit 0
    foreach g [$n getGuides] { set q [$g getBox]; if {[$q xMin] <= $wx1 && [$q xMax] >= $wx0 && [$q yMin] <= $wy1 && [$q yMax] >= $wy0} { set hit 1; break } }
    if {$hit} { incr kept } else { lappend dead $n }
  }
  say "hard clip: signal nets kept $kept, deleting [llength $dead]"
  foreach i [$b getInsts] { if {[$i isDoNotTouch]} { $i setDoNotTouch 0 } }
  foreach n $dead { $n setDoNotTouch 0; odb::dbNet_destroy $n }
  set dead {}; set ki 0
  foreach i [$b getInsts] {
    if {[$i isBlock]} { incr ki; continue }
    set q [$i getBBox]; if {[$q xMin] <= $wx1 && [$q xMax] >= $wx0 && [$q yMin] <= $wy1 && [$q yMax] >= $wy0} { incr ki; continue }
    set used 0
    foreach t [$i getITerms] { set n [$t getNet]; if {$n ne "NULL" && $n ne "" && [$n getSigType] ni {POWER GROUND} && ![$n isSpecial]} { set used 1; break } }
    if {$used} { incr ki } else { lappend dead $i }
  }
  say "hard clip: instances kept $ki, deleting [llength $dead]"
  foreach i $dead { if {[catch {$i setDoNotTouch 0; odb::dbInst_destroy $i}]} { incr ki } }
}
foreach k [split [env_or DA_KEEPOUT ""] ";"] {
  if {[llength $k] != 5} continue
  lassign $k lay x0 y0 x1 y1
  odb::dbObstruction_create $b [$tech findLayer $lay] $x0 $y0 $x1 $y1
  say "added routing blockage $lay $x0 $y0 $x1 $y1"
}
set rc [catch {detailed_route -droute_end_iter [env_or DA_END_ITER 64] -verbose 1 -drc_report_iter_step 5 -output_drc $out/drc.rpt -output_maze $out/maze.log} msg]
say "detailed_route rc $rc $msg"
if {$rc} { exit 1 }
say "DRT violations [drt::detailed_route_num_drvs]"
write_db $out/routed.odb
say done
exit
