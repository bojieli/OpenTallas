# ABUT-NET (S81-COL-SEAMPAD 2026-12-03, FABLE-REVIEW-S81-PHYS cause A): a net whose hard-macro pins GEOMETRICALLY ABUT (pin
# rectangles of two different macro instances touch or overlap on the same layer) is connected by abutment.  A buffer on it
# (hold pad, repair_timing, ECO) makes two nets whose pins still touch: unroutable end-of-line markers at the seam (S81
# col_h9_r2 u_view u_c <-> u_ha / u_hb: 2 M4 markers per pin, DRT stall at 120-210) and a silicon short across the cell.
# Derived from pin geometry in the placed DB; such nets are set dont_touch and no tool pads their ends.  Hold on them is
# closed by the clock (tap arrivals of the two macros) or inside the macro.  Not a gate; OT_ABUT_DT=0 switches it off.
proc ot_abut_on {} { expr {![info exists ::env(OT_ABUT_DT)] || $::env(OT_ABUT_DT) ne "0"} }
# SEAM-GAP (COL-PLAN 2026-12-05): the GAPPED form of the same seam.  With OT_ABUT_GAP_UM = G > 0 two same-layer pins of
# different macro instances that FACE each other (their extents overlap across the gap direction) at most G um apart count
# like abutting pins: the net is a straight macro-to-macro seam wire with no legal buffer site that helps hold, so it is
# dont_touch and never padded (S81-COL-REP v2 kit: 132 u_view ends padded with the geometric guard reporting 0 skipped on
# the 39.85-um wing).  Default 0 = touching pins only (unchanged).  Hold on such nets is closed by the tap arrivals.
proc ot_abut_gap {} {
  if {![info exists ::env(OT_ABUT_GAP_UM)] || ![string is double -strict $::env(OT_ABUT_GAP_UM)] || $::env(OT_ABUT_GAP_UM) <= 0} { return 0 }
  expr {int(round($::env(OT_ABUT_GAP_UM) * [[ord::get_db_block] getDbUnitsPerMicron]))}
}
# pin shapes of a hard-macro iterm in block coordinates: list of {layer xl yl xh yh}
proc ot_abut_boxes {it} {
  set inst [$it getInst]; set m [$inst getMaster]
  set w [$m getWidth]; set h [$m getHeight]
  set bb [$inst getBBox]; set ox [$bb xMin]; set oy [$bb yMin]
  set o [$inst getOrient]
  set out {}
  foreach mp [[$it getMTerm] getMPins] {
    foreach g [$mp getGeometry] {
      set ly [$g getTechLayer]
      if {$ly eq "NULL" || $ly eq ""} continue
      set a [$g xMin]; set b [$g yMin]; set c [$g xMax]; set d [$g yMax]
      switch -- $o {
        R0 {}
        MY { lassign [list [expr {$w - $c}] [expr {$w - $a}]] a c }
        MX { lassign [list [expr {$h - $d}] [expr {$h - $b}]] b d }
        R180 { lassign [list [expr {$w - $c}] [expr {$w - $a}]] a c; lassign [list [expr {$h - $d}] [expr {$h - $b}]] b d }
        default { error "OT_ABUT_DT unsupported macro orientation $o on [$inst getName]" }
      }
      lappend out [list [$ly getName] [expr {$ox + $a}] [expr {$oy + $b}] [expr {$ox + $c}] [expr {$oy + $d}]]
    }
  }
  return $out
}
proc ot_abut_touch {p q {g 0}} {
  foreach a $p {
    lassign $a la ax0 ay0 ax1 ay1
    foreach b $q {
      lassign $b lb bx0 by0 bx1 by1
      if {$la ne $lb} continue
      if {$ax0 <= $bx1 && $bx0 <= $ax1 && $ay0 <= $by1 && $by0 <= $ay1} { return 1 }
      # facing across a gap of at most g: overlap on one axis, separation <= g on the other
      # (strict overlap, so two neighbouring pins of one seam that only share a corner coordinate are not a pair)
      if {$g > 0 && (($ay0 < $by1 && $by0 < $ay1 && $ax0 <= $bx1 + $g && $bx0 <= $ax1 + $g) ||
                     ($ax0 < $bx1 && $bx0 < $ax1 && $ay0 <= $by1 + $g && $by0 <= $ay1 + $g))} { return 1 }
    }
  }
  return 0
}
# 1 when two signal pins of DIFFERENT hard-macro instances on this net abut
proc ot_abut_net {net} {
  if {$net eq "NULL" || $net eq "" || [$net getSigType] in {CLOCK POWER GROUND}} { return 0 }
  set seen {}; set g [ot_abut_gap]
  foreach it [$net getITerms] {
    set inst [$it getInst]
    if {![[$inst getMaster] isBlock]} continue
    set n [$inst getName]
    set bx [ot_abut_boxes $it]
    foreach s $seen { if {[lindex $s 0] ne $n && [ot_abut_touch [lindex $s 1] $bx $g]} { return 1 } }
    lappend seen [list $n $bx]
  }
  return 0
}
# every abutted net of the block (walked from the hard macros, so std-cell-only nets cost nothing)
proc ot_abut_nets {} {
  set cnt [dict create]; set net_of [dict create]
  foreach inst [[ord::get_db_block] getInsts] {
    if {![[$inst getMaster] isBlock]} continue
    foreach it [$inst getITerms] {
      set net [$it getNet]
      if {$net eq "NULL" || $net eq "" || [$net getSigType] in {CLOCK POWER GROUND}} continue
      set k [$net getName]
      dict set net_of $k $net
      dict set cnt $k [$inst getName] 1
    }
  }
  set out {}
  dict for {k insts} $cnt {
    if {[dict size $insts] < 2} continue
    set net [dict get $net_of $k]
    if {[ot_abut_net $net]} { lappend out $net }
  }
  return $out
}
# mark every abutted net dont_touch (persisted in the ODB); returns the net count
proc ot_abut_dont_touch {tag} {
  if {![ot_abut_on]} { puts "OT_ABUT_DT $tag off (OT_ABUT_DT=0)"; return 0 }
  set nets [ot_abut_nets]
  set pins 0; set mixed 0
  foreach net $nets {
    set other [llength [$net getBTerms]]
    foreach it [$net getITerms] {
      if {[[[$it getInst] getMaster] isBlock]} { incr pins } else { incr other }
    }
    if {$other} { incr mixed }
    $net setDoNotTouch 1
  }
  set gum [expr {[ot_abut_gap] > 0 ? " gap_um $::env(OT_ABUT_GAP_UM)" : ""}]
  puts "OT_ABUT_DT $tag abutted_nets [llength $nets] macro_pins $pins mixed_nets $mixed$gum (dont_touch: no buffer, pad or split)"
  return [llength $nets]
}
# every pair {output-side iterm, input-side iterm} of DIFFERENT hard-macro instances whose pins abut, whatever nets they sit on now
proc ot_abut_pairs {} {
  set g [ot_abut_gap]
  set grid [expr {$g > 2000 ? $g : 2000}]; set cells [dict create]; set recs {}
  foreach inst [[ord::get_db_block] getInsts] {
    if {![[$inst getMaster] isBlock]} continue
    foreach it [$inst getITerms] {
      if {[[$it getMTerm] getSigType] ne "SIGNAL"} continue
      set bx [ot_abut_boxes $it]
      set k [llength $recs]; lappend recs [list $it [$inst getName] $bx]
      set mine [dict create]
      foreach b $bx {
        lassign $b ly x0 y0 x1 y1
        for {set i [expr {($x0 - 1 - $g) / $grid}]} {$i <= ($x1 + 1 + $g) / $grid} {incr i} {
          for {set j [expr {($y0 - 1 - $g) / $grid}]} {$j <= ($y1 + 1 + $g) / $grid} {incr j} { dict set mine "$ly,$i,$j" 1 }
        }
      }
      foreach key [dict keys $mine] { dict lappend cells $key $k }
    }
  }
  set seen [dict create]; set out {}
  dict for {key ids} $cells {
    foreach a $ids {
      foreach b $ids {
        if {$a >= $b || [dict exists $seen "$a,$b"]} continue
        lassign [lindex $recs $a] ita na bxa; lassign [lindex $recs $b] itb nb bxb
        if {$na eq $nb || ![ot_abut_touch $bxa $bxb $g]} continue
        dict set seen "$a,$b" 1
        if {[$ita isOutputSignal] && [$itb isInputSignal]} { lappend out [list $ita $itb] } elseif {[$itb isOutputSignal] && [$ita isInputSignal]} { lappend out [list $itb $ita] }
      }
    }
  }
  return $out
}
# ECO on an EXISTING database: put every abutted load pin back on its abutting driver's net when buffers (hold pads, repair
# buffers) were inserted between them, then delete the buffers left without a load.  Returns {healed removed unresolved}.
proc ot_abut_buf_in {inst} {
  if {![regexp {^(BUF|HB[0-9]|INV|CKINV)} [[$inst getMaster] getName]]} { return "" }
  set in ""; set n 0
  foreach t [$inst getITerms] { if {[[$t getMTerm] getSigType] eq "SIGNAL" && [$t isInputSignal]} { set in $t; incr n } }
  return [expr {$n == 1 ? $in : ""}]
}
proc ot_abut_heal {} {
  set healed 0; set bad {}; set cand [dict create]
  foreach p [ot_abut_pairs] {
    lassign $p d l
    set dn [$d getNet]; set ln [$l getNet]
    if {$dn eq "NULL" || $ln eq "NULL" || $dn eq "" || $ln eq ""} continue
    if {[$dn getName] eq [$ln getName]} continue
    set n $ln; set chain {}; set inv 0; set ok 0
    for {set h 0} {$h < 40} {incr h} {
      if {[$n getName] eq [$dn getName]} { set ok 1; break }
      set drv ""
      foreach t [$n getITerms] { if {[$t isOutputSignal]} { set drv $t; break } }
      if {$drv eq ""} break
      set i [$drv getInst]
      if {[[$i getMaster] isBlock]} break
      set in [ot_abut_buf_in $i]
      if {$in eq ""} break
      if {[regexp {^(INV|CKINV)} [[$i getMaster] getName]]} { incr inv }
      lappend chain [$i getName]
      set n [$in getNet]
      if {$n eq "NULL" || $n eq ""} break
    }
    # a facing pair across a declared gap that is not one buffered net is two separate nets, not a broken seam
    if {(!$ok || $inv % 2) && ![ot_abut_touch [ot_abut_boxes $d] [ot_abut_boxes $l]]} continue
    if {!$ok || $inv % 2} { lappend bad "[[$d getInst] getName]/[[$d getMTerm] getName] -> [[$l getInst] getName]/[[$l getMTerm] getName]"; continue }
    $ln setDoNotTouch 0; $dn setDoNotTouch 0
    $l disconnect; $l connect $dn
    incr healed
    foreach c $chain { dict set cand $c 1 }
  }
  set removed 0; set go 1
  set blk [ord::get_db_block]
  while {$go} {
    set go 0
    foreach c [dict keys $cand] {
      set i [$blk findInst $c]
      if {$i eq "NULL" || $i eq ""} { dict unset cand $c; continue }
      set out ""
      foreach t [$i getITerms] { if {[[$t getMTerm] getSigType] eq "SIGNAL" && [$t isOutputSignal]} { set out $t } }
      set n [$out getNet]
      if {$n ne "NULL" && $n ne "" && ([llength [$n getITerms]] > 1 || [llength [$n getBTerms]])} continue
      $i setDoNotTouch 0
      odb::dbInst_destroy $i
      if {$n ne "NULL" && $n ne ""} { $n setDoNotTouch 0; odb::dbNet_destroy $n }
      dict unset cand $c; incr removed; set go 1
    }
  }
  puts "OT_ABUT_HEAL reconnected $healed removed_buffers $removed unresolved [llength $bad]"
  foreach b [lrange $bad 0 19] { puts "OT_ABUT_HEAL unresolved $b" }
  return [list $healed $removed [llength $bad]]
}
