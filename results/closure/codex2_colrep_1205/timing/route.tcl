set ::env(OT_HEI_THREADS) 8
utl::set_metrics_stage "detailedroute__{}"
set f [open /eco/tt.libs]; set libs [read $f]; close $f
foreach l $libs {read_liberty $l}
read_db /eco/inserted.odb
read_sdc /work/constraint.sdc
set_propagated_clock [all_clocks]
source /eco/clk_freeze.tcl
ot_clk_freeze /eco/r1
set blk [ord::get_db_block]
set_thread_count [expr {[info exists ::env(OT_HEI_THREADS)] ? $::env(OT_HEI_THREADS) : 4}]
# top routing layer = the highest routing layer that has a track structure in this DB (a hard-core kit has no M8 tracks:
# ODB-0139 "Missing track structure for layer M8" on lep_pair); M8 when present, as before.
set hei_top M8
set hei_best 0
foreach hei_l [[ord::get_db_tech] getLayers] {
  if {[$hei_l getType] eq "ROUTING" && [$blk findTrackGrid $hei_l] ne "NULL" && [$hei_l getRoutingLevel] > $hei_best} { set hei_best [$hei_l getRoutingLevel]; set hei_top [$hei_l getName] }
}
set_routing_layers -signal M2-M8 -clock M2-M8
set_global_routing_layer_adjustment M2-M8 0.25
set fh [open /eco/hold_eco_internal_cells.tsv r]; set names {}
foreach ln [lrange [split [read $fh] \n] 1 end] { if {$ln ne ""} { lappend names [lindex [split $ln \t] 2] } }
close $fh
set selected [dict create]
foreach name $names {
  set inst [$blk findInst $name]
  if {$inst eq "NULL"} { error "OT_HEI_ROUTE missing inserted cell $name" }
  foreach it [$inst getITerms] {
    if {[[$it getMTerm] getSigType] ne "SIGNAL"} continue
    dict set selected [[$it getNet] getName] [$it getNet]
  }
}
set out /eco/r1
set keep [dict create]
foreach n [$blk getNets] {
 if {[$n isSpecial] || [dict exists $selected [$n getName]]} continue
 set w [$n getWire]
 if {$w ne "NULL"} {dict set keep [$n getName] [list [$w length] [$w count]]}
}
set f [open $out/selected_nets.txt w]; set deleted 0
dict for {name net} $selected {
  puts $f $name
  set wire [$net getWire]
  if {$wire ne "NULL"} { odb::dbWire_destroy $wire; incr deleted }
  foreach guide [$net getGuides] { odb::dbGuide_destroy $guide }
}
close $f
puts "OT_HEI_ROUTE cells [llength $names] nets [dict size $selected] ripped_original_wires $deleted"
set rip [dict values $selected]
set_nets_to_route [dict keys $selected]
global_route -guide_file $out/route.guide -congestion_report_file $out/grt_congestion.rpt -congestion_iterations 30 -verbose
ot_clk_freeze_assert r1_grt
set gx [[$blk getGCellGrid] getGridX]; set gy [[$blk getGCellGrid] getGridY]
set px [expr {[lindex $gx 1]-[lindex $gx 0]}]; set py [expr {[lindex $gy 1]-[lindex $gy 0]}]
set tech [[ord::get_db] getTech]; set l0 [$tech findLayer M2]; set l1 [$tech findRoutingLayer [expr {[$l0 getRoutingLevel]+1}]]
set noguide 0
foreach n $rip {
  if {[llength [$n getITerms]] + [llength [$n getBTerms]] < 2 || [llength [$n getGuides]]} continue
  set xs {}; set ys {}
  foreach it [$n getITerms] { set bb [[$it getInst] getBBox]; lappend xs [$bb xMin] [$bb xMax]; lappend ys [$bb yMin] [$bb yMax] }
  foreach bt [$n getBTerms] { set bb [$bt getBBox]; lappend xs [$bb xMin] [$bb xMax]; lappend ys [$bb yMin] [$bb yMax] }
  set x0 [expr {[lindex $gx 0]+$px*int(floor(([tcl::mathfunc::min {*}$xs]-[lindex $gx 0])/double($px)))}]
  set y0 [expr {[lindex $gy 0]+$py*int(floor(([tcl::mathfunc::min {*}$ys]-[lindex $gy 0])/double($py)))}]
  set x1 [expr {max($x0+$px, [lindex $gx 0]+$px*int(ceil(([tcl::mathfunc::max {*}$xs]-[lindex $gx 0])/double($px))))}]
  set y1 [expr {max($y0+$py, [lindex $gy 0]+$py*int(ceil(([tcl::mathfunc::max {*}$ys]-[lindex $gy 0])/double($py))))}]
  foreach l [list $l0 $l1] { odb::dbGuide_create $n $l $l [odb::new_Rect $x0 $y0 $x1 $y1] 0 }
  incr noguide
}
if {$noguide} { puts "$noguide ripped nets had no guide: gcell-box guides added" }
write_db $out/grt.odb
detailed_route -output_drc $out/5_route_drc.rpt -output_maze $out/maze.log -droute_end_iter [ot_drt_fixed_end_iter 64] -verbose 1 -drc_report_iter_step 5
set drvs [drt::detailed_route_num_drvs]
utl::metric_int "route__drc_errors" $drvs
puts "COLREP_ROUTER_DRC $drvs"
ot_clk_freeze_assert r1_drt
set lost 0; set changed 0
dict for {name sig} $keep {
 set wire [[$blk findNet $name] getWire]
 if {$wire eq "NULL"} {incr lost} elseif {[list [$wire length] [$wire count]] ne $sig} {incr changed}
}
set opens {}
dict for {name n} $selected {if {[$n getWire] eq "NULL"} {lappend opens $name}}
puts "COLREP_KEEP lost=$lost differing_length_or_count=$changed selected_opens=$opens"
if {$lost || [llength $opens]} {error "route connectivity regression"}
write_db $out/5_2_route.odb
write_def $out/5_2_route.def
write_verilog $out/route.v
puts COLREP_ROUTE_COMPLETE
