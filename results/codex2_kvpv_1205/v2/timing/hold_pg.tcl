set corner tt
set odb_file $::env(KV_INPUT)
set arm $::env(KV_ARM)
set dest /eco/$arm
source /eco/common.tcl
set b [ord::get_db_block]
source /eco/second/checks.tcl
set ref [pathsources $b]
set ::env(MIN_ROUTING_LAYER) M2;set ::env(MAX_ROUTING_LAYER) M8
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work

set i [$b findInst u_bound.u_ft_ft2_o_3/wire470289]
if {$i eq "NULL" || [[$i getMaster] getName] ne "BUFx4f_ASAP7_75t_L" || [$i getPlacementStatus] ne "PLACED" || [$i isDoNotTouch]} {error "unexpected hold driver"}
set h [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$h eq "NULL" || [$h getWidth] > [[$i getMaster] getWidth] || [$h getHeight] != [[$i getMaster] getHeight]} {error "delay cell does not fit"}
proc loads {i} {
 set res {}
 foreach t [$i getITerms] {
  set p [[$t getMTerm] getName]
  set n [$t getNet]
  if {$n eq "NULL"} {error "missing connection $p"}
  set sig [$n getSigType]
  if {$sig eq "CLOCK"} {error "clock net"}
  set pins {}
  if {$sig eq "SIGNAL"} {
   if {[$n getITermCount] != 2 || [llength [$n getBTerms]]} {error "branch fanout mismatch"}
   foreach ot [$n getITerms] {lappend pins [list [[$ot getInst] getName] [[$ot getMTerm] getName]]}
  }
  lappend res [list $p [$n getName] $sig [lsort $pins]]
 }
 return [lsort $res]
}
source /work/pg_connect.tcl
if {[catch {ot_pg_require_bound v2_before} epg]} {puts "KVPV_SOURCE_PG $epg"}
ot_pg_connect_all v2_before_swap
set before [loads $i]
set loc [$i getLocation];set orient [$i getOrient]
global_route -start_incremental -allow_congestion
if {![$i swapMaster $h]} {error "hold swap failed"}
if {[loads $i] ne $before || [$i getLocation] ne $loc || [$i getOrient] ne $orient} {error "hold swap changed data or supply connections"}
# Trigger geometry invalidation for the two data nets on builds that ignore a master-only change.
lassign $loc x y
$i setLocation [expr {$x+54}] $y
$i setLocation $x $y
if {[pathsources $b] ne $ref} {error "changed setup origins"}
puts "KVPV_HOLD equivalent non-inverting local delay; all signal and supply pins preserved: $before"
ot_pg_require_bound v2_after_swap
check_placement -verbose
global_route -end_incremental -allow_congestion -verbose
ot_grt_pg_replay_end
clock_signature $b $dest/clock.tsv
if {[catch {exec cmp -s /eco/clock_before.tsv $dest/clock.tsv}]} {error "clock signature"}
write_db $dest/5_1_grt.odb
