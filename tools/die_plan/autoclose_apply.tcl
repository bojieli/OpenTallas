# autoclose_apply.tcl (AUTOCLOSE-B): apply eco.json (autoclose.py solve) to the open DB.  Needs autoclose_dump.tcl (acl_nodes / acl_xy of the
# dump the eco was solved on).  Per cut: a flop of the capture flop's family (DFFHQN* is inverting: + an inverter so polarity is kept),
# D = cut net, the listed T sinks move to the new output net, clock on clk_like's clock net (post-CTS: nearest leaf of the same clock root),
# placed at x,y; then detailed_placement, parasitics, optional repair.  Names acl_<iter>_<n>.  Returns {flops cuts_done cuts_skipped}.
package require json
proc acl_is_inv_master {mn} { return [regexp {^(DFFHQN|DFFLQN|DFFASRHQN|DHLx|DLLx)} $mn] }
set acl_cutnames {}; set acl_leaves {}; set acl_leaf_add [dict create]; set acl_root_memo [dict create]
proc acl_clock_root {net} {
  set key [$net getName]
  if {[dict exists $::acl_root_memo $key]} { return [dict get $::acl_root_memo $key] }
  set n $net
  for {set d 0} {$d < 80} {incr d} {
    set drv ""
    foreach it [$n getITerms] { if {[$it isOutputSignal]} { set drv $it; break } }
    if {$drv eq ""} break
    set i [$drv getInst]
    if {![regexp $::acl_clk_re [[$i getMaster] getName]]} break
    set nx ""
    foreach i2 [$i getITerms] { if {[$i2 isInputSignal] && [$i2 getSigType] eq "SIGNAL" && [$i2 isClocked] || ([$i2 isInputSignal] && [$i2 getSigType] eq "SIGNAL" && ![string match {ICG*} [[$i getMaster] getName]])} { set nx [$i2 getNet]; break } }
    if {$nx eq "" || $nx eq "NULL"} break
    set n $nx
  }
  dict set ::acl_root_memo $key [$n getName]
  return [$n getName]
}
proc acl_leaf_index {} {
  if {[llength $::acl_leaves]} return
  set blk [ord::get_db_block]; set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  foreach net [$blk getNets] {
    if {![info exists ::acl_clknet($net)]} continue
    set n 0; set sx 0.0; set sy 0.0
    foreach it [$net getITerms] {
      if {![acl_isclk $it]} continue
      lassign [$it getAvgXY] ok x y
      if {!$ok} continue
      set sx [expr {$sx + $x / $dbu}]; set sy [expr {$sy + $y / $dbu}]; incr n
    }
    if {$n} { lappend ::acl_leaves [list $net [expr {$sx / $n}] [expr {$sy / $n}] $n [acl_clock_root $net]] }
  }
  puts "ACL clock leaves [llength $::acl_leaves]"
}

# ---- F1: clock attach of the new flops (leaf cap + distance limit, new leaf buffer when no leaf has room) ----
set acl_cfg_txt ""
proc acl_cfg {re default} {
  if {$::acl_cfg_txt eq ""} { set ::acl_cfg_txt " "; catch { set f [open /work/config.mk]; set ::acl_cfg_txt [read $f]; close $f } }
  if {[regexp $re $::acl_cfg_txt -> v]} { return $v }
  return $default
}
proc acl_leaf_cap {} { set e [acl_env ACL_LEAF_CAP ""]; if {$e ne ""} { return $e }; return [acl_cfg {sink_clustering_size\s+(\d+)} 24] }
proc acl_leaf_dist {} { set e [acl_env ACL_LEAF_DIST ""]; if {$e ne ""} { return $e }; return [acl_cfg {sink_clustering_max_diameter\s+(\d+)} 60] }
set acl_leafdrv [dict create]
# driver of a leaf net: {inst master parentnet} when it is a plain buffer / inverter, else {}
proc acl_leaf_drv {net} {
  set key [$net getName]
  if {[dict exists $::acl_leafdrv $key]} { return [dict get $::acl_leafdrv $key] }
  set r {}
  foreach it [$net getITerms] { if {[$it isOutputSignal]} {
    set i [$it getInst]; set mn [[$i getMaster] getName]
    if {[regexp {^(BUF|CKBUF|CLKBUF|HB|INV|CKINV)} $mn]} {
      foreach i2 [$i getITerms] { if {[$i2 isInputSignal] && [$i2 getSigType] eq "SIGNAL"} { set pn [$i2 getNet]; if {$pn ne "NULL"} { set r [list $i [$i getMaster] $pn [[$i2 getMTerm] getName] [$it getMTerm]] }; break } }
    }
    break } }
  # Clone only from a parent with a usable native pin. An earlier ECO leaf can still
  # accept direct sinks, but a synthetic-only parent cannot anchor a new branch.
  if {[llength $r] && [lindex [acl_nearest_pin [lindex $r 2] 0 0] 0] == 1e30} {
    set r {}
  }
  dict set ::acl_leafdrv $key $r
  return $r
}
# ---- (a)/(b) clock reach ----
proc acl_reach_dist {} { set e [acl_env ACL_REACH_DIST ""]; if {$e ne ""} { return $e }; return [acl_leaf_dist] }
# Manhattan distance (um) from x,y to the nearest free-running leaf of clock root `root` that a new leaf buffer can be copied from (a plain
# buffer / inverter driver).  A leaf without room is still a reach anchor: the new leaf buffer hangs on that leaf's parent net, so only
# the distance to a leaf matters here, not its fill (the fill is handled by the clustering of acl_assign_clocks).
proc acl_leaf_room_dist {root x y stages cap} {
  set bd 1e30
  foreach l $::acl_leaves {
    lassign $l ln lx ly n lroot
    if {$lroot ne $root} continue
    if {[lindex [acl_clk_info $ln] 1]} continue
    set d [expr {abs($lx - $x) + abs($ly - $y)}]
    if {$d < $bd && [llength [acl_leaf_drv $ln]]} { set bd $d }
  }
  return $bd
}
# (a) a flop site farther than the distance limit from every leaf with room moves along the cut net (driver -> centroid of the T sinks)
# to the point nearest to such a leaf.  plan items carry geo = {drvx drvy sinkx sinky} as element 10.  Returns the plan with new x,y.
proc acl_move_sites {plan} {
  set ::acl_leaves {}; set ::acl_leaf_add [dict create]; set ::acl_leafdrv [dict create]
  acl_leaf_index
  set cap [acl_leaf_cap]; set dist [acl_leaf_dist]
  set out {}; set nmv 0; set nfar 0
  foreach pl $plan {
    lassign $pl k c net clkinst clkpin clknet x y mv stages geo
    set root [acl_clock_root $clknet]
    set d0 [acl_leaf_room_dist $root $x $y $stages $cap]
    if {$d0 > $dist} {
      incr nfar
      if {[llength $geo] == 4} {
        lassign $geo dx dy sx sy
        set bd $d0; set bx $x; set by $y
        for {set i 0} {$i <= 20} {incr i} {
          set t [expr {$i / 20.0}]
          set px [expr {$dx + ($sx - $dx) * $t}]; set py [expr {$dy + ($sy - $dy) * $t}]
          set d [acl_leaf_room_dist $root $px $py $stages $cap]
          if {$d < $bd - 1e-9} { set bd $d; set bx $px; set by $py }
        }
        if {$bx != $x || $by != $y} {
          incr nmv
          if {$nmv <= 40} { puts [format "ACL clock reach: flop site of %s moved (%.1f,%.1f) -> (%.1f,%.1f) along the cut net, nearest leaf with room %.1f -> %.1f um (limit %s)" [dict get $c name] $x $y $bx $by $d0 $bd $dist] }
          set x $bx; set y $by
        }
      }
    }
    lappend out [list $k $c $net $clkinst $clkpin $clknet $x $y $mv $stages $geo]
  }
  puts "ACL clock reach: $nfar of [llength $plan] flop sites farther than $dist um from a leaf of their clock root, $nmv moved (first 40 logged)"
  return $out
}
# nearest pin of a net to x,y: {dist x y}
proc acl_nearest_pin {net x y} {
  set blk [ord::get_db_block]; set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set bd 1e30; set bx $x; set by $y
  foreach it [$net getITerms] {
    if {[string match acl_ck_* [[$it getInst] getName]]} continue   ;# pins of earlier new leaves / repeaters hang on the net via long branches: never an anchor
    lassign [$it getAvgXY] ok px py
    if {!$ok} continue
    set px [expr {$px / $dbu}]; set py [expr {$py / $dbu}]
    set d [expr {abs($px - $x) + abs($py - $y)}]
    if {$d < $bd} { set bd $d; set bx $px; set by $py }
  }
  return [list $bd $bx $by]
}

# assign a clock net to every planned cut: nearest leaf of the same root that is free-running, within the distance limit and
# with room under the cap (existing sinks + new); else queue it for a new leaf buffer.  Returns {assign clusters failed}
#   assign: dict idx -> net object | cluster id (integer); clusters: list of {template_drv parentnet cx cy members}
proc acl_root_family {root} { regsub {_t[0-9]+$} $root {} f; return $f }
set acl_ntapfb 0
proc acl_assign_clocks {plan} {
  set ::acl_ntapfb 0
  set ::acl_leaves {}; set ::acl_leaf_add [dict create]; set ::acl_leafdrv [dict create]
  acl_leaf_index
  set cap [acl_leaf_cap]; set dist [acl_leaf_dist]
  set assign [dict create]; set waiting {}; set failed {}
  set idx -1
  foreach pl $plan {
    incr idx
    lassign $pl k c net clkinst clkpin clknet x y mv stages geo
    set root [acl_clock_root $clknet]
    set best ""; set bd 1e30; set tmpl ""; set td 1e30
    foreach l $::acl_leaves {
      lassign $l ln lx ly n lroot
      if {$lroot ne $root} continue
      if {[lindex [acl_clk_info $ln] 1]} continue
      set d [expr {abs($lx - $x) + abs($ly - $y)}]
      if {$d < $td && [llength [acl_leaf_drv $ln]]} { set td $d; set tmpl $ln }
      set extra [expr {[dict exists $::acl_leaf_add $ln] ? [dict get $::acl_leaf_add $ln] : 0}]
      if {$d <= $dist && $n + $extra + $stages <= $cap && $d < $bd} { set bd $d; set best $ln }
    }
    # ACL_TAP_FALLBACK=1: the tap (clock port clk_t<N>) of this flop has no leaf within reach: take the nearest leaf of another tap of the
    # same clock family (clk_t7 -> clk_t<M>; taps are balanced to one latency window) when that is closer than the own tree by more than
    # ACL_TAP_PENALTY um (default 100); a chain of repeaters on the own tap costs ~40 ps per 60 um
    if {$best eq "" && $td > $dist && [acl_env ACL_TAP_FALLBACK 0] eq "1"} {
      set fam [acl_root_family $root]; set td2 1e30; set tmpl2 ""; set bd2 1e30; set best2 ""
      foreach l $::acl_leaves {
        lassign $l ln lx ly n lroot
        if {$lroot eq $root || [acl_root_family $lroot] ne $fam} continue
        if {[lindex [acl_clk_info $ln] 1]} continue
        set d [expr {abs($lx - $x) + abs($ly - $y)}]
        if {$d < $td2 && [llength [acl_leaf_drv $ln]]} { set td2 $d; set tmpl2 $ln }
        set extra [expr {[dict exists $::acl_leaf_add $ln] ? [dict get $::acl_leaf_add $ln] : 0}]
        if {$d <= $dist && $n + $extra + $stages <= $cap && $d < $bd2} { set bd2 $d; set best2 $ln }
      }
      if {$best2 ne ""} { set best $best2; incr ::acl_ntapfb }
      if {$best eq "" && $tmpl2 ne "" && $td2 + [acl_env ACL_TAP_PENALTY 100] < $td} { set tmpl $tmpl2; incr ::acl_ntapfb }
    }
    if {$best ne ""} { dict incr ::acl_leaf_add $best $stages; dict set assign $idx $best; continue }
    if {$tmpl eq ""} { lappend failed [list [dict get $c name] "no leaf clock buffer of root $root to copy"]; continue }
    lappend waiting [list $idx $x $y $stages $tmpl]
  }
  # cluster the waiting flops by parent net of the template leaf's buffer, capacity cap, diameter dist
  set groups [dict create]
  foreach w $waiting { lassign $w idx x y st tm; set pn [[lindex [acl_leaf_drv $tm] 2] getName]; dict lappend groups $pn $w }
  set clusters {}
  dict for {pn ws} $groups {
    set rem [lsort -real -index 1 $ws]
    while {[llength $rem]} {
      set seed [lindex $rem 0]; lassign $seed sidx sx sy sst stm
      set cand {}
      foreach w [lrange $rem 1 end] { lassign $w widx wx wy wst wtm; set d [expr {abs($wx - $sx) + abs($wy - $sy)}]; if {$d <= $dist} { lappend cand [list $d $w] } }
      set mem [list $seed]; set sum $sst
      foreach cw [lsort -real -index 0 $cand] { set w [lindex $cw 1]; if {$sum + [lindex $w 3] <= $cap} { lappend mem $w; incr sum [lindex $w 3] } }
      set ids {}; set cx 0.0; set cy 0.0
      foreach w $mem { lappend ids [lindex $w 0]; set cx [expr {$cx + [lindex $w 1]}]; set cy [expr {$cy + [lindex $w 2]}] }
      set cx [expr {$cx / [llength $mem]}]; set cy [expr {$cy / [llength $mem]}]
      set cid [llength $clusters]
      # reach budget: a cluster whose parent net is more than ACL_REACH_MAXREP repeater hops of the distance limit away from its centre is
      # not attached by a chain: its cuts fail (all-or-nothing) and the solver re-solves without those nets (--no-cut-nets)
      set qd [lindex [acl_nearest_pin [lindex [acl_leaf_drv $stm] 2] $cx $cy] 0]
      set nneed [expr {int(ceil($qd / [acl_reach_dist])) - 1}]
      if {$nneed > [acl_env ACL_REACH_MAXREP 6]} {
        foreach id $ids { lappend failed [list [dict get [lindex [lindex $plan $id] 1] name] [format "clock reach: parent net %s is %.0f um from the flop site (%d repeaters needed, limit %s)" $pn $qd $nneed [acl_env ACL_REACH_MAXREP 6]]] }
      }
      lappend clusters [list $stm $pn $cx $cy $ids $sum]
      foreach w $mem { dict set assign [lindex $w 0] $cid }
      set rem [lmap w $rem {if {[lsearch -exact $ids [lindex $w 0]] >= 0} continue; set w}]
    }
  }
  return [list $assign $clusters $failed]
}
# F1(d)+(c): clock arrival (ps, max rise) at the CLK pins of the new flops vs the other (non-acl) sinks of the same clock net, or, for a new
# acl_ck leaf, of the template leaf net it was copied from (::acl_ckref).  Per-flop outliers (> reference max + ACL_OUTLIER_PS, default 100)
# are logged as ACL CLKOUTLIER; any outlier > ACL_OUTLIER_FAIL_PS (300) sets ::acl_reach_fail (the loop then stops: CLOCK-REACH-FAIL).
set acl_reach_fail 0
set acl_ckref [dict create]
proc acl_glob_esc {nm} { return [string map {\\ \\\\ [ \\[ ] \\] * \\* ? \\?} $nm] }
proc acl_net_clkpins {nm} {
  # {pinname arrival} for every */CLK pin of the net
  set r {}
  set no [get_nets -quiet [acl_glob_esc $nm]]
  if {$no eq ""} { return $r }
  foreach pin [get_pins -of_objects $no] {
    set pn [get_full_name $pin]
    if {![string match */CLK $pn]} continue
    set a [get_property $pin arrival_max_rise]
    if {![string is double -strict $a]} continue
    lappend r [list $pn $a]
  }
  return $r
}
proc acl_clk_spread {iter} {
  set ::acl_reach_fail 0
  if {[acl_env ACL_SPREAD 1] ne "1"} return
  set blk [ord::get_db_block]
  set t0 [clock seconds]; set tmax [acl_env ACL_SPREAD_SEC 900]
  set oth [acl_env ACL_OUTLIER_PS 100]; set ofail [acl_env ACL_OUTLIER_FAIL_PS 300]
  set bynet [dict create]
  foreach f [$blk getInsts] {
    set nm [$f getName]
    if {![string match acl_${iter}_* $nm] || [string match *_i $nm] || [string match acl_ck* $nm]} continue
    foreach it [$f getITerms] { if {[acl_isclk $it] && [$it isInputSignal]} {
      set n [$it getNet]; if {$n ne "NULL"} { dict lappend bynet [$n getName] $nm }
    } }
  }
  set mine {}; set nb {}; set outl {}; set noref {}; set refmax [dict create]; set nnet 0; set trunc 0
  dict for {nn flops} $bynet {
    if {[clock seconds] - $t0 > $tmax} { set trunc 1; break }
    incr nnet
    if {[catch {
      set own [acl_net_clkpins $nn]
      set rn $nn; if {[dict exists $::acl_ckref $nn]} { set rn [dict get $::acl_ckref $nn] }
      if {$rn eq $nn} { set refpins $own } else { set refpins [acl_net_clkpins $rn] }
      set rm ""
      foreach p $refpins { lassign $p pn a; if {[string match acl_* $pn]} continue; lappend nb $a; if {$rm eq "" || $a > $rm} { set rm $a } }
      foreach p $own {
        lassign $p pn a
        if {![string match acl_${iter}_* $pn]} continue
        lappend mine $a
        if {$rm eq ""} { lappend noref [list [string range $pn 0 end-4] $nn $a]; continue }
        if {$a > $rm + $oth} { lappend outl [list [string range $pn 0 end-4] $nn $a $rm [expr {$a - $rm}]] }
      }
    } e]} { puts "ACL CLKSPREAD error: $e"; break }
  }
  foreach {lab l} [list acl_flops $mine neighbours $nb] {
    if {![llength $l]} { puts "ACL CLKSPREAD iter $iter $lab: n/a"; continue }
    set s [lsort -real $l]
    puts [format "ACL CLKSPREAD iter %s %s: n %d min %.1f median %.1f max %.1f ps (%d clock nets sampled%s)" $iter $lab [llength $s] [lindex $s 0] [lindex $s [expr {[llength $s]/2}]] [lindex $s end] $nnet [expr {$trunc ? ", TRUNCATED by time guard" : ""}]]
  }
  # flops whose own / template net has no non-acl sink to compare with: judged against the largest neighbour arrival of all sampled nets
  if {[llength $noref]} {
    set gmax [lindex [lsort -real $nb] end]
    if {$gmax ne ""} {
      foreach r $noref { lassign $r fn nn a; if {$a > $gmax + $oth} { lappend outl [list $fn $nn $a $gmax [expr {$a - $gmax}]] } }
    }
    puts "ACL CLKSPREAD iter $iter: [llength $noref] acl flops had no same-net neighbour, compared with the global neighbour max [format %.1f $gmax] ps"
  }
  set outl [lsort -real -decreasing -index 4 $outl]
  set worst 0.0; set nbig 0; set i 0
  foreach o $outl {
    lassign $o fn nn a rm d
    if {$d > $worst} { set worst $d }
    if {$d > $ofail} { incr nbig }
    if {$i < 300} { puts [format "ACL CLKOUTLIER iter %s flop %s clock_net %s arrival %.1f neighbour_max %.1f delta +%.1f ps" $iter $fn $nn $a $rm $d] }
    incr i
  }
  puts "ACL CLKOUTLIERS iter $iter: [llength $outl] flops > +$oth ps over neighbours, $nbig > +$ofail ps, worst +[format %.1f $worst] ps"
  if {$nbig > 0} { set ::acl_reach_fail 1; puts "ACL CLOCK-REACH-FAIL iter $iter: $nbig acl flops arrive > +$ofail ps after their neighbours (worst +[format %.1f $worst] ps)" }
}
proc acl_clock_net {x y orig} {
  set mode [acl_env ACL_CLK auto]
  if {$mode eq "same"} { return $orig }
  if {$mode eq "auto" && [acl_env OT_POSTPLACE_WORST 0] eq "1"} { return $orig }
  acl_leaf_index
  set root [acl_clock_root $orig]
  set best $orig; set bd 1e30
  foreach l $::acl_leaves {
    lassign $l net lx ly n lroot
    if {$lroot ne $root} continue
    if {[lindex [acl_clk_info $net] 1]} continue
    set extra [expr {[dict exists $::acl_leaf_add $net] ? [dict get $::acl_leaf_add $net] : 0}]
    if {$n + $extra >= [acl_env ACL_LEAF_MAX 60]} continue
    set d [expr {abs($lx - $x) + abs($ly - $y)}]
    if {$d < $bd} { set bd $d; set best $net }
  }
  dict incr ::acl_leaf_add $best
  return $best
}
proc acl_pick_flop {clkinst} {
  set blk [ord::get_db_block]; set db [ord::get_db]
  set cm [[$clkinst getMaster] getName]
  if {[regexp {^DFFHQ(N)?x} $cm]} { set fm $cm } else { set fm [acl_env ACL_FLOP DFFHQNx2_ASAP7_75t_R] }
  set m [$db findMaster $fm]
  if {$m eq "NULL"} { error "ACL: flop master $fm not in the DB" }
  return $m
}
proc acl_inst_clk {inst} {
  foreach it [$inst getITerms] { if {[acl_isclk $it] && [$it isInputSignal]} { set n [$it getNet]; if {$n ne "NULL"} { return [list $n [[$it getMTerm] getName]] } } }
  return ""
}
proc acl_node_xy {nid} { set h [lindex $::acl_nodes $nid]; if {[lindex $::acl_isport $nid]} { return [list 0 0] }
  set blk [ord::get_db_block]; set dbu [expr {double([$blk getDbUnitsPerMicron])}]; lassign [$h getLocation] a b; return [list [expr {$a/$dbu}] [expr {$b/$dbu}]] }
proc acl_nearest_free_leaf {x y} {
  acl_leaf_index
  set best ""; set bd 1e30
  foreach l $::acl_leaves {
    lassign $l net lx ly n lroot
    if {[lindex [acl_clk_info $net] 1]} continue
    set d [expr {abs($lx - $x) + abs($ly - $y)}]
    if {$d < $bd} { set bd $d; set best $net }
  }
  return $best
}
set acl_anyflop ""
proc acl_any_flop_inst {} {
  if {$::acl_anyflop ne ""} { return $::acl_anyflop }
  foreach i [[ord::get_db_block] getInsts] { if {[regexp {^DFFHQN?x} [[$i getMaster] getName]]} { set ::acl_anyflop $i; return $i } }
  error "ACL: no DFFHQ flop in design"
}
# T4: all-or-nothing.  Phase 1 validates every cut (net, clock, ALL listed T sinks present and movable); on any failure nothing is edited,
# the failures go to ACL_OUT/uncut_nets.txt (one net name per line) + ::acl_failed {name reason}, and the loop undoes / stops.
set acl_failed {}
proc acl_apply {ecofile iter} {
  set blk [ord::get_db_block]; set db [ord::get_db]; set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set fh [open $ecofile]; set d [json::json2dict [read $fh]]; close $fh
  if {[dict exists $d iter] && [string is integer -strict [dict get $d iter]]} { set iter [dict get $d iter] }   ;# T7: names follow the eco's iter
  set invm [$db findMaster [acl_env ACL_INV INVx2_ASAP7_75t_R]]
  set ::acl_failed {}
  set plan {}
  set k -1
  foreach c [dict get $d cuts] {
    incr k
    set nm [dict get $c name]
    set net [$blk findNet $nm]
    if {$net eq "NULL"} { lappend ::acl_failed [list $nm "net not found"]; continue }
    if {[$net isDoNotTouch]} { lappend ::acl_failed [list $nm "net dont_touch"]; continue }
    # JSON null / absent fields (json2dict gives the string "null"): treat as absent
    set cl ""; if {[dict exists $c clk_like]} { set cl [dict get $c clk_like] }
    if {![string is integer -strict $cl] || $cl < 0} { set cl "" }
    set x ""; set y ""
    if {[dict exists $c x]} { set x [dict get $c x] }
    if {[dict exists $c y]} { set y [dict get $c y] }
    if {![string is double -strict $x] || ![string is double -strict $y] || $x eq "" || $y eq ""} { lassign [acl_node_xy [lindex [dict get $c drv] 0]] x y }
    set clkinst ""; set clknet ""; set clkpin CLK
    if {$cl ne "" && ![lindex $::acl_isport $cl]} { set clkinst [lindex $::acl_nodes $cl] }
    if {$clkinst eq ""} {
      foreach s [dict get $c t_sinks] { set h [lindex $::acl_nodes [lindex $s 0]]; if {![lindex $::acl_isport [lindex $s 0]] && [acl_inst_clk $h] ne ""} { set clkinst $h; break } }
      if {$clkinst eq ""} { set h [lindex $::acl_nodes [lindex [dict get $c drv] 0]]; if {![lindex $::acl_isport [lindex [dict get $c drv] 0]] && [acl_inst_clk $h] ne ""} { set clkinst $h } }
    }
    if {$clkinst ne ""} {
      lassign [acl_inst_clk $clkinst] clknet clkpin
      if {$clknet eq ""} { set clkinst "" }
    }
    if {$clkinst eq ""} {
      set clknet [acl_nearest_free_leaf $x $y]
      if {$clknet eq ""} { lappend ::acl_failed [list $nm "no clock found"]; continue }
      set clkinst [acl_any_flop_inst]; set clkpin CLK
    }
    lassign [acl_clk_info $clknet] croot cgated cfree
    if {$cgated} { set clknet $cfree }
    set cn ""; if {[dict exists $c clk_net]} { set cn [dict get $c clk_net] }
    if {[string is integer -strict $cn] && $cn >= 0} { set clknet [lindex $::acl_nets $cn] }   ;# never an ICG-gated net
    set stages 1; if {[dict exists $c stages] && [string is integer -strict [dict get $c stages]] && [dict get $c stages] >= 1} { set stages [dict get $c stages] }
    set mv {}; set bad ""
    foreach s [dict get $c t_sinks] {
      lassign $s sn sp
      set h [lindex $::acl_nodes $sn]
      if {[lindex $::acl_isport $sn]} {
        if {[$h getNet] eq $net} { lappend mv [list $h 1] } else { set bad "T sink port [$h getName] not on net" }
      } else {
        if {[$h isDoNotTouch]} { set bad "T sink [$h getName] dont_touch"; break }
        set it [$h findITerm $sp]
        if {$it ne "NULL" && [$it getNet] eq $net} { lappend mv [list $it 0] } else { set bad "T sink [$h getName]/$sp not on net" }
      }
      if {$bad ne ""} break
    }
    if {$bad eq "" && ![llength $mv]} { set bad "no T sinks" }
    if {$bad ne ""} { lappend ::acl_failed [list $nm $bad]; continue }
    set geo {}
    set drvn [lindex [dict get $c drv] 0]
    if {![lindex $::acl_isport $drvn]} {
      lassign [acl_node_xy $drvn] gdx gdy
      set sxs 0.0; set sys 0.0; set ns 0
      foreach m $mv { lassign $m o isb; if {$isb} continue
        lassign [[$o getInst] getLocation] la lb; set sxs [expr {$sxs + $la / $dbu}]; set sys [expr {$sys + $lb / $dbu}]; incr ns }
      if {$ns} { set geo [list $gdx $gdy [expr {$sxs / $ns}] [expr {$sys / $ns}]] }
    }
    lappend plan [list $k $c $net $clkinst $clkpin $clknet $x $y $mv $stages $geo]
  }
  if {[llength $::acl_failed]} {
    set fo [open [acl_env ACL_OUT /out]/uncut_nets.txt a]
    foreach f $::acl_failed { puts $fo [lindex $f 0]; puts "ACL FAILED cut [lindex $f 0]: [lindex $f 1]" }
    close $fo
    puts "ACL apply iter $iter: [llength $::acl_failed] of [llength [dict get $d cuts]] cuts cannot be applied: nothing edited"
    return [list 0 0 [llength $::acl_failed] {} 0]
  }
  # F1: clock attach plan (legacy single-net mode for ideal-clock post-place sessions)
  set legacy [expr {[acl_env ACL_CLK auto] eq "same" || ([acl_env ACL_CLK auto] eq "auto" && [acl_env OT_POSTPLACE_WORST 0] eq "1")}]
  set assign [dict create]; set clusters {}
  if {!$legacy} {
    set plan [acl_move_sites $plan]
    lassign [acl_assign_clocks $plan] assign clusters cfail
    if {[llength $cfail]} {
      set fo [open [acl_env ACL_OUT /out]/uncut_nets.txt a]
      foreach f $cfail { puts $fo [lindex $f 0]; puts "ACL FAILED cut [lindex $f 0]: [lindex $f 1]" }
      close $fo
      set ::acl_failed $cfail
      return [list 0 0 [llength $cfail] {} 0]
    }
  }
  # new leaf buffers (same master as the nearest leaf buffer, same parent net => same insertion delay to first order)
  set ckcells 0; set cknets {}; set ::acl_nchain 0; set ::acl_nrep 0
  set n 0
  foreach cl $clusters {
    lassign $cl tm pn cx cy ids sum
    set tdrv [acl_leaf_drv $tm]
    lassign $tdrv tinst tmaster tparent tinpin tout
    set bname "acl_ck_${iter}_$n"
    # (b) reach: the new leaf must not hang on a parent net stretched over more than the distance limit: repeater chain from the parent net
    set reach [acl_reach_dist]
    lassign [acl_nearest_pin $tparent $cx $cy] qd qx qy
    set parent_use $tparent; set nrep 0
    if {$qd > $reach} {
      set nrep [expr {int(ceil($qd / $reach)) - 1}]
      if {[regexp {^(INV|CKINV)} [$tmaster getName]] && ($nrep % 2)} { incr nrep }   ;# an inverting template: even chain keeps the polarity
      set prev $tparent
      for {set r 1} {$r <= $nrep} {incr r} {
        set rname "acl_ck_r_${iter}_${n}_$r"
        set ri [odb::dbInst_create $blk $tmaster $rname]
        set rn [odb::dbNet_create $blk ${rname}_n]
        foreach bit [$ri getITerms] {
          if {[$bit getSigType] eq "POWER" || [$bit getSigType] eq "GROUND"} continue
          if {[[$bit getMTerm] getIoType] eq "OUTPUT"} { $bit connect $rn } else { $bit connect $prev }
        }
        $rn setSigType CLOCK
        set rx [expr {$qx + ($cx - $qx) * $r / double($nrep + 1)}]; set ry [expr {$qy + ($cy - $qy) * $r / double($nrep + 1)}]
        $ri setLocation [expr {int($rx * $dbu - [$tmaster getWidth] / 2)}] [expr {int($ry * $dbu - [$tmaster getHeight] / 2)}]; $ri setPlacementStatus PLACED
        dict set ::acl_ckref [$rn getName] [$tm getName]
        incr ckcells
        set prev $rn
      }
      set parent_use $prev
      incr ::acl_nchain; incr ::acl_nrep $nrep
      puts [format "ACL clock reach: leaf %s parent %s nearest pin %.1f um (limit %s): chain of %d x %s from the parent net" $bname [$tparent getName] $qd $reach $nrep [$tmaster getName]]
    }
    set bi [odb::dbInst_create $blk $tmaster $bname]
    set bn [odb::dbNet_create $blk ${bname}_n]
    foreach bit [$bi getITerms] {
      if {[$bit getSigType] eq "POWER" || [$bit getSigType] eq "GROUND"} continue
      if {[[$bit getMTerm] getIoType] eq "OUTPUT"} { $bit connect $bn } else { $bit connect $parent_use }
    }
    $bn setSigType CLOCK
    set bw [$tmaster getWidth]; set bh [$tmaster getHeight]
    $bi setLocation [expr {int($cx * $dbu - $bw / 2)}] [expr {int($cy * $dbu - $bh / 2)}]; $bi setPlacementStatus PLACED
    dict set ::acl_ckref [$bn getName] [$tm getName]
    lappend cknets $bn; incr ckcells
    puts "ACL clock leaf $bname [$tmaster getName] parent [$tparent getName] sinks $sum at [format %.1f $cx] [format %.1f $cy] (template leaf [$tm getName])"
    incr n
  }
  if {$::acl_ntapfb} { puts "ACL clock reach: $::acl_ntapfb flop sites / new leaves took a leaf of another tap of the same clock family (ACL_TAP_FALLBACK)" }
  puts "ACL clock reach: $::acl_nchain of [llength $clusters] new leaves needed a repeater chain ($::acl_nrep repeaters)"
  set made 0; set flops 0; set cells 0; set nets {}
  set pidx -1
  foreach pl $plan {
    incr pidx
    lassign $pl k c net clkinst clkpin clknet x y mv stages geo
    if {!$legacy} {
      set a [dict get $assign $pidx]
      if {[string is integer -strict $a]} { set clknet_use [lindex $cknets $a] } else { set clknet_use $a }
    } else { set clknet_use $clknet }
    set nm [dict get $c name]
    set fm [acl_pick_flop $clkinst]
    set w [$fm getWidth]; set h [$fm getHeight]
    set din $net
    for {set st 0} {$st < $stages} {incr st} {
      set fname "acl_${iter}_$k"; if {$st > 0} { append fname "_$st" }
      set f [odb::dbInst_create $blk $fm $fname]
      set qpin ""
      foreach it [$f getITerms] {
        set mt [$it getMTerm]; set mn [$mt getName]
        if {[$it getSigType] eq "POWER" || [$it getSigType] eq "GROUND"} continue   ;# the CLK pin has sigtype CLOCK: must be wired
        if {[$mt getIoType] eq "OUTPUT"} { set qpin $it; continue }
        if {$mn eq "D"} { $it connect $din } elseif {$mn eq $clkpin || [acl_isclk $it]} { $it connect $clknet_use } elseif {[regexp {^(SET|RESET)N$} $mn]} { $it connect [acl_tiehi] }
      }
      set q [odb::dbNet_create $blk ${fname}_q]; $qpin connect $q
      $f setLocation [expr {int($x * $dbu - $w / 2)}] [expr {int($y * $dbu - $h / 2)}]; $f setPlacementStatus PLACED
      set out $q; incr flops; incr cells
      if {[acl_is_inv_master [$fm getName]]} {
        set iv [odb::dbInst_create $blk $invm ${fname}_i]
        foreach it [$iv getITerms] {
          if {[$it getSigType] ne "SIGNAL"} continue
          if {[[$it getMTerm] getIoType] eq "OUTPUT"} { set yn [odb::dbNet_create $blk ${fname}_y]; $it connect $yn; set out $yn } else { $it connect $q }
        }
        $iv setLocation [expr {int($x * $dbu - $w / 2 + $w)}] [expr {int($y * $dbu - $h / 2)}]; $iv setPlacementStatus PLACED
        incr cells
      }
      set din $out
    }
    lappend ::acl_cutnames $nm [[lindex $::acl_nodes [lindex [dict get $c drv] 0]] getName] [$clkinst getName]
    foreach m $mv { lassign $m o isb; $o disconnect; $o connect $out }
    lappend nets $nm [$out getName]
    incr made
  }
  puts "ACL apply iter $iter: $made cuts done, 0 skipped, $flops flops / [expr {$flops + ($cells - $flops)}] cells added"
  if {$made} {
    detailed_placement
    if {[catch {check_placement -verbose} e]} { puts "ACL check_placement: $e" }
  }
  return [list $flops $made 0 $nets $cells]
}
set acl_tiehi_net ""
proc acl_tiehi {} {
  if {$::acl_tiehi_net ne ""} { return $::acl_tiehi_net }
  set blk [ord::get_db_block]
  foreach i [$blk getInsts] { if {[string match {TIEHI*} [[$i getMaster] getName]]} { foreach it [$i getITerms] { if {[$it isOutputSignal]} { set ::acl_tiehi_net [$it getNet]; return $::acl_tiehi_net } } } }
  error "ACL: no TIEHI in the design for an ASR flop family"
}
# re-estimate parasitics after the edit (placement RC; GRT stage: incremental global route of the touched nets first)
proc acl_grt_begin {} { global ot_tt_rc; if {$ot_tt_rc eq "grt"} { global_route -allow_congestion -start_incremental } }
proc acl_grt_end {} { global ot_tt_rc; if {$ot_tt_rc eq "grt"} { global_route -allow_congestion -end_incremental } }
# re-estimate parasitics after the edit.  GRT stage: acl_grt_begin ran BEFORE the netlist edit and acl_grt_end runs after it (re-routes the
# new / changed nets); only then estimate_parasitics -global_routing, so the accept / rollback decision sees fresh timing.
proc acl_estimate {} {
  global ot_tt_rc
  if {$ot_tt_rc eq "grt"} { estimate_parasitics -global_routing } else { estimate_parasitics -placement }
}
# optional stock TT setup repair (ACL_REPAIR=1): the FABLE-TOOLING 3.1 recipe
proc acl_repair {} {
  if {[acl_env ACL_REPAIR 0] ne "1"} return
  repair_design -slew_margin 50 -cap_margin 20 -verbose
  repair_timing -setup -setup_margin 20 -repair_tns 100 -max_buffer_percent 100 -verbose
  detailed_placement
  acl_estimate
}
# repair only the nets this iteration created (regdup.tcl's guard: a new flop loads the cut net's driver and drives a long net)
proc acl_repair_nets {names} {
  if {[acl_env ACL_NETREPAIR 1] ne "1" || ![llength $names]} return
  set map [dict create]
  foreach s [get_nets -hierarchical *] { dict set map [[sta::sta_to_db_net $s] getName] $s }
  set wl [rsz::check_max_wire_length [sta::distance_ui_sta 0] false]
  set n 0
  foreach nm $names { if {[dict exists $map $nm]} { if {![catch {rsz::repair_net_cmd [dict get $map $nm] $wl 0.0 0.0}]} { incr n } } }
  puts "ACL repaired $n of [llength $names] touched nets"
}

# FF hold (BC scene, TT-frame sessions with the multiscene on): wns / tns / #violations and the acl flops that launch or capture one
proc acl_hold {tag dir} {
  if {[catch {
    set w [sta::worst_slack -min]; set t [sta::total_negative_slack -min]
    sta::redirect_string_begin
    report_checks -path_delay min -group_path_count 20000 -endpoint_path_count 1 -slack_max 0 -format end -digits 2
    set rep [sta::redirect_string_end]
    set n [regexp -all {VIOLATED} $rep]
    set na 0
    foreach l [split $rep "\n"] { if {[string match {*VIOLATED*} $l] && [string match {*acl_*} $l]} { incr na } }
    puts "ACL HOLD $tag wns $w tns $t n_viol $n n_viol_on_acl_flops $na"
    set fh [open $dir/hold_$tag.rpt w]; puts $fh $rep; close $fh
    return [list $w $t $n $na]
  } e]} { puts "ACL HOLD $tag not available: $e"; return [list NA NA NA NA] }
}
# report SDC exceptions that touch a cut net / driver / sink / capture flop name
proc acl_sdc_exceptions {sdcfile outfile} {
  set fh [open $outfile w]
  if {![file exists $sdcfile]} { puts $fh "no sdc $sdcfile"; close $fh; return 0 }
  set names [lsort -unique $::acl_cutnames]
  set f [open $sdcfile]; set txt [read $f]; close $f
  set hits 0
  foreach ln [split $txt "\n"] {
    if {![regexp {^\s*set_(false_path|multicycle_path|max_delay|min_delay|disable_timing)} $ln]} continue
    set toks [regexp -all -inline {[^\s\[\]\{\}"]+} $ln]
    set hit 0
    foreach t $toks { if {[string index $t 0] eq "-"} continue; foreach nm $names { if {[string match $t $nm]} { set hit 1; break } }; if {$hit} break }
    if {$hit} { puts $fh $ln; incr hits }
  }
  close $fh
  puts "ACL SDC exceptions touching cuts: $hits (see $outfile)"
  return $hits
}
