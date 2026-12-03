# openroad -no_init: append M4 patch stubs (DEF "NEW M4 ( x y ) RECT (...)") to the owning nets' routed wire.
# env: ODB in, EDITS (lines: net x0 y0 x1 y1, nm), OUT odb; sources clk_freeze.tcl (ot_clk_wire_ops) from $env(TOOL)
source $env(TOOL)/clk_freeze.tcl
read_db $env(ODB)
set block [ord::get_db_block]
set m4 [[ord::get_db_tech] findLayer M4]
set per [dict create]
set fh [open $env(EDITS)]; foreach ln [split [read $fh] \n] { if {$ln ne ""} { dict lappend per [lindex $ln 0] [lrange $ln 1 4] } }; close $fh
set n 0
dict for {nm edits} $per {
  set net [$block findNet $nm]
  if {$net eq "NULL" || $net eq ""} { error "M4_TIP: no net $nm" }
  set types [ot_clk_wire_types $net]
  if {$types ne {96} && $types ne {64}} { error "M4_TIP: $nm wire types $types" }
  set ops [ot_clk_wire_ops $net]
  set wt [expr {$types eq {64} ? "FIXED" : "ROUTED"}]
  set nw [odb::dbWire_create $block]
  set enc [odb::dbWireEncoder]
  $enc begin $nw
  set props {}
  foreach a $ops {
    if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2]; continue }
    if {[string match newPath* [lindex $a 0]]} { set j [lsearch -exact $a FIXED]; lset a $j $wt }
    $enc {*}$a
  }
  foreach r $edits {
    lassign $r x0 y0 x1 y1
    set yc [expr {($y0 + $y1) / 2}]
    $enc newPath $m4 $wt
    $enc addPoint $x0 $yc
    $enc addRect 0 [expr {$y0 - $yc}] [expr {$x1 - $x0}] [expr {$y1 - $yc}]
    incr n
  }
  $enc end
  foreach p $props { if {![$nw setProperty {*}$p]} { error "M4_TIP: property lost on $nm" } }
  odb::dbWire_destroy [$net getWire]
  $nw attach $net
}
write_db $env(OUT)
puts "M4_TIP_APPLIED $n stubs on [dict size $per] nets"
