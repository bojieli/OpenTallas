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
set target [[$blk findInst wire472082] findITerm A]
set root [$blk findNet _004089_]
set old [$target getNet]
set net $old;set inversions {};set visited {}
while {$net ne $root} {
 if {$net eq "NULL" || [$net getName] in $visited} {error "could not trace rq source"}
 lappend visited [$net getName]
 set drivers {};foreach p [$net getITerms] {if {[$p isOutputSignal]} {lappend drivers [$p getInst]}}
 if {[llength $drivers]!=1} {error "cannot trace driver"}
 set drv [lindex $drivers 0]; set key [[$drv getMaster] getName]
 if {[string match INVx* $key]} {lappend inversions [$drv getName]} elseif {![string match BUFx* $key]} {error "unexpected gate [$drv getName] $key"}
 set net [[$drv findITerm A] getNet]
}
if {$inversions ne {_072264_}} {error "rq bypass polarity mismatch $inversions"}
puts "RQ_EQUIV_CHECK old chain [llength $visited], single inverter $inversions, bypass net [$old getName]"
set inv [[$blk findInst _072264_] getMaster]
set buf [[ord::get_db] findMaster BUFx10_ASAP7_75t_SL]
if {$buf eq "NULL"} {error "missing buffer"}
set idx 0;set parent $root
set f [open /out/pos.txt]
while {[gets $f line]>=0} {
 lassign $line x y
 set m [expr {$idx==0?$inv:$buf}]
 set name rq_target_relay_$idx
 if {[$blk findInst $name] ne "NULL"} {error "collision $name"}
 set inst [odb::dbInst_create $blk $m $name]
 $inst setLocation $x $y
 $inst setPlacementStatus PLACED
 set net [odb::dbNet_create $blk rq_target_net_$idx]
 $net setSigType SIGNAL
 [$inst findITerm A] connect $parent
 [$inst findITerm Y] connect $net
 dict set dirty [$parent getName] 1;dict set dirty [$net getName] 1
 set parent $net;incr idx
}
close $f
$target disconnect
$target connect $parent
dict set dirty [$old getName] 1
set nbuf $idx;set nconn 1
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
