source /tools/timing_libs.tcl
ot_lib_load TT /out/libs_TT.json /work/config.mk
read_db /seed.odb
read_sdc /input.sdc
set_propagated_clock [all_clocks]
set blk [ord::get_db_block]
set old_placed {}; set dirty {}
foreach cell [$blk getInsts] {
 if {[$cell getPlacementStatus] eq "PLACED"} {lappend old_placed [$cell getName]; $cell setPlacementStatus FIRM}
}
set mst [[ord::get_db] findMaster BUFx8_ASAP7_75t_SL]
if {$mst eq "NULL"} {set mst [[ord::get_db] findMaster BUFx10_ASAP7_75t_SL]}
if {$mst eq "NULL"} {error "buffer master unavailable"}
set fin [open /out/plan.tsv]
set nbuf 0
set nconn 0
while {[gets $fin line]>=0} {
 lassign [split $line "\t"] op name net parent a b
 if {$op eq "BUF"} {
  set src [$blk findNet $parent]
  if {$src eq "NULL"} {error "unknown input net: $parent"}
  if {[$blk findNet $net] ne "NULL" || [$blk findInst $name] ne "NULL"} {error "name collision $name $net"}
  set cell [odb::dbInst_create $blk $mst $name]
  $cell setLocation $a $b
  $cell setPlacementStatus PLACED
  set sink [odb::dbNet_create $blk $net]
  $sink setSigType SIGNAL
  [$cell findITerm A] connect $src
  [$cell findITerm Y] connect $sink
  dict set dirty $parent 1;dict set dirty $net 1
  incr nbuf
 } elseif {$op eq "CONNECT"} {
  set cell [$blk findInst $name]
  if {$cell eq "NULL"} {error "unknown instance $name"}
  set pin [$cell findITerm $a]
  set src [$blk findNet $net]
  if {$pin eq "NULL" || $src eq "NULL" || [[$pin getNet] getName] ne $parent} {error "failed driver check $line"}
  $pin disconnect; $pin connect $src; incr nconn
 } elseif {$op eq "REMOVE"} {
  set cell [$blk findInst $name]
  set old [$blk findNet $net]
  if {$cell eq "NULL" || $old eq "NULL" || [$cell isDoNotTouch]} {error "cannot replace protected or missing cell $name"}
  if {![string match BUFx* [[$cell getMaster] getName]] || [llength [$old getBTerms]] || [llength [$old getITerms]] != 1} {error "branch not isolated $line"}
  set output [lindex [$old getITerms] 0]
  if {[$output getInst] ne $cell || ![$output isOutputSignal]} {error "unexpected terminal $line"}
  set innet [[$cell findITerm A] getNet]
  dict set dirty [$innet getName] 1
  if {[dict exists $dirty $net]} {dict unset dirty $net}
  odb::dbInst_destroy $cell
  odb::dbNet_destroy $old
 } else {error "unknown operation: $line"}
}
close $fin
if {$nbuf==0 || $nconn==0} {error "empty plan"}
source /pg.tcl
ot_pg_connect_all data_repair
ot_pg_require_bound data_repair
detailed_placement -incremental -use_diamond_legalizer -max_displacement {220 220}
foreach name $old_placed {set cell [$blk findInst $name]; if {$cell ne "NULL"} {$cell setPlacementStatus PLACED}}
check_placement -verbose
puts "DATA_PLACEMENT_PASS frozen [llength $old_placed] new $nbuf reconnected $nconn dirty [dict size $dirty]"
set f [open /out/dirty.txt w];puts $f [join [dict keys $dirty] "\n"];close $f
foreach net [dict keys $dirty] {grt::add_net_to_route [$blk findNet $net]}
global_route -allow_congestion -congestion_iterations 30 -congestion_report_file /out/congestion.rpt
write_db /out/data.odb
write_global_route_segments /out/data.seg
puts DATA_ROUTE_COMPLETE
