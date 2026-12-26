# pg_short_v56 (S81-COL 12-25, COORD): takes out the M5-M6 supply vias pdngen makes where an M5 strap ends inside the M6 strap.
# The overlap is then lower than the M6 strap and pdngen falls back to an array of 32 nm cuts, although V5.M6.AUX.2 wants a V5 exactly
# as wide as the M6 wire.  Opt-in per kit (gen env OT_PG_SHORT_V56=drop, default off: counted kits stay as they are).
# Runs after pdngen and pg_macro_jog, before the pin and rail checks.  A via is removed only if its M5 strap keeps at least
# OT_PG_SHORT_V56_MIN (default 4) full-height vias, each place counted once (pdngen stores many vias twice); else it stays and is listed.
proc ot_pg_short_v56 {} {
  set b [ord::get_db_block]
  set min [expr {[info exists ::env(OT_PG_SHORT_V56_MIN)] ? $::env(OT_PG_SHORT_V56_MIN) : 4}]
  set gone 0; set kept 0; set seen 0
  foreach n [$b getNets] {
    if {[$n getSigType] ni {POWER GROUND}} { continue }
    set m5 {}; set m6 {}; set vias {}
    foreach w [$n getSWires] { foreach s [$w getWires] {
      if {[$s isVia]} {
        set v [$s getTechVia]; if {$v eq "NULL"} { set v [$s getBlockVia] }
        set vn [$v getName]
        if {![info exists h($vn)]} {
          set h($vn) 0
          foreach q [$v getBoxes] {
            set l [$q getTechLayer]
            if {$l ne "NULL" && [$l getName] eq "V5"} { set h($vn) [expr {max($h($vn), [$q yMax] - [$q yMin])}] }
          }
        }
        if {$h($vn) > 0} { lappend vias [list $s $h($vn) [expr {([$s xMin] + [$s xMax]) / 2}] [$s yMin] [$s yMax]] }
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
      lassign $v s hv x y0 y1
      set y [expr {($y0 + $y1) / 2}]; set hs 0; set kb [expr {$y / 2000}]
      if {[info exists r6($kb)]} { foreach r $r6($kb) { lassign $r a c d e
        if {$a <= $x && $x <= $d && $c <= $y && $y <= $e && ($hs == 0 || $e - $c < $hs)} { set hs [expr {$e - $c}] } } }
      if {$hs == 0} { error "OT_PG_SHORT_V56: no M6 strap under a V5 of [$n getName] at $x $y" }
      if {$hv < $hs} { lappend short [list $s $x $y] } else { dict set full($x) $y 1 }
    }
    foreach z $short {
      lassign $z s x y; incr seen; set keep 0; set kb [expr {$x / 2000}]
      if {[info exists r5($kb)]} { foreach r $r5($kb) { lassign $r a c d e
        if {$a > $x || $x > $d || $c > $y || $y > $e} { continue }
        set k 0; if {[info exists full($x)]} { foreach f [dict keys $full($x)] { if {$c <= $f && $f <= $e} { incr k } } }
        if {$k > $keep} { set keep $k } } }
      if {$keep >= $min} { odb::dbSBox_destroy $s; incr gone
      } else { incr kept; puts "OT_PG_SHORT_V56 KEPT [$n getName] $x $y full vias on its strap $keep, need $min" }
    }
  }
  puts "OT_PG_SHORT_V56 short $seen removed $gone kept $kept min_full $min"
}
ot_pg_short_v56
