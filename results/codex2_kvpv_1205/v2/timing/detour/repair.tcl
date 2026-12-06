set corner tt
set odb_file /eco/winning.odb
source /eco/common.tcl
source /eco/clock_proc.tcl
set b [ord::get_db_block]
set missing {net255909 net255943 net255960 net255993 net256075 net256007}
lappend missing {u_bound.pd19_i_astk_E_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_108\[0\]}
clock_signature $b /eco/clock_before.tsv
set ::env(MIN_ROUTING_LAYER) M2
set ::env(MAX_ROUTING_LAYER) M8
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
set i [$b findInst wire458851]
set nets {}
foreach t [$i getITerms] {
 if {[$t isSpecial]} continue
 set n [$t getNet]
 if {[$n getSigType] ne "SIGNAL" || [$n getNonDefaultRule] ne "NULL" || [$n isDoNotTouch]} {error "unsafe layer range"}
 lappend nets [$n getName]
 puts "ATTACH_UPPER [$n getName] [$n getITermCount] pins"
}
if {"net256007" ni $nets || [llength $nets]!=2} {error "wrong data branch $nets"}
if {[set_net_routing_layers -nets $nets -layers M6-M8]!=2} {error "range assignment"}
global_route -start_incremental -allow_congestion
set f [open /eco/move.tsv]; set moved 0; set affected {}
while {[gets $f line]>=0} {
 lassign [split $line \t] name x y nx ny dist
 set i [$b findInst $name]
 if {$i eq "NULL" || [$i getLocation] ne [list $x $y] || [$i isDoNotTouch] || [$i getPlacementStatus] ne "PLACED" || ![regexp {^(BUF|INV)} [[$i getMaster] getName]]} {error "unsafe move $name"}
 foreach it [$i getITerms] {
  if {[$it isSpecial]} continue
  set n [$it getNet]
  if {$n eq "NULL" || [$n getSigType] ne "SIGNAL" || [$n getNonDefaultRule] ne "NULL" || [$n isDoNotTouch]} {error "protected net on $name"}
  dict set affected [$n getName] 1
 }
 $i setLocation $nx $ny; incr moved
}
close $f
if {$moved!=7} {error "incomplete $moved"}
foreach nn $missing {if {![dict exists $affected $nn]} {error "missing intended incident net $nn"}}
check_placement -verbose
global_route -end_incremental -allow_congestion -verbose
ot_grt_pg_replay_end
clock_signature $b /eco/clock_after.tsv
exec cmp /eco/clock_before.tsv /eco/clock_after.tsv
set f [open /eco/added_ranges.tsv w]
foreach nn $nets {
 set n [$b findNet $nn];set counts {}
 foreach p [$n getGuides] {dict incr counts [[$p getLayer] getName]}
 puts $f "$nn\t$counts"
}
close $f
write_db /eco/5_1_grt.odb
