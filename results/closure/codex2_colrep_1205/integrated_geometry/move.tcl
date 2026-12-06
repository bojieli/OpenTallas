# Move terminal-track coordinates without changing wire graph, terminal bindings, vias or widths.
proc move_points {filename} {
 set block [ord::get_db_block]
 set f [open $filename]; set table {}
 foreach ln [split [string trim [read $f]] "\n"] {
   lassign [split $ln "\t"] name x y a b
   set n [$block findNet $name]
   if {$n eq "NULL"} { set n [$block findNet [string map [list \[ {\[} \] {\]}] $name]] }
   if {$n eq "NULL"} {error "no net $name"}
   dict set table [$n getName] [list $x $y] [list $a $b]
 }
 close $f
 dict for {nm coords} $table {
  set n [$block findNet $nm];set w [$n getWire]
  if {$w eq "NULL"} {error "missing wire $nm"}
  set types [ot_clk_wire_types $n]
  if {$types ni {{64} {96}}} {error "unexpected wire type $nm: $types"}
  set wt [expr {$types eq {64} ? "FIXED" : "ROUTED"}]
  set nw [odb::dbWire_create $block];set enc [odb::dbWireEncoder]
  $enc begin $nw
  set props {};set seen {}
  set xmap {}
  dict for {old dest} $coords {dict set xmap [lindex $old 0] [lindex $dest 0]}
  foreach op [ot_clk_wire_ops $n] {
   set method [lindex $op 0]
   if {$method eq "wireProperty"} { lappend props [lrange $op 1 2];continue }
   if {[string match newPath* $method]} {lset op [lsearch -exact $op FIXED] $wt}
   if {$method eq "addPoint"} {
    set pt [lrange $op 1 2]
    if {[dict exists $coords $pt]} {
     set dest [dict get $coords $pt];lset op 1 [lindex $dest 0];lset op 2 [lindex $dest 1]
     dict set seen $pt 1
    }
   }
   $enc {*}$op
  }
  $enc end
  foreach p $props {if {![$nw setProperty {*}$p]} {error "property lost: $nm"}}
  if {[dict size $seen]!=[dict size $coords]} {error "source coordinates missing $nm: $seen / $coords"}
  if {[$nw length]!=[$w length]} {error "wire graph size changed $nm"}
  set diffs 0
  for {set i 0} {$i<[$w length]} {incr i} {
   if {[$w getOpcode $i]!=[$nw getOpcode $i]} {error "opcode changed $nm at $i"}
   set old [$w getData $i];set new [$nw getData $i]
   if {$old==$new} continue
   if {![dict exists $xmap $old] || [dict get $xmap $old]!=$new} {error "unrequested operand change $nm at $i ($old -> $new)"}
   incr diffs
  }
  if {!$diffs} {error "no coordinates changed $nm"}
  odb::dbWire_destroy $w
  $nw attach $n
  puts "VIA_TRACK $nm $wt raw_coordinate_changes=$diffs endpoint_moves=$coords"
 }
}
