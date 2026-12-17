# AUTO-CLOSE2 12-10 (COORD: "the closer has no data-path setup repair"): post-route data-path SETUP repair of a routed database:
# resize / swap / buffer / split on the failing TT paths (the resizer, the lever the old kits' post-route fix-up hooks used), no clock
# change and no register stage (no RTL latency change).  Sourced by hold_eco_internal_run.py --insert-tcl (TT libraries read, DB open),
# the incremental route then re-routes only the nets of the instances this script changed, added or moved.
# Plan ($::env(OT_PRD_HOLD_PLAN)): rows  endpoint<TAB>extracted_tt_slack_ps  (the sign-off's numbers of the failing internal ends); comments #.
# The session only has the placement parasitic estimate, the sign-off has the routed extraction: the frame gap is measured on the
# listed ends (median of extracted - session) and the repair margin is moved by it, so the session repairs to the SIGN-OFF target.
# Env: S2_SDC (/work/constraint.sdc)  S2_SETRC  S2S_TARGET_PS (-37: sign-off slack the repaired ends are taken to)  S2S_MAX_PASSES (400)
#      S2S_SEQUENCE ("sizeup,swap,buffer,split")  S2S_KEEP_FILLER (0)
# Writes $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv and setup_repair.tsv (what changed).  Fails closed on a structural surprise.
namespace eval ::s2s {
  proc env {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
  proc median {l} { set s [lsort -real $l]; set n [llength $s]; if {!$n} { return 0.0 }; return [lindex $s [expr {$n / 2}]] }
  # margin the session needs so that the sign-off slack reaches target: session = extracted - offset  =>  margin = target - offset
  proc margin {target offset} { expr {$target - $offset} }
  proc read_plan {path} {
    set fh [open $path r]; set rows {}
    foreach ln [split [read $fh] \n] {
      if {$ln eq "" || [string index $ln 0] eq "#"} continue
      lassign [split $ln \t] pin ps
      if {$pin eq "" || ![string is double -strict $ps]} { close $fh; error "S2S_BAD_PLAN_ROW $ln" }
      lappend rows [list $pin $ps]
    }
    close $fh
    return $rows
  }
  # COORD 12-09 / owner rule: low-VT (_L / _SL) only on unsigned, unclosed units: a signed record'"'"'s RVT cells are never swapped.  The plan file carries "# no_vt 1".
  proc no_vt {path} {
    set fh [open $path r]; set d [read $fh]; close $fh
    return [regexp {(?n)^#\s*no_vt\s+1\s*$} $d]
  }
  proc vt_of {master} { if {[regexp {_75t_(R|L|SL)$} $master -> v]} { return $v }; return "-" }
  proc wire_rc {} {
    foreach f [list [env S2_SETRC ""] /work/setRC_rcx.tcl /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl] {
      if {$f ne "" && [file exists $f]} { uplevel #0 [list source $f]; puts "OT_SETUPREP wire rc $f"; return }
    }
    error "S2S_NO_WIRE_RC no setRC file"
  }
  # Setup repair writes an ODB before sign-off connects supplies in its own reader.
  # Bind missing supplies on new or resized cells before writing that ODB.
  proc bind_changed_supplies {block inst} {
    set count 0
    foreach terminal [$inst getITerms] {
      set master_term [$terminal getMTerm]
      set role [$master_term getSigType]
      if {$role ni {POWER GROUND}} continue
      set net [$terminal getNet]
      if {$net ne "NULL" && $net ne ""} {
        if {[$net getSigType] ne $role} {
          error "S2S_SUPPLY_TYPE [$inst getName]/[$master_term getName] has [$net getSigType], needs $role"
        }
        continue
      }
      # The setup ECO supports the standard single-rail kit; do not infer a
      # power domain for an unbound resizer clone in a multi-rail design.
      set candidates {}
      foreach candidate [$block getNets] {
        if {[$candidate getSigType] eq $role} { lappend candidates $candidate }
      }
      if {[llength $candidates] != 1} {
        error "S2S_SUPPLY_AMBIGUOUS [$inst getName]/[$master_term getName]: [llength $candidates] $role nets"
      }
      $terminal connect [lindex $candidates 0]
      incr count
    }
    return $count
  }
  # GRT-REFRESH 12-11 (HOLD-ECO-GRT; 3 live failed closes): the routed base carries global-route guides from before the register-insert step, so a
  # net the insert tapped has a guide with fewer pins than the net now has.  repair_timing -setup rebuffers from those guides: a clean
  # RSZ-0074 ("found route to 1 pins, expected 3") or, on a worse mismatch, a SIGSEGV in GlobalRouter::getPinGridPositions.  Re-run global_route
  # on the session first so every guide matches the current connectivity.  Ceiling = highest layer any existing guide uses (as the ECO route step).
  proc grt_top_layer {blk} {
    set tech [ord::get_db_tech]; set cap 0
    foreach n [$blk getNets] { foreach g [$n getGuides] { set lv [[$g getLayer] getRoutingLevel]; if {$lv > $cap} { set cap $lv } } }
    if {$cap < 2} { return "" }
    return [[$tech findRoutingLayer $cap] getName]
  }
  proc refresh_grt {blk} {
    set top [env S2S_GRT_TOP [grt_top_layer $blk]]
    if {$top eq ""} { puts "OT_SETUPREP GRT refresh skipped: no global-route guide in the database"; return 0 }
    set_routing_layers -signal M2-$top -clock M2-$top
    global_route -allow_congestion -verbose
    puts "OT_SETUPREP GRT refresh: global_route re-run on M2-$top before repair_timing -setup"
    return 1
  }
  # Pin swaps can leave the change tables empty. Use Tcl lists so names with
  # whitespace and bus indices compare exactly. A change of traversal order
  # only costs an extra route. Failure to take either snapshot does the same.
  proc wiring {blk} {
    set state ""
    foreach net [$blk getNets] {
      set pins {}
      foreach it [$net getITerms] {
        lappend pins [[$it getInst] getName] [[$it getMTerm] getName]
      }
      set ports {}
      foreach bt [$net getBTerms] { lappend ports [$bt getName] }
      append state [list [$net getName] $pins $ports] "\n"
    }
    return $state
  }
  proc snapshot {} {
    set d [dict create]
    foreach i [[ord::get_db_block] getInsts] {
      set bb [$i getBBox]
      dict set d [$i getName] [list [[$i getMaster] getName] [$bb xMin] [$bb yMin] [$i getOrient]]
    }
    return $d
  }
}
if {[llength [info commands ::s2s::__test_only]]} return
# the sign-off frame (session.tcl of its tt corner): the kit's golden constraint.sdc (not the flow's write_sdc), setup uncertainty 0, propagated
# clocks, and the virtual IO clock latency set to the mean clock arrival of the boundary registers (FLOW-30 pin_flop_mean).  Without that
# latency every input-launched path is optimistic by the whole insertion delay (vclk 446 ps on qkd_hr_core_tx): gap 63..121 ps, spread 58 ps.
set s2s_sdc [::s2s::env S2_SDC /work/constraint.sdc]
if {[file exists /work/constraint.sdc]} { set s2s_sdc /work/constraint.sdc }
read_sdc $s2s_sdc
catch {set_clock_uncertainty 0 -setup [all_clocks]}
set_propagated_clock [all_clocks]
::s2s::wire_rc
set blk [ord::get_db_block]; set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
# fillers out of the way (the resizer legalises into free sites); the caller refills from the "removed N filler cells" line below
set removed 0
if {![::s2s::env S2S_KEEP_FILLER 0]} {
  foreach i [$blk getInsts] {
    if {[string match FILLER* [$i getName]] || [[$i getMaster] getType] eq "CORE_SPACER"} { odb::dbInst_destroy $i; incr removed }
  }
}
set before [::s2s::snapshot]
set s2s_have_wiring [expr {![catch {::s2s::wiring $blk} s2s_wiring]}]
# COORD 12-09: the session times with the sign-off's own parasitics, not the placement estimate (gap 63..121 ps, spread 58 ps on
# qkd_hr_core_tx): OpenRCX extraction of this routed database with the platform rules, as the sign-off session does (session.tcl:
# setRC.tcl, extract_parasitics -ext_model_file rcx_patterns.rules).  S2S_RCX=0 falls back to the placement estimate.
if {[file exists /in/6_final.spef] && [::s2s::env S2S_SPEF 1]} {
  read_spef /in/6_final.spef
  puts "OT_SETUPREP parasitics: the routed database's own 6_final.spef"
} elseif {[::s2s::env S2S_RCX 1]} {
  source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
  extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules
  puts "OT_SETUPREP parasitics: OpenRCX extraction of the routed database"
} else {
  estimate_parasitics -placement
  puts "OT_SETUPREP parasitics: placement estimate"
}
set s2s_vclk {}
foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend s2s_vclk $c } }
set native_tt_vclk [::s2s::env S2S_NATIVE_TT_VCLK ""]
if {$native_tt_vclk ne ""} {
  lassign $native_tt_vclk clock_name latency_ps
  if {[llength $s2s_vclk] != 1 || [get_full_name [lindex $s2s_vclk 0]] ne $clock_name} {
    error "S2S_VCLK_MISMATCH sign-off measured $clock_name, setup repair found $s2s_vclk"
  }
  set_clock_latency -source $latency_ps [lindex $s2s_vclk 0]
  puts "OT_SETUPREP vclk latency $latency_ps ps (native TT reference $clock_name)"
} elseif {[llength $s2s_vclk] == 1} {
  set din {}; set ckp {}
  foreach c [all_clocks] { foreach sr [get_property $c sources] { if {[llength [get_ports -quiet [get_full_name $sr]]]} { lappend ckp [get_full_name $sr] } } }
  foreach p [all_inputs] { if {[get_full_name $p] ni $ckp} { lappend din $p } }
  set regs [dict create]
  foreach p [all_registers -clock_pins] { dict set regs [regsub {/[^/]+$} [get_full_name $p] {}] $p }
  set asy [dict create]; set dat [dict create]
  foreach p [all_registers -async_pins] { dict set asy [get_full_name $p] 1 }
  foreach p [all_registers -data_pins] { if {![dict exists $asy [get_full_name $p]]} { dict set dat [get_full_name $p] 1 } }
  set bnd [dict create]
  if {[llength $din]} {
    foreach p [get_fanout -from $din -flat -endpoints_only -trace_arcs all] {
      set n [get_full_name $p]
      if {![dict exists $dat $n]} continue
      set i [regsub {/[^/]+$} $n {}]
      if {[dict exists $regs $i]} { dict set bnd $i 1 }
    }
  }
  if {[llength [all_outputs]]} {
    foreach p [get_fanin -to [all_outputs] -flat -startpoints_only -trace_arcs all] {
      set i [regsub {/[^/]+$} [get_full_name $p] {}]
      if {[dict exists $regs $i]} { dict set bnd $i 1 }
    }
  }
  find_timing_paths -path_delay max -group_path_count 1
  set sum 0.0; set cnt 0
  dict for {i u} $bnd {
    set a [get_property [dict get $regs $i] arrival_max_rise]
    if {[string is double -strict $a] && ![regexp -nocase {inf|nan} $a]} { set sum [expr {$sum + $a}]; incr cnt }
  }
  if {$cnt} {
    set_clock_latency -source [expr {$sum / $cnt}] [lindex $s2s_vclk 0]
    puts "OT_SETUPREP vclk latency [format %.3f [expr {$sum / $cnt}]] ps (mean of $cnt boundary registers)"
  } else { puts "OT_SETUPREP vclk latency not set: no boundary register" }
}
set fh_plan [open $::env(OT_PRD_HOLD_PLAN) r]; set ptxt_plan [read $fh_plan]; close $fh_plan
set rows [::s2s::read_plan $::env(OT_PRD_HOLD_PLAN)]
if {![llength $rows]} { error "S2S_EMPTY_PLAN" }
set gaps {}
foreach r $rows {
  lassign $r pin ext
  set p [get_pins -quiet $pin]
  if {[llength $p] != 1} { puts "OT_SETUPREP skip pin $pin (not unique)"; continue }
  set s [get_property $p slack_max]
  if {$s eq "" || [regexp -nocase {inf|nan} $s]} continue
  lappend gaps [expr {$ext - $s}]
}
if {![llength $gaps]} { error "S2S_NO_FRAME_GAP no listed end has a session slack" }
set offset [::s2s::median $gaps]
# COORD 12-10 (t60n 09:45: ONE listed end, gap -158.8 ps, a +121.8 ps margin asked of the resizer, OpenROAD SIGSEGV): a large gap resting on very few ends is
# not a calibration; skip the step (the closer goes on to its other steps)
if {[llength $gaps] < [::s2s::env S2S_MIN_GAP_ENDS 5] && abs($offset) > [::s2s::env S2S_MAX_FEW_GAP_PS 50.0]} {
  puts "OT_SETUPREP SKIP: gap [format %.2f $offset] ps rests on only [llength $gaps] ends"
  error "S2S_SKIP gap [format %.1f $offset] ps over [llength $gaps] ends (fewer than [::s2s::env S2S_MIN_GAP_ENDS 5]): no margin asked"
}
set gmin [lindex [lsort -real $gaps] 0]; set gmax [lindex [lsort -real $gaps] end]
set spread [expr {$gmax - $gmin}]
puts "OT_SETUPREP frame gap min [format %.2f $gmin] median [format %.2f $offset] max [format %.2f $gmax] spread [format %.2f $spread] ps"
# the session sees the placement parasitic estimate and the plain SDC; the sign-off sees the RCX extraction and its own uncertainty / vclk overlay.
# A constant gap is calibrated away by the margin; a gap that differs end to end cannot be, so the step refuses (the caller restores nothing: no database written)
if {$spread > [::s2s::env S2S_MAX_SPREAD 25.0]} { error "S2S_FRAME_UNRELIABLE gap spread [format %.1f $spread] ps over [llength $gaps] ends: the setup-repair frame does not rank the ends like the sign-off" }
set target [::s2s::env S2S_TARGET_PS -37.0]
# the plan names the sign-off slack the repair aims at ("# target_ps X"): the session is optimistic after the route (core_tx: session -36.8, sign-off -73.9),
# so the caller aims lower than the gate
if {[regexp {(?n)^#\s*target_ps\s+(-?[0-9.]+)\s*$} $ptxt_plan -> tp]} { set target $tp }
set margin [::s2s::margin $target $offset]
puts "OT_SETUPREP frame gap median [format %.2f $offset] ps over [llength $gaps] ends; session margin [format %.2f $margin] ps (sign-off target $target)"
set maxp [::s2s::env S2S_MAX_PASSES 400]
if {[::s2s::env S2S_GRT_REFRESH 1]} { ::s2s::refresh_grt $blk } else { puts "OT_SETUPREP GRT refresh off (S2S_GRT_REFRESH=0)" }
# COORD 12-10: on an UNSIGNED record the resizer runs with its default move set (size up, pin swap, buffer, split, gate cloning, VT swap, critical
# VT swap); on a SIGNED input record VT swaps (and with them any LVT/SLVT cell) are off.  Never size down, never remove a buffer.  S2S_SEQUENCE
# names an explicit move list instead (that list alone then decides which moves run).
set opts "-skip_buffer_removal -skip_size_down"
if {[::s2s::no_vt $::env(OT_PRD_HOLD_PLAN)]} { append opts " -skip_vt_swap -skip_crit_vt_swap"; puts "OT_SETUPREP no VT swaps (signed input record)" } else { puts "OT_SETUPREP VT swap and gate cloning allowed (unsigned input record)" }
if {[::s2s::env S2S_SEQUENCE ""] ne ""} { append opts " -sequence [::s2s::env S2S_SEQUENCE ""]" }
# RSZ-0074 ("failed to build tree from global routes ... found route to 1 pins, expected 2") stops a repair pass on one stale net after the moves
# made so far (core_tx, target -7): keep what was done, run the pass again (up to S2S_RETRIES, default 4), and count the errors in the log
set s2s_err 0
for {set s2s_try 0} {$s2s_try <= [::s2s::env S2S_RETRIES 4]} {incr s2s_try} {
  if {![catch {eval repair_timing -setup -setup_margin [format %.3f $margin] -repair_tns 100 -max_passes $maxp $opts -verbose} s2s_msg]} break
  if {![string match "*RSZ-0074*" $s2s_msg]} { error $s2s_msg }
  incr s2s_err
  puts "OT_SETUPREP RSZ-0074 pass $s2s_try stopped: [string range $s2s_msg 0 160]"
}
puts "OT_SETUPREP repair passes stopped by RSZ-0074: $s2s_err"
if {[catch {detailed_placement; check_placement -verbose} m]} { error "S2S_PLACEMENT $m" }
set after [::s2s::snapshot]
set out [open $::env(RESULTS_DIR)/hold_eco_internal_cells.tsv w]
puts $out "capture\tstage\tname\tx_um\ty_um\torient"
set rep [open $::env(RESULTS_DIR)/setup_repair.tsv w]
puts $rep "inst\tchange\tmaster_before\tmaster_after\tvt_before\tvt_after"
set n_vt 0
set n_new 0; set n_sized 0; set n_moved 0; set k 0
set supply_pins 0
dict for {name v} $after {
  lassign $v m x y
  set ch ""
  if {![dict exists $before $name]} { set ch NEW; incr n_new; set mb "-"
  } else {
    lassign [dict get $before $name] mb xb yb
    if {$mb ne $m} { set ch SIZED; incr n_sized } elseif {$xb != $x || $yb != $y} { set ch MOVED; incr n_moved } else { continue }
  }
  set i [$blk findInst $name]
  if {$ch in {NEW SIZED}} { incr supply_pins [::s2s::bind_changed_supplies $blk $i] }
  puts $out "setup\t$k\t$name\t[expr {double($x) / $dbu}]\t[expr {double($y) / $dbu}]\t[$i getOrient]"; incr k
  set vb [::s2s::vt_of $mb]; set va [::s2s::vt_of $m]
  if {$ch eq "SIZED" && $vb ne $va} { incr n_vt }
  puts $rep "$name\t$ch\t$mb\t$m\t$vb\t$va"
}
dict for {name v} $before { if {![dict exists $after $name]} { puts $rep "$name\tREMOVED\t[lindex $v 0]\t-\t[::s2s::vt_of [lindex $v 0]]\t-"} }
close $out; close $rep
puts "OT_SETUPREP supply pins connected on new or resized cells: $supply_pins"
puts "OT_HEI inserted $n_new new, $n_sized resized, $n_moved moved cells by setup repair ($n_vt of them changed VT), removed $removed filler cells (setup_repair_insert)"

if {$k == 0 && $before eq $after && $s2s_have_wiring &&
    ![catch {::s2s::wiring $blk} s2s_final_wiring] && $s2s_wiring eq $s2s_final_wiring} {
  puts "OT_SETUPREP placement and connectivity unchanged"
}
unset -nocomplain s2s_wiring s2s_final_wiring
