# TOOL-RESET T2 (FABLE-TOOLING 11-28, owner "do all the tooling"): placement-driven reset tree synthesiser.  Opt-in
# OT_RST_TREE=1 (unset = no-op, byte-identical).  Sourced from pre_cts.tcl AFTER clock_taps.tcl (taps final, tap_reset_split
# copies exist) and reset_taps.tcl, before clock_tree_synthesis.
#
# Why: a reset source (a DFF whose output reaches async RESETN/SETN pins through INV/BUF only) keeps the fan-out the plan
# and the earlier passes gave it: plan seats at one point, tap_reset_split copies at their sinks' centroids, all sharing one
# unbuffered net.  S81 leaf t12 c085: lpad_leafdn_i0.q[0] drives 62 async loads over 2,090 um, recovery -635 ps at CTS
# (13 buffers, 1,074 ps endpoint slew).  Nothing in the flow re-clusters those loads by THIS placement.
#
# What, per source S (downstream sources first, so a copy made for an upstream source sees its final loads):
#   1. leaves = every load pin reached from S's output through INV/BUF/HB/CKINV cells (the whole transparent tree,
#      repair buffers included), with polarity parity.  Ports, macro pins and dont-touch nets/cells make S ineligible
#      (left as is, reported).
#   2. group leaves by the clock-tap net of their flop (launch and capture on one tree; leaves without a tap clock join
#      S's own clock group), then recursive median bisection until each cluster has <= OT_RST_TREE_FANOUT (16) leaves
#      and a half-perimeter <= 2 x OT_RST_TREE_RADIUS_UM (150).
#   3. each cluster gets one driver: the cluster nearest S reuses S (S moves only if PLACED), every other one a copy
#      <S>_rtap_<tap>_rt<k> (same master, same D/RESETN/SETN nets, CLK on the cluster's tap; lec.py TAP_CLONE pairs it with
#      S as a duplicate register), plus one INV when the cluster has inverted leaves.  Seat = the cluster's medoid leaf
#      (a legal std-cell area, not a plan point), stepped by whole sites to a unique origin (native CTS one-sink-per-xy).
#   4. the old transparent tree is deleted once it has no loads (buffers only; no register, no cycle change).
#   5. LAUNCH (OT_RST_TREE_LAUNCH_DEPTH, default 2): S's D net now feeds S and its copies (clusters here: geometry only, on L's
#      own clock, half-perimeter up to OT_RST_TREE_REACH_UM; each copy halfway between its own launcher and its cluster).  When S's D driver L is a DFF that
#      is not FIRM/LOCKED (pin registers stay), whose D is not a TIE (synchroniser first stages stay) and whose D does not come
#      from a port through INV/BUF (boundary capture registers stay, their port leg must not grow), L is treated as a
#      source of the same kind with its own loads as leaves (async or not), so the copies' D legs are re-clustered too.
#   Depth is the bound one: every leaf keeps its exact stage count (copies are the same stage).  A leg still longer than
#   OT_RST_TREE_REACH_UM (405) after the tree is reported as DEPTH_NEED (feedback to the bind: one more relay stage).
#   6. OT_RST_TREE_REPAIR (default 1): estimate_parasitics -placement + repair_design -max_wire_length
#      OT_RST_TREE_REPAIR_WIRE_UM (300) for the new nets.
# OT_RST_TREE_REPORT_ONLY=1: steps 1-2 only, report what would change.  Report: one OT_RST_TREE line per source, one summary
# line, and JSON at OT_RST_TREE_JSON (default $::env(REPORTS_DIR)/rst_tree.json when REPORTS_DIR exists).

namespace eval ::ot_rst_tree {
 variable stat {}
 proc env {k d} { if {[info exists ::env($k)] && $::env($k) ne ""} {return $::env($k)}; return $d }
 proc mname {inst} { return [[$inst getMaster] getName] }
 proc is_tr {inst} {
  set n [mname $inst]
  return [expr {[string match BUF* $n] || [string match INV* $n] || [string match HB* $n] || [string match CKINV* $n]}]
 }
 proc is_inv {inst} { set n [mname $inst]; return [expr {[string match INV* $n] || [string match CKINV* $n]}] }
 proc is_dff {inst} { return [string match DFF* [mname $inst]] }
 proc dnt_inst {inst} { if {[catch {set v [$inst isDoNotTouch]}]} {return 0}; return $v }
 proc dnt_net {net} { if {[catch {set v [$net isDoNotTouch]}]} {return 0}; return $v }
 proc ctr {inst} {
  set b [$inst getBBox]
  return [list [expr {([$b xMin]+[$b xMax])/2}] [expr {([$b yMin]+[$b yMax])/2}]]
 }
 proc clkterm {inst} {
  foreach it [$inst getITerms] { if {[[$it getMTerm] getName] in {CLK CLKN}} {return $it} }
  return {}
 }
 proc clknet {inst} {
  set c [clkterm $inst]
  if {$c eq {} || [$c getNet] eq "NULL"} {return {}}
  return [$c getNet]
 }
 proc outs {inst} {
  set r {}
  foreach it [$inst getITerms] { if {[$it isOutputSignal] && [$it getNet] ne "NULL"} {lappend r $it} }
  return $r
 }
 proc uniq {blk base} {
  set n $base; set k 0
  while {[$blk findInst $n] ne "NULL" || [$blk findNet $n] ne "NULL"} {incr k; set n ${base}_$k}
  return $n
 }
 # transparent tree below net: -> {ok leaves tree} ; leaves = {iterm parity}, tree = transparent insts
 proc walk {net par depth leavesV treeV} {
  upvar $leavesV leaves $treeV tree
  if {[dnt_net $net]} {return 0}
  if {[llength [$net getBTerms]]} {return 0}
  if {$depth > 32} {return 0}
  # keeps collecting past an ineligible branch (so the caller can report the source), returns 0 if any branch is
  set ok 1
  foreach it [$net getITerms] {
   if {[$it isOutputSignal]} continue
   set inst [$it getInst]
   if {[[$inst getMaster] isBlock]} {set ok 0; continue}
   if {[is_tr $inst]} {
    if {[dnt_inst $inst]} {set ok 0; continue}
    lappend tree $inst
    set p2 [expr {[is_inv $inst] ? 1 - $par : $par}]
    foreach o [outs $inst] { if {![walk [$o getNet] $p2 [expr {$depth+1}] leaves tree]} {set ok 0} }
   } else {
    lappend leaves [list $it $par]
   }
  }
  return $ok
 }
 proc n_async {leaves} {
  set n 0
  foreach l $leaves { if {[[[lindex $l 0] getMTerm] getName] in {RESETN SETN}} {incr n} }
  return $n
 }
 proc span {pts} {
  set xs {}; set ys {}
  foreach p $pts {lappend xs [lindex $p 0]; lappend ys [lindex $p 1]}
  return [list [tcl::mathfunc::min {*}$xs] [tcl::mathfunc::min {*}$ys] [tcl::mathfunc::max {*}$xs] [tcl::mathfunc::max {*}$ys]]
 }
 # recursive median bisection of items {x y payload}
 proc bisect {items fan hp} {
  if {[llength $items] <= 1} {return [list $items]}
  lassign [span $items] x0 y0 x1 y1
  if {[llength $items] <= $fan && ($x1-$x0)+($y1-$y0) <= $hp} {return [list $items]}
  set ax [expr {($x1-$x0) >= ($y1-$y0) ? 0 : 1}]
  set s [lsort -integer -index $ax $items]
  set m [expr {[llength $s] / 2}]
  return [concat [bisect [lrange $s 0 [expr {$m-1}]] $fan $hp] [bisect [lrange $s $m end] $fan $hp]]
 }
 proc medoid {items} {
  set cx 0; set cy 0
  foreach i $items {incr cx [lindex $i 0]; incr cy [lindex $i 1]}
  set cx [expr {$cx / [llength $items]}]; set cy [expr {$cy / [llength $items]}]
  set best {}; set bd -1
  foreach i $items {
   set d [expr {abs([lindex $i 0]-$cx) + abs([lindex $i 1]-$cy)}]
   if {$bd < 0 || $d < $bd} {set bd $d; set best $i}
  }
  return [list [lindex $best 0] [lindex $best 1]]
 }
 proc dist {a b} { return [expr {abs([lindex $a 0]-[lindex $b 0]) + abs([lindex $a 1]-[lindex $b 1])}] }

 # -> dict with keys ok reason leaves tree outterm groups (key -> clusters)
 proc analyse {blk S taps fan hp bytap} {
  set r [dict create ok 0 reason "" leaves {} tree {} out {}]
  set os [outs $S]
  if {[llength $os] != 1} {dict set r reason "outputs=[llength $os]"; return $r}
  set o [lindex $os 0]
  set leaves {}; set tree {}
  if {![walk [$o getNet] 0 0 leaves tree]} {dict set r reason "port/macro/dont_touch in tree"; return $r}
  set sck [clknet $S]
  if {$sck eq {}} {dict set r reason "no clock"; return $r}
  set skey [$sck getName]
  set s_on_tap [expr {$bytap && [dict exists $taps $skey]}]
  set groups {}
  foreach l $leaves {
   lassign $l it par
   set li [$it getInst]
   if {$li eq $S} {dict set r reason "self-load"; return $r}
   set key $skey
   if {$s_on_tap} {
    set lc [clknet $li]
    if {$lc ne {} && [dict exists $taps [$lc getName]]} {set key [$lc getName]}
   }
   lassign [ctr $li] x y
   dict lappend groups $key [list $x $y $l]
  }
  set cl {}
  dict for {k items} $groups { foreach c [bisect $items $fan $hp] {lappend cl [list $k $c]} }
  dict set r ok 1; dict set r leaves $leaves; dict set r tree $tree; dict set r out $o; dict set r clusters $cl
  return $r
 }
 proc inv_master {db tree} {
  set m [$db findMaster INVx2_ASAP7_75t_R]
  if {$m ne "NULL"} {return $m}
  foreach t $tree { if {[is_inv $t]} {return [$t getMaster]} }
  return "NULL"
 }
 proc site_w {blk} {
  set rows [$blk getRows]
  if {[llength $rows]} {return [[[lindex $rows 0] getSite] getWidth]}
  return 54
 }
 proc seat {inst x y} {
  variable taken; variable sw
  while {[dict exists $taken "$x,$y"]} {incr x $sw}
  dict set taken "$x,$y" 1
  $inst setLocation $x $y; $inst setPlacementStatus PLACED
 }
 # edit S: returns {copies invs removed maxleg_before maxleg_after}
 proc build {blk db S a taps lv} {
  variable seq
  set o [dict get $a out]; set omt [[$o getMTerm] getName]
  set tree [dict get $a tree]
  set sp [ctr $S]
  set before 0
  foreach l [dict get $a leaves] { set d [dist $sp [ctr [[lindex $l 0] getInst]]]; if {$d > $before} {set before $d} }
  set cls [dict get $a clusters]
  # the cluster whose medoid is nearest S keeps S
  set home -1; set hd -1; set i 0
  set sck [clknet $S]
  foreach c $cls {
   lassign $c k items
   set d [dist $sp [medoid $items]]
   if {$k ne [$sck getName]} {incr d 1000000000}
   if {$hd < 0 || $d < $hd} {set hd $d; set home $i}
   incr i
  }
  set im [inv_master $db $tree]
  # LAUNCH levels (lv > 0): the copy sits halfway between its own D launcher and its cluster, so both legs shrink
  set up {}
  if {$lv > 0} { set U [d_driver $S]; if {$U ne {}} {set up [ctr $U]} }
  set ncopy 0; set ninv 0; set after 0; set i 0
  set movable [expr {[$S getPlacementStatus] eq "PLACED"}]
  foreach c $cls {
   lassign $c k items
   set m [medoid $items]
   if {$up ne {}} { set m [list [expr {([lindex $m 0]+[lindex $up 0])/2}] [expr {([lindex $m 1]+[lindex $up 1])/2}]] }
   if {$i == $home} {
    set drv $S
    if {$movable} {seat $S {*}$m}
    # no cluster on S's own tap: S serves the nearest cluster and joins its tap (same clock, other tap tree)
    if {$k ne [$sck getName]} { set ct [clkterm $S]; $ct disconnect; $ct connect [$blk findNet $k] }
    set pnet [odb::dbNet_create $blk [uniq $blk "[$S getName]_rt_q"]]
    $o disconnect; $o connect $pnet
    # S's old net keeps nothing: its leaves are re-pointed below; dangling tree is removed later
   } else {
    set cn [uniq $blk "[$S getName]_rtap_${k}_rt$i"]
    set drv [odb::dbInst_create $blk [$S getMaster] $cn]
    foreach it [$S getITerms] {
     set mt [[$it getMTerm] getName]
     if {[$it isOutputSignal] || $mt in {CLK CLKN}} continue
     if {[$it getNet] ne "NULL"} {[$drv findITerm $mt] connect [$it getNet]}
    }
    set kn [$blk findNet $k]
    [$drv findITerm [[[clkterm $S] getMTerm] getName]] connect $kn
    set pnet [odb::dbNet_create $blk [uniq $blk "${cn}_q"]]
    [$drv findITerm $omt] connect $pnet
    seat $drv {*}$m
    incr ncopy
   }
   set nnet {}
   foreach it $items {
    lassign [lindex $it 2] lt par
    if {$par} {
     if {$nnet eq {}} {
      if {$im eq "NULL"} {error "OT_RST_TREE no INV master"}
      set iv [odb::dbInst_create $blk $im [uniq $blk "[$drv getName]_rtinv"]]
      foreach t [$iv getITerms] {
       if {[$t isInputSignal]} {$t connect $pnet}
      }
      set nnet [odb::dbNet_create $blk [uniq $blk "[$drv getName]_rt_qn"]]
      foreach t [$iv getITerms] { if {[$t isOutputSignal]} {$t connect $nnet} }
      seat $iv {*}$m
      incr ninv
     }
     $lt disconnect; $lt connect $nnet
    } else {
     $lt disconnect; $lt connect $pnet
    }
    set d [dist [ctr $drv] [list [lindex $it 0] [lindex $it 1]]]
    if {$d > $after} {set after $d}
   }
   incr i
  }
  # remove the now load-less transparent tree (iterate: deepest first)
  set removed 0
  set changed 1
  while {$changed} {
   set changed 0; set keep {}
   foreach t $tree {
    if {$t eq ""} continue
    set loads 0
    foreach ot [outs $t] { foreach x [[$ot getNet] getITerms] { if {![$x isOutputSignal]} {incr loads} } }
    if {$loads == 0} {
     set onets {}
     foreach ot [outs $t] {lappend onets [$ot getNet]}
     set inets {}
     foreach x [$t getITerms] { if {[$x isInputSignal] && [$x getNet] ne "NULL"} {lappend inets [$x getNet]} }
     odb::dbInst_destroy $t
     foreach n $onets { if {[llength [$n getITerms]] == 0 && [llength [$n getBTerms]] == 0} {odb::dbNet_destroy $n} }
     foreach n $inets { if {[llength [$n getITerms]] == 0 && [llength [$n getBTerms]] == 0} {odb::dbNet_destroy $n} }
     incr removed; set changed 1
    } else {lappend keep $t}
   }
   set tree $keep
  }
  return [list $ncopy $ninv $removed $before $after]
 }
 proc d_driver {S} {
  set d [$S findITerm D]
  if {$d eq "NULL" || [$d getNet] eq "NULL"} {return {}}
  set n [$d getNet]
  for {set k 0} {$k < 6} {incr k} {
   set drv {}
   foreach it [$n getITerms] { if {[$it isOutputSignal]} {set drv [$it getInst]; break} }
   if {$drv eq {}} {return {}}
   if {[is_dff $drv]} {return $drv}
   if {![is_tr $drv]} {return {}}
   set n {}
   foreach it [$drv getITerms] { if {[$it isInputSignal] && [$it getNet] ne "NULL"} {set n [$it getNet]} }
   if {$n eq {}} {return {}}
  }
  return {}
 }
 # D reaches a port (through INV/BUF): a boundary capture register, never copied (its port leg would grow)
 proc port_fed {inst} {
  set d [$inst findITerm D]
  if {$d eq "NULL" || [$d getNet] eq "NULL"} {return 0}
  set n [$d getNet]
  for {set k 0} {$k < 6} {incr k} {
   if {[llength [$n getBTerms]]} {return 1}
   set drv {}
   foreach it [$n getITerms] { if {[$it isOutputSignal]} {set drv [$it getInst]; break} }
   if {$drv eq {} || ![is_tr $drv]} {return 0}
   set n {}
   foreach it [$drv getITerms] { if {[$it isInputSignal] && [$it getNet] ne "NULL"} {set n [$it getNet]} }
   if {$n eq {}} {return 0}
  }
  return 0
 }
 proc const_d {inst} {
  set d [$inst findITerm D]
  if {$d eq "NULL" || [$d getNet] eq "NULL"} {return 1}
  foreach it [[$d getNet] getITerms] {
   if {[$it isOutputSignal] && [string match TIE* [mname [$it getInst]]]} {return 1}
  }
  return 0
 }
 proc run {} {
  variable taken; variable sw
  set blk [ord::get_db_block]; set db [ord::get_db]
  set dbu [$blk getDefUnits]
  set fan [env OT_RST_TREE_FANOUT 16]
  set rad [expr {round([env OT_RST_TREE_RADIUS_UM 150] * $dbu)}]
  set hp [expr {2 * $rad}]
  set minspan [expr {round([env OT_RST_TREE_MIN_SPAN_UM 300] * $dbu)}]
  set reach [expr {round([env OT_RST_TREE_REACH_UM 405] * $dbu)}]
  set ldepth [env OT_RST_TREE_LAUNCH_DEPTH 2]
  set ronly [expr {[env OT_RST_TREE_REPORT_ONLY 0] eq "1"}]
  set taps {}
  if {[info exists ::ct_taps]} { foreach tp $::ct_taps { dict set taps [[lindex $tp 1] getName] 1 } }
  set sw [site_w $blk]
  set taken {}
  foreach inst [$blk getInsts] { lassign [$inst getLocation] x y; dict set taken "$x,$y" 1 }
  # candidate reset sources (collected before any edit)
  set cand {}; set nineligible 0
  foreach inst [$blk getInsts] {
   if {![is_dff $inst]} continue
   set os [outs $inst]
   if {[llength $os] != 1} continue
   set leaves {}; set tree {}
   if {![walk [[lindex $os 0] getNet] 0 0 leaves tree]} {
    # a port, macro pin or dont-touch cell/net in the tree: left as is, reported when it is a reset source
    if {[n_async $leaves] >= 2} {puts "OT_RST_TREE skip [$inst getName] level 0: port/macro/dont_touch in tree"; incr nineligible}
    continue
   }
   if {[n_async $leaves] < 2} continue
   set pts {}
   foreach l $leaves {lappend pts [ctr [[lindex $l 0] getInst]]}
   lassign [span $pts] x0 y0 x1 y1
   set far 0; set sp [ctr $inst]
   foreach p $pts { set d [dist $sp $p]; if {$d > $far} {set far $d} }
   if {($x1-$x0)+($y1-$y0) < $minspan && $far <= $rad} continue
   dict set cand [$inst getName] $leaves
  }
  # order: a source whose leaves contain other candidates comes after them
  set order {}; set done {}
  set names [lsort [dict keys $cand]]
  set guard 0
  while {[llength $order] < [llength $names] && $guard < 64} {
   incr guard
   foreach n $names {
    if {[dict exists $done $n]} continue
    set ready 1
    foreach l [dict get $cand $n] {
     set ln [[[lindex $l 0] getInst] getName]
     if {$ln ne $n && [dict exists $cand $ln] && ![dict exists $done $ln]} {set ready 0; break}
    }
    if {$ready} {lappend order $n; dict set done $n 1}
   }
  }
  foreach n $names { if {![dict exists $done $n]} {lappend order $n} }
  set js {}; set tot {sources 0 copies 0 invs 0 removed 0 skipped 0 launch 0 depth_need 0}
  set work {}
  foreach n $order {lappend work [list $n 0]}
  set seen {}
  while {[llength $work]} {
   set w [lindex $work 0]; set work [lrange $work 1 end]
   lassign $w n lv
   if {[dict exists $seen $n]} continue
   dict set seen $n 1
   set S [$blk findInst $n]
   if {$S eq "NULL"} continue
   # async level: local clusters (fan-out and radius caps); launch levels feed D pins, a synchronous leg: clusters up to the reach
   set a [expr {$lv == 0 ? [analyse $blk $S $taps $fan $hp 1] : [analyse $blk $S $taps $fan [expr {max($hp, $reach)}] 0]}]
   if {![dict get $a ok]} {
    puts "OT_RST_TREE skip $n level $lv: [dict get $a reason]"
    dict incr tot skipped; continue
   }
   set ncl [llength [dict get $a clusters]]
   set nl [llength [dict get $a leaves]]
   if {$lv > 0 && $ncl <= 1} continue
   if {$ronly} {
    set sp [ctr $S]; set before 0
    foreach l [dict get $a leaves] { set d [dist $sp [ctr [[lindex $l 0] getInst]]]; if {$d > $before} {set before $d} }
    set res [list [expr {$ncl-1}] 0 0 $before -1]
   } else {
    set res [build $blk $db $S $a $taps $lv]
   }
   lassign $res nc ni nr b af
   dict incr tot sources; dict incr tot copies $nc; dict incr tot invs $ni; dict incr tot removed $nr
   if {$lv > 0} {dict incr tot launch}
   set need [expr {$af > $reach ? 1 : 0}]
   if {$need} {dict incr tot depth_need}
   set line [format "OT_RST_TREE src %s level %d leaves %d async %d clusters %d copies %d invs %d bufs_removed %d max_leg_um %.1f -> %.1f%s" \
     $n $lv $nl [n_async [dict get $a leaves]] $ncl $nc $ni $nr [expr {$b/double($dbu)}] [expr {$af/double($dbu)}] [expr {$need ? " DEPTH_NEED" : ""}]]
   puts $line
   lappend js [format {{"src":"%s","level":%d,"leaves":%d,"clusters":%d,"copies":%d,"max_leg_before_um":%.1f,"max_leg_after_um":%.1f,"depth_need":%d}} \
     [string map {\\ \\\\ \" \\\"} $n] $lv $nl $ncl $nc [expr {$b/double($dbu)}] [expr {$af/double($dbu)}] $need]
   # LAUNCH: the D driver of S, when it is a movable non-synchroniser DFF
   if {!$ronly && $lv < $ldepth} {
    set L [d_driver $S]
    if {$L ne {} && [$L getPlacementStatus] eq "PLACED" && ![const_d $L] && ![port_fed $L]} { lappend work [list [$L getName] [expr {$lv+1}]] }
   }
  }
  puts [format "OT_RST_TREE_SUMMARY candidates %d sources %d launch %d copies %d invs %d bufs_removed %d skipped %d depth_need %d fanout %d radius_um %s report_only %d" \
    [dict size $cand] [dict get $tot sources] [dict get $tot launch] [dict get $tot copies] [dict get $tot invs] [dict get $tot removed] [expr {[dict get $tot skipped] + $nineligible}] [dict get $tot depth_need] $fan [env OT_RST_TREE_RADIUS_UM 150] $ronly]
  set jp [env OT_RST_TREE_JSON [expr {[info exists ::env(REPORTS_DIR)] ? "$::env(REPORTS_DIR)/rst_tree.json" : ""}]]
  if {$jp ne ""} {
   set f [open $jp w]; puts $f "\{\"schema\":\"opentallas.rst_tree.v1\",\"report_only\":$ronly,\"sources\":\[[join $js ,]\]\}"; close $f
  }
  if {!$ronly && [env OT_RST_TREE_REPAIR 1] eq "1" && [dict get $tot sources] > 0} {
   set n0 [llength [$blk getInsts]]
   estimate_parasitics -placement
   repair_design -max_wire_length [env OT_RST_TREE_REPAIR_WIRE_UM 300]
   puts "OT_RST_TREE_REPAIR buffers [expr {[llength [$blk getInsts]] - $n0}]"
  }
 }
}
if {[info exists ::env(OT_RST_TREE)] && $::env(OT_RST_TREE) eq "1"} { ::ot_rst_tree::run }
