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
      if {![$it isClocked]} continue
      lassign [$it getAvgXY] ok x y
      if {!$ok} continue
      set sx [expr {$sx + $x / $dbu}]; set sy [expr {$sy + $y / $dbu}]; incr n
    }
    if {$n} { lappend ::acl_leaves [list $net [expr {$sx / $n}] [expr {$sy / $n}] $n [acl_clock_root $net]] }
  }
  puts "ACL clock leaves [llength $::acl_leaves]"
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
  set made 0; set flops 0; set cells 0; set nets {}
  foreach pl $plan {
    lassign $pl k c net clkinst clkpin clknet x y mv stages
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
        if {$mn eq "D"} { $it connect $din } elseif {$mn eq $clkpin || [$it isClocked]} { $it connect [acl_clock_net $x $y $clknet] } elseif {[regexp {^(SET|RESET)N$} $mn]} { $it connect [acl_tiehi] }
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
