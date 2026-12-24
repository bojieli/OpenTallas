# PAD-CHAIN-SITE (FABLE-FIX-QC 11-18): site the landing-pad register chains `ot_dp_dly #(.W(1), .D(pad)) u_pd<pad>_<bus>_<bit>` of a
# kit from the kit's OWN netlist and FIRM geometry, in PRE_GLOBAL_PLACE (end of face_flops.tcl, after istations / relay_sites,
# core_input_anchor and tail_copy_anchor).
# Class (QC sle_ctl x7, N4 kits, TT at CTS -86 / -98 / -109): the pad depth is an as-built number (R8 strap pad, lane as-built
# cycles), so it differs between the types of one family and moves with every plan event, while plan relay_sites rows are keyed by
# it (u_pd11_x_fw_i_236.r[3]).  One table shared by the seven sle_ctl types matched 8,492..11,708 of 21,808 keys; the other pad
# chains (u_pd14_x_st_a_i, u_pd7_b_tw_data_i, u_pd6_x_fw_p1_i on cl372cea1c) were left to GPL.  And the rows that did match were
# aimed at the consumer core's RECTANGLE, not at its pins (type_relay_sites.py point()): u_pd11_x_fw_i_236.q at (750,145), the pin
# u_u_ctl/chd_q[236] on the core's top edge at (550,596): 651 um in the last hop, 102 ends to -97.9 ps.
# Rule here, per chain (every stage feeds only the next, through unary BUF/INV cells):
#   launch A  = what drives the first stage: a hard-macro output pin, a FIRM flop, or a block port;
#   captures  = what the last stage reaches through combinational cells: hard-macro input pins, FIRM flops, block ports
#               (flops GPL still owns are not anchors; a chain with no located capture or launch is left alone);
#   tail B    = L1 centre of the captures; inside a hard core (+ halo) it moves to the core edge point or corner with the smallest
#               largest ROUTED distance (around the cores) to the captures; all captures on one core within 60 um of each other:
#               1.5 um outside the nearest pin;
#   stages    = equal hops d = (route(A,B) + rb) / (n + 1) along a Manhattan route around the hard cores, rb = the largest
#               capture distance from B; stage j at path length min(route, j * d).
# No netlist change.  Sited cells are FIRM through GPL and listed in ot_face_flops.txt (released to PLACED for DPL).
# Opt-in at gen time (gen_phys.pad_chain_site_place, gen env OT_PAD_CHAIN_SITE; unset = no hook, kit unchanged):
#   unsited  only chains no earlier hook made FIRM (a matching plan relay_sites row always wins);
#   auto     unsited + STALE plan-sited chains: a chain whose plan-sited last stage is more than the reach (OT_PAD_CHAIN_HOP_UM,
#            380 um) from a capture, or that is only partly sited, is sited again from the netlist;
#   all      every chain (derived sites replace plan rows);   off  nothing.
# Tail-split copies and trunks (tail_copies.tsv, tail_copy_anchor.tcl) are never touched.
# OT_PAD_CHAIN_PITCH_CAP_UM (plan budgets.pad_chain_pitch_cap_um, FABLE-CBC-QK-0130 s3; unset = as before): a chain whose depth
# cannot keep every hop <= the cap (pcs_cap_ok) keeps its equal spread and is listed in ot_pad_chain_cap.tsv (dry:
# $OT_PAD_CHAIN_SITE_OUT.cap.tsv) with the stages it needs, for +pad stages on its latency group in the plan.
# OT_PAD_CHAIN_SITE_DRY=1: no cell moves; the targets go to $OT_PAD_CHAIN_SITE_OUT (tsv) for a read on any placed DB (placed cells
# count as anchors); =firm: the same read with FIRM anchors only (3_3_place_gp.odb still holds the PRE_GLOBAL_PLACE FIRM set).
# OT_PAD_CHAIN_SITE=spread (TOOLFIX-PADSPREAD, DEFAULT OFF; QC-REBUILD-3 W3 cbf_q00_s2: rx_flit_serdes_rx_i 598 chains on ONE route = a
# 250 x 23 um lattice, pack_check hot_bins 554): chains are selected as in mode all, but the route of chain bit b is offset: lane
# b mod N (N = free rows beside the route at its middle, or OT_PAD_CHAIN_SPREAD_ROWS) puts the stages (b mod N) rows beside the route,
# and the slot (b div N) mod m moves them along it over OT_PAD_CHAIN_SPREAD_UM (m = ceil(bus bits / N), pitch = UM / m; unset = no
# sideways spread).  Every stage of a chain gets the same offset, so hops stay equal along the offset route; a stage that sits on the
# tail B stays on B; the offset is halved until every hop (A, stages, B + capture fan) is <= OT_PAD_CHAIN_HOP_UM (and the pitch cap
# where the chain holds it), 0 as the last resort.  Invalid OT_PAD_CHAIN_SPREAD_* values are an error.  Unset = this file's output as before.
# C-STREET-LANDPILE (QC-R3-STREET 11-29): a pad that kit_dly_lockup.py split into segments <chain>_sg<j> (hop lockup latches
# u_fl_<chain>_sg<j> between them, walked as repeaters by tcs_ffdriver / tcs_follow) is ONE chain.  Before, the _sg<j> names matched
# nothing, so every segmented pad was left to GPL: cbn_q00 u_pd12_na_i00 (515 bits x 12) collapsed onto the u_t00 n_a window,
# 92 % of the 18.6k GRT overflow (OT_PAD_CHAIN_SITE ... chains 0 of 0).
proc pcs_chain_of {nm} {
  set nm [string map {\\ {}} $nm]
  if {![regexp {(?:^|[./])(u_pd[0-9]+_[A-Za-z0-9_]+?_[0-9]+)(?:_sg[0-9]+)?[./](?:r\[[0-9]+\]|q)(?:\$|$)} $nm -> c]} { return "" }
  return $c
}
proc pcs_isseq {i} { return [regexp {^(DFF|SDF|DLL|DHL|ICG|ASYNC)} [[$i getMaster] getName]] }
proc pcs_ctr {i} { set b [$i getBBox]; return [list [expr {([$b xMin] + [$b xMax]) / 2}] [expr {([$b yMin] + [$b yMax]) / 2}]] }
# a hard-core pin as a route end: the point 1.5 um outside the core face nearest the pin (a pin box lies inside the core box, so a
# route that starts at the pin itself counts as entering the core)
proc pcs_pin_out {it} { return [tcs_out_pos $it 1.5 [[ord::get_db_block] getDbUnitsPerMicron]] }
proc pcs_bterm_xy {bt} { set b [$bt getBBox]; return [list [expr {([$b xMin] + [$b xMax]) / 2}] [expr {([$b yMin] + [$b yMax]) / 2}]] }
set ::pcs_anchor_status {FIRM LOCKED COVER}
# launch point of net n (through up to 6 unary repeaters / flops GPL still owns): {x y kind} or {}
proc pcs_launch {n} {
  for {set h 0} {$h < 7} {incr h} {
    if {$n eq "" || $n eq "NULL"} { return {} }
    foreach bt [$n getBTerms] { if {[$bt getIoType] ne "OUTPUT"} { return [concat [pcs_bterm_xy $bt] port] } }
    set drv ""
    foreach it [$n getITerms] { if {[[$it getMTerm] getIoType] eq "OUTPUT"} { set drv $it } }
    if {$drv eq ""} { return {} }
    set di [$drv getInst]
    if {[[$di getMaster] isBlock]} { return [concat [pcs_pin_out $drv] macro] }
    if {[pcs_isseq $di]} {
      if {[$di getPlacementStatus] in $::pcs_anchor_status} { return [concat [pcs_ctr $di] flop] }
      # a flop GPL still owns (the unsited last stage of a packed lane pad): look through it to what feeds it
      if {![tcs_isff $di]} { return {} }
      set n [tcs_dnet $di]
      continue
    }
    if {![tcs_isrep $di]} { return {} }
    set ins {}
    foreach it [$di getITerms] { if {[[$it getMTerm] getIoType] eq "INPUT"} { set x [$it getNet]; if {$x ne "" && $x ne "NULL"} { lappend ins $x } } }
    if {[llength $ins] != 1} { return {} }
    set n [lindex $ins 0]
  }
  return {}
}
# captures of flop f through combinational cells: {{{x y} ..} macros soft} (macros = list of hard cores holding a capture pin,
# soft = sequential captures GPL still owns)
proc pcs_captures {f {maxcells 600}} {
  set pts {}; set macs {}; set soft 0; set seen [dict create]; set front [list [tcs_out $f]]; set ncell 0
  while {[llength $front] && $ncell < $maxcells} {
    set nf {}
    foreach n $front {
      if {$n eq "" || $n eq "NULL" || [dict exists $seen $n]} continue
      dict set seen $n 1
      foreach bt [$n getBTerms] { if {[$bt getIoType] ne "INPUT"} { lappend pts [pcs_bterm_xy $bt] } }
      foreach it [$n getITerms] {
        if {[[$it getMTerm] getIoType] ne "INPUT"} continue
        set c [$it getInst]; set m [$c getMaster]
        if {[$m isBlock]} { lappend pts [pcs_pin_out $it]; if {[lsearch -exact $macs $c] < 0} { lappend macs $c }; continue }
        if {[pcs_isseq $c] && ![tcs_isrep $c]} {
          if {[[$it getMTerm] getName] in {CLK CLKN CK}} continue
          if {[$c getPlacementStatus] in $::pcs_anchor_status} { lappend pts [pcs_ctr $c] } else { incr soft }
          continue
        }
        if {[pcs_isseq $c] && [[$it getMTerm] getName] in {CLK CLKN CK}} continue   ;# a hop lockup latch is a repeater: through D only
        incr ncell
        foreach ot [$c getITerms] { if {[[$ot getMTerm] getIoType] eq "OUTPUT"} { set x [$ot getNet]; if {$x ne "" && $x ne "NULL"} { lappend nf $x } } }
      }
    }
    set front $nf
  }
  return [list $pts $macs $soft]
}
# the extreme points of pts in u = x + y and v = x - y (at most 4): enough to bound the largest L1 / routed distance cheaply
proc pcs_extremes {pts} {
  set a ""; set b ""; set c ""; set d ""
  foreach p $pts {
    lassign $p x y; set u [expr {$x + $y}]; set v [expr {$x - $y}]
    if {$a eq "" || $u < [lindex $a 0]} { set a [list $u $p] }; if {$b eq "" || $u > [lindex $b 0]} { set b [list $u $p] }
    if {$c eq "" || $v < [lindex $c 0]} { set c [list $v $p] }; if {$d eq "" || $v > [lindex $d 0]} { set d [list $v $p] }
  }
  set out {}
  foreach e [list $a $b $c $d] { set p [lindex $e 1]; if {[lsearch -exact $out $p] < 0} { lappend out $p } }
  return $out
}
# tail point for captures pts: {x y}.  boxes = hard cores grown by the halo, raw = hard cores, step = push-out step (dbu).
# Candidates: the L1 centre (when outside every core), the middle of the routed path between the two captures that are farthest
# apart by route, and, when the centre is inside a core, that core's edge projections and corners.  The candidate with the
# smallest largest routed distance to the capture extremes wins.
proc pcs_tail {pts boxes raw halo step} {
  set ext [pcs_extremes $pts]
  lassign [tcs_l1_centre $pts] cx cy
  set cands {}
  set hit [tcs_inside $cx $cy $boxes]
  if {$hit eq ""} {
    lappend cands [list $cx $cy]
  } else {
    lassign $hit x0 y0 x1 y1
    foreach x [list [expr {$x0 - $step}] $cx [expr {$x1 + $step}]] { foreach y [list [expr {$y0 - $step}] $cy [expr {$y1 + $step}]] {
      if {$x == $cx && $y == $cy} continue
      if {[tcs_inside $x $y $boxes] eq ""} { lappend cands [list $x $y] }
    } }
  }
  set far ""
  for {set i 0} {$i < [llength $ext]} {incr i} { for {set j [expr {$i + 1}]} {$j < [llength $ext]} {incr j} {
    set r [tcs_route [lindex $ext $i] [lindex $ext $j] $raw $halo]
    if {$far eq "" || [lindex $r 0] > [lindex $far 0]} { set far $r }
  } }
  if {$far ne ""} {
    lassign [tcs_frac $far 0.5] mx my
    lassign [tcs_push_out $mx $my $boxes $step] mx my clear
    if {$clear} { lappend cands [list $mx $my] }
  }
  set best ""
  foreach c $cands {
    set worst 0
    foreach p $ext { set l [lindex [tcs_route $c $p $raw $halo] 0]; if {$l > $worst} { set worst $l } }
    if {$best eq "" || $worst < [lindex $best 0]} { set best [list $worst {*}$c] }
  }
  if {$best eq ""} { lassign [tcs_push_out $cx $cy $boxes $step] x y _; return [list $x $y] }
  return [lrange $best 1 2]
}
# stage targets: n points along route {len hits pts..} at path length min(len, j * (len + rb) / (n + 1)), j = 1..n
proc pcs_stage_points {route n rb} {
  set len [lindex $route 0]; set out {}
  set d [expr {double($len + $rb) / ($n + 1)}]
  for {set j 1} {$j <= $n} {incr j} {
    set f [expr {$len > 0 ? min(1.0, $j * $d / $len) : 1.0}]
    lappend out [tcs_frac $route $f]
  }
  return $out
}
# PAD-PITCH-CAP (FABLE-CBC-QK-0130 section 3, plan key budgets.pad_chain_pitch_cap_um -> OT_PAD_CHAIN_PITCH_CAP_UM): the fewest
# stages whose hops all stay <= cap on a chain of route length len plus capture fan rb beyond the tail (all in one unit):
# ceil((len + rb) / cap) - 1.  The equal spread of pcs_stage_points keeps every hop <= cap exactly when n >= that count and
# rb <= cap (hops are (len + rb) / (n + 1); stages past the tail wait at the tail, the consumer end).  Otherwise 0 cycles cannot
# hold the cap: the chain keeps today's spread and is reported, and the plan owner adds pad stages on the latency group.
proc pcs_cap_need {len rb cap} {
  return [expr {max(0, int(ceil(double($len + $rb) / $cap - 1e-9)) - 1)}]
}
proc pcs_cap_ok {len rb n cap} {
  return [expr {$rb <= $cap * (1 + 1e-9) && [pcs_cap_need $len $rb $cap] <= $n}]
}
# PAD-CHAIN-ZERO (QC-R3-CBPILE 11-30): a kit that has pad chains and sites none says so.  fail = no chain has an anchored launch
# (every one is no_launch / broken): the siting was disabled by something upstream (OT_TOOLPLACE_UNSEAT released the launch seats:
# cbf_q00_s2, cbn_q00 0 of 514, the 515 x 12 pad collapsed onto its capture window, GRT overflow 148k / 45k).  warn = 0 sited with
# other causes too (captures GPL still owns: st_b, hc, glue, su_c today), report only.  OT_PAD_CHAIN_ZERO=warn never fails.
proc pcs_zero_verdict {total sited kept nolaunch broken} {
  if {$total == 0 || $sited > 0 || $kept > 0} { return ok }
  return [expr {$nolaunch + $broken == $total ? "fail" : "warn"}]
}
# ---- spread mode (pure arithmetic, tested without openroad) ----
# a positive number from the environment (empty / unset = default); anything else is an error, as an invalid OT_PAD_CHAIN_SITE is
proc pcs_env_pos {name default int} {
  if {![info exists ::env($name)] || $::env($name) eq ""} { return $default }
  set v $::env($name)
  if {![regexp {^\+?([0-9]+(\.[0-9]*)?|\.[0-9]+)([eE][-+]?[0-9]+)?$} $v] || $v <= 0 || ($int && ![string is integer -strict $v])} {
    error "pad_chain_site: $name must be a positive [expr {$int ? {integer} : {number}}] (got $v)"
  }
  return $v
}
proc pcs_bit_of {c} { if {[regexp {_([0-9]+)$} $c -> b]} { scan $b %d b; return $b }; return 0 }
# lane of a bit: bit index modulo the number of rows
proc pcs_lane {bit n} { return [expr {$bit % $n}] }
# signed row offset of lane l among n lanes with down / up free rows beside the route: the block of n rows is centred, then pushed
# inside [-down, +up] when it fits there
proc pcs_lane_row {l n down up} {
  set lo [expr {($n - 1) / 2}]
  if {$n - 1 - $up <= $down} { set lo [expr {max($n - 1 - $up, min($down, $lo))}] }
  return [expr {$l - $lo}]
}
# free rows below / above the point {x y} of a route segment: horizontal (lat = y) or vertical (lat = x) inside the core and clear of boxes
proc pcs_free_rows {x y horiz boxes core sh} {
  lassign $core cx0 cy0 cx1 cy1
  if {$horiz} { set lo $cy0; set hi $cy1; set c $y; set o $x } else { set lo $cx0; set hi $cx1; set c $x; set o $y }
  foreach b $boxes {
    lassign $b x0 y0 x1 y1
    if {$horiz} { set a0 $x0; set a1 $x1; set l0 $y0; set l1 $y1 } else { set a0 $y0; set a1 $y1; set l0 $x0; set l1 $x1 }
    if {$o <= $a0 || $o >= $a1} continue
    if {$l1 <= $c && $l1 > $lo} { set lo $l1 }
    if {$l0 >= $c && $l0 < $hi} { set hi $l0 }
  }
  return [list [expr {max(0, int(floor(double($c - $lo) / $sh)))}] [expr {max(0, int(floor(double($hi - $c) / $sh)))}]]
}
# the offset of chain bit: {dlat dalong} in dbu.  nenv > 0 = OT_PAD_CHAIN_SPREAD_ROWS, else N = down + up free rows; busw = bits of the
# bus, wdbu = OT_PAD_CHAIN_SPREAD_UM (0 = none)
proc pcs_spread_plan {bit nenv down up busw wdbu sh} {
  set n [expr {$nenv > 0 ? $nenv : max(1, $down + $up)}]
  set row [pcs_lane_row [pcs_lane $bit $n] $n $down $up]
  set m [expr {max(1, ($busw + $n - 1) / $n)}]
  set slot [expr {($bit / $n) % $m}]
  return [list [expr {$row * $sh}] [expr {round(($slot - ($m - 1) / 2.0) * ($wdbu / double($m)))}] $n]
}
# stage points of the offset route: stage j at path length j * d + dalong (clamped to the route), moved dlat sideways; a stage on the
# tail (path length >= len) stays on B.  Returns the n raw points
proc pcs_offset_points {route n rb dlat dalong} {
  set len [lindex $route 0]; set out {}
  set d [expr {double($len + $rb) / ($n + 1)}]
  set eps [expr {max(2.0, $len / 200.0)}]
  for {set j 1} {$j <= $n} {incr j} {
    set pos [expr {$j * $d}]
    if {$len <= 0 || $pos >= $len - 1e-6} { lappend out [tcs_frac $route 1.0]; continue }
    set pos [expr {max(0.0, min(double($len), $pos + $dalong))}]
    lassign [tcs_frac $route [expr {$pos / $len}]] x y
    lassign [tcs_frac $route [expr {max(0.0, $pos - $eps) / $len}]] x1 y1
    lassign [tcs_frac $route [expr {min(double($len), $pos + $eps) / $len}]] x2 y2
    if {abs($x2 - $x1) >= abs($y2 - $y1)} { set y [expr {$y + $dlat}] } else { set x [expr {$x + $dlat}] }
    lappend out [list $x $y]
  }
  return $out
}
# largest hop of a: first stage ... last stage ... B + capture fan rb (dbu)
proc pcs_max_hop {a pts b rb} {
  set q $a; set w 0
  foreach p $pts { set h [tcs_md $q $p]; if {$h > $w} { set w $h }; set q $p }
  set h [expr {[tcs_md $q $b] + $rb}]
  return [expr {max($w, $h)}]
}
# the sites of chain bit in spread mode (raw points, before the caller's push-out / snap): the offset is halved until the snapped hops
# are <= limit, 0 = the equal spread of today when nothing else holds
proc pcs_spread_sites {a route n rb b bit nenv down up busw wdbu limit boxes core ox oy sw sh} {
  lassign [pcs_spread_plan $bit $nenv $down $up $busw $wdbu $sh] dlat dalong
  foreach s {1.0 0.5 0.25 0.0} {
    set pts [pcs_offset_points $route $n $rb [expr {round($dlat * $s)}] [expr {round($dalong * $s)}]]
    if {$s == 0.0} { return $pts }
    set sn {}
    foreach p $pts { lassign [tcs_push_out [lindex $p 0] [lindex $p 1] $boxes $sw] x y _; lappend sn [tcs_snap $x $y $core $ox $oy $sw $sh] }
    if {[pcs_max_hop $a $sn $b $rb] <= $limit} { return $pts }
  }
}
proc pcs_run {} {
  set mode [expr {[info exists ::env(OT_PAD_CHAIN_SITE)] ? $::env(OT_PAD_CHAIN_SITE) : "unsited"}]
  if {$mode eq "off" || $mode eq "0"} { puts "OT_PAD_CHAIN_SITE off"; return }
  if {$mode ni {unsited auto all spread}} { error "pad_chain_site: OT_PAD_CHAIN_SITE must be unsited, auto, all, spread or off (got $mode)" }
  set spread [expr {$mode eq "spread"}]
  set sp_rows 0; set sp_wdbu 0.0
  if {$spread} {
    set sp_rows [pcs_env_pos OT_PAD_CHAIN_SPREAD_ROWS 0 1]
    set sp_um [pcs_env_pos OT_PAD_CHAIN_SPREAD_UM 0.0 0]
  }
  set dry [expr {[info exists ::env(OT_PAD_CHAIN_SITE_DRY)] && $::env(OT_PAD_CHAIN_SITE_DRY) in {1 firm}}]
  # anchors: cells an earlier PRE_GLOBAL_PLACE hook fixed; a dry read on a placed DB (everything PLACED) takes placed cells too
  set ::pcs_anchor_status [expr {($dry && $::env(OT_PAD_CHAIN_SITE_DRY) eq "1") ? {FIRM LOCKED COVER PLACED} : {FIRM LOCKED COVER}}]
  set blk [ord::get_db_block]
  set dbu [$blk getDbUnitsPerMicron]
  set hop_um [expr {[info exists ::env(OT_PAD_CHAIN_HOP_UM)] ? $::env(OT_PAD_CHAIN_HOP_UM) : 380.0}]
  # PAD-PITCH-CAP: unset / empty = no cap check (the kit and its log line are as before)
  set cap_um [expr {[info exists ::env(OT_PAD_CHAIN_PITCH_CAP_UM)] && $::env(OT_PAD_CHAIN_PITCH_CAP_UM) ne "" ? double($::env(OT_PAD_CHAIN_PITCH_CAP_UM)) : 0.0}]
  set halo [expr {round(9.0 * $dbu)}]
  if {$spread} { set sp_wdbu [expr {$sp_um * $dbu}] }
  set cb [$blk getCoreArea]; set core [list [$cb xMin] [$cb yMin] [$cb xMax] [$cb yMax]]
  set row [lindex [$blk getRows] 0]
  lassign [$row getOrigin] ox oy
  set sw [[$row getSite] getWidth]; set sh [[$row getSite] getHeight]
  set boxes {}; set raw {}
  foreach i [$blk getInsts] {
    if {[[$i getMaster] isBlock]} { set b [$i getBBox]; lappend raw [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]]; lappend boxes [list [expr {[$b xMin] - $halo}] [expr {[$b yMin] - $halo}] [expr {[$b xMax] + $halo}] [expr {[$b yMax] + $halo}]] }
  }
  set capf ""; set capbad 0; set capover 0; set capbus [dict create]
  if {$cap_um > 0} {
    # one row per chain the cap cannot hold at its depth: type, chain, bus, span (route + capture fan), fan, D, stages needed
    set capp ""
    if {!$dry} { set capp $::env(RESULTS_DIR)/ot_pad_chain_cap.tsv } elseif {[info exists ::env(OT_PAD_CHAIN_SITE_OUT)]} { set capp $::env(OT_PAD_CHAIN_SITE_OUT).cap.tsv }
    if {$capp ne ""} { set capf [open $capp w]; puts $capf "# type\tchain\tbus\tspan_um\tfan_um\tD\tstages_needed\tcap_um" }
  }
  set copies [dict create]
  if {[file exists /work/tail_copies.tsv]} { set copies [tcs_read_tsv /work/tail_copies.tsv] }
  set cff [dict create]
  foreach i [$blk getInsts] {
    if {![tcs_isff $i]} continue
    set nm [$i getName]
    set c [pcs_chain_of $nm]
    if {$c eq "" || [dict exists $copies $c] || [tcs_is_trunk $nm]} continue
    dict lappend cff $c $i
  }
  set busw [dict create]
  if {$spread} { dict for {c ffs} $cff { regexp {^u_pd[0-9]+_(.*)_[0-9]+$} $c -> bs; set bb_ [expr {[pcs_bit_of $c] + 1}]; if {![dict exists $busw $bs] || $bb_ > [dict get $busw $bs]} { dict set busw $bs $bb_ } } }
  set spn [dict create]
  set nchain 0; set ncell 0; set stale 0; set broken 0; set nolaunch 0; set nocap 0; set kept 0; set maxhop 0.0; set over 0; set inside 0; set softonly 0
  set bybus [dict create]
  set out ""; set tsv ""
  if {$dry} {
    if {[info exists ::env(OT_PAD_CHAIN_SITE_OUT)]} { set tsv [open $::env(OT_PAD_CHAIN_SITE_OUT) w] }
  } else { set out [open $::env(RESULTS_DIR)/ot_face_flops.txt a] }
  set use_ff [expr {!$dry && [llength [info commands ff_put_near]] > 0}]
  dict for {c ffs} $cff {
    set k [llength $ffs]
    set firm 0
    foreach f $ffs { if {[$f getPlacementStatus] in {FIRM LOCKED COVER}} { incr firm } }
    if {$firm && $mode eq "unsited"} { incr kept; continue }
    # chain order by connectivity
    set prev [dict create]; set first ""
    foreach f $ffs {
      set d [tcs_ffdriver [tcs_dnet $f]]
      set p [expr {[llength $d] ? [lindex $d 0] : ""}]
      if {$p ne "" && [lsearch -exact $ffs $p] >= 0} { dict set prev $p $f } else { set first $f }
    }
    if {$first eq "" || [dict size $prev] != $k - 1} { incr broken; continue }
    set chain [list $first]
    while {[dict exists $prev [lindex $chain end]]} { lappend chain [dict get $prev [lindex $chain end]] }
    if {[llength $chain] != $k} { incr broken; continue }
    set a [pcs_launch [tcs_dnet $first]]
    if {![llength $a]} { incr nolaunch; continue }
    lassign [pcs_captures [lindex $chain end]] pts macs soft
    if {![llength $pts]} { incr nocap; if {$soft} { incr softonly }; continue }
    set ext [pcs_extremes $pts]
    if {$firm && $mode eq "auto"} {
      # plan-sited chain: kept unless only partly sited or its last stage is out of reach of a capture (a stale row)
      set far 0; set t [pcs_ctr [lindex $chain end]]
      foreach p $ext { set dd [tcs_md $t $p]; if {$dd > $far} { set far $dd } }
      if {$firm == $k && $far <= $hop_um * $dbu} { incr kept; continue }
      incr stale
    }
    set b [pcs_tail $pts $boxes $raw $halo $sw]
    if {[llength $macs] == 1} {
      set spread 0; foreach p $ext { foreach q $ext { set dd [tcs_md $p $q]; if {$dd > $spread} { set spread $dd } } }
      if {$spread <= 60 * $dbu} {
        # one core, one pin cluster: the last stage sits 1.5 um outside the nearest pin
        set pin ""; set best 1e30
        foreach it [tcs_sinks_macro [lindex $chain end] [lindex $macs 0]] { set dd [tcs_md [tcs_pin_xy $it] $b]; if {$dd < $best} { set best $dd; set pin $it } }
        if {$pin ne ""} { set b [tcs_out_pos $pin 1.5 $dbu] }
      }
    }
    lassign [tcs_push_out [lindex $b 0] [lindex $b 1] $boxes $sw] bx by clear
    if {!$clear} { incr inside }
    set b [list $bx $by]
    set rb 0; foreach p $ext { set l [lindex [tcs_route $b $p $raw $halo] 0]; if {$l > $rb} { set rb $l } }
    set route [tcs_route [lrange $a 0 1] $b $raw $halo]
    set tg [pcs_stage_points $route $k $rb]
    if {$spread} {
      set mid [tcs_frac $route 0.5]
      set rl [lindex $route 0]; set e_ [expr {max(2.0, $rl / 200.0)}]
      set m1 [tcs_frac $route [expr {$rl > 0 ? max(0.0, 0.5 - $e_ / $rl) : 0.0}]]; set m2 [tcs_frac $route [expr {$rl > 0 ? min(1.0, 0.5 + $e_ / $rl) : 1.0}]]
      set hz [expr {abs([lindex $m2 0] - [lindex $m1 0]) >= abs([lindex $m2 1] - [lindex $m1 1])}]
      lassign [pcs_free_rows [lindex $mid 0] [lindex $mid 1] $hz $boxes $core $sh] fdn fup
      regexp {^u_pd[0-9]+_(.*)_[0-9]+$} $c -> bs_
      set lim [expr {$hop_um * $dbu}]
      if {$cap_um > 0 && [pcs_cap_ok [lindex $route 0] $rb $k [expr {$cap_um * $dbu}]]} { set lim [expr {min($lim, $cap_um * $dbu)}] }
      set tg [pcs_spread_sites [lrange $a 0 1] $route $k $rb $b [pcs_bit_of $c] $sp_rows $fdn $fup [dict get $busw $bs_] $sp_wdbu $lim $boxes $core $ox $oy $sw $sh]
      lassign [pcs_spread_plan [pcs_bit_of $c] $sp_rows $fdn $fup [dict get $busw $bs_] $sp_wdbu $sh] _ _ nl_
      dict incr spn $nl_
    }
    if {$cap_um > 0 && ![pcs_cap_ok [lindex $route 0] $rb $k [expr {$cap_um * $dbu}]]} {
      # PAD-PITCH-CAP: D cannot hold the cap at 0 cycles; keep the equal spread (fail-open) and report the chain
      set need [pcs_cap_need [lindex $route 0] $rb [expr {$cap_um * $dbu}]]
      set cbus $c; regexp {^u_pd[0-9]+_(.*)_[0-9]+$} $c -> cbus
      set span [expr {([lindex $route 0] + $rb) / double($dbu)}]
      incr capbad
      if {![dict exists $capbus $cbus] || $need > [lindex [dict get $capbus $cbus] 2]} { dict set capbus $cbus [list $span $k $need] }
      if {$capf ne ""} { puts $capf [format "%s\t%s\t%s\t%.1f\t%.1f\t%d\t%d\t%g" [$blk getName] [string map {\\ {}} $c] $cbus $span [expr {$rb / double($dbu)}] $k $need $cap_um] }
    }
    set q [lrange $a 0 1]; set worst 0.0
    for {set s_ 0} {$s_ < $k} {incr s_} {
      set f [lindex $chain $s_]
      lassign [lindex $tg $s_] x y
      lassign [tcs_push_out $x $y $boxes $sw] x y clear
      if {!$clear} { incr inside }
      set p [tcs_snap $x $y $core $ox $oy $sw $sh]
      set h [expr {[tcs_md $q $p] / double($dbu)}]; if {$h > $worst} { set worst $h }
      set q $p
      if {$dry} {
        if {$tsv ne ""} { puts $tsv "[string map {\\ {}} [$f getName]]\t[expr {[lindex $p 0] / double($dbu)}]\t[expr {[lindex $p 1] / double($dbu)}]\t[lindex $a 2]\t[llength $pts]\t$soft\t[join [lmap e $ext {format %.0f,%.0f [expr {[lindex $e 0] / double($dbu)}] [expr {[lindex $e 1] / double($dbu)}]}] { }]" }
        continue
      }
      lassign [tcs_follow $f] reps _
      if {$use_ff} {
        set got [ff_put_near $f [lindex $p 0] [lindex $p 1]]
        if {$got eq ""} { tcs_unfix $f; $f setLocation {*}$p; $f setPlacementStatus FIRM } else { set p $got }
      } else { tcs_unfix $f; $f setLocation {*}$p; $f setPlacementStatus FIRM }
      puts $out [$f getName]; incr ncell
      foreach cell $reps { tcs_unfix $cell; $cell setLocation {*}$p; $cell setPlacementStatus FIRM; puts $out [$cell getName]; incr ncell }
    }
    set h [expr {$rb / double($dbu)}]; if {$h > $worst} { set worst $h }
    if {$worst > $maxhop} { set maxhop $worst }; if {$worst > $hop_um} { incr over }
    if {$cap_um > 0 && $worst > $cap_um} { incr capover }
    regexp {^u_pd[0-9]+_(.*)_[0-9]+$} $c -> bus
    if {![dict exists $bybus $bus] || $worst > [dict get $bybus $bus]} { dict set bybus $bus $worst }
    incr nchain
  }
  if {$out ne ""} { close $out }
  if {$tsv ne ""} { close $tsv }
  if {$capf ne ""} { close $capf }
  set bb {}; dict for {bus w} $bybus { lappend bb [format "%s %.0f" $bus $w] }
  puts [format "OT_PAD_CHAIN_SITE mode %s%s chains %d of %d sited (%d cells, %d stale plan-sited re-sited) kept_plan_sited %d broken %d no_launch %d no_capture %d (soft only %d) max_hop %.1f um over_%g %d in_halo %d | worst hop per bus: %s" \
          $mode [expr {$dry ? " DRY" : ""}] $nchain [dict size $cff] $ncell $stale $kept $broken $nolaunch $nocap $softonly $maxhop $hop_um $over $inside [join $bb ", "]]
  if {$spread} { set sb {}; dict for {n_ c_} $spn { lappend sb "N=$n_: $c_ chains" }; puts "OT_PAD_CHAIN_SPREAD rows [expr {$sp_rows > 0 ? $sp_rows : {free}}] width_um $sp_um | [join $sb {, }]" }
  set zv [pcs_zero_verdict [dict size $cff] $nchain $kept $nolaunch $broken]
  if {!$dry && $zv ne "ok"} {
    set zm "OT_PAD_CHAIN_ZERO [string toupper $zv]: [dict size $cff] pad chains, 0 sited (no_launch $nolaunch broken $broken no_capture $nocap)"
    puts $zm
    if {$zv eq "fail" && !([info exists ::env(OT_PAD_CHAIN_ZERO)] && $::env(OT_PAD_CHAIN_ZERO) eq "warn")} {
      error "$zm: no chain has a FIRM launch (released launch seats? OT_TOOLPLACE_UNSEAT); OT_PAD_CHAIN_ZERO=warn overrides"
    }
  }
  if {$cap_um > 0} {
    set cbb {}; dict for {bus r} $capbus { lassign $r span d need; lappend cbb [format "%s span %.0f D %d needs %d" $bus $span $d $need] }
    puts [format "OT_PAD_CHAIN_PITCH_CAP %g um: %d chains over the cap at their depth (kept, +pad stages on the latency group) %d sited chains with a hop over the cap after snap | %s" \
            $cap_um $capbad $capover [join $cbb ", "]]
  }
}
# hard-macro input pins of core mac reached from flop f through unary repeaters only
proc tcs_sinks_macro {f mac} {
  set out {}; set front [list [tcs_out $f]]; set seen [dict create]
  for {set h 0} {$h < 8 && [llength $front]} {incr h} {
    set nf {}
    foreach n $front {
      if {$n eq "" || $n eq "NULL" || [dict exists $seen $n]} continue
      dict set seen $n 1
      foreach it [tcs_sinks $n] {
        set c [$it getInst]
        if {$c eq $mac} { lappend out $it } elseif {[tcs_isrep $c]} { lappend nf [tcs_out $c] }
      }
    }
    set front $nf
  }
  return $out
}
# ORIGIN-SITE (FABLE-FIX-QC 11-19, same hook and env): the landing start origin `ot_dp_landing_origin(_s) u_cland_origin` of an origin
# partition is a synchroniser (s0 s1 s2 [sf] + pd taps) whose `start` feeds every reader / writer / forwarded start flop of the
# partition AND the region relay tx flop u_cland_rstart_tx at its pin.  Its flops are soft: GPL puts them with the majority of the
# loads and the one far load pays the whole distance in one hop (QC sle_st_b_v2__cl14c98df5__pvcd986c42: origin at (99,470), 13 loads
# within 300 um, u_cland_rstart_tx at (313,1331): 1,075 um, 1 end at -106.2 ps TT at GRT; st_b x5 kits -4..-106 on that end).
# p_start into s0 is asynchronous, so the origin may sit anywhere: when the FIRM captures of `start` are spread over more than the
# reach, all origin flops go to the point with the smallest largest routed distance to them (pcs_tail), FIRM through GPL.  0 cycles,
# no netlist change.  An origin an earlier hook made FIRM is kept (mode all re-sites it).
proc pcs_origin_of {nm} {
  set nm [string map {\\ {}} $nm]
  if {![regexp {^(.*(?:^|[./])u_cland_origin)[./](s0|s1|s2|sf|pd(?:\[[0-9]+\])?)(?:\$|$)} $nm -> o st]} { return "" }
  return [list $o $st]
}
proc pcs_origin_run {} {
  set mode [expr {[info exists ::env(OT_PAD_CHAIN_SITE)] ? $::env(OT_PAD_CHAIN_SITE) : "unsited"}]
  if {$mode ni {unsited auto all spread}} { return }
  set dry [expr {[info exists ::env(OT_PAD_CHAIN_SITE_DRY)] && $::env(OT_PAD_CHAIN_SITE_DRY) in {1 firm}}]
  set blk [ord::get_db_block]
  set dbu [$blk getDbUnitsPerMicron]
  set hop_um [expr {[info exists ::env(OT_PAD_CHAIN_HOP_UM)] ? $::env(OT_PAD_CHAIN_HOP_UM) : 380.0}]
  set halo [expr {round(9.0 * $dbu)}]
  set row [lindex [$blk getRows] 0]; set sw [[$row getSite] getWidth]; set sh [[$row getSite] getHeight]
  lassign [$row getOrigin] ox oy
  set cb [$blk getCoreArea]; set core [list [$cb xMin] [$cb yMin] [$cb xMax] [$cb yMax]]
  set boxes {}; set raw {}; set org [dict create]
  foreach i [$blk getInsts] {
    if {[[$i getMaster] isBlock]} { set b [$i getBBox]; lappend raw [list [$b xMin] [$b yMin] [$b xMax] [$b yMax]]; lappend boxes [list [expr {[$b xMin] - $halo}] [expr {[$b yMin] - $halo}] [expr {[$b xMax] + $halo}] [expr {[$b yMax] + $halo}]]; continue }
    if {![pcs_isseq $i]} continue
    set o [pcs_origin_of [$i getName]]
    if {$o ne ""} { dict lappend org [lindex $o 0] [list $i [lindex $o 1]] }
  }
  set nsite 0; set nkeep 0; set nnear 0; set ncell 0; set rep {}
  set out ""; if {!$dry && [dict size $org]} { set out [open $::env(RESULTS_DIR)/ot_face_flops.txt a] }
  dict for {o recs} $org {
    set firm 0; set pts {}; set own {}
    foreach r $recs { lappend own [lindex $r 0]; if {!$dry && [[lindex $r 0] getPlacementStatus] in {FIRM LOCKED COVER}} { incr firm } }
    if {$firm && $mode ni {all spread}} { incr nkeep; continue }
    foreach r $recs {
      lassign $r f st
      if {$st ni {s0 s1 sf}} { foreach p [lindex [pcs_captures $f] 0] { lappend pts $p } }
    }
    # the origin's own stages are not captures (a dry read on a placed DB sees them placed)
    set keep {}; foreach p $pts { set mine 0; foreach f $own { if {[pcs_ctr $f] eq $p} { set mine 1; break } }; if {!$mine} { lappend keep $p } }
    set pts [lsort -unique $keep]
    if {[llength $pts] < 2} { incr nnear; continue }
    set ext [pcs_extremes $pts]
    set spread 0; foreach p $ext { foreach q $ext { set dd [tcs_md $p $q]; if {$dd > $spread} { set spread $dd } } }
    if {$spread <= $hop_um * $dbu} { incr nnear; continue }
    lassign [pcs_tail $pts $boxes $raw $halo $sw] bx by
    lassign [tcs_push_out $bx $by $boxes $sw] bx by _
    set b [tcs_snap $bx $by $core $ox $oy $sw $sh]
    set worst 0; foreach p $ext { set l [lindex [tcs_route $b $p $raw $halo] 0]; if {$l > $worst} { set worst $l } }
    lappend rep [format "%s at (%.1f,%.1f) %d captures spread %.0f worst hop %.0f um" [string map {\\ {}} $o] [expr {[lindex $b 0] / double($dbu)}] [expr {[lindex $b 1] / double($dbu)}] [llength $pts] [expr {$spread / double($dbu)}] [expr {$worst / double($dbu)}]]
    incr nsite
    if {$dry} continue
    foreach f $own {
      if {[llength [info commands ff_put_near]]} {
        if {[ff_put_near $f [lindex $b 0] [lindex $b 1]] eq ""} { tcs_unfix $f; $f setLocation {*}$b; $f setPlacementStatus FIRM }
      } else { tcs_unfix $f; $f setLocation {*}$b; $f setPlacementStatus FIRM }
      puts $out [$f getName]; incr ncell
    }
  }
  if {$out ne ""} { close $out }
  puts "OT_ORIGIN_SITE mode $mode[expr {$dry ? " DRY" : ""}] origins [dict size $org] sited $nsite ($ncell flops) kept_firm $nkeep captures_within_reach $nnear | [join $rep {; }]"
}
if {[llength [info commands tcs_route]] == 0} { uplevel #0 {source [file join [file dirname [info script]] tail_copy_anchor.tcl]} }
if {![info exists ::pcs_no_run]} { pcs_run; pcs_origin_run }
