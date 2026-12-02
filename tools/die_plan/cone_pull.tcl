# cone_pull.tcl: TOOL-CONEPULL (PLACE-F 12-01, class "logic cone displaced from its endpoint flops", PLACE-CAUSES-1201 f-logic: 21 of 61 REAL types).
# After global placement, before repair_design (PRE_RESIZE, chained behind the stage balancer), a failing register-to-register setup path whose
# start and end flops are close but whose logic went out and back (path length far above the Manhattan distance of its two flops: the
# placer parked the cone with the 260-flop bank it reduces, kv3_pc u_boot.u_test phase -> ok: ends 4 um apart, cone 370 um away, 1,650 um of
# wire, 16 buffers) gets its interior cells moved toward the midpoint of its end flops.  Coordinates only, no netlist change.
#   OT_CONEPULL=report  find + log the displaced cones, DB unchanged
#   OT_CONEPULL=move    the same, then apply (halved step per round, measured; a round that does not improve the measured WNS / TNS
#                       is reverted, and a cone whose own endpoint got worse is reverted)
# Timing basis: estimate_parasitics -placement on the unbuffered placement (every long leg is priced at its real distance; ranking, not
# signoff).  Knobs: OT_CONEPULL_ROUNDS (3), OT_CONEPULL_STEP (0.5 of the way to the midpoint per round), OT_CONEPULL_PATHS (2000 worst
# endpoints read per round), OT_CONEPULL_MIN_EXCESS_UM (150: path length minus end-to-end Manhattan distance), OT_CONEPULL_MAX_MOVE_UM (600
# cumulative per cell), OT_CONEPULL_MAX_CELLS (20000 moved per round), OT_CONEPULL_OUT (default RESULTS_DIR).
# Never moves: macros, FIRM / LOCKED / dont_touch cells, PLACE-REGION members, clock cells, flops (the end flops are the anchors).
proc cp_env {n d} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }
proc cp_um {v} { return [expr {double($v) / $::cp_dbu}] }
proc cp_center {inst} {
  set b [$inst getBBox]
  return [list [expr {([$b xMin] + [$b xMax]) / 2.0}] [expr {([$b yMin] + [$b yMax]) / 2.0}]]
}
# -> {} or a paths record list: {slack S_inst E_inst {interior insts} L_um D_um}
proc cp_one {pe} {
  if {[$pe check_role] ne "setup"} { return {} }
  set sp [get_property $pe startpoint]
  set ep [get_property $pe endpoint]
  if {[$sp is_top_level_port] || [$ep is_top_level_port]} { return {} }
  set seq {}
  foreach pt [get_property $pe points] {
    set pin [get_property $pt pin]
    if {[$pin is_top_level_port]} { return {} }
    set i [[sta::sta_to_db_pin $pin] getInst]
    if {![llength $seq] || [lindex $seq end] ne $i} { lappend seq $i }
  }
  if {[llength $seq] < 3} { return {} }
  set s [lindex $seq 0]; set e [lindex $seq end]
  set L 0.0; set prev ""
  foreach i $seq {
    set c [cp_center $i]
    if {$prev ne ""} { set L [expr {$L + abs([lindex $c 0] - [lindex $prev 0]) + abs([lindex $c 1] - [lindex $prev 1])}] }
    set prev $c
  }
  set cs [cp_center $s]; set ce [cp_center $e]
  set D [expr {abs([lindex $cs 0] - [lindex $ce 0]) + abs([lindex $cs 1] - [lindex $ce 1])}]
  return [list [get_property $pe slack] $s $e [lrange $seq 1 end-1] [cp_um $L] [cp_um $D]]
}
proc cp_paths {n} {
  set out {}
  set pes [find_timing_paths -path_delay max -group_path_count $n -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack -slack_max 0]
  foreach pe $pes {
    if {[catch {cp_one $pe} rec]} { puts "CONEPULL path skipped: $rec"; continue }
    if {[llength $rec]} { lappend out $rec }
  }
  return $out
}
proc cp_movable {inst} {
  set m [$inst getMaster]
  if {[$m isBlock] || [string match "*DFF*" [$m getName]] || [string match "*DLL*" [$m getName]] || [string match "*DHL*" [$m getName]]} { return 0 }
  if {[$inst isDoNotTouch] || [$inst getPlacementStatus] ne "PLACED" || [$inst getRegion] ne "NULL"} { return 0 }
  # clock network cells
  foreach it [$inst getITerms] { if {[$it getNet] ne "NULL" && [$it getSigType] eq "CLOCK"} { return 0 } }
  return 1
}
# odb keeps bus-bit instance names escaped (q\[13\]$_DFF_P_), sta finds them plain
proc cp_sta_pin {iname mterm} {
  set plain [string map [list "\\\[" "\[" "\\\]" "\]"] $iname]
  foreach c [list "$plain/$mterm" "$iname/$mterm"] {
    if {![catch {sta::find_pin $c} p] && $p ne "NULL" && $p ne ""} { return $p }
  }
  return ""
}
proc cp_slack {p} {
  if {$p eq ""} { return "" }
  if {[catch {get_property $p slack_max} s] || $s eq "" || [regexp -nocase {inf|nan} $s]} { return "" }
  return $s
}
# -> {wns tns} in ps (UI time units)
proc cp_wns_tns {} {
  return [list [sta::time_sta_ui [sta::worst_slack_cmd max]] [sta::time_sta_ui [sta::total_negative_slack_cmd max]]]
}
proc cp_est {} { estimate_parasitics -placement }
proc conepull_run {} {
  set mode [cp_env OT_CONEPULL ""]
  if {$mode ne "report" && $mode ne "move"} { return }
  set t0 [clock seconds]
  set blk [ord::get_db_block]
  set ::cp_dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set rounds [cp_env OT_CONEPULL_ROUNDS 3]
  set step [cp_env OT_CONEPULL_STEP 0.5]
  set npaths [cp_env OT_CONEPULL_PATHS 2000]
  set minx [cp_env OT_CONEPULL_MIN_EXCESS_UM 150]
  set maxm [cp_env OT_CONEPULL_MAX_MOVE_UM 600]
  set maxc [cp_env OT_CONEPULL_MAX_CELLS 20000]
  set odir [cp_env OT_CONEPULL_OUT $::env(RESULTS_DIR)]
  set rows {}
  set moved [dict create]   ;# inst name -> {orig x y (dbu) cumulative}
  cp_est
  lassign [cp_wns_tns] w0 t0s
  puts "CONEPULL start mode=$mode wns=$w0 tns=$t0s paths=$npaths"
  set w_first $w0; set t_first $t0s
  for {set r 1} {$r <= $rounds} {incr r} {
    set recs [cp_paths $npaths]
    set groups {}
    set claimed [dict create]
    set ncand 0
    foreach rec $recs {
      lassign $rec sl s e inter L D
      if {$L - $D < $minx} continue
      set mv {}
      foreach i $inter { if {[cp_movable $i] && ![dict exists $claimed [$i getName]]} { lappend mv $i } }
      if {![llength $mv]} continue
      incr ncand
      if {[dict size $claimed] + [llength $mv] > $maxc} break
      foreach i $mv { dict set claimed [$i getName] 1 }
      lappend groups [list $sl $s $e $mv $L $D]
    }
    if {![llength $groups]} { puts "CONEPULL round $r: no displaced cone (paths [llength $recs])"; break }
    if {$mode eq "report"} {
      foreach g $groups { lassign $g sl s e mv L D; lappend rows [list $r $sl [$s getName] [$e getName] [llength $mv] $L $D] }
      puts "CONEPULL report round $r: [llength $groups] displaced cones, [dict size $claimed] cells"
      break
    }
    # apply: every interior cell moves by step * (midpoint of the end flops - centroid of the interior)
    set undo {}
    set gundo {}
    foreach g $groups {
      lassign $g sl s e mv L D
      set cs [cp_center $s]; set ce [cp_center $e]
      set tx [expr {([lindex $cs 0] + [lindex $ce 0]) / 2.0}]; set ty [expr {([lindex $cs 1] + [lindex $ce 1]) / 2.0}]
      set cx 0.0; set cy 0.0
      foreach i $mv { set c [cp_center $i]; set cx [expr {$cx + [lindex $c 0]}]; set cy [expr {$cy + [lindex $c 1]}] }
      set cx [expr {$cx / [llength $mv]}]; set cy [expr {$cy / [llength $mv]}]
      set dx [expr {$step * ($tx - $cx)}]; set dy [expr {$step * ($ty - $cy)}]
      set gu {}
      foreach i $mv {
        set nm [$i getName]
        set b [$i getBBox]
        set ox [$b xMin]; set oy [$b yMin]
        if {[dict exists $moved $nm]} { lassign [dict get $moved $nm] x0 y0 } else { set x0 $ox; set y0 $oy }
        set nx [expr {int($ox + $dx)}]; set ny [expr {int($oy + $dy)}]
        # cumulative cap measured from the original seat
        if {abs($nx - $x0) + abs($ny - $y0) > $maxm * $::cp_dbu} continue
        set core [$blk getCoreArea]
        if {$nx < [$core xMin] || $ny < [$core yMin] || $nx + ([$b xMax] - [$b xMin]) > [$core xMax] || $ny + ([$b yMax] - [$b yMin]) > [$core yMax]} continue
        lappend gu [list $i $ox $oy $x0 $y0]
        $i setLocation $nx $ny
        dict set moved $nm [list $x0 $y0]
      }
      lappend gundo [list $g $gu [list [expr {$dx / $::cp_dbu}] [expr {$dy / $::cp_dbu}]]]
    }
    cp_est
    lassign [cp_wns_tns] w1 t1
    # a cone whose own end point got worse goes back
    set nrev 0
    set grows {}
    foreach gu $gundo {
      lassign $gu g cells dxy
      lassign $g sl s e mv L D
      set p [cp_sta_pin [$e getName] D]
      if {$p eq ""} continue
      set sa [cp_slack $p]
      set rv 0
      if {$sa ne "" && $sa < $sl - 1.0} {
        foreach c $cells { lassign $c i ox oy x0 y0; $i setLocation $ox $oy }
        incr nrev; set rv 1
      }
      lappend grows [list $r [$s getName] [$e getName] [llength $mv] [format %.0f $L] [format %.0f $D] [format %.0f [lindex $dxy 0]] [format %.0f [lindex $dxy 1]] [format %.1f $sl] $sa $rv]
    }
    if {$nrev} { cp_est; lassign [cp_wns_tns] w1 t1 }
    set gf [open [file join $odir cone_pull_groups.tsv] a]; foreach gr $grows { puts $gf [join $gr "\t"] }; close $gf
    puts "CONEPULL round $r: [llength $groups] cones ([dict size $claimed] cells), $nrev reverted, wns $w0 -> $w1, tns $t0s -> $t1"
    if {$w1 < $w0 - 2.0 || $t1 < $t0s} {
      # the round hurt the measured design: undo it all and stop
      foreach gu $gundo { foreach c [lindex $gu 1] { lassign $c i ox oy x0 y0; $i setLocation $ox $oy } }
      cp_est
      lassign [cp_wns_tns] w1 t1
      puts "CONEPULL round $r REJECTED (worse): restored, wns $w1 tns $t1"
      break
    }
    lappend rows [list $r $w0 $w1 $t0s $t1 [llength $groups] $nrev]
    set w0 $w1; set t0s $t1
  }
  set fh [open [file join $odir cone_pull.tsv] w]
  foreach row $rows { puts $fh [join $row "\t"] }
  close $fh
  puts "CONEPULL done [expr {[clock seconds] - $t0}] s, wns $w_first -> $w0, tns $t_first -> $t0s, cells moved [dict size $moved]"
}
conepull_run
