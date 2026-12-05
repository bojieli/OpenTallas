read_db $::env(CR_DB)
set_thread_count 12
source [file join [file dirname [info script]] advance_latch_for_route.tcl]
set block [ord::get_db_block]
set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$master eq "NULL"} {error "HB4 master unavailable"}
set n 0
set f [open /crtool/pairs_FF_min.tsv]
while {[gets $f row] >= 0} {
  lassign [split $row "\t"] start end slack
  if {$slack >= 10} continue
  if {[string first / $start] < 0} {
    set dir input
    set signal $end
  } elseif {[string first / $end] < 0} {
    set dir output
    set signal $start
  } else { continue }
  if {[info exists seen($signal)]} continue
  set seen($signal) 1
  set offset [string last / $signal]
  set name [string range $signal 0 $offset-1]
  set inst [$block findInst $name]
  if {$inst eq "NULL"} {
    set inst [$block findInst [string map [list {[} {\[} {]} {\]}] $name]]
  }
  if {$inst eq "NULL"} {error "unknown instance $name"}
  set terminal [$inst findITerm [string range $signal $offset+1 end]]
  set old [$terminal getNet]
  if {$old eq "NULL"} {error "unconnected $signal"}
  set pad [odb::dbInst_create $block $master h2_hold_$n]
  set net [odb::dbNet_create $block h2_hold_net_$n]
  lassign [$inst getLocation] x y
  $pad setLocation $x $y
  $pad setPlacementStatus PLACED
  set input [$pad findITerm A]
  set output [$pad findITerm Y]
  $terminal disconnect
  $terminal connect $net
  if {$dir eq "input"} {
    $input connect $old
    $output connect $net
  } else {
    $input connect $net
    $output connect $old
  }
  incr n
}
close $f
puts "H2_HOLD inserted $n pads"
detailed_placement -use_diamond_legalizer -max_displacement {1495 1279}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all H2
ot_pg_require_bound H2
write_db /out/prepared.odb
