source /work/pg_macro_reach.tcl
set b [ord::get_db_block]
set tech [ord::get_db_tech]
set m7 [$tech findLayer M7]
set via [$b findVia via6_7_288_288_4_1_322_66]
if {$via eq "NULL"} {error "missing 288 nm M6-M7 PG via"}
# Two narrow bands immediately outside the wing are sufficient for a local stitch.
foreach name {VDD VSS} {
 set m6wire($name) {}
 set m7wire($name) {}
 foreach sw [[$b findNet $name] getSWires] {
  foreach s [$sw getWires] {
   if {[$s isVia]} continue
   set layer [[$s getTechLayer] getName]
   if {$layer ni {M6 M7}} continue
   set y0 [$s yMin]; set y1 [$s yMax]
   if {$y1 < 930000 || $y0 > 1186000} continue
   set box [list [$s xMin] $y0 [$s xMax] $y1]
   if {$layer eq "M6"} {lappend m6wire($name) $box} else {lappend m7wire($name) $box}
  }
 }
}
foreach side {e w} {
 set inst [$b findInst [format {u_bound.u_u_e13%s.u_view} $side]]
 set bb [$inst getBBox]
 set low [$bb yMin]; set high [$bb yMax]
 set transform [$inst getTransform]
 foreach {name other} {VDD VSS VSS VDD} {
  set sw [odb::dbSWire_create [$b findNet $name] ROUTED]
  set mt [[$inst findITerm $name] getMTerm]
  set made 0; set missing 0
  foreach mp [$mt getMPins] {
   foreach box [$mp getGeometry] {
    if {[[$box getTechLayer] getName] ne "M7"} continue
    lassign [ot_pg_mr_place $transform $box] x0 y0 x1 y1
    set x [expr {($x0+$x1)/2}]
    set best {}
    foreach rail $m6wire($name) {
     lassign $rail ax ay bx by
     set y [expr {($ay+$by)/2}]
     if {$x-$ax < 190 || $bx-$x < 190 || $by-$ay < 288} continue
     if {$y > $low && $y < $high} continue
     set a [expr {$y <= $low ? $y-144 : $y1-144}]
     set z [expr {$y <= $low ? $y0+144 : $y+144}]
     if {$z-$a > 18000 || ($best ne {} && $z-$a >= [lindex $best 0])} continue
     set ok 1
     foreach blocker $m7wire($other) {
      lassign $blocker lx ly hx hy
      if {$lx < $x1+96 && $hx > $x0-96 && $ly < $z+96 && $hy > $a-96} {set ok 0; break}
     }
     if {$ok} {set best [list [expr {$z-$a}] $a $z $y]}
    }
    if {$best eq {}} {incr missing; continue}
    lassign $best length a z y
    odb::dbSBox_create $sw $m7 $x0 $a $x1 $z STRIPE
    odb::dbSBox_create $sw $via $x $y STRIPE
    incr made
   }
  }
  puts "WING_PG [$inst getName] $name made=$made missing=$missing"
  if {$made==0} {error "no legal same-net parent M6 rail reachable"}
 }
}
