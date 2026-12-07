# Full signal-population GRT discriminator, based on a preserved CTS checkpoint.
lassign $::env(PAIR_ARM) family mode out
read_db /work/input/$family.odb
set db [ord::get_db]
set block [ord::get_db_block]
set die [$block getDieArea]
set highX [$die xMax]
set highY [$die yMax]

proc box {inst} {
  set b [$inst getBBox]
  return [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]]
}
proc target {inst} {
  set m [[$inst getMaster] getName]
  return [regexp {^(kv3_head_eighth_|kv3_pv_pair$)} $m]
}
proc gaps {spans limit} {
  set cursor 0
  set result {}
  foreach span [lsort -integer -index 0 $spans] {
    lassign $span lo hi
    if {$lo > $cursor} { lappend result [list $cursor $lo] }
    set cursor [expr {max($hi,$cursor)}]
  }
  if {$cursor < $limit} { lappend result [list $cursor $limit] }
  return $result
}
proc mapping {v gaps growth} {
  set offset 0
  foreach g $gaps {
    lassign $g lo hi
    incr offset [expr {max(0,min($hi,$v)-$lo)*$growth}]
  }
  return [expr {$v+$offset}]
}
proc move {i x y} {
  set status [$i getPlacementStatus]
  $i setPlacementStatus PLACED
  $i setLocation $x $y
  $i setPlacementStatus $status
}
proc overlap {a b {margin 0}} {
  lassign $a x0 y0 x1 y1
  lassign $b u0 v0 u1 v1
  return [expr {$x0 < $u1+$margin && $u0 < $x1+$margin && $y0 < $v1+$margin && $v0 < $y1+$margin}]
}

set xSpans {}
set ySpans {}
set macros {}
foreach i [$block getInsts] {
  set m [$i getMaster]
  if {[$m isBlock]} { lappend macros $i }
  if {![target $i] && ![regexp {u_columns\.u_q[0-3]$} [$i getName]] && [$m getName] ne "ot_qwen_tp8_pv_join_t"} continue
  lassign [box $i] x0 y0 x1 y1
  lappend xSpans [list $x0 $x1]
  lappend ySpans [list $y0 $y1]
}
set gx [gaps $xSpans $highX]
set gy [gaps $ySpans $highY]
# Growth above original gap length. The arrangement arm spends growth in Y
# for PV, then staggers the wide pairs into the available X corridor.
set growX [expr {$family eq "pv" ? 1 : 3}]
set growY 3
set highX [mapping $highX $gx $growX]
set highY [mapping $highY $gy $growY]
set rect [odb::Rect]
$rect init 0 0 $highX $highY
$block setDieArea $rect
foreach i [$block getInsts] {
  if {[$i getPlacementStatus] in {NONE UNPLACED}} continue
  lassign [$i getLocation] x y
  move $i [mapping $x $gx $growX] [mapping $y $gy $growY]
}
foreach bt [$block getBTerms] {
  foreach bp [$bt getBPins] {
    set shapes {}
    foreach bx [$bp getBoxes] {
      set xa [$bx xMin]; set xb [$bx xMax]
      set ya [$bx yMin]; set yb [$bx yMax]
      set cx [expr {($xa+$xb)/2}]
      set cy [expr {($ya+$yb)/2}]
      set dx [expr {[mapping $cx $gx $growX]-$cx}]
      set dy [expr {[mapping $cy $gy $growY]-$cy}]
      lappend shapes [list [$bx getTechLayer] [expr {$xa+$dx}] [expr {$ya+$dy}] [expr {$xb+$dx}] [expr {$yb+$dy}]]
    }
    set status [$bp getPlacementStatus]
    odb::dbBPin_destroy $bp
    set pin [odb::dbBPin_create $bt]
    foreach shape $shapes { odb::dbBox_create $pin {*}$shape }
    $pin setPlacementStatus $status
  }
}
foreach tg [$block getTrackGrids] { odb::dbTrackGrid_destroy $tg }
source /work/input/make_tracks.tcl
foreach n [$block getNets] {
  if {[$n isSpecial]} {
    foreach wire [$n getSWires] { odb::dbSWire_destroy $wire }
  }
}
foreach ob [$block getObstructions] { odb::dbObstruction_destroy $ob }
puts "PAIRABS family=$family arm=$mode die_dbu=${highX}x$highY upper=M8 stripped_parent_pg_and_routing_obstructions=1"

if {$mode eq "stagger"} {
  source /work/stagger.tcl
} elseif {$mode eq "channel"} {
  source /work/channel.tcl
} elseif {$mode eq "exact"} {
  source /work/exact.tcl
} elseif {$mode eq "upper" && $family eq "hg"} {
  source /work/upper.tcl
} else {
  error "Unknown arm $mode"
}
set_routing_layers -signal M2-M8 -clock M2-M8
set_global_routing_layer_adjustment M2 0.4
set_global_routing_layer_adjustment M3 0.4
puts "PAIRABS strict GRT starts"
flush stdout
global_route -congestion_report_file /work/$out/congestion.rpt -guide_file /work/$out/route.guide -verbose -congestion_iterations 8
puts "PAIRABS strict GRT completed"
write_db /work/$out/estimate_grt.odb
