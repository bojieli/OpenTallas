read_db /seed/padded.odb
set b [ord::get_db_block]; set scale [$b getDbUnitsPerMicron]
set parent [[ord::get_db] findMaster BUFx16f_ASAP7_75t_SL]
set added {}; set count 0
proc mid {p} {
 set bb [$p getBBox]; return [list [expr {([$bb xMin]+[$bb xMax])/2}] [expr {([$bb yMin]+[$bb yMax])/2}]]
}
proc dist {p q} {
 lassign $p x y; lassign $q a b; return [expr {abs($x-$a)+abs($y-$b)}]
}
proc walk {coords at} {
 set p [lindex $coords 0]
 foreach q [lrange $coords 1 end] {
  set d [dist $p $q]; if {$at<=$d && $d>0} {
   lassign $p x y; lassign $q a b; set f [expr {double($at)/$d}]
   return [list [expr {round($x+$f*($a-$x))}] [expr {round($y+$f*($b-$y))}]]
  }
  set at [expr {$at-$d}]; set p $q
 }
 return $p
}
set blocks {}
foreach i [$b getInsts] {if {[[$i getMaster] isBlock]} {lappend blocks [$i getBBox]}}
proc avoid {p blocks scale} {
 lassign $p x y
 foreach bb $blocks {
  set l [expr {[$bb xMin]-2*$scale}]; set r [expr {[$bb xMax]+2*$scale}]
  set a [expr {[$bb yMin]-2*$scale}]; set z [expr {[$bb yMax]+2*$scale}]
  if {$x<=$l||$x>=$r||$y<=$a||$y>=$z} continue
  set margins [list [expr {$x-$l}] [expr {$r-$x}] [expr {$y-$a}] [expr {$z-$y}]]
  set idx [lsearch -exact $margins [tcl::mathfunc::min {*}$margins]]
  switch $idx {0 {set x $l} 1 {set x $r} 2 {set y $a} 3 {set y $z}}
 }
 return [list $x $y]
}
proc segment_penalty {p q blocks} {
 lassign $p x y; lassign $q a b
 set blocked 0
 foreach box $blocks {
  set left [$box xMin]; set right [$box xMax]; set low [$box yMin]; set high [$box yMax]
  if {$x==$a && $x>$left && $x<$right} {
   incr blocked [expr {max(0,min(max($y,$b),$high)-max(min($y,$b),$low))}]
  } elseif {$y==$b && $y>$low && $y<$high} {
   incr blocked [expr {max(0,min(max($x,$a),$right)-max(min($x,$a),$left))}]
  }
 }
 return [expr {[dist $p $q] + 12*$blocked}]
}
proc shortest_channel {p q blocks scale} {
 lassign $p x y; lassign $q a b
 set candidates [list [list $p [list $a $y] $q] [list $p [list $x $b] $q]]
 foreach box $blocks {
  foreach t [list [expr {[$box xMin]-4*$scale}] [expr {[$box xMax]+4*$scale}]] {
   lappend candidates [list $p [list $t $y] [list $t $b] $q]
  }
  foreach t [list [expr {[$box yMin]-4*$scale}] [expr {[$box yMax]+4*$scale}]] {
   lappend candidates [list $p [list $x $t] [list $a $t] $q]
  }
 }
 set best {}; set score Inf
 foreach points $candidates {
  set old $p; set cost 0
  foreach next [lrange $points 1 end] {incr cost [segment_penalty $old $next $blocks]; set old $next}
  if {$cost<$score} {set best $points; set score $cost}
 }
 return $best
}

proc driver {net} {
 set ds {}
 foreach t [$net getITerms] {if {[[$t getMTerm] getIoType] eq "OUTPUT"} {lappend ds $t}}
 if {[llength $ds]!=1} {error "expected one driver on [$net getName]"}
 return [lindex $ds 0]
}
proc trunk {from sink pitch} {
 global b blocks scale parent added count
 set src [mid $from]; set cap [mid $sink]
 set pts [shortest_channel $src $cap $blocks $scale]
 set length 0; set prev $src
 foreach point [lrange $pts 1 end] {incr length [dist $prev $point]; set prev $point}
 set pieces [expr {max(1,int(ceil(double($length)/($pitch*$scale))))}]
 set wire [$from getNet]
 for {set k 1} {$k<$pieces} {incr k} {
  set p [walk $pts [expr {double($length)*$k/$pieces}]]
  lassign [avoid $p $blocks $scale] x y
  set name g3_net_trunk_[incr count]
  set i [odb::dbInst_create $b $parent $name]; set nn [odb::dbNet_create $b ${name}_net]
  $i setLocation $x $y; $i setPlacementStatus PLACED; dict set added [$i getId] 1
  [$i findITerm A] connect $wire; [$i findITerm Y] connect $nn; set wire $nn
 }
 $sink connect $wire
 puts "TRUNK [[$from getInst] getName] -> [[$sink getInst] getName]/[[$sink getMTerm] getName] len [expr {double($length)/$scale}] pieces $pieces"
}
set pi [$b findInst {codex_reset_source_ri_kvpc0_f_rst_n_0_}]
if {$pi eq "NULL"} {error "reset launch absent"}
set from [$pi findITerm Y]; set original [[$from getNet] getITerms]
foreach p $original {
 if {[[$p getMTerm] getIoType] ne "INPUT"} continue
 if {[dist [mid $from] [mid $p]]>125*$scale} {trunk $from $p 85}
}
set gate [$b findInst {u_bound.u_lrg_slg_8/_0_}]
if {$gate eq "NULL"} {error "missing reset driver AND gate"}
set p [$gate findITerm B]; set origin [driver [$p getNet]]
set removed 0
while {[string match BUFx* [[[$origin getInst] getMaster] getName]]} {
 set pin [[$origin getInst] findITerm A]; set origin [driver [$pin getNet]]
 if {[incr removed]>120} {error "buffer trace cycle"}
}
if {!$removed} {error "unexpected reset trunk"}
puts "RESET_AND_UPSTREAM same polarity skipped $removed stages, anchor [[$origin getInst] getName]"
trunk $origin $p 85
set frozen {}
foreach i [$b getInsts] {if {[$i getPlacementStatus] eq "PLACED" && ![dict exists $added [$i getId]]} {$i setPlacementStatus FIRM; lappend frozen $i}}
detailed_placement -use_diamond_legalizer -max_displacement {1150 1521}
foreach i $frozen {$i setPlacementStatus PLACED}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all g3_trunks
ot_pg_require_bound g3_trunks
write_db /trial/edited.odb
