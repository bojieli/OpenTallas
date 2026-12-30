# V2.M3.AUX.2: a V2 cut must be exactly as wide as its M3.  The ASAP7 platform grid's M2-M5 connect makes a stacked via with three
# 18 nm V2 cuts on one 90 nm M3 pad (VIA23_1_3_36_36 under VIA34_1_2_58_52, plus an M3 fill box).  The mid deck marks only the middle
# cut; the two flush outer cuts are just as illegal.  Fix: two V2 cuts, each on its own 18 nm M3 strip that also carries the V3 cut.
# Power geometry only.  Cost: two V2 cuts per stack instead of three.
# Use: POST_PDN_TCL hook (source this file), or on a routed database:
#   OT_DB=in.odb OT_OUT=out.odb openroad -no_init -exit v2m3_via_fix.tcl
# Anything it does not recognise is an error, never silently left in place.

proc ot_v2m3_rects {via layer} {
  set out {}
  foreach b [$via getBoxes] {
    if {[[$b getTechLayer] getName] eq $layer} { lappend out [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]] }
  }
  return [lsort $out]
}

proc ot_v2m3_nm {block v} { return [expr {$v * 1000 / [$block getDbUnitsPerMicron]}] }

# A V2 cut is legal only if every M3 box of its own via that overlaps it has the cut's x extent.
proc ot_v2m3_bad {via} {
  foreach c [ot_v2m3_rects $via V2] {
    foreach m [ot_v2m3_rects $via M3] {
      lassign $c cx0 cy0 cx1 cy1; lassign $m mx0 my0 mx1 my1
      if {$mx0 < $cx1 && $mx1 > $cx0 && ($mx0 != $cx0 || $mx1 != $cx1)} { return 1 }
    }
  }
  return 0
}

# One half of a stack (side = L or R): the old via with only that side's strip and cuts.  Two halves, not one via with two
# disjoint M3 rects, and each half with its origin on its own strip: check_power_grid reports a strip unconnected
# (PSM-0038) when the via origin lies outside it.  Returns {via x_offset_of_origin}.
proc ot_v2m3_newvia {block old side strip v2} {
  set tech [ord::get_db_tech]
  set nv [odb::dbVia_create $block "[$old getName]_S2$side"]
  lassign $strip sx0 sy0 sx1 sy1
  set dx [expr {($sx0 + $sx1) / 2}]
  foreach b [$old getBoxes] {
    set l [[$b getTechLayer] getName]
    if {$l eq "M3" || ($l eq "V2" && [llength $v2])} continue
    if {$l eq "V3" && !([$b xMin] == $sx0 && [$b xMax] == $sx1)} continue
    odb::dbBox_create $nv [$b getTechLayer] [expr {[$b xMin] - $dx}] [$b yMin] [expr {[$b xMax] - $dx}] [$b yMax]
  }
  odb::dbBox_create $nv [$tech findLayer M3] [expr {$sx0 - $dx}] $sy0 [expr {$sx1 - $dx}] $sy1
  if {[llength $v2]} { lassign $v2 x0 y0 x1 y1; odb::dbBox_create $nv [$tech findLayer V2] [expr {$x0 - $dx}] $y0 [expr {$x1 - $dx}] $y1 }
  return [list $nv $dx]
}

proc ot_v2m3_fix {} {
  set block [ord::get_db_block]
  set s [expr {[$block getDbUnitsPerMicron] / 1000}]
  if {$s * 1000 != [$block getDbUnitsPerMicron]} { error "ot_v2m3: database unit is not a whole number per nm" }
  set strips {}
  foreach x {{-35 -17 -17 17} {17 -17 35 17}} { set q {}; foreach v $x { lappend q [expr {$v * $s}] }; lappend strips $q }
  set cuts {}
  foreach x {{-35 -9 -17 9} {17 -9 35 9}} { set q {}; foreach v $x { lappend q [expr {$v * $s}] }; lappend cuts $q }

  set bad {}
  # only vias that a special net places: after a repair the old definitions stay in the block, unused
  set used {}
  foreach net [$block getNets] {
    foreach sw [$net getSWires] {
      foreach sb [$sw getWires] { if {[$sb isVia] && [$sb getBlockVia] ne "NULL"} { dict set used [[$sb getBlockVia] getName] [$sb getBlockVia] } }
    }
  }
  dict for {name via} $used { if {[llength [ot_v2m3_rects $via V2]] && [ot_v2m3_bad $via]} { dict set bad $name $via } }
  if {![dict size $bad]} { puts "OT-V2M3 nothing to do"; return 0 }
  dict for {name via} $bad {
    set c {}; foreach x [ot_v2m3_rects $via V2] { lassign $x x0 y0 x1 y1; lappend c [list [expr {($x0 + $x1) / 2 / $s}] [expr {($x1 - $x0) / $s}] [expr {($y1 - $y0) / $s}]] }
    if {[lsort -integer -index 0 $c] ne {{-36 18 18} {0 18 18} {36 18 18}}} { error "ot_v2m3: unsupported illegal V2 via $name cuts=$c" }
  }

  # centres of the stacks to change
  set at {}
  foreach net [$block getNets] {
    foreach sw [$net getSWires] {
      foreach sb [$sw getWires] {
        if {[$sb isVia] && [$sb getBlockVia] ne "NULL" && [dict exists $bad [[$sb getBlockVia] getName]]} {
          lassign [$sb getViaXY] x y; dict set at "[$net getName] $x $y" 1
        }
      }
    }
  }
  set new {}; set nvia 0; set nfill 0; set nold 0
  foreach net [$block getNets] {
    foreach sw [$net getSWires] {
      set kill {}; set add {}
      foreach sb [$sw getWires] {
        if {[$sb isVia]} {
          set v [$sb getBlockVia]
          if {$v eq "NULL"} continue
          lassign [$sb getViaXY] x y
          if {![dict exists $at "[$net getName] $x $y"]} continue
          set n [$v getName]
          if {[dict exists $bad $n]} {
            if {![dict exists $new $n]} { dict set new $n [list [ot_v2m3_newvia $block $v L [lindex $strips 0] [lindex $cuts 0]] [ot_v2m3_newvia $block $v R [lindex $strips 1] [lindex $cuts 1]]] }
          } elseif {[llength [ot_v2m3_rects $v V3]] && [llength [ot_v2m3_rects $v M3]]} {
            foreach c3 [ot_v2m3_rects $v V3] {
              lassign $c3 x0 y0 x1 y1
              if {!(($x0 == -35*$s && $x1 == -17*$s) || ($x0 == 17*$s && $x1 == 35*$s))} { error "ot_v2m3: V3 cuts of $n do not sit on the strips: $c3" }
            }
            if {![dict exists $new $n]} { dict set new $n [list [ot_v2m3_newvia $block $v L [lindex $strips 0] {}] [ot_v2m3_newvia $block $v R [lindex $strips 1] {}]] }
          } else continue
          foreach h [dict get $new $n] { lassign $h nv dx; lappend add [list $nv [expr {$x + $dx}] $y [$sb getWireShapeType]] }; lappend kill $sb; incr nold
        } elseif {[[$sb getTechLayer] getName] eq "M3"} {
          set x [expr {([$sb xMin] + [$sb xMax]) / 2}]; set y [expr {([$sb yMin] + [$sb yMax]) / 2}]
          if {[dict exists $at "[$net getName] $x $y"]} {
            if {[$sb xMax] - [$sb xMin] > 90*$s || [$sb yMax] - [$sb yMin] > 34*$s} { error "ot_v2m3: M3 strap, not a stack pad, at $x $y" }
            lappend kill $sb; incr nfill
          }
        }
      }
      if {![llength $kill] && ![llength $add]} continue
      # dbSBox_destroy walks the swire's box list from its head, so killing boxes one by one is O(kills x boxes) (3e6 kills in
      # 8.7e6 boxes on a KV hg die: about 60 h).  Rebuild instead: copy the kept boxes to a new swire and destroy the old one,
      # which takes its boxes from the head.
      set dead {}; foreach sb $kill { dict set dead [$sb getId] 1 }
      set nsw [odb::dbSWire_create $net [$sw getWireType] [$sw getShield]]
      foreach sb [$sw getWires] {
        if {[dict exists $dead [$sb getId]]} continue
        if {[$sb isVia]} {
          set v [$sb getBlockVia]; if {$v eq "NULL"} { set v [$sb getTechVia] }
          lassign [$sb getViaXY] x y
          odb::dbSBox_create $nsw $v $x $y [$sb getWireShapeType]
        } else {
          odb::dbSBox_create $nsw [$sb getTechLayer] [$sb xMin] [$sb yMin] [$sb xMax] [$sb yMax] [$sb getWireShapeType] [$sb getDirection]
        }
      }
      foreach a $add { lassign $a nv x y type; odb::dbSBox_create $nsw $nv $x $y $type; incr nvia }
      odb::dbSWire_destroy $sw
    }
  }
  if {!$nvia} { error "ot_v2m3: illegal V2 via definitions are not used by any special net" }
  puts "OT-V2M3 stacks=[dict size $at] via_instances_replaced=$nold m3_fill_removed=$nfill new_vias=[dict keys $new]"
  return $nold
}

if {[info exists ::env(OT_DB)]} {
  read_db $::env(OT_DB)
  ot_v2m3_fix
  write_db $::env(OT_OUT)
} else {
  ot_v2m3_fix
}
