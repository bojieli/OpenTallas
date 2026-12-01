# regdup.tcl (TOOL-REGDUP, FABLE-TOOLING-R2 N3): post-place register duplication.
# Appended to the TT frame (tt_setup_repair.tcl up to ot_tt_wns: ODB + libs + SDC loaded).  For each selected flop:
#   1. its output net tree is flattened: repair buffers / inverter pairs on the net (cells BUF*/HB*, and INV* that only feed
#      buffers) are removed with remove_buffers on exactly those instances, so the flop (or flop + one QN inverter) drives the
#      real loads directly;
#   2. the loads are clustered (k-means on placed pin positions, k = ceil(loads / RD_CAP), split again until every cluster
#      radius <= RD_RADIUS um);
#   3. the flop (and its QN inverter) is cloned once per extra cluster: same master, same D / CLK / reset / scan nets, the
#      cluster's loads move to the clone's output net, the clone sits at the cluster centroid (PLACED; DPL legalises);
#   Guard (C-REGDUP-INPUT-UNBUFFERED 11-29, hd_serdes CTS -45 -> -547 ps): a clone adds a load to every input net of its
#   original, and nothing later in the kit buffers them.  So the clones' input and output nets are repaired here, and each
#   flop is a trial: it is kept only if TT setup TNS or worst slack (placement RC) improves and neither they nor the
#   slew-violation count get worse, else it is put back (odb ECO undo).  Reset sources (any load on an async set / reset pin) are refused
#   outright (TOOL-RESET's).
#   4. a merge record (JSON) lists original -> clones for LEC guidance (TOOL-LECGUIDE): every clone is the same function of
#      the same input nets, so sequential equivalence holds with the clones merged into the original.
# Refused: dont_touch flops or nets, names of stations / relays / reset relays / synchronisers / keep registers
# (RD_REFUSE_RE), flops whose output net has a top port, multi-output drivers.  Env: RD_FLOPS (glob list) or RD_AUTO=1
# (fan-out >= RD_FANOUT and load bbox half-perimeter >= RD_BBOX_UM), RD_CAP 32, RD_RADIUS 150, RD_OUT (odb), RD_RECORD (json).
proc rd_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
set rd_cap [rd_env RD_CAP 32]
set rd_radius [rd_env RD_RADIUS 150]
set rd_fanout [rd_env RD_FANOUT 64]
set rd_bbox [rd_env RD_BBOX_UM 300]
set rd_refuse [rd_env RD_REFUSE_RE {(^|[./])(u_ist_|u_y_|u_lk_|u_rr|rrl|u_lpad|lpad_|u_rs|u_rst|rst_|reset|sync|u_sync|meta|u_bin_|u_bout_|u_fl_|relay|u_st_|u_lst_|_st[0-9]|keep)|(^|[./])rs_[a-z](\\|\[|\$)}]
# in-kit (gen_phys regdup_cfg, pre_cts.tcl): runs only while config.mk exports OT_REGDUP = 1
if {[rd_env RD_INKIT 0] eq "1" && !([info exists ::env(OT_REGDUP)] && $::env(OT_REGDUP) eq "1")} {
  puts "OT_REGDUP skip: OT_REGDUP is not 1 in this kit"
  return
}
set rd_block [ord::get_db_block]
set rd_dbu [expr {double([$rd_block getDbUnitsPerMicron])}]

# JSON string body of an odb name: bus bits are stored as r\[0\], an invalid JSON escape unless the backslash is doubled
proc rd_js {s} { return [string map {\\ \\\\ \" \\\"} $s] }
proc rd_is_buf {inst} {
  set m [[$inst getMaster] getName]
  return [regexp {^(BUF|HB)} $m]
}
proc rd_is_inv {inst} { return [regexp {^INV} [[$inst getMaster] getName]] }
proc rd_out_iterm {inst} {
  set outs {}
  foreach it [$inst getITerms] {
    if {[$it getSigType] ne "SIGNAL"} continue
    if {[$it isOutputSignal]} { lappend outs $it }
  }
  return $outs
}
proc rd_sinks {net} {
  set s {}
  foreach it [$net getITerms] { if {[$it isInputSignal]} { lappend s $it } }
  return $s
}
proc rd_xy {it} {
  lassign [$it getAvgXY] ok x y
  if {!$ok} { set b [[$it getInst] getBBox]; set x [expr {([$b xMin] + [$b xMax]) / 2}]; set y [expr {([$b yMin] + [$b yMax]) / 2}] }
  return [list [expr {$x / $::rd_dbu}] [expr {$y / $::rd_dbu}]]
}
# buffers / inverter pairs below net (repair trees); stops at any other cell
# final loads below a net through its repair buffer tree (what the clones will drive), read-only
proc rd_leaf_loads {net {depth 0}} {
  set out {}
  if {$depth > 40} { return $out }
  foreach it [rd_sinks $net] {
    set i [$it getInst]
    if {[rd_is_buf $i] && ![$i isDoNotTouch]} {
      foreach o [rd_out_iterm $i] { set n2 [$o getNet]; if {$n2 ne "NULL"} { lappend out {*}[rd_leaf_loads $n2 [expr {$depth + 1}]] } }
    } else { lappend out $it }
  }
  return $out
}
proc rd_tree {net {depth 0}} {
  set out {}
  if {$depth > 40} { return $out }
  foreach it [rd_sinks $net] {
    set i [$it getInst]
    if {[rd_is_buf $i] && ![$i isDoNotTouch]} {
      lappend out $i
      foreach o [rd_out_iterm $i] { set n2 [$o getNet]; if {$n2 ne "NULL"} { lappend out {*}[rd_tree $n2 [expr {$depth + 1}]] } }
    }
  }
  return $out
}
proc rd_kmeans {pts k} {
  set n [llength $pts]
  set cs {}
  for {set j 0} {$j < $k} {incr j} { lappend cs [lindex $pts [expr {int(($j + 0.5) * $n / $k)}]] }
  set asg [lrepeat $n 0]
  for {set it 0} {$it < 25} {incr it} {
    set asg {}
    foreach p $pts {
      set best 0; set bd 1e30
      for {set j 0} {$j < $k} {incr j} {
        set c [lindex $cs $j]
        set d [expr {abs([lindex $p 0] - [lindex $c 0]) + abs([lindex $p 1] - [lindex $c 1])}]
        if {$d < $bd} { set bd $d; set best $j }
      }
      lappend asg $best
    }
    set sx [lrepeat $k 0.0]; set sy [lrepeat $k 0.0]; set sn [lrepeat $k 0]
    foreach p $pts a $asg {
      lset sx $a [expr {[lindex $sx $a] + [lindex $p 0]}]; lset sy $a [expr {[lindex $sy $a] + [lindex $p 1]}]; lset sn $a [expr {[lindex $sn $a] + 1}]
    }
    set nc {}
    for {set j 0} {$j < $k} {incr j} {
      if {[lindex $sn $j] > 0} { lappend nc [list [expr {[lindex $sx $j] / [lindex $sn $j]}] [expr {[lindex $sy $j] / [lindex $sn $j]}]] } else { lappend nc [lindex $cs $j] }
    }
    set cs $nc
  }
  return [list $cs $asg]
}
proc rd_cluster {pts cap radius} {
  set n [llength $pts]
  set k [expr {max(1, int(ceil(double($n) / $cap)))}]
  while {1} {
    lassign [rd_kmeans $pts $k] cs asg
    set worst 0.0; set big 0
    set cnt [lrepeat $k 0]
    foreach p $pts a $asg {
      set c [lindex $cs $a]
      set d [expr {abs([lindex $p 0] - [lindex $c 0]) + abs([lindex $p 1] - [lindex $c 1])}]
      if {$d > $worst} { set worst $d }
      lset cnt $a [expr {[lindex $cnt $a] + 1}]
    }
    foreach c $cnt { if {$c > $big} { set big $c } }
    if {($worst <= $radius && $big <= $cap) || $k >= $n || $k >= 256} { return [list $cs $asg $worst] }
    incr k
  }
}
# clock leaves: clock nets that drive sequential clock pins, with their sink centroid and sink count
set rd_leaves {}
proc rd_leaf_index {} {
  if {[llength $::rd_leaves]} return
  foreach net [$::rd_block getNets] {
    if {[$net getSigType] ne "CLOCK" && ![string match "*clk*" [$net getName]]} continue
    set n 0; set sx 0.0; set sy 0.0
    foreach it [$net getITerms] {
      if {![$it isClocked]} continue
      lassign [rd_xy $it] x y; set sx [expr {$sx + $x}]; set sy [expr {$sy + $y}]; incr n
    }
    if {$n} { lappend ::rd_leaves [list $net [expr {$sx / $n}] [expr {$sy / $n}] $n] }
  }
  puts "REGDUP clock leaves [llength $::rd_leaves]"
}
set rd_leaf_add [dict create]
proc rd_clock_leaf {x y fallback} {
  # RD_PRECTS=1 (placement-opt order: regdup after place, before CTS): the clone stays on its original's clock net and
  # CTS builds its leaf; the nearest-leaf attach is the post-CTS fallback only
  if {[rd_env RD_PRECTS 0] eq "1"} { return $fallback }
  rd_leaf_index
  set best $fallback; set bd 1e30
  foreach l $::rd_leaves {
    lassign $l net lx ly n
    set extra [expr {[dict exists $::rd_leaf_add $net] ? [dict get $::rd_leaf_add $net] : 0}]
    if {$n + $extra >= [rd_env RD_LEAF_MAX 40]} continue
    set d [expr {abs($lx - $x) + abs($ly - $y)}]
    if {$d < $bd} { set bd $d; set best $net }
  }
  dict incr ::rd_leaf_add $best
  return $best
}
proc rd_clone_inst {inst name x y} {
  set m [$inst getMaster]
  set c [odb::dbInst_create $::rd_block $m $name]
  foreach it [$inst getITerms] {
    if {[$it isOutputSignal]} continue
    set n [$it getNet]
    if {$n eq "NULL"} continue
    set ci [$c findITerm [[$it getMTerm] getName]]
    if {[$it isClocked] || [$n getSigType] eq "CLOCK"} {
      # a clone hangs on the clock leaf nearest its seat, never on the original's leaf (that leaf would carry every
      # clone, and its latency jumps hundreds of ps); falls back to the original net when no leaf is known
      set ln [rd_clock_leaf $x $y $n]
      $ci connect $ln
    } else { $ci connect $n }
  }
  set w [$m getWidth]; set h [$m getHeight]
  $c setLocation [expr {int($x * $::rd_dbu - $w / 2)}] [expr {int($y * $::rd_dbu - $h / 2)}]
  $c setPlacementStatus PLACED
  return $c
}

proc rd_is_async_pin {it} { return [regexp {^(RESET|SET)N?$} [[$it getMTerm] getName]] }
# non-clock signal input nets of a flop: what every clone loads a second time
proc rd_in_nets {inst} {
  set out {}
  foreach it [$inst getITerms] {
    if {[$it getSigType] ne "SIGNAL" || ![$it isInputSignal] || [$it isClocked]} continue
    set n [$it getNet]
    if {$n ne "NULL" && [$n getSigType] ne "CLOCK"} { lappend out $n }
  }
  return $out
}
proc rd_repair_nets {names} {
  # rsz wants STA net handles; the map is rebuilt each call (trials create and undo nets, a cached one goes stale)
  set map [dict create]
  foreach s [get_nets -hierarchical *] { dict set map [[sta::sta_to_db_net $s] getName] $s }
  set wl [rsz::check_max_wire_length [sta::distance_ui_sta 0] false]
  foreach nm $names {
    if {![dict exists $map $nm]} { error "REGDUP: net $nm not found for repair" }
    rsz::repair_net_cmd [dict get $map $nm] $wl 0.0 0.0
  }
}
proc rd_score {} {
  estimate_parasitics -placement
  return [list [sta::total_negative_slack -max] [sta::worst_slack -max] [sta::max_slew_violation_count]]
}
proc rd_worse {before after} {
  lassign $before t0 w0 s0
  lassign $after t1 w1 s1
  if {$t1 < $t0 - 1.0 || $w1 < $w0 - 1.0 || $s1 > $s0} { return 1 }   ;# ps (asap7 time unit)
  # no measurable gain: keep the netlist as it was rather than carry clones for nothing
  return [expr {!($t1 > $t0 + 1.0 || $w1 > $w0 + 1.0)}]   ;# a slew count alone is not a gain
}
proc rd_undo {} {
  odb::dbDatabase_endEco $::rd_block
  odb::dbDatabase_undoEco $::rd_block
}
set rd_rejected {}
set rd_records {}
set rd_added 0
set rd_cells0 [llength [$rd_block getInsts]]
set rd_sel {}
if {[rd_env RD_AUTO 0] eq "1"} {
  foreach inst [$rd_block getInsts] {
    if {![[$inst getMaster] isSequential]} continue
    lappend rd_sel $inst
  }
} else {
  foreach g [split [rd_env RD_FLOPS ""] ","] {
    foreach inst [$rd_block getInsts] { if {[string match $g [$inst getName]]} { lappend rd_sel $inst } }
  }
}
puts "REGDUP candidates [llength $rd_sel]"
set rd_seq 0
set rd_auto [expr {[rd_env RD_AUTO 0] eq "1"}]
# census of the flops left alone, so "0 flops duplicated" says why (C-REGDUP-NOOP-ON-FANOUT): fan-out through logic is not
# register fan-out (the flop's own final loads are what a clone can take over)
set rd_cn [dict create flops 0 few_loads 0 clustered 0 name_refused 0 multi_output 0]
set rd_top {}
proc rd_load_hp {pl} {
  set xs {}; set ys {}
  foreach it $pl { lassign [rd_xy $it] x y; lappend xs $x; lappend ys $y }
  if {![llength $xs]} { return 0 }
  return [expr {[tcl::mathfunc::max {*}$xs] - [tcl::mathfunc::min {*}$xs] + [tcl::mathfunc::max {*}$ys] - [tcl::mathfunc::min {*}$ys]}]
}
foreach f $rd_sel {
  set fn [$f getName]
  set outs [rd_out_iterm $f]
  if {[llength $outs] != 1} { dict incr rd_cn multi_output; if {!$rd_auto} { puts "REGDUP REFUSE $fn: [llength $outs] outputs" }; continue }
  if {[$f isDoNotTouch]} { if {!$rd_auto} { puts "REGDUP REFUSE $fn: dont_touch" }; continue }
  if {[regexp -- $rd_refuse $fn]} {
    if {!$rd_auto} { puts "REGDUP REFUSE $fn: name class (station / relay / reset / sync / keep)"; continue }
    set o [[lindex $outs 0] getNet]
    if {$o ne "NULL"} {
      set pl [rd_leaf_loads $o]
      if {[llength $pl] >= $rd_fanout && [rd_load_hp $pl] >= $rd_bbox} { dict incr rd_cn name_refused }
    }
    continue
  }
  set qn [[lindex $outs 0] getNet]
  if {$qn eq "NULL" || [$qn isDoNotTouch] || [llength [$qn getBTerms]]} { puts "REGDUP REFUSE $fn: output net dont_touch / port"; continue }
  # 0. threshold on the final loads, before anything is edited (a skipped flop keeps its repair tree)
  set pq [rd_sinks $qn]; set pnet $qn
  if {[llength $pq] == 1 && [rd_is_inv [[lindex $pq 0] getInst]]} { set po [lindex [rd_out_iterm [[lindex $pq 0] getInst]] 0]; if {[$po getNet] ne "NULL"} { set pnet [$po getNet] } }
  set pl [rd_leaf_loads $pnet]
  set pn [llength $pl]
  set php [rd_load_hp $pl]
  dict incr rd_cn flops
  if {$pn < $rd_fanout || $php < $rd_bbox} {
    dict incr rd_cn [expr {$pn < $rd_fanout ? "few_loads" : "clustered"}]
    lappend rd_top [list $pn $php $fn]
    if {[llength $rd_top] > 4000} { set rd_top [lrange [lsort -integer -decreasing -index 0 $rd_top] 0 4] }
    if {[rd_env RD_AUTO 0] ne "1"} { puts [format "REGDUP SKIP %s: final loads %d bbox %.0f um under threshold (%d / %d), untouched" $fn $pn $php $rd_fanout $rd_bbox] }
    continue
  }
  set async 0
  foreach it $pl { if {[rd_is_async_pin $it]} { set async 1; break } }
  if {$async} { puts "REGDUP REFUSE $fn: drives async set / reset pins (reset source, TOOL-RESET)"; continue }
  set in_dnt 0
  foreach n [rd_in_nets $f] { if {[$n isDoNotTouch]} { set in_dnt 1 } }
  if {$in_dnt} { puts "REGDUP REFUSE $fn: input net dont_touch (its extra clone loads could not be buffered)"; continue }
  set before [rd_score]
  odb::dbDatabase_beginEco $rd_block
  set added0 $rd_added
  # 1. flatten repair trees below the flop output and below a single QN inverter
  set inv ""
  set qs [rd_sinks $qn]
  if {[llength $qs] == 1 && [rd_is_inv [[lindex $qs 0] getInst]] && ![[[lindex $qs 0] getInst] isDoNotTouch]} { set inv [[lindex $qs 0] getInst] }
  set tree [rd_tree $qn]
  if {$inv ne ""} { set ln [[lindex [rd_out_iterm $inv] 0] getNet]; if {$ln ne "NULL"} { lappend tree {*}[rd_tree $ln] } }
  if {[llength $tree]} {
    # dissolve exactly these buffers here (remove_buffers in this OpenROAD build removes every buffer of the design
    # whatever list it is given): each buffer's loads move to its input net, then the buffer and its output net go
    set nb [llength [$rd_block getInsts]]
    foreach b [lreverse $tree] {
      set bi ""; set bo ""
      foreach it [$b getITerms] {
        if {[$it getSigType] ne "SIGNAL"} continue
        if {[$it isInputSignal]} { set bi [$it getNet] } elseif {[$it isOutputSignal]} { set bo [$it getNet] }
      }
      if {$bi eq "" || $bi eq "NULL"} { error "REGDUP $fn: buffer [$b getName] has no input net" }
      if {$bo ne "" && $bo ne "NULL"} {
        if {[llength [$bo getBTerms]]} { error "REGDUP $fn: buffer [$b getName] drives a port" }
        foreach it [$bo getITerms] { if {[$it getInst] ne $b} { $it disconnect; $it connect $bi } }
      }
      odb::dbInst_destroy $b
      if {$bo ne "" && $bo ne "NULL"} { odb::dbNet_destroy $bo }
    }
    set na [llength [$rd_block getInsts]]
    puts "REGDUP $fn: removed [expr {$nb - $na}] repair buffers of its output tree"
  }
  set qs [rd_sinks $qn]
  set inv ""
  if {[llength $qs] == 1 && [rd_is_inv [[lindex $qs 0] getInst]]} { set inv [[lindex $qs 0] getInst] }
  set lnet [expr {$inv ne "" ? [[lindex [rd_out_iterm $inv] 0] getNet] : $qn}]
  if {[llength [$lnet getBTerms]]} { puts "REGDUP REFUSE $fn: load net reaches a port"; rd_undo; continue }
  set loads [rd_sinks $lnet]
  set n [llength $loads]
  set pts {}
  foreach it $loads { lappend pts [rd_xy $it] }
  set xs {}; set ys {}
  foreach p $pts { lappend xs [lindex $p 0]; lappend ys [lindex $p 1] }
  set hp [expr {$n ? ([tcl::mathfunc::max {*}$xs] - [tcl::mathfunc::min {*}$xs] + [tcl::mathfunc::max {*}$ys] - [tcl::mathfunc::min {*}$ys]) : 0}]
  if {$n < $rd_fanout || $hp < $rd_bbox} {
    if {[rd_env RD_AUTO 0] ne "1"} { puts [format "REGDUP SKIP %s: loads %d bbox %.0f um under threshold (%d / %d)" $fn $n $hp $rd_fanout $rd_bbox] }
    rd_undo
    continue
  }
  lassign [rd_cluster $pts $rd_cap $rd_radius] cs asg worst
  set k [llength $cs]
  # 3. the original keeps the cluster nearest its own seat
  set fb [$f getBBox]; set fx [expr {([$fb xMin] + [$fb xMax]) / 2.0 / $rd_dbu}]; set fy [expr {([$fb yMin] + [$fb yMax]) / 2.0 / $rd_dbu}]
  set keep 0; set bd 1e30
  for {set j 0} {$j < $k} {incr j} {
    set c [lindex $cs $j]; set d [expr {abs([lindex $c 0] - $fx) + abs([lindex $c 1] - $fy)}]
    if {$d < $bd} { set bd $d; set keep $j }
  }
  set clones {}; set invs {}
  for {set j 0} {$j < $k} {incr j} {
    if {$j == $keep} continue
    lassign [lindex $cs $j] cx cy
    incr rd_seq
    set cn "${fn}__rd$j"
    set cf [rd_clone_inst $f $cn $cx $cy]
    set cq [odb::dbNet_create $rd_block "${cn}_q"]
    [lindex [rd_out_iterm $cf] 0] connect $cq
    set drv $cq
    if {$inv ne ""} {
      set ci [rd_clone_inst $inv "[$inv getName]__rd$j" $cx $cy]
      foreach it [$ci getITerms] { if {[$it isInputSignal] && [$it getSigType] eq "SIGNAL"} { $it disconnect; $it connect $cq } }
      set co [odb::dbNet_create $rd_block "${cn}_y"]
      [lindex [rd_out_iterm $ci] 0] connect $co
      set drv $co
      lappend invs [$ci getName]
      incr rd_added
    }
    foreach it $loads a $asg { if {$a == $j} { $it disconnect; $it connect $drv } }
    lappend clones $cn
    incr rd_added
  }
  # repair what the trial loaded (the original's inputs) and created (clone output nets), then judge it
  set fix {}
  foreach it [$lnet getITerms] { if {[$it isOutputSignal]} { lappend fix [$lnet getName] } }
  foreach c $clones { foreach o [rd_out_iterm [$rd_block findInst $c]] { lappend fix [[$o getNet] getName] } }
  foreach c $invs { foreach o [rd_out_iterm [$rd_block findInst $c]] { lappend fix [[$o getNet] getName] } }
  foreach nn [rd_in_nets $f] { lappend fix [$nn getName] }
  estimate_parasitics -placement
  rd_repair_nets [lsort -unique $fix]
  set after [rd_score]
  if {[rd_worse $before $after]} {
    puts [format "REGDUP REJECT %s: %d clones are worse or gain nothing (tns %.4g -> %.4g, wns %.4g -> %.4g, slew violations %d -> %d), undone" \
      $fn [llength $clones] [lindex $before 0] [lindex $after 0] [lindex $before 1] [lindex $after 1] [lindex $before 2] [lindex $after 2]]
    rd_undo
    set rd_added $added0
    lappend rd_rejected [format {"%s"} [rd_js $fn]]
    continue
  }
  odb::dbDatabase_endEco $rd_block
  puts [format "REGDUP ACCEPT %s: tns %.4g -> %.4g, wns %.4g -> %.4g, slew violations %d -> %d" \
    $fn [lindex $before 0] [lindex $after 0] [lindex $before 1] [lindex $after 1] [lindex $before 2] [lindex $after 2]]
  puts [format "REGDUP %s loads %d bbox %.0f um -> %d clusters (radius <= %.0f um), %d clones%s" $fn $n $hp $k $worst [llength $clones] [expr {$inv ne "" ? " + inverters" : ""}]]
  lappend rd_records [format {{"orig": "%s", "orig_inv": "%s", "loads": %d, "bbox_um": %.1f, "clusters": %d, "clones": [%s], "inv_clones": [%s]}} \
    [rd_js $fn] [expr {$inv ne "" ? [rd_js [$inv getName]] : ""}] $n $hp $k [join [lmap c $clones {format {"%s"} [rd_js $c]}] ", "] [join [lmap c $invs {format {"%s"} [rd_js $c]}] ", "]]
}
set rd_top [lrange [lsort -integer -decreasing -index 0 $rd_top] 0 4]
puts [format "REGDUP census: %d flops measured; left alone: %d under %d final loads, %d with loads clustered under %g um, %d refused by name though over threshold" \
  [dict get $rd_cn flops] [dict get $rd_cn few_loads] $rd_fanout [dict get $rd_cn clustered] $rd_bbox [dict get $rd_cn name_refused]]
set rd_topj {}
foreach t $rd_top {
  lassign $t n hp fn
  puts [format "REGDUP census top: %d final loads in %.0f um at %s" $n $hp $fn]
  lappend rd_topj [format {{"flop": "%s", "loads": %d, "bbox_um": %.1f}} [rd_js $fn] $n $hp]
}
set rd_cells1 [llength [$rd_block getInsts]]
puts [format "REGDUP added %d cells (%d -> %d, +%.3f%%), %d flops duplicated" $rd_added $rd_cells0 $rd_cells1 [expr {100.0 * ($rd_cells1 - $rd_cells0) / max(1, $rd_cells0)}] [llength $rd_records]]
if {[rd_env RD_RECORD ""] ne ""} {
  set fh [open [rd_env RD_RECORD ""] w]
  puts $fh [format {{"schema": "regdup.merge.v1", "equivalence": "each clone (and its inverter clone) has the master and every input net of its original; merge clones into the original for LEC", "cells_before": %d, "cells_after": %d, "rejected": [%s], "census": {"flops": %d, "few_loads": %d, "clustered": %d, "name_refused": %d, "fanout": %d, "bbox_um": %g, "top": [%s]}, "merges": [%s]}} \
    $rd_cells0 $rd_cells1 [join $rd_rejected ", "] [dict get $rd_cn flops] [dict get $rd_cn few_loads] [dict get $rd_cn clustered] [dict get $rd_cn name_refused] $rd_fanout $rd_bbox [join $rd_topj ", "] [join $rd_records ",\n  "]]
  close $fh
}
if {[llength $rd_records]} {
  detailed_placement
  check_placement -verbose
}
if {[rd_env RD_INKIT 0] eq "1"} {
  # in-kit PRE_CTS step (gen_phys regdup_cfg): the stage writes the DB, nothing is measured here, no exit
  puts "OT_REGDUP done: [llength $rd_records] flops duplicated, $rd_added cells added"
} else {
  if {[rd_env RD_OUT ""] ne ""} { ord::write_db [rd_env RD_OUT ""] }
  lassign [ot_tt_wns measure] rd_w rd_t
  puts [format "REGDUP TT wns %.2f tns %.2f (placement RC, before repair)" $rd_w $rd_t]
  exit 0
}
