# S81-COL-LANE 12-13 PAD-KEEPOUT: die pads reserved at route time instead of detected afterwards.
# The die needs two kinds of pads free of signal metal on M8/M9 (content-keepout rule, tools/die_plan/odb_short_scan.py die_pads_of):
#   pg  : via-stack sites every 4.32 um (from 2.16 um, none within 4.411 um of the S / N edge) on each vertical M7 supply strap
#   tap : 0.4 um squares over the clock-tap and reset pins on M7 (not within 1 um of the die edge)
# ot_pad_list reads them from the database itself (same rule as die_pads_of); ot_pad_keepout puts M8 / M9 routing obstructions over them
# (source it before global route; global and detail route then keep out); ot_pad_halo puts hard placement blockages OT_PAD_HALO_UM
# (default 0.5) around the tap pads only, so no cell and no pin access point lands next to a tap pad (clk_obs_halo.tcl lesson: DRT-0255).
# Each keepout obstruction carries the integer property OT_PAD_KEEPOUT (dbIntProperty, saved in the .odb).  ot_pad_keepout_remove
# (POST_DETAIL_ROUTE, before ORFS writes 5_2_route.odb) destroys exactly the obstructions with that property, so the routed database
# carries no keepout: ORFS detail_route.tcl runs in a new process that loads 5_1_grt.odb, so no in-memory list of what was added
# survives to the removal; the property does.  An obstruction without it (die PG / m8_grant / die-bay reservations, even one with the
# very rectangle of a pad) is never touched.  Idempotent: ot_pad_keepout first removes its own earlier keepouts, then adds them once.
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
set ::ot_pad_keepout_prop OT_PAD_KEEPOUT
set ::ot_pad_route_prop OT_PAD_KEEPOUT_ROUTE
proc ot_pad_keepout {} {
  set block [ord::get_db_block]
  set tech [[ord::get_db] getTech]
  ot_pad_keepout_remove
  set pads [ot_pad_list $block]
  set n 0
  foreach L {M8 M9} {
    set lay [$tech findLayer $L]
    foreach p $pads {
      set o [odb::dbObstruction_create $block $lay [lindex $p 0] [lindex $p 1] [lindex $p 2] [lindex $p 3]]
      odb::dbIntProperty_create $o $::ot_pad_keepout_prop 1
      incr n
    }
  }
  # S81-LEAF-OVF F5: the block remembers that it was routed with the pad keepout (a block property, kept in every later .odb), so a
  # re-route session on 5_2_route / 6_final (hold / ECO: ot_pad_eco_begin) lays the keepout again although the obstructions are gone
  if {[odb::dbIntProperty_find $block $::ot_pad_route_prop] eq "NULL"} { odb::dbIntProperty_create $block $::ot_pad_route_prop 1 }
  puts "OT_PAD_KEEPOUT pads=[llength $pads] pg=[llength [lsearch -all -glob $pads {* pg}]] tap=[llength [lsearch -all -glob $pads {* tap}]] obstructions=$n"
  return $n
}
proc ot_pad_keepout_remove {} {
  set block [ord::get_db_block]
  set want [dict create]
  foreach p [ot_pad_list $block] { foreach L {M8 M9} { dict set want [list $L {*}[lrange $p 0 3]] 1 } }
  set n 0
  set matched 0
  set kept 0
  foreach o [$block getObstructions] {
    if {[odb::dbIntProperty_find $o $::ot_pad_keepout_prop] eq "NULL"} { incr kept; continue }
    set b [$o getBBox]
    if {[dict exists $want [list [[$b getTechLayer] getName] [$b xMin] [$b yMin] [$b xMax] [$b yMax]]]} { incr matched }
    odb::dbObstruction_destroy $o
    incr n
  }
  puts "OT_PAD_KEEPOUT_REMOVE removed=$n pad_matched=$matched kept=$kept"
  if {$matched != $n} { puts "OT_PAD_KEEPOUT_REMOVE WARNING: [expr {$n - $matched}] removed keepouts no longer sit on a pad of ot_pad_list" }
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
# S81-LEAF-OVF F5: re-route sessions on a ROUTED database (hold ECO, eco2, physloop eco_reroute, post_route_drv direct router calls).
# The keepout obstructions were removed before 5_2_route.odb was written, so such a session would route through the pads again.
# ot_pad_eco_begin lays the keepout again (before the session's GRT / DRT); ot_pad_eco_end removes it (before its write_db).  Wanted
# when the block carries OT_PAD_KEEPOUT_ROUTE (routed with the plan key pad_keepout); OT_PAD_ECO=1 forces it, OT_PAD_ECO=0 opts out.
# A block routed without the keepout: both are no-ops (nothing listed, created or destroyed).
# OT_PAD_ECO=0 MEANS TWO DIFFERENT THINGS (review-177 M2, measured on the fixture), depending on whether the session reached this file:
#   - no usable pad_keepout.tcl (missing, or older than ::ot_pad_keepout_version 2): the session's ot_pad_eco_nofile removes the tagged
#     keepouts AT BEGIN, so the re-route runs WITHOUT any keepout and may cross the pads (fixture: 8 pg / 4 tap hits);
#   - this file present: ot_pad_eco_begin does nothing, so a db that came in holding tagged keepouts (hei_grt.odb resume) is re-routed WITH
#     those stale keepouts still in place (fixture: 0 hits), and ot_pad_eco_end strips them before the write.
#   Either way no output carries a tagged keepout.  Kept as is on purpose: the file-present form keeps the pads free, and it is the form
#   the sessions take by default.  ot_pad_keepout_drop_tagged in ot_pad_eco_end is what keeps that output clean (pinned by a real route).
# ::ot_pad_keepout_version: 2 = ot_pad_eco_end drops tagged leftovers when the keepout is not wanted (review-168 N3).  The ECO sessions
# accept this file only at version >= 2 and treat an older copy (a kit's /work copy from #168) like a missing one (review-177 M1).
set ::ot_pad_keepout_version 2
proc ot_pad_keepout_drop_tagged {{tag eco}} {
  if {[info commands odb::dbIntProperty_find] eq ""} { return 0 }
  set n 0
  foreach o [[ord::get_db_block] getObstructions] {
    if {[odb::dbIntProperty_find $o $::ot_pad_keepout_prop] ne "NULL"} { odb::dbObstruction_destroy $o; incr n }
  }
  if {$n} { puts "OT_PAD_ECO $tag: $n tagged pad keepouts left in the input db removed" }
  return $n
}
proc ot_pad_eco_wanted {} {
  if {[info exists ::env(OT_PAD_ECO)] && $::env(OT_PAD_ECO) ne ""} { return [expr {$::env(OT_PAD_ECO) ? 1 : 0}] }
  if {[info commands odb::dbIntProperty_find] eq ""} { return 0 }       ;# no OpenDB in this interpreter (unit-test tclsh)
  return [expr {[odb::dbIntProperty_find [ord::get_db_block] $::ot_pad_route_prop] ne "NULL"}]
}
proc ot_pad_eco_begin {{tag eco}} {
  if {![ot_pad_eco_wanted]} { return 0 }
  puts "OT_PAD_ECO $tag: pad keepout laid again for this re-route"
  return [ot_pad_keepout]
}
proc ot_pad_eco_end {{tag eco}} {
  # S81-LEAF-OVF N3: not wanted (no property, or OT_PAD_ECO=0) but the db came in holding tagged keepouts (a resume from a db saved
  # inside a keepout window, hei_grt.odb): drop them by property, so no output carries them.  Untagged db: nothing destroyed.
  if {![ot_pad_eco_wanted]} { return [ot_pad_keepout_drop_tagged $tag] }
  puts "OT_PAD_ECO $tag: pad keepout removed before the database is written"
  return [ot_pad_keepout_remove]
}