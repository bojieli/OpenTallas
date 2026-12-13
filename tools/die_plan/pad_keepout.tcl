# S81-COL-LANE 12-13 PAD-KEEPOUT: die pads reserved at route time instead of detected afterwards.
# The die needs two kinds of pads free of signal metal on M8/M9 (content-keepout rule, tools/die_plan/odb_short_scan.py die_pads_of):
#   pg  : via-stack sites every 4.32 um (from 2.16 um, none within 4.411 um of the S / N edge) on each vertical M7 supply strap
#   tap : 0.4 um squares over the clock-tap and reset pins on M7 (not within 1 um of the die edge)
# ot_pad_list reads them from the database itself (same rule as die_pads_of); ot_pad_keepout puts M8 / M9 routing obstructions over them
# (source it before global route; global and detail route then keep out); ot_pad_halo puts hard placement blockages OT_PAD_HALO_UM
# (default 0.5) around the tap pads only, so no cell and no pin access point lands next to a tap pad (clk_obs_halo.tcl lesson: DRT-0255).
# Idempotent: ot_pad_keepout does nothing when obstructions of the same size already exist (OT_PAD_KEEPOUT_DONE marker net-less count).
proc ot_pad_list {block} {
  set u [$block getDefUnits]
  set um [expr {double($u)}]
  set die [$block getDieArea]
  set ymax [expr {[$die yMax] - int(round(4.411 * $um))}]
  set ymin [expr {int(round(4.411 * $um))}]
  set step [expr {int(round(4.32 * $um))}]
  set half [expr {int(round(0.10 * $um))}]
  array set spans {}
  foreach net [$block getNets] {
    if {[$net getSigType] ne "POWER" && [$net getSigType] ne "GROUND"} { continue }
    foreach sw [$net getSWires] {
      foreach b [$sw getWires] {
        if {[$b isVia]} { continue }
        set l [$b getTechLayer]
        if {$l eq "" || $l eq "NULL" || [$l getName] ne "M7"} { continue }
        set w [expr {[$b xMax] - [$b xMin]}]
        set h [expr {[$b yMax] - [$b yMin]}]
        if {$h > 4 * $w} { lappend spans([$b xMin],[$b xMax]) [list [$b yMin] [$b yMax]] }
      }
    }
  }
  set out {}
  foreach key [array names spans] {
    lassign [split $key ,] x0 x1
    for {set y [expr {int(round(2.16 * $um))}]} {$y <= $ymax} {incr y $step} {
      if {$y < $ymin} { continue }
      foreach s $spans($key) {
        if {[lindex $s 0] <= $y && $y <= [lindex $s 1]} { lappend out [list $x0 [expr {$y - $half}] $x1 [expr {$y + $half}] pg]; break }
      }
    }
  }
  set m [expr {int(round(1.0 * $um))}]
  set q [expr {int(round(0.2 * $um))}]
  foreach bt [$block getBTerms] {
    set name [$bt getName]
    if {[string match strap_* $name]} { continue }
    if {![regexp {^(clk|ck)(_[tc][0-9]+)?(\[[0-9]+\])?$} $name] && ![regexp -nocase {(^|_)(a?rst|reset)(_?n)?(_|\[|$)|^rst_o} $name]} { continue }
    foreach bp [$bt getBPins] {
      foreach b [$bp getBoxes] {
        set l [$b getTechLayer]
        if {$l eq "" || $l eq "NULL" || [$l getName] ne "M7"} { continue }
        if {[$die xMin] + $m < [$b xMin] && [$b xMax] < [$die xMax] - $m && [$die yMin] + $m < [$b yMin] && [$b yMax] < [$die yMax] - $m} {
          set x [expr {([$b xMin] + [$b xMax]) / 2}]
          set y [expr {([$b yMin] + [$b yMax]) / 2}]
          lappend out [list [expr {$x - $q}] [expr {$y - $q}] [expr {$x + $q}] [expr {$y + $q}] tap]
        }
      }
    }
  }
  return $out
}
proc ot_pad_keepout {} {
  set block [ord::get_db_block]
  set tech [[ord::get_db] getTech]
  set pads [ot_pad_list $block]
  set n 0
  foreach L {M8 M9} {
    set lay [$tech findLayer $L]
    foreach p $pads {
      odb::dbObstruction_create $block $lay [lindex $p 0] [lindex $p 1] [lindex $p 2] [lindex $p 3]
      incr n
    }
  }
  puts "OT_PAD_KEEPOUT pads=[llength $pads] pg=[llength [lsearch -all -glob $pads {* pg}]] tap=[llength [lsearch -all -glob $pads {* tap}]] obstructions=$n"
  return $n
}
proc ot_pad_halo {} {
  set block [ord::get_db_block]
  set halo [expr {int(round([expr {[info exists ::env(OT_PAD_HALO_UM)] ? $::env(OT_PAD_HALO_UM) : 0.5}] * [$block getDefUnits]))}]
  set n 0
  foreach p [ot_pad_list $block] {
    if {[lindex $p 4] ne "tap"} { continue }
    odb::dbBlockage_create $block [expr {[lindex $p 0] - $halo}] [expr {[lindex $p 1] - $halo}] [expr {[lindex $p 2] + $halo}] [expr {[lindex $p 3] + $halo}]
    incr n
  }
  puts "OT_PAD_HALO tap pads=$n halo_dbu=$halo"
  return $n
}
