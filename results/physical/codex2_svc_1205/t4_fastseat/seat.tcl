set blk [ord::get_db_block]
set rank [dict create]
estimate_parasitics -placement
set prio 0
foreach path [find_timing_paths -path_delay max -slack_max 0 -group_path_count 3000 -endpoint_path_count 1 -sort_by_slack] {
 foreach pt [get_property $path points] {
   set pin [get_property $pt pin]
   set name [get_full_name $pin]
   set end [string last "/" $name]
   if {$end<0} continue
   set name [string range $name 0 [expr {$end-1}]]
   if {![dict exists $rank $name]} { dict set rank $name $prio }
 }
 incr prio
}
puts "CRITSEAT timing_paths $prio path_cells [dict size $rank]"
set f [open /arm/seat.in w]
foreach row [$blk getRows] {
 lassign [$row getOrigin] x y
 puts $f "R $x $y [$row getSpacing] [$row getSiteCount] [[$row getSite] getHeight] [$row getOrient]"
}
foreach block [$blk getBlockages] {
 if {[$block isSoft]} continue
 set box [$block getBBox]
 puts $f "F [$box xMin] [$box yMin] [$box xMax] [$box yMax]"
}
set insts {}
set timed 0
foreach i [$blk getInsts] {
 set m [$i getMaster]
 set box [$i getBBox]
 if {[$m isBlock] || [$i getPlacementStatus] in {FIRM FIXED LOCKED COVER}} {
   puts $f "F [$box xMin] [$box yMin] [$box xMax] [$box yMax]"
   continue
 }
 set name [$i getName]
 if {[dict exists $rank $name]} {
   set p [dict get $rank $name]; incr timed
 } elseif {[regexp {(^|/)(wire|load_slew|fanout|rebuffer|gain)[0-9]+$} $name]} {
   set p 100001
 } else {set p 100000}
 puts $f "C [$box xMin] [$box yMin] [$m getWidth] [$m getHeight] $p"
 lappend insts $i
}
close $f
puts "CRITSEAT matched $timed timed movable instances"
puts [exec /arm/seat /arm/seat.in /arm/seat.out]
set f [open /arm/seat.out r]
set n 0
while {[gets $f ln]>=0} {
 lassign $ln id x y orient
 set i [lindex $insts $id]; $i setOrient $orient; $i setLocation $x $y; $i setPlacementStatus PLACED
 incr n
}
close $f
if {$n != [llength $insts]} {error "incomplete seat coverage"}
check_placement
puts "CRITSEAT legal after $n movable seats"
