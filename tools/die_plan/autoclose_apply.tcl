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
  dict set ::acl_leafdrv $key $r
  return $r
}
# assign a clock net to every planned cut: nearest leaf of the same root that is free-running, within the distance limit and
# with room under the cap (existing sinks + new); else queue it for a new leaf buffer.  Returns {assign clusters failed}
#   assign: dict idx -> net object | cluster id (integer); clusters: list of {template_drv parentnet cx cy members}
proc acl_assign_clocks {plan} {
  set ::acl_leaves {}; set ::acl_leaf_add [dict create]; set ::acl_leafdrv [dict create]
  acl_leaf_index
  set cap [acl_leaf_cap]; set dist [acl_leaf_dist]
  set assign [dict create]; set waiting {}; set failed {}
  set idx -1
  foreach pl $plan {
    incr idx
    lassign $pl k c net clkinst clkpin clknet x y mv stages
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
      lappend clusters [list $stm $pn $cx $cy $ids $sum]
      foreach w $mem { dict set assign [lindex $w 0] $cid }
      set rem [lmap w $rem {if {[lsearch -exact $ids [lindex $w 0]] >= 0} continue; set w}]
    }
  }
  return [list $assign $clusters $failed]
}
# F1(d): clock arrival (ps, max rise) at the CLK pins of the new flops vs the other sinks of the same clock nets (min / median / max)
proc acl_clk_spread {iter} {
  if {[acl_env ACL_SPREAD 1] ne "1"} return
  set blk [ord::get_db_block]
  set mine {}; set nb {}; set seen [dict create]; set t0 [clock seconds]; set maxn [acl_env ACL_SPREAD_N 60]
  foreach f [$blk getInsts] {
    if {[dict size $seen] >= $maxn || [clock seconds] - $t0 > 120} break
    set nm [$f getName]
    if {![string match acl_${iter}_* $nm] || [string match *_i $nm] || [string match acl_ck_* $nm]} continue
    foreach it [$f getITerms] { if {[acl_isclk $it]} {
      set n [$it getNet]; if {$n eq "NULL" || [dict exists $seen [$n getName]]} continue
      dict set seen [$n getName] 1
      if {[catch {
        foreach pin [get_pins -of_objects [get_nets [$n getName]]] {
          set pn [get_full_name $pin]
          if {![string match */CLK $pn]} continue
          set a [get_property $pin arrival_max_rise]
          if {![string is double -strict $a]} continue
          if {[string match acl_* $pn]} { lappend mine $a } else { lappend nb $a }
        }
      } e]} { puts "ACL CLKSPREAD error: $e"; break }
    } }
  }
  foreach {lab l} [list acl_flops $mine neighbours $nb] {
    if {![llength $l]} { puts "ACL CLKSPREAD iter $iter $lab: n/a"; continue }
    set s [lsort -real $l]
    puts [format "ACL CLKSPREAD iter %s %s: n %d min %.1f median %.1f max %.1f ps (%d clock nets sampled)" $iter $lab [llength $s] [lindex $s 0] [lindex $s [expr {[llength $s]/2}]] [lindex $s end] [dict size $seen]]
  }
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
    lappend plan [list $k $c $net $clkinst $clkpin $clknet $x $y $mv $stages]
  }
  if {[llength $::acl_failed]} {
    set fo [open [acl_env ACL_OUT /out]/uncut_nets.txt w]
    foreach f $::acl_failed { puts $fo [lindex $f 0]; puts "ACL FAILED cut [lindex $f 0]: [lindex $f 1]" }
    close $fo
    puts "ACL apply iter $iter: [llength $::acl_failed] of [llength [dict get $d cuts]] cuts cannot be applied: nothing edited"
    return [list 0 0 [llength $::acl_failed] {} 0]
  }
  # F1: clock attach plan (legacy single-net mode for ideal-clock post-place sessions)
  set legacy [expr {[acl_env ACL_CLK auto] eq "same" || ([acl_env ACL_CLK auto] eq "auto" && [acl_env OT_POSTPLACE_WORST 0] eq "1")}]
  set assign [dict create]; set clusters {}
  if {!$legacy} {
    lassign [acl_assign_clocks $plan] assign clusters cfail
    if {[llength $cfail]} {
      set fo [open [acl_env ACL_OUT /out]/uncut_nets.txt w]
      foreach f $cfail { puts $fo [lindex $f 0]; puts "ACL FAILED cut [lindex $f 0]: [lindex $f 1]" }
      close $fo
      set ::acl_failed $cfail
      return [list 0 0 [llength $cfail] {} 0]
    }
  }
  # new leaf buffers (same master as the nearest leaf buffer, same parent net => same insertion delay to first order)
  set ckcells 0; set cknets {}
  set n 0
  foreach cl $clusters {
    lassign $cl tm pn cx cy ids sum
    set tdrv [acl_leaf_drv $tm]
    lassign $tdrv tinst tmaster tparent tinpin tout
    set bname "acl_ck_${iter}_$n"
    set bi [odb::dbInst_create $blk $tmaster $bname]
    set bn [odb::dbNet_create $blk ${bname}_n]
    foreach bit [$bi getITerms] {
      if {[$bit getSigType] eq "POWER" || [$bit getSigType] eq "GROUND"} continue
      if {[[$bit getMTerm] getIoType] eq "OUTPUT"} { $bit connect $bn } else { $bit connect $tparent }
    }
    $bn setSigType CLOCK
    set bw [$tmaster getWidth]; set bh [$tmaster getHeight]
    $bi setLocation [expr {int($cx * $dbu - $bw / 2)}] [expr {int($cy * $dbu - $bh / 2)}]; $bi setPlacementStatus PLACED
    lappend cknets $bn; incr ckcells
    puts "ACL clock leaf $bname [$tmaster getName] parent [$tparent getName] sinks $sum at [format %.1f $cx] [format %.1f $cy] (template leaf [$tm getName])"
    incr n
  }
  set made 0; set flops 0; set cells 0; set nets {}
  set pidx -1
  foreach pl $plan {
    incr pidx
    lassign $pl k c net clkinst clkpin clknet x y mv stages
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
