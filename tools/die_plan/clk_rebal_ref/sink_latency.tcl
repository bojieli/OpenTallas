# TOOL-SINKLAT (COORD 2026-12-04): per-sink-group clock latency, default OFF.
# A declared group of registers (instance-name regex, or "the registers whose Q drives a pin set") gets a delay-buffer
# chain between its clock leaf and its clock pins, sized from the measured clock arrival until the group's pins arrive
# >= delay_ps later (tolerance tol_ps).  Why a physical chain and not set_clock_latency: the kits time propagated clocks
# on routed parasitics, so only a real buffer chain is seen by CPPR, the related-pair skew gate, GRT/route and sign-off;
# the chain sits after the leaf driver, so launch/capture pairs that share the leaf keep their common path (CPPR) and only
# the added chain is skew.  Motivating case (KV-GRID): 24-39 soft reset relay flops launch into a hard landing macro whose
# internal clock insertion is ~50 ps EARLIER (hold need ~143 ps); a pad ECO costs setup, a latency on the launch group does not.
# Hook: POST_CTS, AFTER leaf_affinity.tcl (so affinity cannot undo it), before the final detailed placement it runs itself.
# Env: OT_SINKLAT_FILE  groups file (unset or empty = this script does nothing, no netlist or timing change)
#      OT_SINKLAT_CELL  delay master (default HB4xp67_ASAP7_75t_R, the pad-flow precedent; else BUFx2_ASAP7_75t_R)
#      OT_SINKLAT_MAX_STAGES per leaf (default 16)   OT_SINKLAT_REPORT_ONLY=1  count members, change nothing
# Groups file, one group per line, TAB separated (# comments):  name  delay_ps  tol_ps  corner(ff|tt)  mode(sinks|drives)  regex  [cell]
#   cell (optional) = delay master of that group (default OT_SINKLAT_CELL)
#   sinks : regex on the register INSTANCE name;  drives : regex on "inst/pin" of loads reached from the register Q
#   through <= 3 buffer/inverter hops.  corner ff = measure with arrival_min (hold corner), tt = arrival_max.
# A declared group matching no register is an ERROR (OT_SINKLAT_EMPTY): a stale regex must not pass silently.
# Prints OT_SINKLAT lines (per leaf: stages, added ps min/mean/max in the FF and TT properties) and OT_SINKLAT_DONE.
namespace eval ::ot_sl {
  proc env {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
  proc parse {path} {
    set fh [open $path]; set out {}; set names {}
    while {[gets $fh line] >= 0} {
      if {[string trim $line] eq "" || [string match "#*" [string trim $line]]} continue
      set f [split $line "\t"]
      if {[llength $f] != 6 && [llength $f] != 7} { close $fh; error "OT_SINKLAT_BAD_LINE: need 6 (or 7 with cell) TAB fields, got [llength $f]: $line" }
      lassign $f name delay tol corner mode re cell
      if {![string is double -strict $delay] || $delay <= 0 || ![string is double -strict $tol] || $tol < 0} { close $fh; error "OT_SINKLAT_BAD_LINE: delay/tol: $line" }
      if {$corner ni {ff tt}} { close $fh; error "OT_SINKLAT_BAD_LINE: corner must be ff|tt: $line" }
      if {$mode ni {sinks drives macro}} { close $fh; error "OT_SINKLAT_BAD_LINE: mode must be sinks|drives|macro: $line" }
      if {[catch {regexp -- $re ""} m]} { close $fh; error "OT_SINKLAT_BAD_LINE: regex: $m" }
      if {[lsearch -exact $names $name] >= 0} { close $fh; error "OT_SINKLAT_BAD_LINE: duplicate group $name" }
      lappend names $name
      lappend out [dict create name $name delay $delay tol $tol corner $corner mode $mode re $re cell $cell]
    }
    close $fh
    if {![llength $out]} { error "OT_SINKLAT_BAD_FILE: $path declares no group" }
    return $out
  }
  # registers reached forward from a Q iterm through buffer / inverter cells (<= depth hops): list of "inst/pin"
  proc is_bufinv {inst} { regexp {^(BUF|INV|HB|CKINV|CKBUF)} [[$inst getMaster] getName] }
  proc loads {inst depth} {
    set res {}
    foreach it [$inst getITerms] {
      if {![$it isOutputSignal]} continue
      set net [$it getNet]; if {$net eq "NULL"} continue
      foreach l [$net getITerms] {
        if {[$l isOutputSignal]} continue
        set li [$l getInst]
        lappend res "[string map [list "\\" ""] [$li getName]]/[[$l getMTerm] getName]"
        if {$depth > 0 && [is_bufinv $li]} { lappend res {*}[loads $li [expr {$depth - 1}]] }
      }
    }
    return $res
  }
  proc stages_needed {added_by_stage target tol} {
    # added_by_stage: list of min-added ps after 1,2,...; first n with added >= target - tol, else -1
    set n 0
    foreach a $added_by_stage { incr n; if {$a >= $target - $tol} { return $n } }
    return -1
  }
  proc arr {pin prop} { set v [get_property $pin $prop]; if {$v eq ""} { return "" }; return $v }
  proc measure {pins} {
    # pins: dict name -> sta pin; returns dict name -> {min max}
    set r [dict create]
    dict for {n p} $pins { dict set r $n [list [arr $p arrival_min_rise] [arr $p arrival_max_rise]] }
    return $r
  }
  proc run {file} {
    set groups [parse $file]
    set blk [ord::get_db_block]
    set dbu [$blk getDbUnitsPerMicron]
    set defcell [env OT_SINKLAT_CELL HB4xp67_ASAP7_75t_R]
    set maxst [env OT_SINKLAT_MAX_STAGES 16]
    set ronly [env OT_SINKLAT_REPORT_ONLY 0]
    # registers: inst name -> {iterm stapin}
    set regs [dict create]
    set mregs [dict create]   ;# hard-macro clock pins "inst/pin"; only groups of mode macro see them
    foreach p [all_registers -clock_pins] {
      set it [sta::sta_to_db_pin $p]
      if {$it eq "NULL" || $it eq ""} continue
      set inst [$it getInst]
      if {[[$inst getMaster] isBlock]} { dict set mregs "[$inst getName]/[[$it getMTerm] getName]" [list $it $p]; continue }
      dict set regs [$inst getName] [list $it $p]
    }
    set used [dict create]
    set ncells 0
    foreach g $groups {
      set gname [dict get $g name]; set re [dict get $g re]
      set cellname [expr {[dict get $g cell] ne "" ? [dict get $g cell] : $defcell}]
      set master ""
      foreach l [[ord::get_db] getLibs] { set m [$l findMaster $cellname]; if {$m ne "NULL"} { set master $m; break } }
      if {$master eq ""} { error "OT_SINKLAT_NO_CELL: $cellname is not in the loaded libraries" }
      set mi ""; set mo ""
      foreach t [$master getMTerms] { if {[$t getSigType] ne "SIGNAL"} continue; if {[$t getIoType] eq "INPUT"} {set mi [$t getName]} elseif {[$t getIoType] eq "OUTPUT"} {set mo [$t getName]} }
      set members {}
      if {[dict get $g mode] eq "macro"} {
        dict for {name v} $mregs {
          set iname [string map [list "\\" ""] [[[lindex $v 0] getInst] getName]]
          if {[regexp -- $re $iname]} { lappend members $name; dict set regs $name $v }
        }
      }
      dict for {name v} [expr {[dict get $g mode] eq "macro" ? {} : $regs}] {
        # odb stores bus names escaped (rx\[0\]$_DFF_P_): regexes are written against the plain name
        set plain [string map [list "\\" ""] $name]
        if {[dict get $g mode] eq "sinks"} { set hit [regexp -- $re $plain] } else {
          set hit 0
          foreach l [loads [[lindex $v 0] getInst] 3] { if {[regexp -- $re $l]} { set hit 1; break } }
        }
        if {$hit} { lappend members $name }
      }
      if {![llength $members]} { error "OT_SINKLAT_EMPTY: group $gname ($re) matches no register" }
      foreach m $members { if {[dict exists $used $m]} { error "OT_SINKLAT_OVERLAP: register $m is in groups [dict get $used $m] and $gname" }; dict set used $m $gname }
      # members per clock net (leaf)
      set leaves [dict create]
      foreach m $members {
        set net [[lindex [dict get $regs $m] 0] getNet]
        if {$net eq "NULL"} { error "OT_SINKLAT_NO_CLOCK: $m clock pin unconnected" }
        dict lappend leaves [$net getName] $m
      }
      puts "OT_SINKLAT group $gname members [llength $members] leaves [dict size $leaves] delay_ps [dict get $g delay] tol_ps [dict get $g tol] corner [dict get $g corner]"
      if {$ronly} continue
      set prop [expr {[dict get $g corner] eq "ff" ? 0 : 1}]
      set li 0
      dict for {lname ms} $leaves {
        incr li
        set pins [dict create]; set sx 0; set sy 0
        foreach m $ms {
          dict set pins $m [lindex [dict get $regs $m] 1]
          set cit [lindex [dict get $regs $m] 0]
          set bb [expr {[[[$cit getInst] getMaster] isBlock] ? [$cit getBBox] : [[$cit getInst] getBBox]}]   ;# macro: at the pin, not the macro centre
          set sx [expr {$sx + ([$bb xMin] + [$bb xMax]) / 2}]; set sy [expr {$sy + ([$bb yMin] + [$bb yMax]) / 2}]
        }
        set cx [expr {int($sx / [llength $ms])}]; set cy [expr {int($sy / [llength $ms])}]
        estimate_parasitics -placement
        set base [measure $pins]
        dict for {n v} $base { if {[lindex $v 0] eq "" || [lindex $v 1] eq ""} { error "OT_SINKLAT_NO_ARRIVAL: $n clock pin has no arrival (clock not propagated?)" } }
        set cur [$blk findNet $lname]
        set st 0; set added 0.0
        while {$st < $maxst} {
          incr st
          set inst [odb::dbInst_create $blk $master "sinklat_${gname}_${li}_$st"]
          $inst setLocation [expr {$cx - [$master getWidth] / 2}] [expr {$cy - [$master getHeight] / 2}]
          $inst setPlacementStatus PLACED
          set nn [odb::dbNet_create $blk "sinklat_${gname}_${li}_n$st"]
          $nn setSigType CLOCK
          [$inst findITerm $mi] connect $cur
          [$inst findITerm $mo] connect $nn
          foreach m $ms { set it [lindex [dict get $regs $m] 0]; $it disconnect; $it connect $nn }
          set cur $nn; incr ncells
          estimate_parasitics -placement
          set now [measure $pins]
          set mn 1e9
          dict for {n v} $now { set d [expr {[lindex $v $prop] - [lindex [dict get $base $n] $prop]}]; if {$d < $mn} { set mn $d } }
          set added $mn
          if {$added >= [dict get $g delay] - [dict get $g tol]} break
        }
        # legalise this chain with the rest at the end; final report below
        lappend ::ot_sl::pending [list $gname $li $lname $pins $base $prop $st [dict get $g delay]]
      }
    }
    if {$ronly} { puts "OT_SINKLAT_DONE report_only"; return }
    if {[catch {detailed_placement} msg]} { error "OT_SINKLAT_DPL: $msg" }
    check_placement -verbose
    estimate_parasitics -placement
    catch {global_connect}
    foreach r $::ot_sl::pending {
      lassign $r gname li lname pins base prop st target
      set now [measure $pins]
      set dff {}; set dtt {}
      dict for {n v} $now {
        lappend dff [expr {[lindex $v 0] - [lindex [dict get $base $n] 0]}]
        lappend dtt [expr {[lindex $v 1] - [lindex [dict get $base $n] 1]}]
      }
      set dff [lsort -real $dff]; set dtt [lsort -real $dtt]
      set mean [expr {[tcl::mathop::+ {*}$dff] / [llength $dff]}]
      puts [format "OT_SINKLAT leaf %s/%d net %s regs %d stages %d added_min_ps FF min %.1f mean %.1f max %.1f | TT min %.1f max %.1f target %.1f" \
        $gname $li $lname [llength $dff] $st [lindex $dff 0] $mean [lindex $dff end] [lindex $dtt 0] [lindex $dtt end] $target]
      if {$st >= [env OT_SINKLAT_MAX_STAGES 16]} { puts "OT_SINKLAT WARN leaf $gname/$li hit the stage cap" }
    }
    puts "OT_SINKLAT_DONE cells $ncells"
  }
  set pending {}
}
if {[info exists ::env(OT_SINKLAT_FILE)] && $::env(OT_SINKLAT_FILE) ne ""} {
  set ::ot_sl::pending {}
  ::ot_sl::run $::env(OT_SINKLAT_FILE)
}
