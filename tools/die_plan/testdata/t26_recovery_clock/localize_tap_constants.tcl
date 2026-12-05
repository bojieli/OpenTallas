read_db $::env(CR_DB)
set_thread_count 12
source /crtool/timing_libs.tcl
ot_lib_load TT /out/libs_TT.json /work/config.mk
read_sdc $::env(CR_SDC)
set_propagated_clock [all_clocks]
source /work/setRC_rcx.tcl
puts "H2_EXISTING_ROUTE [grt::have_routes]"
if {![grt::have_routes]} {error "Seed lacks global routes"}
global_route -start_incremental
set block [ord::get_db_block]
set dbu [$block getDbUnitsPerMicron]
set minimum [expr {20 * $dbu}]
set changes {}
set repaired292 0
foreach source [$block getInsts] {
  if {![regexp {^TIE(HI|LO)x1_ASAP7_75t_R$} [[$source getMaster] getName]]} continue
  lassign [$source getLocation] sx sy
  foreach drive [$source getITerms] {
    if {[[$drive getMTerm] getIoType] ne "OUTPUT"} continue
    set old [$drive getNet]
    if {$old eq "NULL" || [$old isSpecial] || [llength [$old getBTerms]]} continue
    set shared [$old getITerms]
    if {[llength $shared] < 3} continue
    set local 0
    set distant {}
    foreach sink $shared {
      if {$sink eq $drive} continue
      set flop [$sink getInst]
      lassign [$flop getLocation] x y
      set distance [expr {abs($x-$sx)+abs($y-$sy)}]
      if {$distance < $minimum} {incr local; continue}
      if {[[$sink getMTerm] getName] ni {SETN RESETN} || ![string match {*rtap_clk_t*} [$flop getName]]} continue
      lappend distant [list $source $drive $sink $old $x $y $distance]
    }
    if {$local} {lappend changes {*}$distant}
  }
}
set fp [open /out/ties.tsv w]
puts $fp "former_net\toriginal_driver\tconstant_master\tcapture\tpin\told_distance_dbu\tnew_instance"
set n 0
foreach change $changes {
  lassign $change source drive sink old x y distance
  set clone [odb::dbInst_create $block [$source getMaster] h2_tap_tie_$n]
  set net [odb::dbNet_create $block h2_tap_const_$n]
  $clone setLocation $x $y
  $clone setPlacementStatus PLACED
  [ $clone findITerm [[$drive getMTerm] getName]] connect $net
  $sink disconnect
  $sink connect $net
  if {[$old getName] eq "net292"} {incr repaired292}
  puts $fp [join [list [$old getName] [$source getName] [[$source getMaster] getName] [[$sink getInst] getName] [[$sink getMTerm] getName] $distance [$clone getName]] "\t"]
  incr n
}
close $fp
puts "H2_TAP_TIE changed $n net292 $repaired292"
if {$repaired292 != 2} {error "expected both remote net292 preset pins"}
detailed_placement -use_diamond_legalizer -max_displacement {1495 1279}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all H2
ot_pg_require_bound H2
global_route -end_incremental -allow_congestion -congestion_iterations 30 -verbose -congestion_report_file /out/inc.rpt
set old [$block findNet net292]
puts "H2_NET292 remaining_iterms [llength [$old getITerms]] guides [llength [$old getGuides]]"
if {[llength [$old getITerms]] != 2} {error "net292 retains a remote preset"}
set maximum 0
set fp [open /out/local_tie_check.tsv w]
foreach change $changes {
  lassign $change source drive sink old x y distance
  set net [$sink getNet]
  set iterms [$net getITerms]
  if {[llength $iterms]!=2 || ![llength [$net getGuides]]} {error "local tie route incomplete [$net getName]"}
  foreach t $iterms {
    if {[$t getInst] eq [$sink getInst]} continue
    set cloned [$t getInst]
    if {[$cloned getMaster] ne [$source getMaster] || [[$t getMTerm] getName] ne [[$drive getMTerm] getName]} {error "constant polarity mismatch"}
    lassign [$cloned getLocation] cx cy
    lassign [[$sink getInst] getLocation] sx sy
    set dist [expr {abs($cx-$sx)+abs($cy-$sy)}]
    set maximum [expr {max($maximum,$dist)}]
    puts $fp "[$net getName]\t[$cloned getName]\t[[$sink getInst] getName]\t$dist"
  }
}
close $fp
puts "H2_TAP_TIE_MAX_AFTER_DBU $maximum"
write_db /out/5_1_grt.odb
write_guides /out/route.guide
