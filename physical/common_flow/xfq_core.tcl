# xfq_core.tcl (IQ-LEPW-KV512 12-25): the ring router's leaf input registers u_xg.u_r.xf_q[0..1379] (lane k = bits 276k..276k+275): find each lane's real source from the
# netlist, choose one small box per lane inside the router box, report hops.  Needs ::oxq_box {x0 y0 x1 y1} in um.  No name, no count, no source = error.
proc oxq_nm {i} { string map {\\ {}} [$i getName] }
proc oxq_xy {i} { set b [$i getBBox]; list [expr {([$b xMin]+[$b xMax])/2.0/$::oxq_u}] [expr {([$b yMin]+[$b yMax])/2.0/$::oxq_u}] }
proc oxq_isff {i} { regexp {^(DFF|SDF|DLL|DHL)} [[$i getMaster] getName] }
proc oxq_din {i} { foreach t [$i getITerms] { if {[[$t getMTerm] getName] eq "D"} { return $t } }; return "" }
# the register that drives input D of i, through buffers and inverters only
proc oxq_src {i} {
  set t [oxq_din $i]
  for {set d 0} {$d < 30} {incr d} {
    if {$t eq ""} { return "" }; set n [$t getNet]; if {$n eq "NULL"} { return "" }
    set o ""; foreach q [$n getITerms] { if {[$q isOutputSignal]} { set o $q; break } }
    if {$o eq ""} { return "" }; set c [$o getInst]; if {[oxq_isff $c]} { return $c }; if {[[$c getMaster] isBlock]} { return $c }
    set in {}; foreach q [$c getITerms] { if {[$q isInputSignal]} { lappend in $q } }
    if {[llength $in] != 1} { return "" }; set t [lindex $in 0]
  }
  return ""
}
# farthest register reached from the output of i through any gates (second hop, straight distance), depth limit 14
proc oxq_next {i} {
  set far 0; array set seen {}; set fr {}; foreach t [$i getITerms] { if {[$t isOutputSignal]} { lappend fr [$t getNet] } }; lassign [oxq_xy $i] x y; set nx 0
  for {set d 0} {$d < 14 && [llength $fr]} {incr d} {
    set nf {}
    foreach n $fr {
      if {$n eq "NULL" || [info exists seen([$n getId])]} continue; set seen([$n getId]) 1; if {[llength [$n getITerms]] > 400} continue
      foreach q [$n getITerms] { if {![$q isInputSignal]} continue; set c [$q getInst]
        if {[oxq_isff $c] || [[$c getMaster] isBlock]} { lassign [oxq_xy $c] a b; set v [expr {abs($a-$x)+abs($b-$y)}]; if {$v > $far} { set far $v }; incr nx
        } else { foreach o [$c getITerms] { if {[$o isOutputSignal]} { lappend nf [$o getNet] } } } }
    }
    set fr $nf
  }
  return [list $far $nx]
}
proc oxq_collect {} {
  set ::oxq_soft 0
  set ::oxq_b [ord::get_db_block]; set ::oxq_u [expr {double([$::oxq_b getDbUnitsPerMicron])}]; array unset ::oxq_i; set n 0
  foreach i [$::oxq_b getInsts] { if {[regexp {u_xg[./]u_r[./]xf_q\[(\d+)\]} [oxq_nm $i] - k]} { if {[info exists ::oxq_i($k)]} { error "OT_XFQ STOP bit $k twice" }; set ::oxq_i($k) $i; incr n } }
  if {$n != 1380} { error "OT_XFQ STOP $n xf_q registers found, 1380 wanted" }
  for {set k 0} {$k < 1380} {incr k} { if {![info exists ::oxq_i($k)]} { error "OT_XFQ STOP bit $k missing" } }
  # per lane: members (xf_q, or the unplaced register before it) and their placed sources
  for {set l 0} {$l < 5} {incr l} {
    set m {}; set s {}; set mode ""; set none 0
    for {set k [expr {276*$l}]} {$k < 276*($l+1)} {incr k} {
      set i $::oxq_i($k); set r [oxq_src $i]
      if {$r eq ""} { incr none; continue }
      # a station has a fixed seat.  Not fixed: look one register further back; a fixed one there means r is the extra register d1.  Neither fixed: r is taken where it stands
      set mo xf_q
      if {[info exists ::oxq_force($l)]} { set mo $::oxq_force($l); if {$mo eq "d1"} { set i $r; set r [oxq_src $r]; if {$r eq ""} { incr none; continue } }
      } elseif {![$r isFixed]} { set r2 [oxq_src $r]; if {$r2 ne "" && [$r2 isFixed]} { set mo d1; set i $r; set r $r2 } else { if {![$r isPlaced]} { incr none; continue }; incr ::oxq_soft } }
      if {$mode eq ""} { set mode $mo } elseif {$mode ne $mo} { error "OT_XFQ STOP lane $l mixes direct and d1 bits" }
      lappend m $i; lappend s $r
    }
    if {$none > 27} { error "OT_XFQ STOP lane $l: $none of 276 bits without a placed source register" }
    if {$mode eq ""} { error "OT_XFQ STOP lane $l has no source" }
    set ::oxq_m($l) $m; set ::oxq_s($l) $s; set ::oxq_mode($l) $mode; set ::oxq_none($l) $none
  }
}
proc oxq_warn {} { if {$::oxq_soft} { puts "OT_XFQ NOTE $::oxq_soft source registers have no fixed seat, their present place was taken" } }
proc oxq_med {v} { set v [lsort -real $v]; lindex $v [expr {[llength $v]/2}] }
proc oxq_report {tag} {
  for {set l 0} {$l < 5} {incr l} {
    set h1 {}; set h2 {}; set hn 0; set over 0
    foreach i $::oxq_m($l) s $::oxq_s($l) { lassign [oxq_xy $i] x y; lassign [oxq_xy $s] a b; set v [expr {abs($x-$a)+abs($y-$b)}]; lappend h1 $v; if {$v > 405} { incr over }; lassign [oxq_next $i] f c; lappend h2 $f; if {$f > 405} { incr hn } }
    set h1 [lsort -real $h1]; set h2 [lsort -real $h2]
    puts [format "OT_XFQ HOPS %s lane %d (%s, source %s): first hop median %.0f max %.0f over405 %d | second hop median %.0f max %.0f over405 %d | bits %d, without source %d" $tag $l $::oxq_mode($l) [regsub {\[\d+\].*} [oxq_nm [lindex $::oxq_s($l) 0]] {}] [oxq_med $h1] [lindex $h1 end] $over [oxq_med $h2] [lindex $h2 end] $hn [llength $h1] $::oxq_none($l)]
  }
}
# A lane box may be used only if the placer can really fill it.  A partial blockage (the router box density cap, setMaxDensity d%) leaves
# d% of the area under it; fixed cells take their area out of what is left.  The registers must then fill no more than oxq_util of it.
# h = half side, ar = register area of the lane, fx = fixed cell boxes, caps = {x0 y0 x1 y1 d}; all in um.
set ::oxq_util 0.70
proc oxq_overlap {x y h q} { lassign $q p0 p1 p2 p3; return [expr {max(0.0,min($x+$h,$p2)-max($x-$h,$p0))*max(0.0,min($y+$h,$p3)-max($y-$h,$p1))}] }
proc oxq_fits {x y h ar fx caps} {
  set a [expr {4.0*$h*$h}]; set fa 0.0; foreach q $fx { set fa [expr {$fa+[oxq_overlap $x $y $h $q]}] }
  if {$fa > 0.4*$a} { return 0 }
  set free [expr {$a-$fa}]; foreach q $caps { set free [expr {$free-(1.0-[lindex $q 4]/100.0)*[oxq_overlap $x $y $h [lrange $q 0 3]]}] }
  return [expr {$free*$::oxq_util >= $ar}]
}
proc oxq_place {} {
  # one box per lane: smallest max(first hop, distance to the box middle + W); W = logic behind the register, as wire length
  set W 200.0; lassign $::oxq_box X0 Y0 X1 Y1; set mx [expr {($X0+$X1)/2.0}]; set my [expr {($Y0+$Y1)/2.0}]; set u $::oxq_u; set hard {}
  set caps {}
  foreach k [$::oxq_b getBlockages] { if {[$k isSoft]} continue; set q [$k getBBox]; set r [list [expr {[$q xMin]/$u}] [expr {[$q yMin]/$u}] [expr {[$q xMax]/$u}] [expr {[$q yMax]/$u}]]; if {[$k getMaxDensity] > 0} { lappend caps [concat $r [$k getMaxDensity]] } else { lappend hard $r } }
  set fx {}; foreach i [$::oxq_b getInsts] { if {![$i isFixed]} continue; set q [$i getBBox]; set a [expr {[$q xMin]/$u}]; set b [expr {[$q yMin]/$u}]; set c [expr {[$q xMax]/$u}]; set d [expr {[$q yMax]/$u}]; if {$c>$X0 && $a<$X1 && $d>$Y0 && $b<$Y1} { if {[[$i getMaster] isBlock]} { lappend hard [list $a $b $c $d] } else { lappend fx [list $a $b $c $d] } } }
  set ord {}
  for {set l 0} {$l < 5} {incr l} {
    set xs {}; set ys {}; set ar 0.0; foreach s $::oxq_s($l) { lassign [oxq_xy $s] a b; lappend xs $a; lappend ys $b }; foreach i $::oxq_m($l) { set m [$i getMaster]; set ar [expr {$ar+[$m getWidth]*[$m getHeight]/$u/$u}] }
    set xs [lsort -real $xs]; set ys [lsort -real $ys]; set e($l) [list [lindex $xs 0] [lindex $xs end] [lindex $ys 0] [lindex $ys end]]; set side($l) [expr {ceil(sqrt($ar/0.10))}]
    set area($l) $ar; lassign $e($l) a b c d; lappend ord [list [expr {max(abs($mx-$a),abs($mx-$b))+max(abs($my-$c),abs($my-$d))}] $l]
  }
  set used {}
  foreach o [lsort -real -decreasing -index 0 $ord] {
    set l [lindex $o 1]; set h [expr {$side($l)/2.0}]; lassign $e($l) a b c d; set best ""
    for {set x [expr {$X0+$h+2}]} {$x <= $X1-$h-2} {set x [expr {$x+6}]} { for {set y [expr {$Y0+$h+2}]} {$y <= $Y1-$h-2} {set y [expr {$y+6}]} {
      set f [expr {max(abs($x-$a),abs($x-$b))+max(abs($y-$c),abs($y-$d))+2*$h}]; set g [expr {abs($x-$mx)+abs($y-$my)+$W}]; set v [expr {max($f,$g)+0.05*($f+$g)}]
      if {$best ne "" && $v >= [lindex $best 0]} continue
      set bad 0; foreach q [concat $used $hard] { lassign $q p0 p1 p2 p3; if {$x+$h>$p0 && $x-$h<$p2 && $y+$h>$p1 && $y-$h<$p3} { set bad 1; break } }; if {$bad} continue
      if {![oxq_fits $x $y $h $area($l) $fx $caps]} continue
      set best [list $v $x $y $f $g] } }
    if {$best eq ""} { error "OT_XFQ STOP no free place for lane $l in the router box" }
    lassign $best v x y f g; lappend used [list [expr {$x-$h}] [expr {$y-$h}] [expr {$x+$h}] [expr {$y+$h}]]; set ::oxq_pl($l) [list [expr {$x-$h}] [expr {$y-$h}] [expr {$x+$h}] [expr {$y+$h}]]
    set ::oxq_note($l) [format "first hop at most %.0f (box middle %.0f), to the box middle %.0f" $f [lindex $o 0] [expr {$g-$W}]]
  }
}
proc oxq_regions {} {
  set c [$::oxq_b getCoreArea]; set r [lindex [$::oxq_b getRows] 0]; set sw [[$r getSite] getWidth]; set rh [[$r getSite] getHeight]; set u $::oxq_u
  for {set l 0} {$l < 5} {incr l} {
    lassign $::oxq_pl($l) a b e d; set q {}; foreach {v o s} [list $a [$c xMin] $sw $b [$c yMin] $rh $e [$c xMin] $sw $d [$c yMin] $rh] { lappend q [expr {$o+int(round(($v*$u-$o)/double($s)))*$s}] }
    set rg [odb::dbRegion_create $::oxq_b ot_xfq_lane$l]; odb::dbBox_create $rg {*}$q; set g [odb::dbGroup_create $rg ot_xfq_lane${l}_grp]; $g setType PHYSICAL_CLUSTER; set n 0
    foreach i $::oxq_m($l) { set og [$i getGroup]; if {$og ne "NULL"} { $og removeInst $i }; $g addInst $i; if {![$i isPlaced]} { $i setLocation [lindex $q 0] [lindex $q 1]; $i setPlacementStatus PLACED }; incr n }
    puts [format "OT_XFQ REGION lane %d (%s, source %s): %d registers, box (%.1f %.1f)-(%.1f %.1f), %s" $l $::oxq_mode($l) [regsub {\[\d+\].*} [oxq_nm [lindex $::oxq_s($l) 0]] {}] $n {*}$::oxq_pl($l) $::oxq_note($l)]
  }
}
proc oxq_note_modes {} { if {[catch {set f [open /work/xfq_modes.txt w]; for {set l 0} {$l < 5} {incr l} { puts $f "$l $::oxq_mode($l)" }; close $f} e]} { puts "OT_XFQ NOTE modes not written: $e" } }
proc oxq_read_modes {p} { set f [open $p]; foreach r [split [string trim [read $f]] "\n"] { set ::oxq_force([lindex $r 0]) [lindex $r 1] }; close $f }
proc oxq_release {} {
  set b [ord::get_db_block]; set n 0
  foreach g [$b getGroups] { if {![regexp {^ot_xfq_lane\d_grp$} [$g getName]]} continue; foreach i [$g getInsts] { $g removeInst $i }; set r [$g getRegion]; odb::dbGroup_destroy $g; if {$r ne "NULL"} { odb::dbRegion_destroy $r }; incr n }
  puts "OT_XFQ released $n lane regions before detail place"; if {$n != 5} { error "OT_XFQ STOP $n lane regions found, 5 wanted" }
}
