# fwdclk_balance.tcl (C-FWDCLK-PHASE-BALANCE, QC-R3-SCCLK 11-29): POST_CTS export-branch delay balance for forwarded clock
# outputs fclk_out_<x>, sourced by cts_post.tcl when OT_FWDCLK_BALANCE=1, after the tap balance and before pg_connect.
#
# Why (QC CTS probes, KV phaserev OpenSTA, TT, data minus forwarded clock at the export pins, stock window -385 / +166.6):
#   Each bus has a near-constant data arrival at its pins, D ~ 375-400 ps from the clk source edge, set by the launch tap
#   insertion, clk-to-q and the output path.  So d-f max ~ D - fclk pin arrival.  The fclk pin arrival is the tap's sink
#   insertion plus the export branch.  Every QC tap has about the same sink mean (240-280 ps), so the tap choice does not
#   decide the phase; the export branch does.
#     near tap, short branch (4-7 buffers): fclk arrives 110-190 ps, d-f max 185-260 -> FAIL max
#       (slw_st_b_v1 cle6023ec2 repoint x_st_a_o 124 ps / 251.2; coll_core shr_r_tx 110 ps / 260.1)
#     far tap, long leg (12-19 buffers over 1.7 mm): fclk arrives 500-880 ps, d-f min -460..-560 -> FAIL min
#       (coll_core 77f2 io_collective out_* 859-883 ps)
#     balanced branch (9-11 buffers, fclk ~ tap sink mean): d-f max 115-160 -> PASS
#       (coll_core flt_o, out_err ... on the repoint)
#   The repoint to the nearest tap (reach <= 405 um) fixes the far-tap MIN side but leaves short branches early.  This
#   hook keeps the near tap and pads each early export branch AT ITS PORT with clock buffers until the measured
#   d-f max is at or below OT_FWB_HI, never letting d-f min fall below OT_FWB_LO.
#
# What: per output port fclk_out_<x> that has data ports <x>[*] and/or cland_fstart_out_<x>[*] (an export with no data bus,
# e.g. cland_up, is skipped): measure, from the clk source edge, the data arrival max/min over its bus pins and the clock
# arrival max/min at the fclk port pin, per scene; d-f max = Dmax - Fmax, d-f min = Dmin - Fmin (worst scene).  While
# d-f max > HI, insert ONE buffer between the port and its net (placed at the port, clamped into the core), re-estimate
# placement parasitics, re-measure; keep it only when d-f max drops by >= OT_FWB_GAIN and d-f min stays >= LO, else
# remove it and try the next smaller ladder master (OT_FWB_BUFS, default BUFx4 BUFx2 HB1xp67).  At most OT_FWB_MAX buffers
# per port (default 12).  Inserted cells and nets are CLOCK / dont_touch; no SDC, port, function or tap change.
# A port already in the window, or late (d-f max <= HI), is never touched: this hook only delays.
# Lines: OT_FWB <port> ... per step, OT_FWB DONE <port> buffers=n d-f max a -> b min c -> d, OT_FWB SUMMARY.
# Knobs: OT_FWB_HI (60), OT_FWB_LO (-285), OT_FWB_GAIN (2), OT_FWB_MAX (16), OT_FWB_BUFS, OT_FWB_CLOCK (clk),
#   OT_FWB_SINGLE_START (0): 1 also measures a cland_fstart_out_<x> that is one bit without an index (the form the bind writes),
#   OT_FWB_WIN_HI (171.6) / OT_FWB_WIN_LO (-385): the stock receiver window; a port left outside it prints OT_FWB WINDOW-FAIL.
# Safety (Opus reviews 11-29): any error rolls back every buffer and net this run made (ports back on their own nets), so
# 4_1_cts.odb is either fully balanced and legalized or carries none of its buffers (cells DPL already moved stay legal); names are unique on a re-run; the final DONE / SUMMARY
# numbers are measured after detailed_placement.

# ---- pure decision helpers (tclsh-testable) -----------------------------------------------------------------------
proc ot_fwb_knob {name default} {
  if {[info exists ::env($name)] && $::env($name) ne ""} { return $::env($name) }
  return $default
}
proc ot_fwb_need {dfmax hi} {
  # 1 when the branch is early (d-f max above the target), else 0
  expr {$dfmax ne "" && $dfmax > $hi}
}
proc ot_fwb_keep {before after lo gain} {
  # before / after: {dfmax dfmin}; a step is kept when it lowers d-f max by >= gain and keeps d-f min >= lo
  lassign $before b0 b1
  lassign $after a0 a1
  if {$a0 eq "" || $a1 eq ""} { return 0 }
  expr {($a0 <= $b0 - $gain) && ($a1 >= $lo)}
}
proc ot_fwb_window {dfmax dfmin whi wlo} {
  # PASS / FAIL against the stock receiver window, NA when no arrival pair
  if {$dfmax eq "" || $dfmin eq ""} { return NA }
  expr {($dfmax <= $whi && $dfmin >= $wlo) ? "PASS" : "FAIL"}
}
proc ot_fwb_bus_of {port} {
  # fclk_out_<x>[0] / fclk_out_<x> -> <x>
  regsub {\[[0-9]+\]$} $port {} p
  if {![regexp {^fclk_out_(.+)$} $p -> x]} { return "" }
  return $x
}
proc ot_fwb_data_ports {x single} {
  # data ports measured against fclk_out_<x>.  The bind writes cland_fstart_out_<x> as ONE bit without an index, which the
  # indexed pattern never finds; single = 1 (OT_FWB_SINGLE_START) takes it by its exact name.  Only when no indexed port of
  # that name exists: the exact name of a real bus is the bus itself, not a pin.
  set out {}
  foreach p [get_ports -quiet [list "$x\[*\]"]] { lappend out $p }
  set start [get_ports -quiet [list "cland_fstart_out_$x\[*\]"]]
  if {![llength $start] && $single} { set start [get_ports -quiet [list "cland_fstart_out_$x"]] }
  foreach p $start { lappend out $p }
  return $out
}

# ---- OpenROAD part --------------------------------------------------------------------------------------------------
proc ot_fwb_arr {pin minmax clockprop clock} {
  # {scene -> arrival ps} of one clock at a pin: worst (max: latest, min: earliest) over rise/fall pin transitions, rising
  # clock edge only; clockprop 1 = the clock network arrival, 0 = data arrival launched by that clock
  if {$minmax eq "max"} { sta::worst_slack_cmd max } else { sta::worst_slack_cmd min }
  set out {}
  foreach transition {rise fall} {
    foreach vertex [$pin vertices] {
      if {$vertex eq "NULL"} continue
      set paths [$vertex path_iterator $transition $minmax]
      while {[$paths has_next]} {
        set path [$paths next]
        set tag [$path tag]
        # tag: id scene <tr><minmax> CLOCK <clock edge> [(clock prop)] ...; only paths of the RISING clock edge (the
        # falling-edge clock-network tag sits half a period later and is not the forwarded edge)
        if {[lindex $tag 3] ne $clock || [lindex $tag 4] ne "^"} continue
        set isprop [expr {[string first "(clock prop)" $tag] >= 0}]
        if {$isprop != $clockprop} continue
        set a [sta::time_sta_ui [$path arrival]]
        if {![string is double -strict $a] || [regexp -nocase {inf|nan} $a]} continue
        set s [lindex $tag 1]
        if {![dict exists $out $s] || ($minmax eq "max" && $a > [dict get $out $s]) || ($minmax eq "min" && $a < [dict get $out $s])} {
          dict set out $s $a
        }
      }
      $paths finish
    }
  }
  return $out
}
proc ot_fwb_measure {r} {
  # -> r with dfmax / dfmin (worst over scenes present on both sides)
  # data is launched by the master clock (clk); the forwarded clock at its port is the generated clock defined there
  # (create_generated_clock -name fclk_out_<x> -master_clock clk ... [get_ports fclk_out_<x>]), whose arrival includes its
  # source latency from the clk source edge, so both sides share one time origin
  set clock [dict get $r clock]
  set fclock [dict get $r fclock]
  set fmax [ot_fwb_arr [dict get $r fpin] max 1 $fclock]
  set fmin [ot_fwb_arr [dict get $r fpin] min 1 $fclock]
  set dmax {}; set dmin {}
  foreach p [dict get $r dpins] {
    dict for {s a} [ot_fwb_arr $p max 0 $clock] { if {![dict exists $dmax $s] || $a > [dict get $dmax $s]} { dict set dmax $s $a } }
    dict for {s a} [ot_fwb_arr $p min 0 $clock] { if {![dict exists $dmin $s] || $a < [dict get $dmin $s]} { dict set dmin $s $a } }
  }
  set hi ""; set lo ""
  dict for {s a} $dmax { if {[dict exists $fmax $s]} { set v [expr {$a - [dict get $fmax $s]}]; if {$hi eq "" || $v > $hi} { set hi $v } } }
  dict for {s a} $dmin { if {[dict exists $fmin $s]} { set v [expr {$a - [dict get $fmin $s]}]; if {$lo eq "" || $v < $lo} { set lo $v } } }
  dict set r dfmax $hi
  dict set r dfmin $lo
  return $r
}
proc ot_fwb_insert {block bm ain aout r} {
  dict with r {
    set old [$bt getNet]
    set k $n
    while {[$block findInst "ot_fwb_${tag}_$k"] ne "NULL" || [$block findNet "ot_fwb_n_${tag}_$k"] ne "NULL"} { incr k }
    set b [odb::dbInst_create $block $bm "ot_fwb_${tag}_$k"]
    if {$b eq "NULL"} { error "OT_FWB: cannot create buffer on $port" }
    if {![dict exists $::ot_fwb_orig $port]} { dict set ::ot_fwb_orig $port [list $bt $old [$old isDoNotTouch] [$old getName]] }
    lappend ::ot_fwb_objs $b
    $b setLocation [expr {int($px)}] [expr {int($py)}]
    $b setPlacementStatus PLACED
    set nn [odb::dbNet_create $block "ot_fwb_n_${tag}_$k"]
    lappend ::ot_fwb_objs $nn
    $nn setSigType CLOCK
    set dt [$old isDoNotTouch]
    if {$dt} { $old setDoNotTouch 0 }
    $bt disconnect
    [$b findITerm $ain] connect $old
    [$b findITerm $aout] connect $nn
    $bt connect $nn
    if {$dt} { $old setDoNotTouch 1 }
    set last [list $b $nn $old]
    lappend made $b $nn
    incr n
  }
  return $r
}
proc ot_fwb_remove_last {r} {
  dict with r {
    lassign $last b nn old
    set made [lrange $made 0 end-2]
    set dt [$old isDoNotTouch]
    if {$dt} { $old setDoNotTouch 0 }
    $bt disconnect
    odb::dbInst_destroy $b
    odb::dbNet_destroy $nn
    set ::ot_fwb_objs [lsearch -all -inline -not -exact [lsearch -all -inline -not -exact $::ot_fwb_objs $b] $nn]
    $bt connect $old
    if {$dt} { $old setDoNotTouch 1 }
    incr n -1
    set last {}
  }
  return $r
}
proc ot_fwb_export_bus_names {block} {
  set names {}
  foreach getter {getBTerms getNets} {
    foreach object [$block $getter] {
      set name [$object getName]
      if {[string match {ot_fwb_src_*} $name] && [regexp {^(.+?)(\[-?[0-9]+\])+$} $name -> base]} {
        dict set names $base 1
      }
    }
  }
  return $names
}
proc ot_fwb_export_names {block recs} {
  foreach r $recs {
    dict with r {
      if {$n == 0} continue
      lassign [dict get $::ot_fwb_orig $port] _ source dt old_name
      if {$old_name ne $port || [$bt getNet] eq $source} continue
      # The BTerm moved to the last buffer net. If the upstream net still
      # has the output port's name, write_verilog aliases the buffer input
      # to the port and closes a loop in the exported netlist.
      if {![info exists bus_names]} { set bus_names [ot_fwb_export_bus_names $block] }
      set stem "ot_fwb_src_$tag"
      set name $stem
      for {set suffix 1} {
        [dict exists $bus_names $name] || [$block findNet $name] ne "NULL"
        || [$block findBTerm $name] ne "NULL" || [$block findInst $name] ne "NULL"
      } {incr suffix} {
        set name "${stem}_$suffix"
      }
      $source setDoNotTouch 0
      try {
        $source rename $name
        if {[$source getName] ne $name} { error "cannot rename source net $old_name to $name" }
      } finally {
        $source setDoNotTouch $dt
      }
      puts "OT_FWB EXPORT $port source net $name"
    }
  }
}
proc ot_fwb_rollback {block} {
  # undo every edit of this run: each touched port back on its original net, every inserted buffer and net destroyed
  set nb 0
  dict for {port pair} $::ot_fwb_orig {
    lassign $pair bt old dt name
    $old setDoNotTouch 0
    if {[$old getName] ne $name} {
      $old rename $name
      if {[$old getName] ne $name} { error "cannot restore source net $name" }
    }
    # GRT-TOOLING: after the padding loop the inserted nets are dont_touch and the BTerm sits on the LAST one; ODB-0375 "Attempt to disconnect
    # bterm of dont_touch net" aborted the rollback (c3x t1: DPL-0033 in check_placement, then rollback failed).  Clear dont_touch on the net
    # the BTerm is on before moving it back.
    set cur [$bt getNet]
    if {$cur ne "" && $cur ne "NULL"} { $cur setDoNotTouch 0 }
    $bt disconnect
    $bt connect $old
    $old setDoNotTouch $dt
  }
  foreach o $::ot_fwb_objs {
    if {[string match *dbInst* $o]} { $o setDoNotTouch 0; odb::dbInst_destroy $o; incr nb }
  }
  foreach o $::ot_fwb_objs {
    if {[string match *dbNet* $o]} { $o setDoNotTouch 0; odb::dbNet_destroy $o }
  }
  set ::ot_fwb_orig {}; set ::ot_fwb_objs {}
  return $nb
}
proc ot_fwb_run {} {
  set block [ord::get_db_block]
  set ::ot_fwb_orig {}; set ::ot_fwb_objs {}
  set whi [ot_fwb_knob OT_FWB_WIN_HI 171.6]
  set wlo [ot_fwb_knob OT_FWB_WIN_LO -385]
  set hi [ot_fwb_knob OT_FWB_HI 60]
  set lo [ot_fwb_knob OT_FWB_LO -285]
  set gain [ot_fwb_knob OT_FWB_GAIN 2]
  set lim [ot_fwb_knob OT_FWB_MAX 16]
  set clock [ot_fwb_knob OT_FWB_CLOCK clk]
  set single [ot_fwb_knob OT_FWB_SINGLE_START 0]
  if {$single ni {0 1}} { error "OT_FWB_SINGLE_START must be 0 or 1, not $single" }
  set ladder {}
  foreach nm [ot_fwb_knob OT_FWB_BUFS "BUFx4_ASAP7_75t_R BUFx2_ASAP7_75t_R HB1xp67_ASAP7_75t_R"] {
    set bm [[ord::get_db] findMaster $nm]
    if {$bm eq "NULL"} { error "OT_FWB: buffer master $nm missing" }
    set ain ""; set aout ""
    foreach mt [$bm getMTerms] {
      if {[$mt getSigType] in {POWER GROUND}} continue
      if {[$mt getIoType] eq "INPUT"} { set ain [$mt getName] } elseif {[$mt getIoType] eq "OUTPUT"} { set aout [$mt getName] }
    }
    lappend ladder [list $nm $bm $ain $aout]
  }
  set core [$block getCoreArea]
  set recs {}
  foreach bt [$block getBTerms] {
    set port [$bt getName]
    set x [ot_fwb_bus_of $port]
    if {$x eq "" || [$bt getIoType] ne "OUTPUT" || [$bt getNet] eq "NULL"} continue
    set dpins {}
    foreach p [ot_fwb_data_ports $x $single] { lappend dpins [sta::get_port_pin_error pin $p] }
    if {![llength $dpins]} { puts "OT_FWB $port skip: no data bus ports $x\[*\]"; continue }
    set fp [get_ports -quiet [list $port]]
    if {[llength $fp] != 1} { puts "OT_FWB $port skip: port not unique in STA"; continue }
    set bb [$bt getBBox]
    set px [expr {min(max(([$bb xMin] + [$bb xMax]) / 2, [$core xMin] + 1000), [$core xMax] - 2000)}]
    set py [expr {min(max(([$bb yMin] + [$bb yMax]) / 2, [$core yMin] + 1000), [$core yMax] - 2000)}]
    set r [dict create port $port bt $bt clock $clock fclock [regsub {\[[0-9]+\]$} $port {}] tag [regsub -all {[^A-Za-z0-9]} $port _] fpin [sta::get_port_pin_error pin $fp] \
      dpins $dpins px $px py $py n 0 last {} made {} rung 0 steps {}]
    lappend recs $r
  }
  if {![llength $recs]} { puts "OT_FWB SUMMARY ports=0 (no forwarded clock export with a data bus)"; return }
  estimate_parasitics -placement
  set nr [llength $recs]
  for {set i 0} {$i < $nr} {incr i} {
    set r [ot_fwb_measure [lindex $recs $i]]
    dict set r d0 [list [dict get $r dfmax] [dict get $r dfmin]]
    dict set r active [ot_fwb_need [dict get $r dfmax] $hi]
    if {[dict get $r dfmax] eq ""} { puts "OT_FWB [dict get $r port] WARN: no data/fclk arrival pair on $clock, untouched" }
    lset recs $i $r
  }
  set round 0
  while 1 {
    set any 0
    for {set i 0} {$i < $nr} {incr i} {
      set r [lindex $recs $i]
      if {![dict get $r active]} continue
      if {[dict get $r n] >= $lim} { dict set r active 0; lset recs $i $r; continue }
      set any 1
      dict set r prev [list [dict get $r dfmax] [dict get $r dfmin]]
      lassign [lindex $ladder [dict get $r rung]] nm bm ain aout
      lset recs $i [ot_fwb_insert $block $bm $ain $aout $r]
    }
    if {!$any} break
    estimate_parasitics -placement
    incr round
    set redo 0
    for {set i 0} {$i < $nr} {incr i} {
      set r [lindex $recs $i]
      if {![dict get $r active] || ![llength [dict get $r last]]} continue
      set r [ot_fwb_measure $r]
      set nm [lindex [lindex $ladder [dict get $r rung]] 0]
      if {[ot_fwb_keep [dict get $r prev] [list [dict get $r dfmax] [dict get $r dfmin]] $lo $gain]} {
        dict lappend r steps $nm
        puts [format "OT_FWB %s keep %s n=%d d-f max %.1f min %.1f" [dict get $r port] $nm [dict get $r n] [dict get $r dfmax] [dict get $r dfmin]]
        if {![ot_fwb_need [dict get $r dfmax] $hi]} { dict set r active 0 }
      } else {
        puts [format "OT_FWB %s drop %s (d-f max %s min %s vs %s)" [dict get $r port] $nm [dict get $r dfmax] [dict get $r dfmin] [dict get $r prev]]
        set r [ot_fwb_remove_last $r]
        lassign [dict get $r prev] pmx pmn
        dict set r dfmax $pmx; dict set r dfmin $pmn
        dict set r rung [expr {[dict get $r rung] + 1}]
        if {[dict get $r rung] >= [llength $ladder]} { dict set r active 0 }
        set redo 1
      }
      dict set r last {}
      lset recs $i $r
    }
    if {$redo} { estimate_parasitics -placement }
  }
  set padded 0
  for {set i 0} {$i < $nr} {incr i} {
    set r [lindex $recs $i]
    if {[llength [dict get $r made]]} {
      foreach o [dict get $r made] { $o setDoNotTouch 1 }
      incr padded
    }
  }
  if {$padded && [llength [info procs ot_pg_standard_bind]]} { ot_pg_standard_bind fwdclk_balance }
  if {$padded} {
    detailed_placement
    check_placement -verbose
  }
  estimate_parasitics -placement
  # final numbers after legalization
  set inwin 0; set left 0; set wfail 0
  for {set i 0} {$i < $nr} {incr i} {
    set r [ot_fwb_measure [lindex $recs $i]]
    dict with r {
      if {$dfmax ne "" && $dfmin ne "" && $dfmax <= $hi && $dfmin >= $lo} { incr inwin } elseif {$dfmax ne ""} { incr left }
      set w [ot_fwb_window $dfmax $dfmin $whi $wlo]
      lassign $d0 a0 b0
      puts "OT_FWB DONE $port buffers=$n steps={$steps} d-f max $a0 -> $dfmax min $b0 -> $dfmin (target max <= $hi, min >= $lo) window=$w"
      if {$w eq "FAIL"} {
        incr wfail
        puts "OT_FWB WINDOW-FAIL $port d-f max $dfmax min $dfmin outside stock window \[$wlo, $whi\] after $n buffers"
      }
    }
  }
  ot_fwb_export_names $block $recs
  puts "OT_FWB SUMMARY ports=$nr padded=$padded in_target=$inwin outside=$left window_fail=$wfail rounds=$round hi=$hi lo=$lo win=\[$wlo,$whi\]"
}
if {![info exists ::ot_fwb_lib_only]} {
  if {[catch { ot_fwb_run } e]} {
    set nb 0
    if {([info exists ::ot_fwb_objs] && [llength $::ot_fwb_objs]) || ([info exists ::ot_fwb_orig] && [dict size $::ot_fwb_orig])} {
      if {[catch { set nb [ot_fwb_rollback [ord::get_db_block]] } e2]} { error "OT_FWB: error $e and rollback failed: $e2" }
      estimate_parasitics -placement
    }
    puts "OT_FWB WARN: not applied (rolled back $nb buffers): $e"
  }
}
