set corner tt
set odb_file /eco/5_1_grt.odb
set arm $::env(KV_ARM)
set dest /eco/$arm
source /eco/common.tcl
set b [ord::get_db_block]
source /eco/second/checks.tcl
set ref [pathsources $b]
set ff [open /eco/second/branches.tsv]; set invariant {}
while {[gets $ff l] >= 0} {
 set v [split $l \t];set n [$b findNet [lindex $v 4]]
 if {$n eq "NULL"} {error "lost net [lindex $v 4]"}
 set ni {}
 foreach it [$n getITerms] {lappend ni [list [[$it getInst] getName] [[$it getMTerm] getName]]}
 dict set invariant [$n getName] [lsort $ni]
}
close $ff
set ::env(MIN_ROUTING_LAYER) M2;set ::env(MAX_ROUTING_LAYER) M8
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
if {[string match "*upper" $arm]} {
 set nets {net255867 net255888 net255849 net458863 net458859 net458866}
 if {[set_net_routing_layers -nets $nets -layers M6-M8] != [llength $nets]} {error "net layer coverage"}
}
global_route -start_incremental -allow_congestion
set ff [open /eco/second/actions.tsv]
while {[gets $ff l]>=0} {
 lassign [split $l \t] name x y nx ny
 set i [$b findInst $name]
 if {[$i getLocation] ne [list $x $y] || [$i isDoNotTouch] || ![string match BUFx* [[$i getMaster] getName]] || [$i getPlacementStatus] ne "PLACED"} {error "illegal source $name"}
 foreach t [$i getITerms] {
  if {[$t isSpecial]} continue
  if {[[$t getNet] getSigType] ne "SIGNAL"} {error "non signal terminal"}
 }
 $i setLocation $nx $ny
}
close $ff
if {[pathsources $b] ne $ref} {error "changed path origins"}
dict for {name pins} $invariant {
 set n [$b findNet $name];set ni {}
 foreach it [$n getITerms] {lappend ni [list [[$it getInst] getName] [[$it getMTerm] getName]]}
 if {[lsort $ni] ne $pins} {error "changed $name fanout"}
}
check_placement -verbose
global_route -end_incremental -allow_congestion -verbose
ot_grt_pg_replay_end
clock_signature $b $dest/clock.tsv
if {[catch {exec cmp -s /eco/clock_before.tsv $dest/clock.tsv}]} {error "clock signature"}
write_db $dest/5_1_grt.odb
