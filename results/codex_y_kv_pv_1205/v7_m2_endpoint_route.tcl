source $::env(SCRIPTS_DIR)/util.tcl
source_env_var_if_exists PLATFORM_TCL
source $::env(SCRIPTS_DIR)/read_liberty.tcl
set dest /work/run/results/asap7/dp_kv3_pv_v7/base
read_db /input/5_1_grt.odb
read_sdc /input/5_1_grt.sdc
if {![grt::have_routes]} {error "reference guides missing"}
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
set block [ord::get_db_block]
set names [open /experiment/candidates.tsv]
set todo {}
set misses 0
set eligible_hist {}
set before_nets [llength [$block getNets]]
set before_insts [llength [$block getInsts]]
proc ot_guide_layers {net} {
 set total {}
 foreach g [$net getGuides] {
   set layer [[$g getLayer] getName]
   dict incr total $layer
 }
 return $total
}
set ref {}
set audit [open /experiment/target2_receipt.tsv w]
puts $audit "markers\tnet\thpwl_dbu\tterminals\told_guides"
while {[gets $names line]>=0} {
 lassign [split $line "\t"] marks nm
 set n [$block findNet $nm]
 if {$n eq "NULL"} {incr misses;continue}
 if {[$n isSpecial] || [$n getSigType] ne "SIGNAL" || [$n isDoNotTouch] || [$n getNonDefaultRule] ne "NULL" || [regexp -nocase {^(clk|fclk|rst)|clock|reset} $nm]} continue
 if {[llength [$n getBTerms]]} continue
 set iterms [$n getITerms]
 if {[llength $iterms]<2 || [llength $iterms]>48} continue
 set pick ""
 set xmin 2147483647;set xmax -2147483647;set ymin 2147483647;set ymax -2147483647
 foreach it $iterms {
   set i [$it getInst]
   set r [$i getBBox]
   set x [expr {([$r xMin]+[$r xMax])/2}]
   set y [expr {([$r yMin]+[$r yMax])/2}]
   set xmin [expr {min($xmin,$x)}];set xmax [expr {max($xmax,$x)}]
   set ymin [expr {min($ymin,$y)}];set ymax [expr {max($ymax,$y)}]
   if {$pick eq "" && ![$i isDoNotTouch] && [[$i getMaster] getType] eq "CORE"} {set pick $it}
 }
 set hpwl [expr {$xmax-$xmin+$ymax-$ymin}]
 if {$pick eq "" || $hpwl<12000} continue
 set gl [ot_guide_layers $n]
 if {![dict exists $gl M2] && ![dict exists $gl M3]} continue
 foreach {layer cnt} $gl {dict incr ref $layer $cnt}
 lappend todo [list $n $pick [lsort $iterms]]
 grt::ot_set_net_layer_range $n 4 8
 puts $audit [join [list $marks $nm $hpwl [llength $iterms] $gl] "\t"]
}
close $names
close $audit
puts "CODEX_Y_TARGET selected [llength $todo] unresolved $misses pre_guides $ref"
if {![llength $todo]} {error "empty selection"}
global_route -allow_congestion -start_incremental
set moves [open /experiment/site_moves.tsv]
gets $moves
set nmove 0
while {[gets $moves line]>=0} {
 lassign [split $line "\t"] inst x y nx width
 set i [$block findInst $inst]
 if {$i eq "NULL" || [$i getPlacementStatus] ne "PLACED" || [$i getLocation] ne [list $x $y] || [$i isDoNotTouch]} {error "ECO cell changed: $inst"}
 $i setLocation $nx $y
 incr nmove
}
close $moves
puts "CODEX_Y endpoint actual moves $nmove"
if {$nmove<1} {error "no physical endpoint moves"}
check_placement -verbose
global_route -end_incremental -allow_congestion -verbose
if {[llength [$block getNets]]!=$before_nets || [llength [$block getInsts]]!=$before_insts} {error "design count drift"}
foreach tr $todo {
 lassign $tr net it endpoints
 if {[lsort [$net getITerms]] ne $endpoints} {error "post-route connectivity drift"}
}
set fraction [grt::ot_report_net_layer_range_usage 0.80]
puts "CODEX_Y_TARGET selected [llength $todo] net layer report $fraction"
ot_grt_pg_replay_end
check_placement
estimate_parasitics -global_routing
write_guides $dest/route.guide
write_db $dest/5_1_grt.odb
puts "CODEX_Y_TARGET_GRT_COMPLETE"
