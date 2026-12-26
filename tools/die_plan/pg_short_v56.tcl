# pg_short_v56 (S81-COL 12-25, COORD): takes out the M5-M6 supply vias pdngen makes where an M5 strap ends inside the M6 strap.
# The overlap is then lower than the M6 strap and pdngen falls back to an array of 32 nm cuts, although V5.M6.AUX.2 wants a V5 exactly
# as wide as the M6 wire.  Opt-in per kit (gen env OT_PG_SHORT_V56=drop, default off: counted kits stay as they are).
# Runs after pdngen and pg_macro_jog, before the pin and rail checks.  A via is removed only if its M5 strap keeps at least
# OT_PG_SHORT_V56_MIN (default 4) full-height vias, each place counted once (pdngen stores many vias twice); else it stays and is listed.
# Where a cell row (V4) lies past the strap's last full via, taking the narrow via out would add drop there: it is replaced by a full via, the
# M5 strap extended to the M6 strap's edge, if the extension stays 100 nm away from every other M5 shape; else the via stays and is listed.
proc ot_pg_short_v56_m5 {v} {                    ;# M5 boxes of a via master, relative
  set o {}
  foreach q [$v getBoxes] { set l [$q getTechLayer]; if {$l ne "NULL" && [$l getName] eq "M5"} { lappend o [list [$q xMin] [$q yMin] [$q xMax] [$q yMax]] } }
  return $o
}
proc ot_pg_short_v56_free {b seg net x0 y0 x1 y1} { ;# "" or what lies in the way; seg = own strap
  lassign $seg s0 s1 s2 s3; set t [expr {50 * [$b getDbUnitsPerMicron] / 1000}]
  foreach n [$b getNets] { foreach w [$n getSWires] { foreach s [$w getWires] {
    if {[$s isVia]} {
      if {[$s xMin] >= $x1 || [$s xMax] <= $x0 || [$s yMin] >= $y1 || [$s yMax] <= $y0} { continue }
      set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getBlockVia] }
      set cx [expr {([$s xMin] + [$s xMax]) / 2}]; set cy [expr {([$s yMin] + [$s yMax]) / 2}]; set L {}
      foreach r [ot_pg_short_v56_m5 $v] { lassign $r a c d e; lappend L [list [expr {$cx + $a}] [expr {$cy + $c}] [expr {$cx + $d}] [expr {$cy + $e}]] }
    } elseif {[[$s getTechLayer] getName] eq "M5"} { set L [list [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]]]
    } else { continue }
    foreach r $L { lassign $r a c d e
      if {$a >= $x1 || $d <= $x0 || $c >= $y1 || $e <= $y0} { continue }
      if {[$n getName] eq $net && $a >= $s0 - $t && $d <= $s2 + $t && $c <= $s3 && $e >= $s1} { continue }
      return "supply [$n getName]" }
  } } }
  foreach i [$b getInsts] {
    set q [$i getBBox]; if {[$q xMin] >= $x1 || [$q xMax] <= $x0 || [$q yMin] >= $y1 || [$q yMax] <= $y0} { continue }
    set tr [$i getTransform]; set L [[$i getMaster] getObstructions]
    foreach m [[$i getMaster] getMTerms] { foreach p [$m getMPins] { foreach g [$p getGeometry] { lappend L $g } } }
    foreach g $L {
      if {[$g isVia]} { return "via shape of [$i getName]" }
      set l [$g getTechLayer]; if {$l eq "NULL" || [$l getName] ne "M5"} { continue }
      lassign [$tr getOffset] ox oy; set o [$tr getOrient]
      if {$o ni {R0 R180 MX MY}} { return "turned block [$i getName]" }
      set fx [expr {$o in {R180 MY} ? -1 : 1}]; set fy [expr {$o in {R180 MX} ? -1 : 1}]
      set a [expr {$ox + $fx * [$g xMin]}]; set d [expr {$ox + $fx * [$g xMax]}]; set c [expr {$oy + $fy * [$g yMin]}]; set e [expr {$oy + $fy * [$g yMax]}]
      if {min($a, $d) < $x1 && max($a, $d) > $x0 && min($c, $e) < $y1 && max($c, $e) > $y0} { return "block [$i getName]" }
    }
  }
  return ""
}
proc ot_pg_short_v56 {} {
  set b [ord::get_db_block]
  set min [expr {[info exists ::env(OT_PG_SHORT_V56_MIN)] ? $::env(OT_PG_SHORT_V56_MIN) : 4}]
  set gone 0; set kept 0; set seen 0; set repl 0; set clr [expr {100 * [$b getDbUnitsPerMicron] / 1000}]
  foreach n [$b getNets] {
    if {[$n getSigType] ni {POWER GROUND}} { continue }
    set m5 {}; set m6 {}; set vias {}; array unset row; array unset done
    foreach w [$n getSWires] { foreach s [$w getWires] {
      if {[$s isVia]} {
        set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getBlockVia] }
        set vn [$v getName]
        if {![info exists h($vn)]} {
          set h($vn) 0; set h4($vn) 0
          foreach q [$v getBoxes] {
            set l [$q getTechLayer]
            if {$l ne "NULL" && [$l getName] eq "V4"} { set h4($vn) 1 }
            if {$l ne "NULL" && [$l getName] eq "V5"} { set h($vn) [expr {max($h($vn), [$q yMax] - [$q yMin])}] }
          }
        }
        if {$h($vn) > 0} { lappend vias [list $s $h($vn) [expr {([$s xMin] + [$s xMax]) / 2}] [$s yMin] [$s yMax] $v] }
        if {$h4($vn)} { dict set row([expr {([$s xMin] + [$s xMax]) / 2}]) [expr {([$s yMin] + [$s yMax]) / 2}] 1 }
      } else {
        set l [[$s getTechLayer] getName]
        if {$l eq "M5"} { lappend m5 [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]]
        } elseif {$l eq "M6"} { lappend m6 [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]] }
      }
    } }
    # buckets of 2000 dbu: straps by the coordinate across them
    array unset r5; array unset r6; array unset full
    foreach r $m5 { lassign $r x0 y0 x1 y1; for {set k [expr {$x0 / 2000}]} {$k <= $x1 / 2000} {incr k} { lappend r5($k) $r } }
    foreach r $m6 { lassign $r x0 y0 x1 y1; for {set k [expr {$y0 / 2000}]} {$k <= $y1 / 2000} {incr k} { lappend r6($k) $r } }
    set short {}
    foreach v $vias {
      lassign $v s hv x y0 y1 vm
      set y [expr {($y0 + $y1) / 2}]; set hs 0; set kb [expr {$y / 2000}]
      if {[info exists r6($kb)]} { foreach r $r6($kb) { lassign $r a c d e
        if {$a <= $x && $x <= $d && $c <= $y && $y <= $e && ($hs == 0 || $e - $c < $hs)} { set hs [expr {$e - $c}]; set lo $c; set hi $e } } }
      if {$hs == 0} { error "OT_PG_SHORT_V56: no M6 strap under a V5 of [$n getName] at $x $y" }
      if {$hv < $hs} { lappend short [list $s $x $y $lo $hi] } else { dict set full($x) $y $vm }
    }
    foreach z $short {
      lassign $z s x y lo hi; incr seen; set keep 0; set seg {}; set kb [expr {$x / 2000}]
      if {[info exists r5($kb)]} { foreach r $r5($kb) { lassign $r a c d e
        if {$a > $x || $x > $d || $c > $y || $y > $e} { continue }
        set k 0; if {[info exists full($x)]} { foreach f [dict keys $full($x)] { if {$c <= $f && $f <= $e} { incr k } } }
        if {$k > $keep} { set keep $k; set seg $r } } }
      if {$keep < $min || $keep == 0} { incr kept; puts "OT_PG_SHORT_V56 KEPT [$n getName] $x $y full vias on its strap $keep, need $min"; continue }
      if {[info exists done($x,$y)]} {              ;# second copy of the same via
        if {$done($x,$y)} { odb::dbSBox_destroy $s; incr gone } else { incr kept }
        continue
      }
      set done($x,$y) 1; lassign $seg a c d e; set f {}
      foreach q [dict keys $full($x)] { if {$c <= $q && $q <= $e} { lappend f $q } }
      set f [lsort -integer $f]; set f0 [lindex $f 0]; set f1 [lindex $f end]; set past 0; set up [expr {$y > $f1}]
      if {($up || $y < $f0) && [info exists row($x)]} { foreach q [dict keys $row($x)] { if {$up ? ($q > $f1 && $q <= $e) : ($q < $f0 && $q >= $c)} { incr past } } }
      if {$past} {
        set vm [dict get $full($x) [expr {$up ? $f1 : $f0}]]; set hh [expr {($hi - $lo) / 2}]
        if {[ot_pg_short_v56_m5 $vm] ne [list [list [expr {$a - $x}] [expr {-$hh}] [expr {$d - $x}] $hh]]} { set why "no fitting full via"
        } else { if {$up} { set y0 [expr {min($e, $lo)}]; set y1 $hi } else { set y0 $lo; set y1 [expr {max($c, $hi)}] }
          set why [ot_pg_short_v56_free $b $seg [$n getName] [expr {$a - $clr}] [expr {$y0 - $clr}] [expr {$d + $clr}] [expr {$y1 + $clr}]] }
        if {$why ne ""} { set done($x,$y) 0; incr kept; puts "OT_PG_SHORT_V56 KEPT [$n getName] $x $y $past row(s) past the last full via, no full via possible: $why"; continue }
        set sw [lindex [$n getSWires] 0]
        odb::dbSBox_create $sw [[ord::get_db_tech] findLayer M5] $a $y0 $d $y1 STRIPE; odb::dbSBox_create $sw $vm $x [expr {($lo + $hi) / 2}] STRIPE
        incr repl; puts "OT_PG_SHORT_V56 REPLACED [$n getName] $x $y by [$vm getName], $past row(s) past the last full via"
      }
      odb::dbSBox_destroy $s; incr gone
    }
  }
  puts "OT_PG_SHORT_V56 short $seen removed $gone replaced $repl kept $kept min_full $min"
}
ot_pg_short_v56
