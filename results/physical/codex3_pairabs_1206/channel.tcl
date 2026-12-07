# Break two-terminal standard-cell crossings with a pair of real, non-inverting
# buffer cells. Port and macro nets retain their original connectivity. Each
# new hop bounding box is screened against all macro footprints.
proc span {a b} {
  lassign $a x y
  lassign $b u v
  return [list [expr {min($x,$u)}] [expr {min($y,$v)}] [expr {max($x,$u)+1}] [expr {max($y,$v)+1}]]
}
proc intersectsAny {bb boxes {margin 0}} {
  foreach obstacle $boxes {
    if {[overlap $bb $obstacle $margin]} { return 1 }
  }
  return 0
}
proc between {value a b} {
  return [expr {$value >= min($a,$b) && $value <= max($a,$b)}]
}
proc midCross {a b bb} {
  lassign $a ax ay
  lassign $b bx by
  lassign $bb x0 y0 x1 y1
  if {min($ax,$bx) < $x0 && max($ax,$bx) > $x1 && max($ay,$by) > $y0 && min($ay,$by) < $y1} { return x }
  if {min($ay,$by) < $y0 && max($ay,$by) > $y1 && max($ax,$bx) > $x0 && min($ax,$bx) < $x1} { return y }
  return {}
}
proc dist {a b} {
  lassign $a x y
  lassign $b u v
  return [expr {abs($x-$u)+abs($y-$v)}]
}
proc routeViaStreet {a b obstacle axis boxes seed occupiedVar} {
  upvar 1 $occupiedVar occupied
  global highX highY
  lassign $a ax ay
  lassign $b bx by
  lassign $obstacle x0 y0 x1 y1
  set options {}
  foreach side {lo hi} {
    for {set band 0} {$band < 24} {incr band} {
      set n [expr {($band+$seed)%24}]
      set clearance [expr {3600+720*$n}]
      set flank [expr {2160+540*($n%11)}]
      if {$axis eq "x"} {
        set y [expr {$side eq "lo" ? $y0-$clearance : $y1+$clearance}]
        set p [list [expr {$ax < $bx ? $x0-$flank : $x1+$flank}] $y]
        set q [list [expr {$ax < $bx ? $x1+$flank : $x0-$flank}] $y]
      } else {
        set x [expr {$side eq "lo" ? $x0-$clearance : $x1+$clearance}]
        set p [list $x [expr {$ay < $by ? $y0-$flank : $y1+$flank}]]
        set q [list $x [expr {$ay < $by ? $y1+$flank : $y0-$flank}]]
      }
      lassign $p px py
      lassign $q qx qy
      if {min($px,$qx,$py,$qy) < 2000 || max($px,$qx) >= $highX-2000 || max($py,$qy) >= $highY-2000} continue
      if {[dict exists $occupied $p] || [dict exists $occupied $q]} continue
      if {[intersectsAny [span $a $p] $boxes 200] || [intersectsAny [span $p $q] $boxes 200] || [intersectsAny [span $q $b] $boxes 200]} continue
      set length [expr {[dist $a $p]+[dist $p $q]+[dist $q $b]}]
      lappend options [list $length $p $q]
    }
  }
  if {![llength $options]} { return {} }
  return [lrange [lindex [lsort -integer -index 0 $options] 0] 1 2]
}

set boxes {}
set targets {}
foreach i $macros {
  set bb [box $i]
  lappend boxes $bb
  if {[target $i]} { lappend targets $bb }
}
set buf [$db findMaster BUFx12f_ASAP7_75t_R]
if {$buf eq "NULL"} { error "BUFx12f_ASAP7_75t_R is missing" }
set in {}
set outPin {}
foreach mt [$buf getMTerms] {
  if {[$mt getSigType] in {POWER GROUND}} continue
  if {[$mt getIoType] eq "INPUT"} { set in [$mt getName] }
  if {[$mt getIoType] eq "OUTPUT"} { set outPin [$mt getName] }
}
if {$in eq "" || $outPin eq ""} { error "Could not identify buffer signal ports" }
set count 0
set crossings 0
set rejected 0
set occupied {}
foreach net [$block getNets] {
  if {[$net getSigType] ne "SIGNAL" || [$net isSpecial] || [llength [$net getBTerms]]} continue
  set its [$net getITerms]
  if {[llength $its] != 2} continue
  lassign $its one two
  if {[[$one getMTerm] getIoType] eq "INPUT"} { lassign [list $two $one] one two }
  if {[[$one getMTerm] getIoType] ne "OUTPUT" || [[$two getMTerm] getIoType] ne "INPUT"} continue
  set drv [$one getInst]
  set load [$two getInst]
  if {[[$drv getMaster] isBlock] || [[$load getMaster] isBlock]} continue
  set a [$drv getLocation]
  set b [$load getLocation]
  if {[dist $a $b] < 190080} continue
  set axis {}
  foreach bb $targets {
    set axis [midCross $a $b $bb]
    if {$axis ne ""} break
  }
  if {$axis eq ""} continue
  incr crossings
  set points [routeViaStreet $a $b $bb $axis $boxes $crossings occupied]
  if {![llength $points]} { incr rejected; continue }
  lassign $points p q
  dict set occupied $p 1
  dict set occupied $q 1
  incr count
  set n1 [odb::dbNet_create $block pa_street_${count}_1]
  set n2 [odb::dbNet_create $block pa_street_${count}_2]
  set b1 [odb::dbInst_create $block $buf pa_street_${count}_b1]
  set b2 [odb::dbInst_create $block $buf pa_street_${count}_b2]
  foreach bufInst [list $b1 $b2] point [list $p $q] {
    $bufInst setLocation {*}$point
    $bufInst setPlacementStatus PLACED
    foreach it [$bufInst getITerms] {
      set pg [[$it getMTerm] getSigType]
      if {$pg ni {POWER GROUND}} continue
      set supply [$block findNet [expr {$pg eq "POWER" ? "VDD" : "VSS"}]]
      if {$supply ne "NULL"} { $it connect $supply }
    }
  }
  set wasFixed [$net isDoNotTouch]
  if {$wasFixed} { $net setDoNotTouch 0 }
  $two disconnect
  [ $b1 findITerm $in ] connect $net
  [ $b1 findITerm $outPin ] connect $n1
  [ $b2 findITerm $in ] connect $n1
  [ $b2 findITerm $outPin ] connect $n2
  $two connect $n2
  if {$wasFixed} { $net setDoNotTouch 1 }
}
puts "PAIRABS channel crossing_nets=$crossings split=$count unsolved=$rejected added_buffers=[expr {2*$count}]"
if {!$count} { error "No physical channel inserted" }
