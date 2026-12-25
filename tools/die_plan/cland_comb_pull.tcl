# FUND-GUNIT cland_comb_pull: post-place (before CTS) re-placement of the COMBINATIONAL cells of the clock landing rings.
# Netlist unchanged.  Every non-sequential, non-FIRM std cell under u_cland_flt_i0 / u_cland_xtier_i0 (plus port buffers that
# only drive them) moves to the median of its neighbours (flops and ports are anchors), iterated, then detailed_placement.
# usage (inside openroad after read_db): source cland_comb_pull.tcl ; ot_cland_comb_pull
proc ot_cland_comb_pull {{iters 40} {prefix_re {(^|[/.])u_cland_(flt|xtier)_i0/}}} {
  set blk [ord::get_db_block]
  set mov {}; set pos {}
  foreach i [$blk getInsts] {
    set m [$i getMaster]
    if {[$m isBlock] || [$m isSequential] || [$i getPlacementStatus] ne "PLACED"} continue
    if {![regexp $prefix_re [string map {\\ {}} [$i getName]]]} continue
    dict set mov [$i getName] $i
  }
  # port buffers: top-level cells whose input is a landing input port and whose loads are all movable landing cells or landing flops
  foreach t [$blk getBTerms] {
    if {![regexp {^(flt_i0\[|xtier_i0\[|cland_fstart_in_(flt|xtier)_i0)} [string map {\\ {}} [$t getName]]]} continue
    foreach it [[$t getNet] getITerms] {
      set i [$it getInst]
      if {[[$i getMaster] isSequential] || [$i getPlacementStatus] ne "PLACED"} continue
      dict set mov [$i getName] $i
    }
  }
  # neighbour anchors per movable cell (signal nets, fanout <= 64)
  set nb {}
  dict for {n i} $mov {
    set l {}
    foreach it [$i getITerms] {
      set net [$it getNet]
      if {$net eq "NULL" || [$net getSigType] in {POWER GROUND CLOCK}} continue
      set its [$net getITerms]
      if {[llength $its] > 64} continue
      foreach o $its { set j [$o getInst]; if {[$j getName] eq $n} continue
        if {[dict exists $mov [$j getName]]} { lappend l [list m [$j getName]] } else { set b [$j getBBox]; lappend l [list f [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] } }
      foreach bt [$net getBTerms] { set b [$bt getBBox]; lappend l [list f [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]] }
    }
    dict set nb $n $l
    set b [$i getBBox]; dict set pos $n [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]]
  }
  set start $pos
  for {set k 0} {$k < $iters} {incr k} {
    dict for {n l} $nb {
      if {![llength $l]} continue
      set xs {}; set ys {}
      foreach e $l { if {[lindex $e 0] eq "m"} { lassign [dict get $pos [lindex $e 1]] x y } else { lassign $e _ x y }; lappend xs $x; lappend ys $y }
      set xs [lsort -integer $xs]; set ys [lsort -integer $ys]
      set c [expr {[llength $xs]/2}]
      if {[llength $xs] % 2} { set x [lindex $xs $c]; set y [lindex $ys $c] } else { set x [expr {([lindex $xs $c]+[lindex $xs [expr {$c-1}]])/2}]; set y [expr {([lindex $ys $c]+[lindex $ys [expr {$c-1}]])/2}] }
      dict set pos $n [list $x $y]
    }
  }
  set moved 0; set sum 0.0; set u [$blk getDbUnitsPerMicron]
  dict for {n i} $mov {
    lassign [dict get $pos $n] x y; lassign [dict get $start $n] x0 y0
    set m [$i getMaster]
    $i setLocation [expr {$x - [$m getWidth]/2}] [expr {$y - [$m getHeight]/2}]
    set d [expr {(abs($x-$x0)+abs($y-$y0))/double($u)}]; set sum [expr {$sum+$d}]; incr moved
  }
  puts "OT_CLAND_COMB_PULL moved $moved mean_move_um [format %.1f [expr {$moved ? $sum/$moved : 0}]]"
  detailed_placement
  check_placement
}
