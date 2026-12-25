# pin_gap_guard.tcl (PIN-GAP 12-22): after pin placement, before global placement.  Two block pins of DIFFERENT nets on one metal layer
# closer than the deck minimum (tools/die_plan/pin_gap_rules.py: M7 32 nm in x, 40 nm in y) are a defect that the router DRC does not
# see and the merged deck flags (pins copied to drawing metal).  A pair is clean when its x separation >= x minimum OR its y
# separation >= y minimum.  Rules in nm: a dict layer -> {x y}, written by gen_phys at kit time.
# mode: stop (default) = error with the pair names; report = print only (named waiver).
proc ot_pin_gap_pairs {rules} {
  set blk [ord::get_db_block]
  set dbu [$blk getDbUnitsPerMicron]
  set pins {}
  foreach bt [$blk getBTerms] {
    set n [$bt getNet]
    set nn [expr {$n eq "NULL" ? [$bt getName] : [$n getName]}]
    foreach bp [$bt getBPins] {
      foreach b [$bp getBoxes] {
        set L [[$b getTechLayer] getName]
        if {![dict exists $rules $L]} continue
        lappend pins [list $L [expr {round([$b xMin]*1000.0/$dbu)}] [expr {round([$b yMin]*1000.0/$dbu)}] \
                           [expr {round([$b xMax]*1000.0/$dbu)}] [expr {round([$b yMax]*1000.0/$dbu)}] $nn]
      }
    }
  }
  set pins [lsort -integer -index 1 [lsort -index 0 $pins]]
  set out {}
  set n [llength $pins]
  for {set i 0} {$i < $n} {incr i} {
    lassign [lindex $pins $i] La ax0 ay0 ax1 ay1 na
    lassign [dict get $rules $La] rx ry
    set m [expr {max($rx, $ry)}]
    for {set j [expr {$i + 1}]} {$j < $n} {incr j} {
      lassign [lindex $pins $j] Lb bx0 by0 bx1 by1 nb
      if {$Lb ne $La} break
      if {$bx0 - $ax1 >= $m} break
      if {$na eq $nb} continue
      set dx [expr {max($bx0 - $ax1, $ax0 - $bx1)}]
      set dy [expr {max($by0 - $ay1, $ay0 - $by1)}]
      if {$dx >= $rx || $dy >= $ry} continue
      lappend out "$La pin $na \[$ax0 $ay0 $ax1 $ay1\] and pin $nb \[$bx0 $by0 $bx1 $by1\]: x separation $dx nm, y separation $dy nm; rule: x >= $rx nm or y >= $ry nm"
    }
  }
  return $out
}

proc ot_pin_gap_guard {rules mode} {
  set pairs [ot_pin_gap_pairs $rules]
  foreach p $pairs { puts "OT_PIN_GAP PAIR $p" }
  puts "OT_PIN_GAP pairs [llength $pairs] mode $mode"
  if {[llength $pairs] > 0 && $mode eq "stop"} {
    error "OT_PIN_GAP: [llength $pairs] different-net pin pair(s) under the deck gap after pin placement (see OT_PIN_GAP PAIR lines): constrain place_pins (two tracks next to a wide pin) or name a waiver (plan key pin_gap_guard_waiver)"
  }
}
