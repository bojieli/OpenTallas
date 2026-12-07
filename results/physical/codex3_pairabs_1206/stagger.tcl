# Alternate horizontal displacement of adjacent macro rows. Only legal
# macro locations are accepted. Displaced standard cells go in the vacated
# strip, for GRT discrimination from the existing CTS placement.
set heightRef [expr {$family eq "hg" ? 216000 : 190080}]
set targetRows {}
foreach i $macros {
  if {[target $i]} { lappend targetRows [lindex [box $i] 1] }
}
set rowBands {}
foreach y [lsort -integer -unique $targetRows] {
  if {![llength $rowBands] || $y-[lindex $rowBands end] > $heightRef/2} { lappend rowBands $y }
}
set strips {}
foreach i $macros {
  if {![target $i]} continue
  lassign [box $i] x0 y0 x1 y1
  set row [expr {[lsearch -bisect -integer $rowBands $y0]}]
  set sign [expr {$row % 2 ? -1 : 1}]
  foreach amount {103680 77760 51840} {
    set dx [expr {$sign*$amount}]
    set trial [list [expr {$x0+$dx}] $y0 [expr {$x1+$dx}] $y1]
    if {[lindex $trial 0] < 8640 || [lindex $trial 2] > $highX-8640} continue
    set clear 1
    foreach other $macros {
      if {$other ne $i && [overlap $trial [box $other] 4320]} { set clear 0; break }
    }
    if {!$clear} continue
    lassign [$i getLocation] x y
    move $i [expr {$x+$dx}] $y
    # Newly occupied strip maps back into the newly vacated strip.
    set left [expr {$dx > 0 ? $x1 : $x0+$dx}]
    set right [expr {$dx > 0 ? $x1+$dx : $x0}]
    set trans [expr {$dx > 0 ? $x0-$x1 : $x1-$x0}]
    lappend strips [list [list $left $y0 $right $y1] $trans]
    puts "PAIRABS stagger [$i getName] dx=$dx"
    break
  }
}
if {![llength $strips]} { error "No legal macro displacement" }
set moved 0
foreach i [$block getInsts] {
  if {[[$i getMaster] isBlock] || [$i getPlacementStatus] in {NONE UNPLACED}} continue
  set bb [box $i]
  foreach strip $strips {
    lassign $strip region dx
    if {![overlap $bb $region]} continue
    lassign [$i getLocation] x y
    move $i [expr {$x+$dx}] $y
    incr moved
    break
  }
}
puts "PAIRABS stagger macros=[llength $strips] displaced_cells=$moved"
