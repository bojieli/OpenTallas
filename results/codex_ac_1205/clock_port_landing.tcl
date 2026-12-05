source /work/clock_ops_snapshot.tcl
set blk [ord::get_db_block]
set m5 [[ord::get_db_tech] findLayer M5]
set patched 0
foreach {name x y} {clk 160008 630176 clk_c3 30024 764448 clk_c4 30024 1049952 clk_t1 160008 310880 clk_t2 160008 908384} {
 set net [$blk findNet $name]
 set old [$net getWire]
 if {$old eq "NULL"} {puts "AC_CLOCK_LANDING $name naturally reopened"; continue}
 set bt [$blk findBTerm $name]
 if {[$bt getNet] ne $net} {error "clock port/physical net mismatch $name"}
 set box [lindex [[lindex [$bt getBPins] 0] getBoxes] 0]
 set cx [expr {([$box xMin]+[$box xMax])/2}]
 set cy [expr {([$box yMin]+[$box yMax])/2}]
 if {[$box getTechLayer] ne $m5 || $cx!=$x || $y<[$box yMin]+12 || $y>[$box yMax]-12} {error "landing outside signed pin $name"}
 set ops [ot_clk_wire_ops $net]
 set hit 0
 set px {}
 set py {}
 foreach op $ops {
  if {[lindex $op 0] eq "addPoint"} {lassign $op dummy px py}
  if {[lindex $op 0] eq "addTechVia" && [[lindex $op 1] getName] eq "VIA56" && $px eq $x && $py eq $y} {set hit 1}
 }
 if {!$hit} {error "expected original VIA56 absent at $name $x $y"}
 set types [ot_clk_wire_types $net]
 if {$types ne {96}} {error "unexpected clock wire type $types for $name"}
 set nw [odb::dbWire_create $blk]
 set enc [odb::dbWireEncoder]
 $enc begin $nw
 set props {}
 foreach op $ops {
  if {[lindex $op 0] eq "wireProperty"} {lappend props [lrange $op 1 2];continue}
  if {[string match newPath* [lindex $op 0]]} {
   set j [lsearch -exact $op FIXED]
   if {$j<0} {error "path type unavailable"}
   lset op $j ROUTED
  }
  $enc {*}$op
 }
 $enc newPath $m5 ROUTED
 $enc addPoint $cx $cy
 $enc addBTerm $bt
 $enc addPoint $x $y
 $enc end
 $enc -delete
 foreach prop $props {if {![$nw setProperty {*}$prop]} {error "wire property dropped"}}
 odb::dbWire_destroy $old
 $nw attach $net
 incr patched
 puts "AC_CLOCK_LANDING $name M5 $cx $cy to VIA56 $x $y, original wire replayed"
}
puts "AC_CLOCK_LANDINGS patched=$patched"
