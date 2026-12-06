proc drop_terminal_vias {filename} {
 set block [ord::get_db_block]
 set f [open $filename]
 foreach line [split [string trim [read $f]] "\n"] {
  lassign [split $line "\t"] name x y
  set n [$block findNet $name]
  if {$n eq "NULL"} {set n [$block findNet [string map [list \[ {\[} \] {\]}] $name]]}
  set w [$n getWire]
  if {[ot_clk_wire_types $n] ne {96}} {error "unexpected signal type on $name"}
  set ops [ot_clk_wire_ops $n]
  set target {}
  for {set i 0} {$i<[llength $ops]} {incr i} {
   set op [lindex $ops $i]
   switch -exact -- [lindex $op 0] {
    newPath {if {[string is integer -strict [lindex $op 1]]} {error "junction path on $name"}}
    addPoint - addTechVia - addRect {}
    default {error "unhandled native op on $name: $op"}
   }
   if {$op ne [list addPoint $x $y]} continue
   set path [lindex $ops [expr {$i-1}]];set via [lindex $ops [expr {$i+1}]]
   if {[lindex $path 0] ne "newPath" || [[lindex $path 1] getName] ne "M4" || [lindex $via 0] ne "addTechVia" || [[lindex $via 1] getName] ne "VIA45"} continue
   set end [expr {$i+2}]
   if {$end<[llength $ops] && [lindex $ops $end 0] ne "newPath"} {error "nonterminal via $name"}
   lappend target $i
  }
  if {[llength $target]!=1} {error "did not find unique standalone VIA45: $name $x $y"}
  set next [lreplace $ops [expr {$target-1}] [expr {$target+1}]]
  set nw [odb::dbWire_create $block];set enc [odb::dbWireEncoder];$enc begin $nw
  foreach op $next {
   if {[lindex $op 0] eq "newPath"} {lset op 2 ROUTED}
   $enc {*}$op
  }
  $enc end
  set removed [expr {[$w length]-[$nw length]}]
  if {$removed<=0} {error "no raw native words removed on $name"}
  set diffs {}
  for {set i 0} {$i<[$w length]} {incr i} {lappend prev [list [$w getOpcode $i] [$w getData $i]]}
  set actual {}
  for {set i 0} {$i<[$nw length]} {incr i} {lappend actual [list [$nw getOpcode $i] [$nw getData $i]]}
  for {set i 0} {$i+$removed-1<[llength $prev]} {incr i} {
   if {[lreplace $prev $i [expr {$i+$removed-1}]] eq $actual} {lappend diffs $i}
  }
  if {[llength $diffs]==0} {error "nonlocal raw edit on $name"}
  unset prev
  odb::dbWire_destroy $w
  $nw attach $n
  if {[ot_clk_wire_ops $n] ne $next} {error "decoded operation mismatch on $name"}
  puts "DROPPED_TERMINAL_VIA $name $x $y"
 }
 close $f
}
