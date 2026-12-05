# PG-only ECO of a held routed DB: publish the child's M6 straps as macro supply pins (same rectangles as the signed child,
# OBS -> PIN) and via every same-net parent M7 strap that crosses them. No instance, signal net or signal wire is touched.
read_db /input.odb
set b [ord::get_db_block]
set tech [ord::get_db_tech]
set masters {}
foreach i [$b getInsts] { set m [$i getMaster]; set n [$m getName]
  if {[string match qfd_tile_n?_a0c $n]} { dict set masters $n $m } }
set db [ord::get_db]
dict for {mn old} $masters {
  set oldlib [$old getLib]
  exec cp /views/$mn.lef /tmp/${mn}__pgview.lef
  read_lef -library /tmp/${mn}__pgview.lef
  set new [[$db findLib ${mn}__pgview] findMaster $mn]
  if {$new eq "NULL"} { error "ECO: new master $mn not read" }
  if {[$new getWidth] != [$old getWidth] || [$new getHeight] != [$old getHeight]} { error "ECO $mn size changed" }
  set insts {}; foreach i [$b getInsts] { if {[[$i getMaster] getName] eq $mn} { lappend insts $i } }
  foreach i $insts {
    set was {}; foreach t [$i getITerms] { set n [$t getNet]; if {$n ne "NULL"} { lappend was [list [[$t getMTerm] getName] [$n getName]] } }
    set loc "[$i getLocation] [$i getOrient] [$i getPlacementStatus]"
    if {![$i swapMaster $new]} { error "ECO swapMaster failed [$i getName]" }
    set now {}; foreach t [$i getITerms] { set n [$t getNet]; if {$n ne "NULL"} { lappend now [list [[$t getMTerm] getName] [$n getName]] } }
    if {[lsort $was] ne [lsort $now]} { error "ECO [$i getName]: connections changed by swap" }
    if {"[$i getLocation] [$i getOrient] [$i getPlacementStatus]" ne $loc} { error "ECO [$i getName]: placement changed by swap" }
    puts "ECO SWAP [$i getName] $mn iterms_connected=[llength $now] unchanged"
  }
  puts "ECO OLDLIB [$oldlib getName] masters=[llength [$oldlib getMasters]]"
  if {[llength [$oldlib getMasters]] == 1} { odb::dbLib_destroy $oldlib } else { error "ECO $mn: old library holds other masters" }
  dict set masters $mn $new
  foreach net {VDD VSS} {
    set mp [lindex [[$new findMTerm $net] getMPins] 0]
    set PR($mn,$net) {}
    foreach bx [$mp getGeometry] { if {[[$bx getTechLayer] getName] eq "M6"} { lappend PR($mn,$net) [list [$bx xMin] [$bx yMin] [$bx xMax] [$bx yMax]] } }
    puts "ECO MASTER $mn $net m6_pin_rects=[llength $PR($mn,$net)]"
    if {[llength $PR($mn,$net)] != 266} { error "ECO $mn $net: unexpected M6 pin count" }
  }
}
set total 0
foreach net {VDD VSS} {
  set dn [$b findNet $net]
  set swire [lindex [$dn getSWires] 0]
  set m7 {}; set via ""; set have {}
  foreach sw [$dn getSWires] { foreach s [$sw getWires] {
    if {[$s isVia]} { set v [$s getBlockVia]
      if {$v ne "NULL" && [[$v getBottomLayer] getName] eq "M6" && [[$v getTopLayer] getName] eq "M7"} {
        set vn [$v getName]
        if {[string match via6_7_288_288_* $vn]} { set via $v }
        dict set have "[expr {([$s xMin]+[$s xMax])/2}],[expr {([$s yMin]+[$s yMax])/2}]" 1 } 
    } elseif {[[$s getTechLayer] getName] eq "M7"} { lappend m7 [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]] }
  } }
  if {$via eq ""} { error "ECO: no M6-M7 288x288 block via on $net" }
  puts "ECO NET $net m7_straps=[llength $m7] via=[$via getName] existing_m6m7=[dict size $have]"
  foreach i [$b getInsts] {
    set m [$i getMaster]; set mn [$m getName]; if {![dict exists $masters $mn]} continue
    set bb [$i getBBox]; set o [$i getOrient]; set W [$m getWidth]; set H [$m getHeight]
    set X [$bb xMin]; set Y [$bb yMin]
    set mine {}; foreach w $m7 { if {[lindex $w 0] >= $X && [lindex $w 2] <= $X + $W} { lappend mine $w } }
    set added 0; set bare 0; set mn_ 100000
    foreach r $PR($mn,$net) {
      lassign $r a c1 c d
      set x0 $a; set x1 $c; set y0 $c1; set y1 $d
      if {$o eq "MY" || $o eq "R180"} { set x0 [expr {$W-$c}]; set x1 [expr {$W-$a}] }
      if {$o eq "MX" || $o eq "R180"} { set y0 [expr {$H-$d}]; set y1 [expr {$H-$c1}] }
      set x0 [expr {$X+$x0}]; set x1 [expr {$X+$x1}]; set y0 [expr {$Y+$y0}]; set y1 [expr {$Y+$y1}]
      set k 0
      foreach w $mine { lassign $w wa wb wc wd
        if {$wa >= $x0 && $wc <= $x1 && $wb <= $y0 && $wd >= $y1} {
          set vx [expr {($wa+$wc)/2}]; set vy [expr {($y0+$y1)/2}]
          if {![dict exists $have "$vx,$vy"]} { odb::dbSBox_create $swire $via $vx $vy STRIPE; dict set have "$vx,$vy" 1; incr added }
          incr k } }
      if {$k == 0} { incr bare }
      if {$k < $mn_} { set mn_ $k }
    }
    incr total $added
    puts "ECO INST [$i getName] $mn $o $net vias_added=$added pins=[llength $PR($mn,$net)] pins_without_strap=$bare min_straps_per_pin=$mn_"
    if {$bare > 0} { error "ECO: $bare pin rects of [$i getName] $net with no crossing M7 strap" }
  }
}
puts "ECO TOTAL_VIAS $total"
write_db /result/6_final.odb
write_def /result/6_final.def
puts "ECO DONE"
