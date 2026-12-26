# TOOL-RESET T2 (FABLE-TOOLING 11-28, owner "do all the tooling"): placement-driven reset tree synthesiser.  Kits: default on (gen_phys.rst_tree_cfg, COORD 506f8ff); here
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
#      repair buffers included), with polarity parity.  A dont-touch cell, or a transparent cell whose output net is
#      dont-touch or carries a port, is PINNED: it and its subtree stay as they are and its input pin is a leaf at its
#      parity (OT_RST_TREE pinned line).  A port on S's own net keeps S on that net; only a dont-touch source net makes S
#      ineligible (OT_RST_TREE skip).
#   2. group leaves by the clock-tap net of their flop (launch and capture on one tree; leaves without a tap clock join
#      S's own clock group), then recursive median bisection until each cluster has <= OT_RST_TREE_FANOUT (16) leaves
#      and a half-perimeter <= 2 x OT_RST_TREE_RADIUS_UM (150).
#   3. each cluster gets one driver: the cluster nearest S reuses S (S moves only if PLACED), every other one a copy
#      <S>_rtap_<tap>_rt<k> (same master, same D/RESETN/SETN nets, CLK on the cluster's tap; lec.py TAP_CLONE pairs it with
#      S as a duplicate register), plus one INV when the cluster has inverted leaves.  Seat = the cluster's medoid leaf
#      (a legal std-cell area, not a plan point), stepped by whole sites to a unique origin (native CTS one-sink-per-xy).
#   4. the old transparent tree is deleted once it has no loads (buffers only; no register, no cycle change).
#   5. LAUNCH (OT_RST_TREE_LAUNCH_DEPTH, default 3): S's D net now feeds S and its copies (clusters here: on L's own clock tap,
#      half-perimeter up to OT_RST_TREE_REACH_UM, at most OT_RST_TREE_LAUNCH_FANOUT (4) loads, so the tree TAPERS: the fixed
#      launcher drives 2-4 first-stage copies, x3-4 per level, the last stage one copy per tap cluster).  EQUAL LEGS
#      (C-LPAD-RESET-LONG-PATH, S81-INT-R3-BITORDER 11-29): the ANCHOR is the first D driver up the chain that is not treed
#      (guard-stopped, e.g. the port-fed bin register, or beyond the launch depth); a level-lv copy sits at 1/(alev-lv+1) of the
#      Manhattan path from its cluster toward the anchor, so the legs anchor -> ... -> cluster come out equal (halfway when the
#      anchor is the next stage up).  A launch stage with one cluster is not split but RE-SEATED to that point when it is
#      OT_RST_TREE_RESEAT_UM (50) or more away (t12: two lane-pad stages 108 um apart covered none of 1,375 um), and the walk
#      goes on up either way.  LATCH: a latch as the final driver of async pins (lockup-on reset relay rows, t27 -442 ps) is
#      never a tree source and is reported (OT_RST_TREE latch_async ... LOCKUP_FALSE, summary latch_async) for the bind.
#      When S's D driver L is a DFF that
#      is not FIRM/LOCKED (pin registers stay), whose D is not a TIE (synchroniser first stages stay) and whose D does not come
#      from a port through INV/BUF (boundary capture registers stay, their port leg must not grow), L is treated as a
#      source of the same kind with its own loads as leaves (async or not), so the copies' D legs are re-clustered too.
#   Depth is the bound one: every leaf keeps its exact stage count (copies are the same stage).  A leg still longer than
#   OT_RST_TREE_REACH_UM (405) after the tree is reported as DEPTH_NEED (feedback to the bind: one more relay stage).
#   6. OT_RST_TREE_REPAIR (default 1): estimate_parasitics -placement + plain repair_design (design-wide; flow margins only
#      with OT_RST_TREE_REPAIR_MARGINS=1, -max_wire_length only with OT_RST_TREE_REPAIR_WIRE_UM > 0).
#   7. ROUNDS (OT_RST_TREE_ROUNDS, default 3): the census is re-taken on the edited netlist until a round changes nothing,
#      so a source widened by this pass's own copies is treed too.  D LEGS: every placed driver against its D launcher;
#      a leg over the reach is reported (OT_RST_TREE dleg ... DEPTH_NEED); xtap_d counts D arcs left between two taps.
#   GUARD (level 0 and launch): synchroniser first/second stages, port-fed D or RESETN/SETN, FIRM/LOCKED and dont-touch
#   registers are never copied or moved (OT_RST_TREE skip ... names why).  HB* hold cells are pinned, never deleted.
#   Order in pre_cts.tcl: after reset_taps.tcl rt_postplace (its re-pointing must come first), so its OT_RESET_LEAF
#   lines describe the netlist BEFORE this pass; OT_RST_TREE lines are the post-edit record.
#   KEEP-BETTER (COORD 506f8ff, OT_RST_TREE_KEEP_BETTER default 1): every source edit runs inside an OpenDB ECO; the worst
#   setup (slack_max) and the worst hold / removal (slack_min) over the edit's scope pins (S's pins, its leaves, every driver the
#   edit made) are measured on placement parasitics before and after.  An edit that makes either worse by more than
#   OT_RST_TREE_KEEP_EPS_PS (1 ps) is undone; on the hold / removal side only when it also ends below -OT_RST_TREE_KEEP_HOLD_FLOOR_PS
#   (100 ps): pre-CTS hold/removal of a few tens of ps is what the post-CTS removal repair and hold repair fix, setup is not
#   (t12 c085: the q[0] edit took setup -664 -> -587 and removal +103 -> -84, and the old rule undid it and every launch stage).  The "after" side is judged REPAIRED (OT_RST_TREE_LOCAL_REPAIR, default 1):
#   rsz::repair_net_cmd on the edit's own nets inside the ECO, so a copy net is not judged as an unbuffered wire.  An undone
#   edit prints an OT_RST_TREE keep_stock line: that net keeps the stock netlist and the stock repair.
#   (KV t4 B8: the tree without this rule took the u_rrl half-cycle relay paths from GRT clk -9.37 to -79.73.)
# OT_RST_TREE_REPORT_ONLY=1: steps 1-2 only (level 0, one round), report what would change.  Report: one OT_RST_TREE line per source, one summary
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
 proc is_hb {inst} { return [string match HB* [mname $inst]] }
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
 # Transparent tree below a net, with pinning.  leaves = {iterm parity}: ordinary load pins, plus PINNED points that keep
 # their own subtree untouched and only need the source at that parity on their input:
 #   - a dont-touch cell: its input pin is a leaf (the cell and everything below it stay as they are);
 #   - a transparent cell T whose output net is dont-touch, carries a port, or is too deep: T and its subtree stay, T's
 #     input pin is a leaf;
 #   - a macro (block) input pin is an ordinary leaf (re-pointing a load pin is safe for any master).
 # tree = transparent insts that may be removed once load-less; whys = what was pinned and why.
 proc pwalk {net par depth leavesV treeV whysV} {
  upvar $leavesV leaves $treeV tree $whysV whys
  if {[dnt_net $net]} {lappend whys "dont_touch net [$net getName]"; return 0}
  if {[llength [$net getBTerms]]} {lappend whys "port on [$net getName]"; return 0}
  if {$depth > 32} {lappend whys "depth > 32 at [$net getName]"; return 0}
  # a load that may not be re-pointed (dont-touch leaf, clock pin) keeps this whole net: its driver is pinned by the caller
  if {[ploads $net $par $depth leaves tree whys]} {return 0}
  return 1
 }
 # -> 1 when a load of net may not be re-pointed (the net must stay as it is); such loads are not leaves
 proc ploads {net par depth leavesV treeV whysV} {
  upvar $leavesV leaves $treeV tree $whysV whys
  set stuck 0
  foreach it [$net getITerms] {
   if {[$it isOutputSignal]} continue
   set inst [$it getInst]
   set mt [[$it getMTerm] getName]
   if {[dnt_inst $inst] && ([[$inst getMaster] isBlock] || ![is_tr $inst])} {lappend whys "dont_touch load [$inst getName]/$mt"; set stuck 1; continue}
   if {$mt in {CLK CLKN} && ![is_tr $inst]} {lappend whys "clock pin [$inst getName]/$mt"; set stuck 1; continue}
   if {[[$inst getMaster] isBlock] || ![is_tr $inst]} {lappend leaves [list $it $par]; continue}
   if {[dnt_inst $inst]} {lappend whys "dont_touch cell [$inst getName]"; lappend leaves [list $it $par]; continue}
   if {[is_hb $inst]} {lappend whys "hold cell [$inst getName]"; lappend leaves [list $it $par]; continue}
   set nl [llength $leaves]; set nt [llength $tree]
   set p2 [expr {[is_inv $inst] ? 1 - $par : $par}]
   set ok 1
   foreach o [outs $inst] { if {![pwalk [$o getNet] $p2 [expr {$depth+1}] leaves tree whys]} {set ok 0} }
   if {$ok} {
    lappend tree $inst
   } else {
    # pin T: drop what was collected below it, T's input becomes the leaf
    set leaves [lrange $leaves 0 [expr {$nl-1}]]; set tree [lrange $tree 0 [expr {$nt-1}]]
    lappend leaves [list $it $par]
   }
  }
  return $stuck
 }
 # S's output net -> {ok leaves tree whys keepnet}; ok 0 only for a dont-touch source net (leaves still counted, for the
 # report); keepnet 1 when the source net carries a port or a load that may not move (S keeps driving it; its home
 # cluster joins it there).
 proc branches {net} {
  set leaves {}; set tree {}; set whys {}
  set stuck [ploads $net 0 0 leaves tree whys]
  if {[dnt_net $net]} {return [list 0 $leaves $tree [list "dont_touch net [$net getName]"] 0]}
  set kn [expr {[llength [$net getBTerms]] > 0 || $stuck}]
  if {[llength [$net getBTerms]]} {lappend whys "port on [$net getName]"}
  return [list 1 $leaves $tree $whys $kn]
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
  set r [dict create ok 0 reason "" leaves {} tree {} out {} whys {} keepnet 0]
  set os [outs $S]
  if {[llength $os] != 1} {dict set r reason "outputs=[llength $os]"; return $r}
  set o [lindex $os 0]
  lassign [branches [$o getNet]] bok leaves tree whys keepnet
  if {!$bok} {dict set r reason [lindex $whys 0]; return $r}
  if {[llength $leaves] == 0} {dict set r reason "no loads"; return $r}
  dict set r whys $whys; dict set r keepnet $keepnet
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
 # (x y) is the wanted CENTRE; the inst's lower-left goes on a row at a site, outside macros, at an origin no other cell
 # has (native CTS: one sink per xy); detailed_placement legalises the rest
 proc seat {inst x y} {
  variable taken; variable sw; variable rowsy; variable rowys; variable macros
  foreach m $macros {
   lassign $m mx0 my0 mx1 my1
   if {$x > $mx0 && $x < $mx1 && $y > $my0 && $y < $my1} {
    set dl [expr {$x-$mx0}]; set dr [expr {$mx1-$x}]; set db [expr {$y-$my0}]; set dt [expr {$my1-$y}]
    set dm [tcl::mathfunc::min $dl $dr $db $dt]
    if {$dm == $dl} {set x [expr {$mx0-$sw}]} elseif {$dm == $dr} {set x [expr {$mx1+$sw}]} elseif {$dm == $db} {set y [expr {$my0-1}]} else {set y [expr {$my1+1}]}
   }
  }
  set b [$inst getBBox]
  set w [expr {[$b xMax]-[$b xMin]}]; set h [expr {[$b yMax]-[$b yMin]}]
  set lx [expr {$x - $w/2}]; set ly [expr {$y - $h/2}]
  if {[llength $rowys]} {
   # nearest row SEGMENT in Manhattan distance (y offset + x distance to the segment's legal span), not just nearest y
   set lo 0; set hi [expr {[llength $rowys]-1}]
   while {$lo < $hi} { set mid [expr {($lo+$hi)/2}]; if {[lindex $rowys $mid] < $ly} {set lo [expr {$mid+1}]} else {set hi $mid} }
   set best {}; set bd -1
   for {set k [expr {max(0,$lo-1)}]} {$k < [llength $rowys]} {incr k} {
    set ry [lindex $rowys $k]; set dy [expr {abs($ry-$ly)}]
    if {$ry > $ly && $bd >= 0 && $dy > $bd} break
    foreach sg [dict get $rowsy $ry] {
     lassign $sg sx0 sx1
     if {$sx1 - $sx0 < $w} continue
     set dx [expr {$lx < $sx0 ? $sx0-$lx : ($lx+$w > $sx1 ? $lx+$w-$sx1 : 0)}]
     if {$bd < 0 || $dy+$dx < $bd} {set bd [expr {$dy+$dx}]; set best [list $ry $sx0 $sx1]}
    }
   }
   for {set k [expr {min($lo-2,[llength $rowys]-1)}]} {$k >= 0} {incr k -1} {
    set ry [lindex $rowys $k]; set dy [expr {abs($ry-$ly)}]
    if {$bd >= 0 && $dy > $bd} break
    foreach sg [dict get $rowsy $ry] {
     lassign $sg sx0 sx1
     if {$sx1 - $sx0 < $w} continue
     set dx [expr {$lx < $sx0 ? $sx0-$lx : ($lx+$w > $sx1 ? $lx+$w-$sx1 : 0)}]
     if {$bd < 0 || $dy+$dx < $bd} {set bd [expr {$dy+$dx}]; set best [list $ry $sx0 $sx1]}
    }
   }
   lassign $best ry rx0 rx1
   set ly $ry
   set lx [expr {$rx0 + (($lx-$rx0)/$sw)*$sw}]
   if {$lx < $rx0} {set lx $rx0}
   if {$lx + $w > $rx1} {set lx [expr {$rx0 + (($rx1-$w-$rx0)/$sw)*$sw}]}
   set dir $sw
   while {[dict exists $taken "$lx,$ly"]} {
    incr lx $dir
    if {$lx + $w > $rx1} {set dir [expr {-$sw}]; set lx [expr {$lx - 2*$sw}]}
    if {$lx < $rx0} break
   }
  } else {
   while {[dict exists $taken "$lx,$ly"]} {incr lx $sw}
  }
  dict set taken "$lx,$ly" 1
  $inst setLocation $lx $ly; $inst setPlacementStatus PLACED
 }
 # EQUAL LEGS: the anchor of a level-lv stage S = the first D driver up its chain that this pass does not tree (a register the
 # guard stops, a register beyond the launch depth, or a non-register driver) -> {inst level} ({} = none, e.g. a port)
 proc anchor {S lv} {
  variable ldepth
  set X $S; set k $lv
  for {set g 0} {$g < 64} {incr g} {
   lassign [back_through [$X findITerm D]] kd u
   if {$kd ni {dff logic} || $u eq {}} {return {}}
   if {$kd ne "dff" || $k >= $ldepth || [guard $u] ne ""} {return [list $u [expr {$k+1}]]}
   set X $u; incr k
  }
  return {}
 }
 # seat point of a level-lv driver for cluster point m: 1/(alev-lv+1) of the way from m to the anchor (lv 0: m itself)
 proc legpt {S lv m} {
  if {$lv == 0} {return $m}
  set an [anchor $S $lv]
  if {$an eq {}} {return $m}
  lassign $an A al
  set nleg [expr {max(2, $al - $lv + 1)}]
  set up [ctr $A]
  return [list [expr {[lindex $m 0] + ([lindex $up 0]-[lindex $m 0])/$nleg}] [expr {[lindex $m 1] + ([lindex $up 1]-[lindex $m 1])/$nleg}]]
 }
 # LEG TAP (OT_RST_TREE_LEG_TAP, default 1; 0 = off): a launch copy whose equal-leg point lies outside its loads' tap box goes
 # on the tap whose sink box is nearest that point, so the seat stays inside a tap box (kv t4 B4 rule) AND the legs stay equal;
 # without it the box clamp pulls an upper stage back into its loads' tap and the anchor leg keeps that distance.  It breaks
 # the same-tap launch/capture contract (the D leg to its loads becomes tap-to-tap, counted in xtap_d).  Default on since the
 # t12 c085 tool-only pair (11-29, post-CTS): off keep-better refuses the launch stage and the lane-pad D leg stays 1356 um
 # (setup -663), on it is treed (760 um, setup -385 = a non-reset path); hold equal, recovery met in both.
 proc legtap {k p} {
  variable tapbox
  if {[env OT_RST_TREE_LEG_TAP 1] ne "1" || ![dict exists $tapbox $k]} {return $k}
  if {[boxd [dict get $tapbox $k] $p] == 0} {return $k}
  set best $k; set bd [boxd [dict get $tapbox $k] $p]
  dict for {tn b} $tapbox { set d [boxd $b $p]; if {$d < $bd} {set bd $d; set best $tn} }
  return $best
 }
 proc boxd {b p} {
  lassign $b x0 y0 x1 y1; lassign $p x y
  return [expr {max(0, $x0-$x, $x-$x1) + max(0, $y0-$y, $y-$y1)}]
 }
 # one-cluster launch stage: re-seat only when it is PLACED and its equal-leg point is >= OT_RST_TREE_RESEAT_UM away
 proc reseat_far {S a lv dbu} {
  if {[$S getPlacementStatus] ne "PLACED"} {return 0}
  lassign [lindex [dict get $a clusters] 0] k items
  set m [legpt $S $lv [medoid $items]]
  set m [inbox [legtap $k $m] $m]
  return [expr {[dist $m [ctr $S]] >= [env OT_RST_TREE_RESEAT_UM 50] * $dbu}]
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
  # LAUNCH levels (lv > 0): the copy sits on the equal-leg point between its cluster and the chain's anchor (legpt)
  set ncopy 0; set ninv 0; set after 0; set i 0; set oldnets {}; variable drivers; variable newnets
  set movable [expr {[$S getPlacementStatus] eq "PLACED"}]
  foreach c $cls {
   lassign $c k items
   set m [legpt $S $lv [medoid $items]]
   if {$lv > 0} {set k [legtap $k $m]}
   if {$i == $home} {
    set drv $S
    set m [inbox $k $m]
    if {$movable} {seat $S {*}$m}
    # no cluster on S's own tap: S serves the nearest cluster and joins its tap (same clock, other tap tree)
    # (a clock pin clock_taps pinned stays on its net)
    if {$k ne [$sck getName] && !([info exists ::ct_pinned] && [dict exists $::ct_pinned [clkterm $S]])} {
     set ct [clkterm $S]; $ct disconnect; $ct connect [$blk findNet $k]
    }
    if {[dict get $a keepnet]} {
     # S's net carries a port: S keeps driving it; the home cluster joins it there
     set pnet [$o getNet]
     dict set newnets [$pnet getName] 1
    } else {
     set onet [$o getNet]
     set pnet [odb::dbNet_create $blk [uniq $blk "[$S getName]_rt_q"]]
     dict set newnets [$pnet getName] 1
     $o disconnect; $o connect $pnet
     lappend oldnets [$onet getName]
    }
    # S's old net keeps nothing: its leaves are re-pointed below; dangling tree is removed later
   } else {
    regsub -all {[^A-Za-z0-9_]} $k _ ks
    set cn [uniq $blk "[$S getName]_rtap_${ks}_rt$i"]
    set drv [odb::dbInst_create $blk [$S getMaster] $cn]
    foreach it [$S getITerms] {
     set mt [[$it getMTerm] getName]
     if {[$it isOutputSignal] || $mt in {CLK CLKN}} continue
     # the copy is a new load on S's input nets (D, RESETN, SETN): they are in the repair scope too (t12 B3: 26 launch
     # copies left one INV with 92 loads, 1.7 ns slew, -5,213 ps setup, because the scoped repair held that net)
     if {[$it getNet] ne "NULL"} {[$drv findITerm $mt] connect [$it getNet]; dict set newnets [[$it getNet] getName] 1}
    }
    set kn [$blk findNet $k]
    [$drv findITerm [[[clkterm $S] getMTerm] getName]] connect $kn
    set pnet [odb::dbNet_create $blk [uniq $blk "${cn}_q"]]
    dict set newnets [$pnet getName] 1
    [$drv findITerm $omt] connect $pnet
    set m [inbox $k $m]
    seat $drv {*}$m
    incr ncopy
   }
   lappend drivers [list [$S getName] $drv]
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
      dict set newnets [$nnet getName] 1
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
  foreach nn $oldnets {
   set n [$blk findNet $nn]
   if {$n ne "NULL" && [llength [$n getITerms]] == 0 && [llength [$n getBTerms]] == 0} {odb::dbNet_destroy $n}
  }
  return [list $ncopy $ninv $removed $before $after]
 }
 # walk back from an input pin through INV/BUF/HB/CKINV (up to 32 cells) -> {kind inst}; kind: dff, const (TIE or
 # undriven), port, logic (any other cell, inst = that cell), none (pin unconnected)
 proc back_through {it} {
  if {$it eq "NULL" || [$it getNet] eq "NULL"} {return {none {}}}
  set n [$it getNet]
  for {set k 0} {$k <= 32} {incr k} {
   if {[llength [$n getBTerms]]} {return {port {}}}
   set drv {}
   foreach t [$n getITerms] { if {[$t isOutputSignal]} {set drv [$t getInst]; break} }
   if {$drv eq {}} {return {const {}}}
   if {[string match TIE* [mname $drv]]} {return {const {}}}
   if {[is_dff $drv]} {return [list dff $drv]}
   if {![is_tr $drv]} {return [list logic $drv]}
   set n {}
   foreach t [$drv getITerms] { if {[$t isInputSignal] && [$t getNet] ne "NULL"} {set n [$t getNet]} }
   if {$n eq {}} {return {const {}}}
  }
  return {logic {}}
 }
 proc d_driver {S} { lassign [back_through [$S findITerm D]] k i; return [expr {$k eq "dff" ? $i : {}}] }
 proc port_fed {inst} { return [expr {[lindex [back_through [$inst findITerm D]] 0] eq "port"}] }
 proc const_d {inst} { return [expr {[lindex [back_through [$inst findITerm D]] 0] in {const none}}] }
 # why S may not be copied or moved ("" = it may): every copy must be the SAME stage and see the same timed inputs.
 #   synchroniser first stage (constant D: its release is the asynchronous sample) and second stage (D from a first stage:
 #   it resolves metastability) - copies would each resolve on their own and could leave reset on different cycles;
 #   a port-fed D or async pin (boundary capture: the port leg would grow); FIRM/LOCKED (pin registers); dont-touch S or a
 #   dont-touch input net (copies must connect to it).
 # SYNC CONTRACT: the tree drives only from a synchroniser's FINAL-stage output; no stage of the chain is ever copied.
 # A stage is any flop within OT_RST_TREE_SYNC_STAGES (default 2 = ot_rst_relay SYNC_STAGES) register-to-register hops
 # of a constant D, or any flop named sync_q (the async_reg chain of ot_rst_relay / ot_reset_sync) whatever its depth.
 proc sync_stage {inst} {
  if {[string match *sync_q* [$inst getName]]} {return "synchroniser stage (async_reg chain [$inst getName])"}
  set cur $inst
  set n [env OT_RST_TREE_SYNC_STAGES 2]
  for {set k 1} {$k <= $n} {incr k} {
   lassign [back_through [$cur findITerm D]] kd u
   if {$kd in {const none}} {
    if {$k == 1} {return "synchroniser first stage (constant D)"}
    if {$k == 2} {return "synchroniser second stage (D from first stage [$cur getName])"}
    return "synchroniser stage $k (D chain to a constant through [$cur getName])"
   }
   if {$kd ne "dff"} {return ""}
   set cur $u
  }
  return ""
 }
 proc guard {S} {
  if {[dnt_inst $S]} {return "dont_touch source"}
  if {[$S getPlacementStatus] in {FIRM LOCKED COVER}} {return "fixed source ([$S getPlacementStatus])"}
  set ss [sync_stage $S]
  if {$ss ne ""} {return $ss}
  lassign [back_through [$S findITerm D]] k u
  if {$k eq "port"} {return "port-fed D"}
  foreach it [$S getITerms] {
   set mt [[$it getMTerm] getName]
   if {[$it isOutputSignal] || $mt in {CLK CLKN} || [$it getNet] eq "NULL"} continue
   if {[dnt_net [$it getNet]]} {return "dont_touch input net [[$it getNet] getName]"}
   if {$mt in {RESETN SETN} && [lindex [back_through $it] 0] eq "port"} {return "port-fed $mt"}
  }
  return ""
 }
 # every tap's sink box, taken BEFORE any edit: a driver put on a tap is seated inside its box, so the tap's CTS tree never
 # gains a far sink (kv_leaf t4 B4: a launch copy seated half-way to its launcher, outside its tap, gave that tap 392 ps
 # latency and -304 ps hold on flops sharing the branch)
 proc tapboxes {taps} {
  variable tapbox {}
  dict for {tn _} $taps {
   set net [[ord::get_db_block] findNet $tn]
   if {$net eq "NULL"} continue
   set x0 {}; set y0 {}; set x1 {}; set y1 {}
   foreach it [$net getITerms] {
    if {[$it isOutputSignal]} continue
    lassign [ctr [$it getInst]] x y
    if {$x0 eq {} || $x < $x0} {set x0 $x}; if {$x1 eq {} || $x > $x1} {set x1 $x}
    if {$y0 eq {} || $y < $y0} {set y0 $y}; if {$y1 eq {} || $y > $y1} {set y1 $y}
   }
   if {$x0 ne {}} {dict set tapbox $tn [list $x0 $y0 $x1 $y1]}
  }
 }
 proc inbox {k p} {
  variable tapbox
  if {![dict exists $tapbox $k]} {return $p}
  lassign [dict get $tapbox $k] x0 y0 x1 y1
  lassign $p x y
  return [list [expr {min(max($x,$x0),$x1)}] [expr {min(max($y,$y0),$y1)}]]
 }
 # seat geometry: rows (std-cell area) and macro boxes, read once per run
 # rows are segmented around macros (many segments share one y): rowsy = y -> {x0 x1 ...}, rowys = sorted unique y
 proc geom {blk} {
  variable rowsy {}; variable rowys {}; variable macros {}
  foreach r [$blk getRows] { set b [$r getBBox]; dict lappend rowsy [$b yMin] [list [$b xMin] [$b xMax]] }
  set rowys [lsort -integer [dict keys $rowsy]]
  foreach i [$blk getInsts] {
   if {[[$i getMaster] isBlock]} { set b [$i getBBox]; lappend macros [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]] }
  }
 }
 # candidate reset sources on the CURRENT netlist: DFFs whose output reaches >= 2 async pins, async loads >= a quarter of
 # all its leaves (a data register with a couple of SETN loads is not a reset source), spread wider than min_span or with
 # a leaf beyond the radius.  -> dict name -> leaves
 proc scan {blk minspan rad round reportedV ninelV taps} {
  upvar $reportedV reported $ninelV nineligible
  set cand {}
  foreach inst [$blk getInsts] {
   if {![is_dff $inst]} continue
   set os [outs $inst]
   if {[llength $os] != 1} continue
   lassign [branches [[lindex $os 0] getNet]] bok leaves tree whys keepnet
   set na [n_async $leaves]
   if {$na < 2 || 4 * $na < [llength $leaves]} continue
   set n [$inst getName]
   set first [expr {![dict exists $reported $n]}]
   dict set reported $n 1
   if {!$bok} {
    if {$first} {puts "OT_RST_TREE skip $n level 0: [lindex $whys 0]"; incr nineligible}
    continue
   }
   set pts {}
   foreach l $leaves {lappend pts [ctr [[lindex $l 0] getInst]]}
   lassign [span $pts] x0 y0 x1 y1
   set far 0; set sp [ctr $inst]
   foreach p $pts { set d [dist $sp $p]; if {$d > $far} {set far $d} }
   # an async leaf on another clock tap than its tap-clocked source (e.g. a launch copy that inherited its RESETN net from a
   # cluster on another tap) is a candidate too, however near: the rebuild gives it a driver on its own tap
   set xt 0
   set sc [clknet $inst]
   if {$sc ne {} && [dict exists $taps [$sc getName]]} {
    foreach l $leaves {
     set lit [lindex $l 0]
     if {[[$lit getMTerm] getName] ni {RESETN SETN}} continue
     set lc [clknet [$lit getInst]]
     if {$lc ne {} && [dict exists $taps [$lc getName]] && [$lc getName] ne [$sc getName]} {set xt 1; break}
    }
   }
   if {!$xt && ($x1-$x0)+($y1-$y0) < $minspan && $far <= $rad} continue
   set g [guard $inst]
   if {$g ne ""} {
    if {$first} {puts "OT_RST_TREE skip $n level 0: $g"; incr nineligible}
    continue
   }
   if {$first && [llength $whys]} {puts "OT_RST_TREE pinned $n: [llength $whys] point(s) kept as is, first: [lindex $whys 0]"}
   dict set cand $n $leaves
  }
  return $cand
 }
 # KEEP-BETTER helpers: scope pin names of an edit, and the worst max / min slack over a pin name list ("" = no timed pin)
 proc scope_names {S a} {
  set out {}
  foreach it [$S getITerms] {lappend out "[$S getName]/[[$it getMTerm] getName]"}
  foreach l [dict get $a leaves] {
   set it [lindex $l 0]
   if {[catch {lappend out "[[$it getInst] getName]/[[$it getMTerm] getName]"}]} continue
  }
  return $out
 }
 proc inst_names {inst} {
  set out {}
  if {[catch {set its [$inst getITerms]}]} {return $out}
  foreach it $its {lappend out "[$inst getName]/[[$it getMTerm] getName]"}
  return $out
 }
 proc worst {names mm} {
  set w ""
  foreach nm $names {
   if {[catch {set p [sta::find_pin $nm]}] || $p eq "" || $p eq "NULL"} continue
   if {[catch {set v [get_property $p slack_$mm]}] || ![string is double -strict $v]} continue
   if {$w eq "" || $v < $w} {set w $v}
  }
  return $w
 }
 # repair_design on single nets (rsz::repair_net_cmd: buffer + resize the driver for slew / cap / fanout); the instances it
 # adds are inside the edit's ECO, so an undo removes them too.  -> {repaired failed}
 proc local_repair {names} {
  set ok 0; set bad 0
  foreach nm $names {
   if {[catch {set n [sta::find_net $nm]}] || $n eq "" || $n eq "NULL"} continue
   if {[catch {rsz::repair_net_cmd $n 0 0 0} e]} {incr bad; puts "OT_RST_TREE local_repair $nm failed: $e"} else {incr ok}
  }
  return [list $ok $bad]
 }
 # LOCAL ESTIMATE (12-25, svc_lo t6: 291 estimates of all 1.41 M nets, each followed by a full timing update, = 5.4 h before the clock tree).
 # An edit changes the wires of the nets on the cells it makes, moves, resizes or re-connects, and of no other net.  Only those are estimated again.
 #   OT_RST_TREE_EST = local (default) | full (every net after every edit, as before) | check (local, then full, and the slacks compared: OT_RST_TREE_EST_CHECK)
 # How it stays the same as a full estimate (OpenROAD 26Q3 est/src/EstimateParasitics.cpp):
 #   - a full estimate leaves the estimator listening to netlist edits; the next repair_net then stops with EST-0104.  quiet_guard, right after the full
 #     estimate, runs one repair_net on a net that needs none: its guard ends the listening, and empties the cache of net drivers (needed after every edit)
 #   - est::estimate_parasitic_net writes the wires but does not tell the timer; set_pi_model on the driver pin does (delaysInvalidFrom), then the estimate
 #     replaces the values it wrote
 # Anything unexpected (no quiet net, a net or driver the timer does not find) makes this and all later steps full ones.  The pass ends with a full estimate.
 proc touched {insts {out {}}} {
  set todo {}; set seen {}
  foreach i $insts {
   if {[catch {set its [$i getITerms]}]} continue
   foreach it $its { if {[$it getNet] ne "NULL"} {lappend todo [$it getNet]} }
  }
  while {[llength $todo]} {
   set net [lindex $todo end]; set todo [lrange $todo 0 end-1]
   set nn [$net getName]
   if {[dict exists $seen $nn]} continue
   dict set seen $nn 1
   if {[$net getSigType] in {POWER GROUND}} continue
   dict set out $nn 1
   if {[$net getSigType] eq "CLOCK"} continue
   foreach it [$net getITerms] {
    set inst [$it getInst]
    if {[$it isOutputSignal]} {
     foreach x [$inst getITerms] {
      if {[$x isOutputSignal] || [$x getNet] eq "NULL" || [[$x getMTerm] getName] in {CLK CLKN}} continue
      if {[is_tr $inst]} {lappend todo [$x getNet]} elseif {![[$inst getMaster] isBlock] && [[$x getNet] getSigType] ni {POWER GROUND}} {dict set out [[$x getNet] getName] 1}
     }
    } elseif {[is_tr $inst]} {
     foreach x [outs $inst] {lappend todo [$x getNet]}
    }
   }
  }
  return $out
 }
 # a net whose repair changes nothing: one flop output on one near flop or gate (no INV/BUF: those belong to trees); kept by name, looked for again when it is gone
 proc quiet_guard {} {
  variable quiet
  set blk [ord::get_db_block]
  if {$quiet ne "" && [$blk findNet $quiet] eq "NULL"} {set quiet ""}
  if {$quiet eq ""} {
   set max [expr {20*[$blk getDefUnits]}]
   foreach n [$blk getNets] {
    if {[$n getSigType] ne "SIGNAL" || [llength [$n getBTerms]] || [dnt_net $n]} continue
    set its [$n getITerms]
    if {[llength $its] != 2} continue
    set ok 1; set ds {}
    foreach it $its {
     set i [$it getInst]
     if {[[$i getMaster] isBlock]} {set ok 0; break}
     if {[$it isOutputSignal]} {lappend ds $i} elseif {[is_tr $i]} {set ok 0; break}
    }
    if {!$ok || [llength $ds] != 1 || ![is_dff [lindex $ds 0]]} continue
    if {[dist [ctr [[lindex $its 0] getInst]] [ctr [[lindex $its 1] getInst]]] > $max} continue
    set quiet [$n getName]; break
   }
   if {$quiet eq ""} {return 0}
  }
  set n [$blk findNet $quiet]
  set c0 [llength [$blk getInsts]]
  set m0 {}; foreach it [$n getITerms] {lappend m0 [mname [$it getInst]]}
  if {[catch {rsz::repair_net_cmd [sta::find_net $quiet] 0 0 0} err]} {puts "OT_RST_TREE_EST guard: $err"; return 0}
  set m1 {}; foreach it [$n getITerms] {lappend m1 [mname [$it getInst]]}
  if {[llength [$blk getInsts]] != $c0 || $m0 ne $m1} {error "OT_RST_TREE_EST: repair_net changed the net $quiet that needs no repair"}
  return 1
 }
 proc est_full {{why ""}} {
  variable nestfull; variable local
  if {$why ne ""} {puts "OT_RST_TREE_EST full from here on: $why"; set local 0}
  incr nestfull; estimate_parasitics -placement
 }
 proc est {names} {
  variable nest; variable nestnets; variable local
  incr nest
  if {!$local} {est_full; return}
  if {![quiet_guard]} {est_full "no quiet net"; return}
  set blk [ord::get_db_block]; set list {}
  foreach nm [dict keys $names] {
   if {[$blk findNet $nm] eq "NULL"} continue
   if {[catch {set n [sta::find_net $nm]}] || $n eq "" || $n eq "NULL"} {est_full "the timer has no net $nm"; return}
   lappend list $n
  }
  incr nestnets [llength $list]
  foreach n $list {
   set pi [$n connected_pin_iterator]; set drv {}
   while {[$pi has_next]} {set p [$pi next]; if {[$p is_driver]} {lappend drv $p}}
   $pi finish
   foreach p $drv {foreach rf {rise fall} {sta::set_pi_model_cmd $p $rf all 0 0 0}}
   ::est::estimate_parasitic_net $n
  }
 }
 # slacks after an estimate: {max min}; mode check reads them again after a full estimate
 proc slacks {sn} {
  variable ncheck; variable maxdiff
  set r [list [worst $sn max] [worst $sn min]]
  if {[env OT_RST_TREE_EST local] eq "check"} {
   estimate_parasitics -placement; quiet_guard
   set f [list [worst $sn max] [worst $sn min]]
   incr ncheck
   foreach a $r b $f {
    set d [expr {$a eq "" || $b eq "" ? ($a eq $b ? 0.0 : 1e9) : abs($a - $b)}]
    if {$d > $maxdiff} {set maxdiff $d}
   }
   puts "OT_RST_TREE_EST_CHECK pins [llength $sn] local $r full $f"
  }
  return $r
 }
 proc worse {b a eps} { return [expr {$b ne "" && $a ne "" && $a < $b - $eps}] }
 # CHAIN MOVE (OT_RST_TREE_CHAIN, default 1; BLK-KV-SOFTRST 11-29, C-SOFTRST-REACH): a level-0 edit the keep-better rule
 # undid is tried once more TOGETHER with its launch chain, as one ECO and one before/after comparison over the pins of
 # every member.  A reset source whose loads sit far from its D launcher (kv3_pv_v1n u_vport_E/W rst_q: rtail stages and
 # rst_q within 3 um of the synchroniser, 113 of 120 async loads 1.7 mm away) cannot improve by level 0 alone: moving the
 # capture copies to the loads lengthens the D leg until the launch stages move too (equal legs).  Same stage count, no
 # register added to a path; synchroniser / FIRM / port-fed / dont-touch stages end the chain (guard).
 # -> {1 members b_max a_max b_min a_min} committed, {0 ...} undone, {} when there is no movable launcher
 proc chain_try {blk db S a taps fan hp lfan rad_launch keps khf dbu} {
  variable taken; variable drivers; variable newnets; variable ldepth
  set members {}; set X $S
  for {set k 1} {$k <= $ldepth} {incr k} {
   set L [d_driver $X]
   if {$L eq {} || [guard $L] ne ""} break
   lappend members $L; set X $L
  }
  if {![llength $members]} {return {}}
  set sn [scope_names $S $a]
  foreach L $members {
   set al [analyse $blk $L $taps $lfan $rad_launch 1]
   if {[dict get $al ok]} {lappend sn {*}[scope_names $L $al]}
  }
  lassign [slacks $sn] b_max b_min
  set st [list $taken $drivers $newnets]
  set mine [concat [list $S] $members]
  set tn [touched $mine]
  odb::dbDatabase_beginEco $blk
  build $blk $db $S $a $taps 0
  set moved {}; set lv 0
  foreach L $members {
   incr lv
   set al [analyse $blk $L $taps $lfan $rad_launch 1]
   if {![dict get $al ok]} break
   if {[llength [dict get $al clusters]] <= 1 && ![reseat_far $L $al $lv $dbu]} continue
   build $blk $db $L $al $taps $lv
   lappend moved [$L getName]
  }
  foreach dd [lrange $drivers [llength [lindex $st 1]] end] {lappend sn {*}[inst_names [lindex $dd 1]]; lappend mine [lindex $dd 1]}
  set tn [touched $mine $tn]
  est $tn
  if {[env OT_RST_TREE_LOCAL_REPAIR 1] ne "0"} {
   set en {}
   foreach k [dict keys $newnets] { if {![dict exists [lindex $st 2] $k]} {dict set en $k 1} }
   foreach m [concat [list $S] $members] {
    foreach it [$m getITerms] { if {[$it isOutputSignal] && [$it getNet] ne "NULL"} {dict set en [[$it getNet] getName] 1} }
   }
   local_repair [dict keys $en]
   set tn [touched $mine $tn]
   est $tn
  }
  odb::dbDatabase_endEco $blk
  lassign [slacks $sn] a_max a_min
  if {![llength $moved] || ![worse $a_max $b_max $keps] || ([worse $b_min $a_min $keps] && $a_min < -1.0*$khf)} {
   odb::dbDatabase_undoEco $blk ;# chain undone
   lassign $st taken drivers newnets
   est $tn
   return [list 0 $moved $b_max $a_max $b_min $a_min]
  }
  return [list 1 $moved $b_max $a_max $b_min $a_min]
 }
 # STRAY (KV-RESET 12-05; kv3_hg_v1p2 u_rrl_340 -> u_ft_ft1_o_3/RESETN recovery -202 ps).  A reset source with exactly ONE
 # async load is no tree, so the census above skips it, and a FIRM source (a relay flop) is never copied or moved.  But the
 # transparent cells of its one leg (the polarity INV of a QN flop, repair buffers) were left wherever global placement
 # put them: the INV sat 800 um from the FIRM relay flop and the FIRM sink, 41 um apart; 21 repeaters, 1.3 ns of wire, and
 # every re-CTS arm of that type read -954 .. -1181 ps for the same reason.  Nothing here changes the register or its stage:
 # when a transparent cell of the leg lies more than OT_RST_TREE_STRAY_UM (default 100) outside the box of source and load
 # the leg is rebuilt as S -> (one INV at the load when the parity is odd) -> load, the old cells are deleted.  Dont-touch /
 # hold / port cells and legs are never touched (branches pins them: the pinned input becomes the leaf, so the leg is not a
 # lone async load); a leg that is already local stays byte-identical.  OT_RST_TREE_STRAY=0 turns it off.
 proc stray_pass {blk db} {
  variable newnets
  if {[env OT_RST_TREE_STRAY 1] ne "1"} {return {0 0}}
  set dbu [$blk getDefUnits]
  set sl [expr {round([env OT_RST_TREE_STRAY_UM 100] * $dbu)}]
  set fixed 0; set removed 0
  foreach inst [$blk getInsts] {
   if {![is_dff $inst]} continue
   set os [outs $inst]
   if {[llength $os] != 1} continue
   set o [lindex $os 0]
   if {[$o getNet] eq "NULL"} continue
   lassign [branches [$o getNet]] bok leaves tree whys keepnet
   if {!$bok || $keepnet || [llength $leaves] != 1 || [n_async $leaves] != 1 || ![llength $tree]} continue
   set lt [lindex $leaves 0 0]; set par [lindex $leaves 0 1]
   set li [$lt getInst]
   if {$li eq $inst || [dnt_inst $inst]} continue
   set bp [list [ctr $inst] [ctr $li]]
   lassign [span $bp] bx0 by0 bx1 by1
   set stray 0; set far 0
   foreach t $tree {
    lassign [ctr $t] tx ty
    set dx [expr {$tx < $bx0 ? $bx0 - $tx : ($tx > $bx1 ? $tx - $bx1 : 0)}]
    set dy [expr {$ty < $by0 ? $by0 - $ty : ($ty > $by1 ? $ty - $by1 : 0)}]
    if {$dx + $dy > $sl} {set stray 1}
    if {$dx + $dy > $far} {set far [expr {$dx + $dy}]}
   }
   if {!$stray} continue
   set pnet [$o getNet]
   set n0 [llength $tree]
   if {$par} {
    set im [inv_master $db $tree]
    if {$im eq "NULL"} {puts "OT_RST_TREE stray [$inst getName] skip: no INV master"; continue}
    set iv [odb::dbInst_create $blk $im [uniq $blk "[$inst getName]_rtsinv"]]
    foreach t [$iv getITerms] { if {[$t isInputSignal]} {$t connect $pnet} }
    set nnet [odb::dbNet_create $blk [uniq $blk "[$inst getName]_rts_qn"]]
    foreach t [$iv getITerms] { if {[$t isOutputSignal]} {$t connect $nnet} }
    dict set newnets [$nnet getName] 1
    lassign [ctr $li] cx cy
    seat $iv $cx $cy
    $lt disconnect; $lt connect $nnet
   } else {
    $lt disconnect; $lt connect $pnet
   }
   dict set newnets [$pnet getName] 1
   # delete the load-less transparent leg (iterate: deepest first)
   set changed 1
   while {$changed} {
    set changed 0; set keep {}
    foreach t $tree {
     set nload 0
     foreach ot [outs $t] { foreach x [[$ot getNet] getITerms] { if {![$x isOutputSignal]} {incr nload} } }
     if {$nload == 0} {
      set onets {}; foreach ot [outs $t] {lappend onets [$ot getNet]}
      set inets {}; foreach x [$t getITerms] { if {[$x isInputSignal] && [$x getNet] ne "NULL"} {lappend inets [$x getNet]} }
      odb::dbInst_destroy $t
      foreach n [concat $onets $inets] { if {[llength [$n getITerms]] == 0 && [llength [$n getBTerms]] == 0} {odb::dbNet_destroy $n} }
      incr removed; set changed 1
     } else {lappend keep $t}
    }
    set tree $keep
   }
   incr fixed
   puts [format "OT_RST_TREE stray %s -> %s parity %d transparent_cells %d stray_um %.1f direct_um %.1f" [$inst getName] [$li getName] $par $n0 [expr {$far/double($dbu)}] [expr {[dist [ctr $inst] [ctr $li]]/double($dbu)}]]
  }
  return [list $fixed $removed]
 }
 proc run {} {
  variable taken; variable sw; variable drivers {}; variable newnets {}; variable ldepth
  set blk [ord::get_db_block]; set db [ord::get_db]
  set dbu [$blk getDefUnits]
  set fan [env OT_RST_TREE_FANOUT 16]
  set rad [expr {round([env OT_RST_TREE_RADIUS_UM 150] * $dbu)}]
  set hp [expr {2 * $rad}]
  set minspan [expr {round([env OT_RST_TREE_MIN_SPAN_UM 300] * $dbu)}]
  set reach [expr {round([env OT_RST_TREE_REACH_UM 405] * $dbu)}]
  set ldepth [env OT_RST_TREE_LAUNCH_DEPTH 3]
  set lfan [env OT_RST_TREE_LAUNCH_FANOUT 4]
  set nrounds [env OT_RST_TREE_ROUNDS 3]
  set ronly [expr {[env OT_RST_TREE_REPORT_ONLY 0] eq "1"}]
  if {$ronly} {set nrounds 1}
  set taps {}
  if {[info exists ::ct_taps]} { foreach tp $::ct_taps { dict set taps [[lindex $tp 1] getName] 1 } }
  set sw [site_w $blk]
  geom $blk
  tapboxes $taps
  set taken {}
  foreach inst [$blk getInsts] { lassign [$inst getLocation] x y; dict set taken "$x,$y" 1 }
  set js {}; set tot {sources 0 copies 0 invs 0 removed 0 skipped 0 launch 0 depth_need 0 order_fallback 0 rounds 0}
  set reported {}; set nineligible 0; set ncand 0
  set treed {}
  set keepb [expr {[env OT_RST_TREE_KEEP_BETTER 1] eq "1" && !$ronly}]
  set keps [env OT_RST_TREE_KEEP_EPS_PS 1]
  set khf [env OT_RST_TREE_KEEP_HOLD_FLOOR_PS 100]
  set stock {}; set nstock 0; set nlrep 0; set nlfail 0
  set nchain 0
  lassign [stray_pass $blk $db] nstray nstrayrm
  puts "OT_RST_TREE_STRAY fixed $nstray bufs_removed $nstrayrm"
  variable nest 0; variable nestnets 0; variable nestfull 0; variable ncheck 0; variable maxdiff 0.0
  variable quiet ""; variable local [expr {[env OT_RST_TREE_EST local] ne "full"}]
  set t0 [clock seconds]
  if {$keepb} {
   estimate_parasitics -placement
   if {$local && ![quiet_guard]} {puts "OT_RST_TREE_EST full from here on: no quiet net"; set local 0}
  }
  # ROUNDS: the census is re-taken on the edited netlist, so a source that only became wide through this pass's own copies
  # (an upstream reset driver now feeding N copies, a launcher re-seated after its driver clustered it) is treed as well
  for {set round 1} {$round <= $nrounds} {incr round} {
   set cand [scan $blk $minspan $rad $round reported nineligible $taps]
   if {$round == 1} {set ncand [dict size $cand]}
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
   foreach n $names { if {![dict exists $done $n]} {lappend order $n; dict incr tot order_fallback} }
   set work {}
   foreach n $order {lappend work [list $n 0]}
   set seen {}; set redits 0
   set made {}; foreach d $drivers {dict set made [[lindex $d 1] getName] 1}
   while {[llength $work]} {
    set w [lindex $work 0]; set work [lrange $work 1 end]
    lassign $w n lv
    if {[dict exists $seen $n] || [dict exists $stock $n]} continue
    dict set seen $n 1
    set S [$blk findInst $n]
    if {$S eq "NULL"} continue
    # async level: local clusters (fan-out and radius caps); launch levels feed D pins, a synchronous leg: clusters up to the
    # reach.  Both group by the loads' clock tap, so every copy launches and captures on one tap tree.
    set a [expr {$lv == 0 ? [analyse $blk $S $taps $fan $hp 1] : [analyse $blk $S $taps $lfan [expr {max($hp, $reach)}] 1]}]
    if {![dict get $a ok]} {
     puts "OT_RST_TREE skip $n level $lv: [dict get $a reason]"
     dict incr tot skipped; continue
    }
    set ncl [llength [dict get $a clusters]]
    set nl [llength [dict get $a leaves]]
    # one-cluster launch stage: re-seated to its equal-leg point only when that is far (reseat_far); the walk goes on up
    if {$lv > 0 && $ncl <= 1 && ($ronly || ![reseat_far $S $a $lv $dbu])} {
     if {!$ronly && $lv < $ldepth} { set L1 [d_driver $S]; if {$L1 ne {} && [guard $L1] eq ""} {lappend work [list [$L1 getName] [expr {$lv+1}]]} }
     continue
    }
    # a later round only rebuilds a source that would actually split, unless it is new to the pass
    if {$round > 1 && $ncl <= 1 && ([dict exists $treed $n] || [dict exists $made $n])} continue
    if {$ronly} {
     set sp [ctr $S]; set before 0
     foreach l [dict get $a leaves] { set d [dist $sp [ctr [[lindex $l 0] getInst]]]; if {$d > $before} {set before $d} }
     set res [list [expr {$ncl-1}] 0 0 $before -1]
    } else {
     if {$keepb} {
      set sn [scope_names $S $a]
      lassign [slacks $sn] b_max b_min
      set st [list $taken $drivers $newnets]
      set mine [list $S]; set tn [touched $mine]
      odb::dbDatabase_beginEco $blk
     }
     set res [build $blk $db $S $a $taps $lv]
     if {$keepb} {
      foreach d [lrange $drivers [llength [lindex $st 1]] end] {lappend sn {*}[inst_names [lindex $d 1]]; lappend mine [lindex $d 1]}
      set tn [touched $mine $tn]
      est $tn
      # LOCAL REPAIR (COORD: judge an edit after incremental repair, as commercial tools do): buffer / resize the edit's own
      # nets (nets it created or gave a copy load, and S's outputs) inside the ECO, so the comparison is repaired tree vs stock
      if {[env OT_RST_TREE_LOCAL_REPAIR 1] eq "1"} {
       set en {}
       foreach k [dict keys $newnets] { if {![dict exists [lindex $st 2] $k]} {dict set en $k 1} }
       foreach it [$S getITerms] { if {[$it isOutputSignal] && [$it getNet] ne "NULL"} {dict set en [[$it getNet] getName] 1} }
       lassign [local_repair [dict keys $en]] lr_ok lr_fail
       incr nlrep $lr_ok; incr nlfail $lr_fail
       set tn [touched $mine $tn]
       est $tn
      }
      odb::dbDatabase_endEco $blk
      lassign [slacks $sn] a_max a_min
      if {[worse $b_max $a_max $keps] || ([worse $b_min $a_min $keps] && $a_min < -$khf)} {
       odb::dbDatabase_undoEco $blk
       lassign $st taken drivers newnets
       est $tn
       puts "OT_RST_TREE keep_stock $n level $lv: setup $b_max -> $a_max hold/removal $b_min -> $a_min (ps; edit undone)"
       set ch {}
       if {$lv == 0 && [env OT_RST_TREE_CHAIN 1] eq "1"} {
        set S [$blk findInst $n]
        set a [analyse $blk $S $taps $fan $hp 1]
        if {[dict get $a ok]} {set ch [chain_try $blk $db $S $a $taps $fan $hp $lfan [expr {max($hp, $reach)}] $keps $khf $dbu]}
       }
       if {![llength $ch]} { dict set stock $n 1; incr nstock; continue }
       lassign $ch cok cmem cb ca cbm cam
       puts "OT_RST_TREE chain $n [expr {$cok ? {kept} : {undone}}]: moved launch [llength $cmem] ($cmem) setup $cb -> $ca hold/removal $cbm -> $cam (ps)"
       if {!$cok} { dict set stock $n 1; incr nstock; continue }
       dict set treed $n 1; foreach m $cmem {dict set seen $m 1; dict set treed $m 1}
       incr redits; dict incr tot sources; incr nchain
       continue
      }
     }
    }
    dict set treed $n 1
    lassign $res nc ni nr b af
    incr redits [expr {$nc + ($ncl > 1 ? 1 : 0)}]
    dict incr tot sources; dict incr tot copies $nc; dict incr tot invs $ni; dict incr tot removed $nr
    if {$lv > 0} {dict incr tot launch}
    set need [expr {$af > $reach ? 1 : 0}]
    if {$need} {dict incr tot depth_need}
    set line [format "OT_RST_TREE src %s level %d round %d leaves %d async %d clusters %d copies %d invs %d bufs_removed %d max_leg_um %.1f -> %.1f%s" \
      $n $lv $round $nl [n_async [dict get $a leaves]] $ncl $nc $ni $nr [expr {$b/double($dbu)}] [expr {$af/double($dbu)}] [expr {$need ? " DEPTH_NEED" : ""}]]
    puts $line
    lappend js [format {{"src":"%s","level":%d,"round":%d,"leaves":%d,"clusters":%d,"copies":%d,"max_leg_before_um":%.1f,"max_leg_after_um":%.1f,"depth_need":%d}} \
      [string map {\\ \\\\ \" \\\"} $n] $lv $round $nl $ncl $nc [expr {$b/double($dbu)}] [expr {$af/double($dbu)}] $need]
    # LAUNCH: the D driver of S, when it may be copied (guard: no synchroniser stage, no pin register, no port leg)
    if {!$ronly && $lv < $ldepth} {
     set L [d_driver $S]
     if {$L ne {} && [guard $L] eq ""} { lappend work [list [$L getName] [expr {$lv+1}]] }
    }
   }
   dict incr tot rounds
   if {$redits == 0} break
  }
  if {$nest > $nestfull} {estimate_parasitics -placement}
  puts "OT_RST_TREE_EST mode [env OT_RST_TREE_EST local] steps $nest nets $nestnets full $nestfull seconds [expr {[clock seconds]-$t0}]"
  if {$ncheck} {puts "OT_RST_TREE_EST_CHECK compared $ncheck largest_difference_ps $maxdiff"}
  # SYNC AUDIT, independent of the guard: no driver this pass made may sit inside a synchroniser chain; one such copy
  # refuses the whole stage (the netlist would break the reset synchroniser contract)
  set sbad {}
  foreach d $drivers {
   lassign $d src drv
   if {[catch {$drv getName}]} continue
   set w [sync_stage $drv]
   if {$w ne ""} {lappend sbad "[$drv getName] (from $src): $w"}
  }
  if {[llength $sbad]} {
   foreach b $sbad {puts "OT_RST_TREE_REFUSE sync-chain copy $b"}
   error "OT_RST_TREE refused: [llength $sbad] cop(ies) inside a synchroniser chain"
  }
  # D LEGS (final netlist): every driver this pass placed, against its D launcher; a synchronous leg longer than the reach
  # is DEPTH_NEED too (the async leg was fixed by moving the stage, the D leg is what the bind must give a stage to)
  set dl {}; set ndn 0; set xtap 0
  foreach d $drivers {
   lassign $d src drv
   if {[catch {$drv getName}]} continue
   lassign [back_through [$drv findITerm D]] k u
   if {$k ni {dff logic} || $u eq {}} continue
   set len [dist [ctr $u] [ctr $drv]]
   if {![dict exists $dl $src] || $len > [dict get $dl $src]} {dict set dl $src $len}
   set c1 [clknet $drv]; set c2 [clknet $u]
   if {$k eq "dff" && $c1 ne {} && $c2 ne {} && $c1 ne $c2 && [dict exists $taps [$c1 getName]] && [dict exists $taps [$c2 getName]]} {incr xtap}
  }
  set djs {}
  dict for {src len} $dl {
   if {$len > $reach} {
    incr ndn
    puts [format "OT_RST_TREE dleg %s max_um %.1f DEPTH_NEED" $src [expr {$len/double($dbu)}]]
   }
   lappend djs [format {{"src":"%s","max_d_leg_um":%.1f,"depth_need":%d}} [string map {\\ \\\\ \" \\\"} $src] [expr {$len/double($dbu)}] [expr {$len > $reach}]]
  }
  # LATCH AUDIT: async pins whose final driver (through INV/BUF/HB) is a latch; the tree never sources a latch, the bind must
  # (reset relay rows lockup=false: a lockup latch launches at the half cycle, t27 -442.52 ps recovery)
  set lat {}
  foreach inst [$blk getInsts] {
   foreach it [$inst getITerms] {
    if {[[$it getMTerm] getName] ni {RESETN SETN} || [$it getNet] eq "NULL"} continue
    lassign [back_through $it] k u
    if {$k eq "logic" && $u ne {} && [regexp {^(DHL|DLL)} [mname $u]]} {dict incr lat [$u getName]}
   }
  }
  set ljs {}
  dict for {ln c} $lat {
   puts "OT_RST_TREE latch_async $ln async_loads $c LOCKUP_FALSE (bind: a latch may not be the final driver of an async fan-out)"
   lappend ljs [format {{"latch":"%s","async_loads":%d}} [string map {\\ \\\\ \" \\\"} $ln] $c]
  }
  puts "OT_RST_TREE_CHAIN committed $nchain"
  puts "OT_RST_TREE_KEEP_BETTER enabled $keepb stock $nstock eps_ps $keps hold_floor_ps $khf local_repair_nets $nlrep local_repair_failed $nlfail"
  puts [format "OT_RST_TREE_SUMMARY candidates %d sources %d launch %d copies %d invs %d bufs_removed %d skipped %d depth_need %d depth_need_d %d xtap_d %d rounds %d order_fallback %d fanout %d radius_um %s report_only %d launch_depth %d launch_fanout %d latch_async %d" \
    $ncand [dict get $tot sources] [dict get $tot launch] [dict get $tot copies] [dict get $tot invs] [dict get $tot removed] [expr {[dict get $tot skipped] + $nineligible}] [dict get $tot depth_need] $ndn $xtap [dict get $tot rounds] [dict get $tot order_fallback] $fan [env OT_RST_TREE_RADIUS_UM 150] $ronly $ldepth $lfan [dict size $lat]]
  set jp [env OT_RST_TREE_JSON [expr {[info exists ::env(REPORTS_DIR)] ? "$::env(REPORTS_DIR)/rst_tree.json" : ""}]]
  if {$jp ne ""} {
   set f [open $jp w]; puts $f "\{\"schema\":\"opentallas.rst_tree.v2\",\"report_only\":$ronly,\"sources\":\[[join $js ,]\],\"d_legs\":\[[join $djs ,]\],\"latch_async\":\[[join $ljs ,]\]\}"; close $f
  }
  # BUFNETS: a net that drives >= OT_RST_TREE_BUFNET_MIN (default 8) reset-tap copies (tap_reset_split _rtap_ flops) on
  # D/RESETN/SETN joins the repair scope, so it is buffered even when no source here was treed (QC coll_core 77f2:
  # u_rrl_300 AND2x4 drove 24 tap copies on one unbuffered 222 fF net, 2,916 ps slew, CTS clk setup -544 ps).  It is
  # buffered only: nothing is copied and no stage is added.
  set bufmin [env OT_RST_TREE_BUFNET_MIN 8]
  set bufnets {}
  if {$bufmin > 0} {
   foreach n [$blk getNets] {
    if {[dict exists $newnets [$n getName]] || [dnt_net $n]} continue
    set c 0
    foreach it [$n getITerms] {
     if {[$it isOutputSignal] || [[$it getMTerm] getName] ni {D RESETN SETN}} continue
     set li [$it getInst]
     if {[is_dff $li] && [string match *_rtap_* [$li getName]]} {incr c}
    }
    if {$c >= $bufmin} {lappend bufnets [$n getName]; puts "OT_RST_TREE bufnet [$n getName] tap_copy_loads $c"}
   }
  }
  puts "OT_RST_TREE_BUFNETS [llength $bufnets] min_tap_copy_loads $bufmin"
  if {!$ronly && [env OT_RST_TREE_REPAIR 1] eq "1" && ([dict get $tot sources] > 0 || $nstray > 0 || [llength $bufnets] > 0)} {
   foreach bn $bufnets {dict set newnets $bn 1}
   set n0 [llength [$blk getInsts]]
   estimate_parasitics -placement
   # repair_design is DESIGN-WIDE, so by default it runs plain: what it fixes beyond the tree's own nets is limited to real
   # max slew/cap/fanout violations.  The flow margins (OT_RST_TREE_REPAIR_MARGINS=1: CAP_MARGIN, SLEW_MARGIN,
   # MATCH_CELL_FOOTPRINT) re-buffered thousands of unrelated nets on kv_leaf t4 c085 (+3,937 buffers vs +63 plain), and a
   # wire cap (OT_RST_TREE_REPAIR_WIRE_UM > 0, default 0) re-buffered dont-touch hold-delay chains (kv_leaf t3: RSZ-3006,
   # CTS stopped).  The tree's clusters are local by construction; the flow's later repairs apply its margins.
   set args {}
   set wl [env OT_RST_TREE_REPAIR_WIRE_UM 0]
   if {$wl > 0} {lappend args -max_wire_length $wl}
   if {[env OT_RST_TREE_REPAIR_MARGINS 0] eq "1"} {
    if {[env CAP_MARGIN ""] ne ""} {lappend args -cap_margin $::env(CAP_MARGIN)}
    if {[env SLEW_MARGIN ""] ne ""} {lappend args -slew_margin $::env(SLEW_MARGIN)}
    if {[env MATCH_CELL_FOOTPRINT 0] eq "1"} {lappend args -match_cell_footprint}
   }
   # SCOPE: repair_design is design-wide; every net this pass did not create, keep for a source or add a copy's input to is
   # dont-touch for the call and restored after, so only the tree's own nets are buffered/resized (never a hold chain, never other logic)
   set held {}; set nfree 0
   foreach n [$blk getNets] {
    if {[dict exists $newnets [$n getName]]} {incr nfree; continue}
    if {[dnt_net $n]} continue
    if {[catch {$n setDoNotTouch 1}]} continue
    lappend held $n
   }
   set rc [catch {repair_design {*}$args} err opts]
   foreach n $held { $n setDoNotTouch 0 }
   if {$rc} {return -options $opts $err}
   puts "OT_RST_TREE_REPAIR buffers [expr {[llength [$blk getInsts]] - $n0}] nets_in_scope $nfree held [llength $held] args $args"
  }
 }
}
if {[info exists ::env(OT_RST_TREE)] && $::env(OT_RST_TREE) eq "1"} { ::ot_rst_tree::run }
