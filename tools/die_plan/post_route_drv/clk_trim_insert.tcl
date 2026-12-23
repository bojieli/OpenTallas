# AUTO-CLOSE 12-06 (owner: "if clock skew, rebalance the clock tree"): post-route per-sink clock latency, sized from the delay
# MEASURED in place under the real load.  Replaces the TOOL-SINKLAT sizing, which put one weak HB4xp67 in front of a whole leaf
# (30 flops) and got +160..+280 ps for 30..95 ps targets: the cell delay was load dependent and only a lower bound was checked.
# Here every group gets  leaf net -> [delay cells, each loaded by ONE cell input] -> load-isolating driver -> the group clock pins.
# Round 0 inserts the driver of every group, later rounds add at most one delay cell per group; after each round ONE parasitics
# estimate and one arrival read for all groups.  A cell is added only when its measured-so-far delay fits the remaining target,
# a cell that takes the group above target + over is removed again, and a group whose driver alone is above target + over is
# undone completely (status MIN-EXCEEDS: the caller pads those ends on the data side).  Never above the target: undershoot is
# safe (hold pads take the rest), overshoot is what cost setup before.
# Sourced by hold_eco_internal_run.py --insert-tcl (same session as hold_eco_internal_insert.tcl: libraries read, DB open).
# Plan ($::env(OT_PRD_HOLD_PLAN)): clock_pin<TAB>added_ps (corner of the loaded libraries), # comments.
# Writes $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv (the incremental route reads it) and clk_trim_groups.tsv.
# Env: S2_SDC (default /work/constraint.sdc)  S2_SETRC (default /work/setRC_rcx.tcl, else the platform setRC.tcl)  S2_TOL (6)  S2_OVER (6)  S2_QUANT (5)  S2_RADIUS_UM (15)  S2_MAX_STAGES (12)
#      S2_MENU "cell:ps ..." start values of the delay cells, replaced by the mean of what is measured in this session
namespace eval ::s2 {
  proc env {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
  # ---- pure helpers (unit tested through tclsh: no OpenROAD command below this line until "session") ----
  proc quantise {ps q} { expr {round(double($ps) / $q) * $q} }
  proc driver_for {n} { expr {$n <= 4 ? "BUFx4_ASAP7_75t_R" : ($n <= 16 ? "BUFx8_ASAP7_75t_R" : "BUFx12_ASAP7_75t_R")} }
  # largest menu cell whose delay fits the remaining need without passing target + over; "" = none fits
  proc pick {menu remaining tol over} {
    if {$remaining <= $tol} { return "" }
    set best ""; set bd -1
    dict for {c d} $menu { if {$d <= $remaining + $over && $d > $bd} { set best $c; set bd $d } }
    return $best
  }
  proc verdict {added target tol over} {
    if {$added > $target + $over} { return OVER }
    if {$added < $target - $tol} { return UNDER }
    return OK
  }
  proc parse_menu {txt} {
    set m [dict create]
    foreach e $txt { lassign [split $e :] c d; if {$c eq "" || ![string is double -strict $d] || $d <= 0} { error "S2_BAD_MENU $e" }; dict set m $c $d }
    return $m
  }
  proc read_plan {path} {
    set fh [open $path r]; set rows {}
    foreach ln [split [read $fh] \n] {
      if {$ln eq "" || [string index $ln 0] eq "#"} continue
      lassign [split $ln \t] pin ps
      if {$pin eq "" || ![string is double -strict $ps] || $ps <= 0} { close $fh; error "S2_BAD_PLAN_ROW $ln" }
      lappend rows [list $pin $ps]
    }
    close $fh
    return $rows
  }
  # ---- session ----
  variable occ; variable fill; variable rows; variable rowh; variable gone; variable removed 0; variable cells {}
  proc occ_build {} {
    variable occ; variable fill; variable rows; variable rowh; variable gone
    set blk [ord::get_db_block]; set rows {}; set rowh 0; set occ [dict create]; set fill [dict create]; set gone [dict create]
    foreach r [$blk getRows] {
      set bb [$r getBBox]; lappend rows [list [$bb yMin] [$bb xMin] [$bb xMax] [$r getOrient] [[$r getSite] getWidth]]
      set rowh [expr {max($rowh, [$bb yMax] - [$bb yMin])}]
    }
    foreach i [$blk getInsts] {
      set bb [$i getBBox]; set y [$bb yMin]
      if {[string match FILLER* [$i getName]] || [[$i getMaster] getType] eq "CORE_SPACER"} {
        dict lappend fill $y [list [$bb xMin] [$bb xMax] [$i getName]]
      } elseif {[[$i getMaster] isBlock] || ([$bb yMax] - $y) > $rowh} {
        foreach rw $rows { set ry [lindex $rw 0]; if {$ry < [$bb yMax] && $ry + $rowh > $y} { dict lappend occ $ry [list [$bb xMin] [$bb xMax]] } }
      } else { dict lappend occ $y [list [$bb xMin] [$bb xMax]] }
    }
    foreach b [$blk getBlockages] {
      if {[$b isSoft]} continue
      set bb [$b getBBox]
      foreach rw $rows { set ry [lindex $rw 0]; if {$ry < [$bb yMax] && $ry + $rowh > [$bb yMin]} { dict lappend occ $ry [list [$bb xMin] [$bb xMax]] } }
    }
    if {[env OT_CLKTRIM_KEEPOUT_NM 0] > 0} { keepout_build [env OT_CLKTRIM_KEEPOUT_NM 0] }
  }
  # S81-COL-STAGE2 12-22 (COORD arm B): a trim cell and its wires never sit within OT_CLKTRIM_KEEPOUT_NM of a wire on M1-M3 of an ORIGINAL clock or reset net
  # (sigtype CLOCK, or a name with clk / rst / reset, that is not one of our own clktrim_* nets): those nets stay frozen in the ECO route, so a trim net that
  # lands on them can only short (pva2370bfd: 6 M2 shorts, all trim net against such a net).  Each such wire marks the rows it touches busy over its x extent
  # plus the margin.  0 = off (the old behaviour).
  # axis-aligned segments {layer x0 y0 x1 y1} of the routed wire of NET (decoder walk; the wire's width is not included)
  proc wire_segs {net} {
    set w [$net getWire]; if {$w eq "NULL"} { return {} }
    set out {}; set dec [odb::dbWireDecoder]; $dec begin $w
    set lay ""; set px ""; set py ""
    for {set g 0} {$g < 1000000} {incr g} {
      set op [$dec next]
      if {$op == $odb::dbWireDecoder_END_DECODE} break
      if {$op in [list $odb::dbWireDecoder_PATH $odb::dbWireDecoder_SHORT $odb::dbWireDecoder_VWIRE]} {
        set lay [[$dec getLayer] getName]; set px ""
      } elseif {$op in [list $odb::dbWireDecoder_POINT $odb::dbWireDecoder_POINT_EXT $odb::dbWireDecoder_JUNCTION]} {
        set p [$dec getPoint]; set x [lindex $p 0]; set y [lindex $p 1]
        if {$px ne "" && $lay ne ""} { lappend out [list $lay [expr {min($px,$x)}] [expr {min($py,$y)}] [expr {max($px,$x)}] [expr {max($py,$y)}]] }
        set px $x; set py $y
      } elseif {$op in [list $odb::dbWireDecoder_VIA $odb::dbWireDecoder_TECH_VIA]} {
        if {![catch {set l [[$dec getLayer] getName]}]} { set lay $l }
      }
    }
    return $out
  }
  proc keepout_build {nm} {
    variable occ; variable rows; variable rowh
    set blk [ord::get_db_block]; set m [expr {int($nm * [$blk getDbUnitsPerMicron] / 1000.0)}]
    set n_wire 0; set n_net 0
    set rowset [dict create]; set ry0 [lindex [lindex $rows 0] 0]
    foreach rw $rows { dict set rowset [lindex $rw 0] 1; if {[lindex $rw 0] < $ry0} { set ry0 [lindex $rw 0] } }
    # the walk below visits ry0 + k*rowh only: a row off that lattice would silently get no keepout (the old all-rows scan blocked it), so refuse
    foreach rw $rows { set ry [lindex $rw 0]; if {($ry - $ry0) % $rowh != 0} { error "keepout_build: row at y=$ry is off the lattice ry0 $ry0 + k*rowh $rowh (irregular row pitch); the row walk would leave it without keepout" } }
    foreach net [$blk getNets] {
      set nn [$net getName]
      if {[string match clktrim_* $nn]} continue
      if {!([$net getSigType] eq "CLOCK" || [regexp -nocase {clk|rst|reset} $nn])} continue
      incr n_net
      foreach sg [wire_segs $net] {
        lassign $sg lay sx0 sy0 sx1 sy1
        if {$lay ni {M1 M2 M3}} continue
        set x0 [expr {$sx0 - $m}]; set x1 [expr {$sx1 + $m}]; set y0 [expr {$sy0 - $m}]; set y1 [expr {$sy1 + $m}]
        incr n_wire
        # rows are rowh apart: walk only the row origins the wire's y range touches (a scan of all rows per segment is O(segments x rows))
        for {set ry [expr {$ry0 + (($y0 - $rowh - $ry0) / $rowh) * $rowh}]} {$ry < $y1} {incr ry $rowh} {
          if {$ry + $rowh > $y0 && [dict exists $rowset $ry]} { dict lappend occ $ry [list $x0 $x1] }
        }
      }
    }
    puts "OT_CLKTRIM keepout ${nm}nm: $n_wire wire shapes of $n_net original clock/reset nets"
  }
  # nearest free legal site for a cell of width mw around (cx, cy): {x y orient}; removes filler under it; error when none within 8 x radius
  proc site {cx cy mw rad0} {
    variable occ; variable fill; variable rows; variable gone; variable removed
    set blk [ord::get_db_block]
    for {set rad $rad0} {$rad <= 8 * $rad0} {set rad [expr {$rad * 2}]} {
      set best ""
      foreach rw $rows {
        lassign $rw ry rx0 rx1 ror sw
        if {abs($ry - $cy) > $rad} continue
        set busy [expr {[dict exists $occ $ry] ? [lsort -integer -index 0 [dict get $occ $ry]] : {}}]
        set x $rx0
        foreach b [concat $busy [list [list $rx1 $rx1]]] {
          lassign $b b0 b1
          if {$b0 > $rx1} { set b0 $rx1 }
          set lo [expr {max($x, $cx - $rad)}]; set hi [expr {min($b0 - $mw, $cx + $rad)}]
          set px [expr {$rx0 + (($lo - $rx0 + $sw - 1) / $sw) * $sw}]
          if {$px <= $hi} {
            # the site of this gap closest to cx
            set want [expr {$rx0 + ((max($lo, min($hi, $cx - $mw / 2)) - $rx0) / $sw) * $sw}]
            if {$want < $px} { set want $px }
            set d [expr {abs($want + $mw / 2 - $cx) + abs($ry - $cy)}]
            if {$best eq "" || $d < [lindex $best 0]} { set best [list $d $want $ry $ror] }
          }
          if {$b1 > $x} { set x $b1 }
        }
      }
      if {$best ne ""} {
        lassign $best d px ry ror
        dict lappend occ $ry [list $px [expr {$px + $mw}]]
        if {[dict exists $fill $ry]} {
          foreach f [dict get $fill $ry] {
            lassign $f f0 f1 fname
            if {$f0 < $px + $mw && $px < $f1 && ![dict exists $gone $fname]} {
              set fi [$blk findInst $fname]
              if {$fi ne "NULL"} { odb::dbInst_destroy $fi; incr removed }
              dict set gone $fname 1
            }
          }
        }
        return [list $px $ry $ror]
      }
    }
    error "S2_NO_SITE within [expr {8 * $rad0}] dbu of $cx $cy"
  }
  proc master {name} {
    set m [[ord::get_db] findMaster $name]
    return [expr {$m eq "NULL" ? "" : $m}]
  }
  # one cell of master M between net IN and a new net; returns {inst outnet}
  proc cell {m name in cx cy rad} {
    set blk [ord::get_db_block]
    # SIGN-QC-HEAD 12-08: a second clock pass on an already trimmed database numbers its groups from 0 again: take the next free name
    set base $name; set k 1
    while {[$blk findInst $name] ne "NULL" || [$blk findNet ${name}_n] ne "NULL"} { set name ${base}_r$k; incr k }
    lassign [site $cx $cy [$m getWidth] $rad] px py ror
    set i [odb::dbInst_create $blk $m $name]
    $i setOrient $ror; $i setLocation $px $py; $i setPlacementStatus PLACED
    set o [odb::dbNet_create $blk ${name}_n]; $o setSigType CLOCK
    foreach mt [$m getMTerms] {
      set t [$i findITerm [$mt getName]]
      if {[$mt getSigType] in {POWER GROUND}} {
        set pg [$blk findNet [$mt getName]]; if {$pg eq "NULL"} { error "S2_NO_PG_NET [$mt getName]" }
        $t connect $pg
      } elseif {[$mt getIoType] eq "INPUT"} { $t connect $in } elseif {[$mt getIoType] eq "OUTPUT"} { $t connect $o }
    }
    return [list $i $o]
  }
  # arrivals are read only after a timing update: get_property on a pin of a session that never searched crashes OpenSTA
  # (Properties::pinArrival, signal 11: first real run 12-06; the same rc 139 TOOL-SINKLAT met)
  proc timing_update {} { find_timing_paths -path_delay min -group_path_count 1 }
  proc wire_rc {} {
    foreach f [list [env S2_SETRC ""] /work/setRC_rcx.tcl /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl] {
      if {$f ne "" && [file exists $f]} { uplevel #0 [list source $f]; puts "OT_CLKTRIM wire rc $f"; return }
    }
    error "S2_NO_WIRE_RC no setRC file (S2_SETRC): the placement estimate would see zero wire capacitance"
  }
  proc arrivals {pins prop} {
    timing_update
    set l {}
    foreach p $pins { set v [get_property $p $prop]; if {$v eq ""} { error "S2_NO_ARRIVAL [get_full_name $p] (clock not propagated?)" }; lappend l $v }
    return $l
  }
  proc added {g} {
    # mean / min / max of (arrival now - base) over the group pins
    set now [arrivals [dict get $g stapins] [dict get $g prop]]; set s 0.0; set mn 1e9; set mx -1e9
    foreach a $now b [dict get $g base] { set d [expr {$a - $b}]; set s [expr {$s + $d}]; if {$d < $mn} {set mn $d}; if {$d > $mx} {set mx $d} }
    return [list [expr {$s / [llength $now]}] $mn $mx]
  }
  # Both growth and final trim remove one stage per measurement. "last" is
  # calibration history only: after a pop it is empty even on a live chain.
  proc trim_head {blk g mean} {
    set leaf [$blk findNet [dict get $g leaf]]
    dict set g last ""
    if {[llength [dict get $g chain]]} {
      set head [lindex [dict get $g chain] 0]
      # Keep the smaller-cell retry during growth, excluding the overshooting type.
      dict lappend g ban [[$head getMaster] getName]
      set out ""
      foreach it [$head getITerms] { if {[$it isOutputSignal]} { set out [$it getNet] } }
      foreach it [$out getITerms] { if {[$it isInputSignal]} { $it disconnect; $it connect $leaf } }
      odb::dbInst_destroy $head; odb::dbNet_destroy $out
      dict set g chain [lrange [dict get $g chain] 1 end]
    } else {
      # Only the driver remains. Restore every original sink before removing it.
      foreach it [dict get $g its] { $it disconnect; $it connect $leaf }
      odb::dbInst_destroy [dict get $g drv]; odb::dbNet_destroy [dict get $g drvnet]
      dict set g state MIN-EXCEEDS; dict set g drv ""; dict set g drvnet ""; dict set g undone_at $mean
    }
    return $g
  }
  proc run {} {
    variable removed; variable cells
    set tol [env S2_TOL 6.0]; set over [env S2_OVER 6.0]; set q [env S2_QUANT 5.0]; set maxst [env S2_MAX_STAGES 12]
    set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
    set rad [expr {round([env S2_RADIUS_UM 15.0] * $dbu)}]
    set prop [env S2_ARRIVAL_PROP arrival_min_rise]
    set menu [dict create]
    dict for {c d} [parse_menu [env S2_MENU "BUFx2_ASAP7_75t_R:10 HB1xp67_ASAP7_75t_R:18 HB2xp67_ASAP7_75t_R:26 HB3xp67_ASAP7_75t_R:32 HB4xp67_ASAP7_75t_R:38"]] {
      if {[master $c] ne ""} { dict set menu $c $d }
    }
    if {![dict size $menu]} { error "S2_NO_DELAY_CELL in the database" }
    set seen [dict create]   ;# cell -> {sum n} of measured increments
    read_sdc [env S2_SDC /work/constraint.sdc]
    set_propagated_clock [all_clocks]
    wire_rc
    # groups: (clock net, quantised target)
    set groups [dict create]
    foreach row [read_plan $::env(OT_PRD_HOLD_PLAN)] {
      lassign $row pin ps
      set p [get_pins -quiet $pin]
      if {[llength $p] != 1} { error "S2_PIN_NOT_UNIQUE $pin" }
      set it [sta::sta_to_db_pin $p]; set net [$it getNet]
      if {$net eq "NULL"} { error "S2_PIN_UNCONNECTED $pin" }
      set t [quantise $ps $q]; if {$t <= 0} continue
      dict lappend groups "[$net getName]\t$t" [list $pin $p $it]
    }
    occ_build
    estimate_parasitics -placement
    set G {}; set gi 0
    dict for {key mem} $groups {
      lassign [split $key \t] lname target
      set stapins {}; set its {}; set sx 0; set sy 0
      foreach m $mem {
        lassign $m pin p it; lappend stapins $p; lappend its $it
        set bb [expr {[[[$it getInst] getMaster] isBlock] ? [$it getBBox] : [[$it getInst] getBBox]}]
        set sx [expr {$sx + ([$bb xMin] + [$bb xMax]) / 2}]; set sy [expr {$sy + ([$bb yMin] + [$bb yMax]) / 2}]
      }
      lappend G [dict create id $gi leaf $lname target $target stapins $stapins its $its prop $prop base [arrivals $stapins $prop] \
        cx [expr {int($sx / [llength $mem])}] cy [expr {int($sy / [llength $mem])}] chain {} state GROW pin0 [lindex [lindex $mem 0] 0]]
      incr gi
    }
    # round 0: the load-isolating driver of every group
    set G2 {}
    foreach g $G {
      set m [master [driver_for [llength [dict get $g its]]]]
      if {$m eq ""} { set m [master BUFx4_ASAP7_75t_R] }
      if {$m eq ""} { error "S2_NO_DRIVER_CELL" }
      set leaf [$blk findNet [dict get $g leaf]]
      # SIGN-QC-HEAD / SIGN-S81 12-07: a group without a free site (next to a macro) is that group's problem, not the pass's
      if {[catch {cell $m clktrim_[dict get $g id]_drv $leaf [dict get $g cx] [dict get $g cy] $rad} made]} {
        if {![string match S2_NO_SITE* $made]} { error $made }
        puts "OT_CLKTRIM skip no_site group [dict get $g id] ([dict get $g pin0])"
        dict set g state MIN-EXCEEDS; dict set g drv ""; dict set g chain {}; dict set g undone_at 0.0
        lappend G2 $g; continue
      }
      lassign $made inst onet
      foreach it [dict get $g its] { $it disconnect; $it connect $onet }
      dict set g drv $inst; dict set g drvnet $onet; dict set g last ""
      lappend G2 $g
    }
    set G $G2
    for {set round 0} {$round <= $maxst} {incr round} {
      estimate_parasitics -placement
      set G2 {}; set active 0
      foreach g $G {
        if {[dict get $g state] ne "GROW"} { lappend G2 $g; continue }
        lassign [added $g] mean mn mx
        set target [dict get $g target]
        # calibrate the menu with what the last cell really added
        if {[dict get $g last] ne ""} {
          lassign [dict get $g last] lc lprev
          set inc [expr {$mean - $lprev}]
          if {$inc > 0} {
            lassign [expr {[dict exists $seen $lc] ? [dict get $seen $lc] : {0.0 0}}] s n
            dict set seen $lc [list [expr {$s + $inc}] [incr n]]
            dict set menu $lc [expr {($s + $inc) / $n}]
          }
        }
        if {$mean > $target + $over} {
          set g [trim_head $blk $g $mean]
          if {[dict get $g state] eq "GROW"} { incr active }
          lappend G2 $g; continue
        }
        set gmenu $menu
        if {[dict exists $g ban]} { foreach bc [dict get $g ban] { set gmenu [dict remove $gmenu $bc] } }
        set c [pick $gmenu [expr {$target - $mean}] $tol $over]
        if {$c eq "" || [llength [dict get $g chain]] >= $maxst} { dict set g state DONE; lappend G2 $g; continue }
        # new delay cell at the head of the chain: leaf -> NEW -> (old head)
        set leaf [$blk findNet [dict get $g leaf]]
        set head [expr {[llength [dict get $g chain]] ? [lindex [dict get $g chain] 0] : [dict get $g drv]}]
        set hin ""
        foreach it [$head getITerms] { if {[$it isInputSignal] && [[$it getMTerm] getSigType] eq "SIGNAL"} { set hin $it } }
        if {[catch {cell [master $c] clktrim_[dict get $g id]_d[llength [dict get $g chain]] $leaf [dict get $g cx] [dict get $g cy] $rad} made]} {
          if {![string match S2_NO_SITE* $made]} { error $made }
          dict set g state DONE; lappend G2 $g; continue          ;# keeps what it has: undershoot is left to pads
        }
        lassign $made inst onet
        $hin disconnect; $hin connect $onet
        dict set g chain [linsert [dict get $g chain] 0 $inst]
        dict set g last [list $c $mean]
        incr active
        lappend G2 $g
      }
      set G $G2
      if {!$active} break
    }
    # final trim (KV ec3 12-06: a group measured in range went 6.5 ps above target + over after LATER chains loaded the same leaf net):
    # with every chain in, a group above target + over loses its head delay cell (or, with the driver alone, is undone); repeated
    # until no group is above.  Nothing is ever left above the bound.
    for {set pass 0} {$pass <= $maxst + 1} {incr pass} {
      estimate_parasitics -placement
      set G2 {}; set changed 0
      foreach g $G {
        if {[dict get $g state] eq "MIN-EXCEEDS"} { lappend G2 $g; continue }
        lassign [added $g] mean mn mx
        if {$mean > [dict get $g target] + $over} {
          set g [trim_head $blk $g $mean]
          incr changed
        }
        lappend G2 $g
      }
      set G $G2
      if {!$changed} break
    }
    set out [open $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv w]
    puts $out "capture\tstage\tname\tx_um\ty_um\torient"
    set rep [open $::env(RESULTS_DIR)/clk_trim_groups.tsv w]
    puts $rep "group\tleaf\tsinks\ttarget_ps\tadded_mean_ps\tadded_min_ps\tadded_max_ps\tcells\tverdict\tfirst_pin"
    set total 0; set nok 0; set nunder 0; set nmin 0; set nover 0
    foreach g $G {
      set target [dict get $g target]
      if {[dict get $g state] eq "MIN-EXCEEDS"} {
        incr nmin
        puts $rep "[dict get $g id]\t[dict get $g leaf]\t[llength [dict get $g its]]\t$target\t0\t0\t0\t-\tMIN-EXCEEDS([format %.1f [dict get $g undone_at]])\t[dict get $g pin0]"
        continue
      }
      lassign [added $g] mean mn mx
      set v [verdict $mean $target $tol $over]
      if {$v eq "OK"} { incr nok } elseif {$v eq "OVER"} { incr nover } else { incr nunder }
      set names {}; set k 0
      foreach i [concat [dict get $g chain] [list [dict get $g drv]]] {
        set bb [$i getBBox]
        puts $out "[dict get $g pin0]\t$k\t[$i getName]\t[expr {double([$bb xMin]) / $dbu}]\t[expr {double([$bb yMin]) / $dbu}]\t[$i getOrient]"
        lappend names [[$i getMaster] getName]; incr k; incr total
      }
      puts $rep "[dict get $g id]\t[dict get $g leaf]\t[llength [dict get $g its]]\t$target\t[format %.1f $mean]\t[format %.1f $mn]\t[format %.1f $mx]\t[join $names ,]\t$v\t[dict get $g pin0]"
      puts [format "OT_CLKTRIM group %s leaf %s sinks %d target %.1f added mean %.1f min %.1f max %.1f cells %s %s" [dict get $g id] [dict get $g leaf] [llength [dict get $g its]] $target $mean $mn $mx [join $names ,] $v]
    }
    close $out; close $rep
    dict for {c d} $menu { puts [format "OT_CLKTRIM menu %s %.1f ps (%s)" $c $d [expr {[dict exists $seen $c] ? "measured x[lindex [dict get $seen $c] 1]" : "start value"}]] }
    puts "OT_CLKTRIM groups [llength $G] ok $nok under $nunder min_exceeds $nmin over $nover"
    # the line hold_eco_internal_run.py reads for the filler refill
    puts "OT_HEI inserted $total clock-trim cells at [llength $G] groups, removed $removed filler cells (clk_trim_insert)"
    if {!$total} { error "S2_NOTHING_INSERTED every group was undone (MIN-EXCEEDS)" }
  }
}
if {![info exists ::env(S2_TEST_ONLY)]} { ::s2::run }
