# tools/die_plan/vclk_measured_hold.tcl (S81-ECO-2 10-27; OPT-IN form, FLOW-SHARED-4 10-27 rebase of 2f4c07767 + 9891c5f4e7).
# Measured FF boundary reference for the coupled two-mode (orfs_hold_mm.tcl) GRT repair: in ot_mm_sync, mode ff, the IO
# virtual clock is bound to the FF IO-boundary pin-register clock-arrival mean measured on the session's GRT parasitics
# (same selection as signoff.py FF_VCLK_TCL), band-checked against the bound FF insertion +- tol (ADVISORY since KW-FIX-4/BAND
# 11-03; OT_POSTCTS_BAND_GATE=1 = the old fail-closed stop), BEFORE
# setup/hold repair.  ONLY when the kit opts in (config.mk OT_MM_MEASURED_HOLD = 1, kit_modes.py stage --measured-hold,
# 'rebind' kits only); no default flow (grt_post.tcl, gen_phys.py, core_flow.py) sources this file.
# Frame note (FLOW-SHARED-4, COORD ruling 3): the bound mean is measured in the SAME RC model the repair times the
# registers in; IO hold slack = in_min + data - (arr_i - mean) - hold (output: (arr_i - mean) + data - out_min), so an
# absolute offset of the whole clock between GRT and RCX (S81 VQ: GRT 226.36 vs routed 211.64 ps FF) cancels exactly;
# binding the routed 211.64 while timing the registers at GRT RC would instead INJECT a 15 ps frame error.  The residual
# risk is the per-register deviation (arr_i - mean) error between GRT RC and RCX (rc_cal fit FF hold-slack error p5 -9.3 /
# p95 +11.4 ps), covered by the hold margin; it is not a binding optimism.
set ::ot_vmh_dir [file dirname [file normalize [info script]]]

proc ot_vmh_reference {} {
  set py [file join $::ot_vmh_dir vclk_ref.py]
  if {![file isfile $py]} { error "OT_VCLK_MEASURED_HOLD: missing $py (kit predates the measured-frame hold step)" }
  if {[catch {exec python3 -I $py $::ot_vmh_dir} out]} { error "OT_VCLK_MEASURED_HOLD: vclk_ref.py failed: $out" }
  set out [string trim $out]
  if {[llength $out] != 3} { error "OT_VCLK_MEASURED_HOLD: bad vclk_ref.py output '$out'" }
  return $out
}

# IO-boundary pin-register clock-arrival mean (SDC units) -> {mean n bad nclocks}; per-clock {n mean} in ::ot_vmh_percl.  The mean pools every sample; the per-clock sums are measured and returned so the
# bind can print them (QC-FLOW-1118: a kit whose pin registers sit on several clocks is measured per clock, not an error)
proc ot_vmh_pinreg_mean {} {
  if {![llength [info commands ot_cf_wire]]} {
    foreach f [list [file join $::ot_vmh_dir clock_family.tcl]] { if {[file isfile $f]} { uplevel #0 [list source $f] } }
  }
  set ck_ports {}
  foreach c [all_clocks] { foreach s [get_property $c sources] { lappend ck_ports [get_full_name $s] } }
  set din {}
  foreach p [all_inputs] { if {[get_full_name $p] ni $ck_ports} { lappend din $p } }
  set regs {}
  # The golden SDC declares the source-forwarded ring families explicitly.
  # Their writer flops have their own input-delay/window contract and cannot
  # contribute to the local IO virtual-clock insertion reference (HEAD-36).
  # Without those declarations the legacy census is unchanged. Keep every
  # declared core root in multi-root kits; never infer ownership from names.
  set fwd_roots {}
  # FABLE-FIX-HEAD-SERDES 11-16 (hd_serdes sd9c: samples 1669, clocks 2): native pad inputs (golden SDC tag
  # # OT_NATIVE_PAD_INPUT <clock> <selector> <min> <max>, e.g. pma_rx[*] on pma_rck) keep their golden eye on their own
  # clock and are never timed against the IO virtual clock (hold_gate.tcl, signoff._native_pad_tcl drop them from the
  # vclk inputs), so the registers they alone reach are no vclk boundary registers.  Fail closed on a malformed tag.
  set native_in {}
  set sdcp [file join $::ot_vmh_dir constraint.sdc]
  if {[file isfile $sdcp]} {
    set fh [open $sdcp]; set sdct [read $fh]; close $fh
    foreach line [split $sdct "\n"] {
      if {[string match {# OT_NATIVE_PAD_INPUT*} $line]} {
        set w [regexp -all -inline {\S+} $line]
        if {[llength $w] != 6 || [lindex $w 1] ne "OT_NATIVE_PAD_INPUT"} {
          error "OT_VCLK_MEASURED_HOLD: malformed native pad declaration"
        }
        set ps [get_ports -quiet [lindex $w 3]]
        if {![llength $ps]} { error "OT_VCLK_MEASURED_HOLD: empty native pad selector [lindex $w 3]" }
        foreach q $ps { dict set native_in [get_full_name $q] 1 }
        continue
      }
      if {![string match {# OT_FWD_RING_INPUTS *} $line]} continue
      if {![regexp {^# OT_FWD_RING_INPUTS\s+(\S+)\s+\S+} $line -> name]} {
        error "OT_VCLK_MEASURED_HOLD: malformed forwarded-ring declaration"
      }
      set clock [get_clocks -quiet $name]
      if {[llength $clock] != 1} { error "OT_VCLK_MEASURED_HOLD: missing unique forwarded clock $name" }
      if {[llength [info commands ot_cf_refresh]]} { ot_cf_refresh }
      set root [expr {[llength [info commands ot_cf_root]] ? [ot_cf_root $name] : $name}]
      dict set fwd_roots $root 1
    }
  }
  foreach p [all_registers -clock_pins] {
    if {[dict size $fwd_roots]} {
      set owners [get_property $p clocks]
      if {[llength $owners] == 1} {
        set name [get_full_name [lindex $owners 0]]
        set root [expr {[llength [info commands ot_cf_root]] ? [ot_cf_root $name] : $name}]
        if {[dict exists $fwd_roots $root]} continue
      }
    }
    dict set regs [regsub {/[^/]+$} [get_full_name $p] {}] $p
  }
  if {[dict size $native_in]} {
    set din [lmap p $din {if {[dict exists $native_in [get_full_name $p]]} continue; set p}]
  }
  set async {}
  foreach p [all_registers -async_pins] { dict set async [get_full_name $p] 1 }
  set data {}
  foreach p [all_registers -data_pins] { set n [get_full_name $p]; if {![dict exists $async $n]} { dict set data $n 1 } }
  set bnd {}
  if {[llength $din]} {
    foreach p [get_fanout -from $din -flat -endpoints_only -trace_arcs all] {
      set n [get_full_name $p]
      if {![dict exists $data $n]} continue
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
  set ::ot_vmh_bnd_pins [lmap i [dict keys $bnd] {dict get $regs $i}]      ;# clock pins of the boundary registers (ot_vmt_measure)
  set sum 0.0; set n 0; set bad 0; set clocks {}; set pcs {}; set pcn {}
  if {[llength [info commands ot_cf_refresh]]} { catch {ot_cf_refresh} }
  dict for {i unused} $bnd {
    set p [dict get $regs $i]
    set cl [get_property $p clocks]
    set a ""
    set cname ""
    if {[llength $cl] == 1} {
      set name [get_full_name [lindex $cl 0]]
      set cname $name
      if {[dict size $fwd_roots] && [llength [info commands ot_cf_root]]} { set name [ot_cf_root $name] }
      dict set clocks $name 1
      if {[llength [info commands ot_cf_wire]]} { catch {set a [ot_cf_wire $p [lindex $cl 0] [expr {[info exists ::ot_ioref_scene] ? $::ot_ioref_scene : ""}]]} }
      if {$a eq ""} { catch {set a [get_property $p arrival_max_rise]} }
    }
    if {![string is double -strict $a] || [regexp -nocase {inf|nan} $a]} { incr bad; continue }
    set sum [expr {$sum + $a}]; incr n
    dict set pcs $cname [expr {[dict exists $pcs $cname] ? [dict get $pcs $cname] + $a : $a}]
    dict set pcn $cname [expr {[dict exists $pcn $cname] ? [dict get $pcn $cname] + 1 : 1}]
  }
  set per {}
  dict for {k v} $pcs { dict set per $k [list [dict get $pcn $k] [expr {$v / [dict get $pcn $k]}]] }
  set ::ot_vmh_percl $per
  return [list [expr {$n ? $sum / $n : "nan"}] $n $bad [dict size $clocks]]
}

proc ot_vclk_measured_bind {} {
  lassign [ot_vmh_reference] ref ffb tol
  if {$ref ne "rebind"} { puts "OT_VCLK_MEASURED_HOLD skip ref $ref (sign-off frame = bound / sdc, already repaired)"; return }
  set vc {}
  foreach c [all_clocks] { if {![llength [get_property $c sources]]} { lappend vc $c } }
  if {[llength $vc] != 1} { error "OT_VCLK_MEASURED_HOLD: expected exactly one IO virtual clock, found [llength $vc]" }
  estimate_parasitics -global_routing
  lassign [ot_vmh_pinreg_mean] mean n bad ncl
  set per [expr {[info exists ::ot_vmh_percl] ? $::ot_vmh_percl : {}}]
  if {$n == 0 || $bad != 0} {
    error "OT_VCLK_MEASURED_HOLD: pin-register mean unavailable (samples $n missing $bad clocks $ncl) -- sign-off would be NOT RUN"
  }
  # QC-FLOW-1118: several clocks are measured per clock (printed below); the IO virtual clock binds to the sample-weighted
  # mean of all pin registers.  Only an empty or unmeasurable census stops the bind.
  dict for {k v} $per { puts [format "OT_VCLK_MEASURED_CLOCK %s samples %d mean %.3f" $k [lindex $v 0] [lindex $v 1]] }
  # KW-FIX-4/BAND 11-03 (OWNER 19:12, all dies): the FF insertion band is ADVISORY.  A measured mean outside bound +- tol
  # is reported (OT_VCLK_MEASURED_BAND line + vclk_measured_band.json beside this file, read by signoff.py into
  # signoff.json insertion_band) and the IO virtual clock is still bound to the MEASURED mean, so the FF hold repair
  # runs in the frame the registers actually see; the band moves to die STA.  OT_POSTCTS_BAND_GATE=1 restores the stop.
  # An unavailable measurement (above) still fails: there is no frame to bind.
  set band_ok [expr {abs($mean - $ffb) <= $tol}]
  set band_gate [expr {[info exists ::env(OT_POSTCTS_BAND_GATE)] && $::env(OT_POSTCTS_BAND_GATE) eq "1"}]
  set bv [expr {$band_ok ? "PASS" : ($band_gate ? "FAIL" : "ADVISORY")}]
  catch {
    set fh [open [file join $::ot_vmh_dir vclk_measured_band.json] w]
    puts $fh [format "{\"corner\": \"FF\", \"source\": \"vclk_measured_hold.tcl\", \"parasitics\": \"global_routing\", \"pinreg_n\": %d, \"pinreg_mean_ps\": %.6f, \"bound_ps\": %s, \"tol_ps\": %s, \"dev_ps\": %.6f, \"band_verdict\": \"%s\"}" \
      $n $mean $ffb $tol [expr {abs($mean - $ffb)}] $bv]
    close $fh
  }
  puts [format "OT_VCLK_MEASURED_BAND FF mean %.3f bound %s tol %s dev %.3f %s" $mean $ffb $tol [expr {abs($mean - $ffb)}] \
    [expr {$bv eq "ADVISORY" ? "ADVISORY (outside the band; not a stop, OWNER 11-03 19:12; die STA owns the band)" : $bv}]]
  if {$bv eq "FAIL"} {
    error "OT_VCLK_MEASURED_HOLD: FF pin-register mean [format %.3f $mean] outside bound $ffb +- $tol (sign-off band FAIL; fix the clock, not the hold)"
  }
  set_clock_latency -source $mean [lindex $vc 0]
  puts "OT_VCLK_MEASURED_BIND clock [get_full_name [lindex $vc 0]] measured [format %.6f $mean] bound $ffb tol $tol samples $n"
  return $mean
}

proc ot_vclk_measured_hold {} {
  source [file join $::ot_vmh_dir hold_sdc_guard.tcl]
  set mean [ot_vclk_measured_bind]
  if {$mean eq ""} { return }
  set hm 0
  foreach k {OT_HOLD_FF_MARGIN HOLD_SLACK_MARGIN} { if {[info exists ::env($k)] && [string is double -strict $::env($k)]} { set hm $::env($k); break } }
  puts "OT_VCLK_MEASURED_HOLD ref rebind measured $mean hold_margin $hm"
  set before [llength [get_cells -quiet -hierarchical hold*]]
  global_route -start_incremental
  repair_timing -hold -hold_margin $hm -max_buffer_percent 100
  detailed_placement
  check_placement -verbose
  global_route -end_incremental
  estimate_parasitics -global_routing
  puts "OT_VCLK_MEASURED_HOLD done hold_cells_before $before after [llength [get_cells -quiet -hierarchical hold*]]"
  report_worst_slack -min -digits 3
}

# TT-VCLK-MEASURED 12-25 (KV bridges kv3_bb_pc_WS_4__3 / kv3_bb_pc_EN_0__1): the TT setup repair timed the ports against the plan
# value OT_VCLK_TT (250 ps) while the built tree arrived at 342 ps and sign-off uses the built tree: +27 ps in the flow, -129 ps signed.
# {mean samples family} of the registers sign-off takes (signoff.py FF_VCLK_TCL, FLOW-30 / DIE-S81-85): clk alone when clk is one of
# several clocks; the die clock's taps clk_clk_t<N> when none sits on clk; otherwise the one clock there is.  Anything else is an error, which the callers turn into a mark.
proc ot_vmt_select {percl bad} {
  if {$bad != 0} { error "$bad boundary registers without a clock arrival" }
  if {[dict size $percl] == 0} { error "no boundary register with a clock arrival" }
  if {[dict exists $percl clk]} { lassign [dict get $percl clk] n m; return [list $m $n clk] }
  if {[dict size $percl] == 1} { lassign [lindex [dict values $percl] 0] n m; return [list $m $n [lindex [dict keys $percl] 0]] }
  set sum 0.0; set n 0
  dict for {k v} $percl { if {[regexp {^clk_clk_t[0-9]+$} $k]} { lassign $v c m; set sum [expr {$sum + $c * $m}]; incr n $c } }
  if {$n == 0} { error "several clocks ([dict keys $percl]) and none is the local clock" }
  return [list [expr {$sum / $n}] $n clk_taps]
}
# is this clock pin on a hard macro?
proc ot_vmt_hard_pin {p} { return [[[sta::sta_to_db_inst [$p instance]] getMaster] isBlock] }
proc ot_vmt_measure {} {
  lassign [ot_vmh_pinreg_mean] mean n bad ncl
  # only hard macros at the boundary (S81 BF wing): sign-off adds the clock tree inside the macro (signoff.py FF_HARD_*, about 297 ps on
  # the wing), which this netlist does not show.  No value from here is comparable, so the caller keeps the plan value and marks it.
  set soft 0
  foreach p $::ot_vmh_bnd_pins { if {![ot_vmt_hard_pin $p]} { set soft 1; break } }
  if {!$soft && [llength $::ot_vmh_bnd_pins]} { error "the boundary has only hard macros ([llength $::ot_vmh_bnd_pins]); sign-off adds the clock tree inside them" }
  return [ot_vmt_select $::ot_vmh_percl $bad]
}
# No gate here (OWNER 11-03: only sign-off blocks; COORD 12-25): an arrival that cannot be measured, or one that moved, is a loud mark
# "OT_TT_VCLK MARK"; run_kit.sh collects the marks in OT_TT_VCLK_MARK.txt.  Sign-off binds the built tree and decides.
proc ot_vclk_tt_mark {why} { puts "OT_TT_VCLK MARK $why" }
# -> the bound latency, or "" when the plan value of the SDC stays (sign-off of this kit keeps it, or a mark says why)
proc ot_vclk_tt_bind {virt} {
  if {[catch {exec python3 -I [file join $::ot_vmh_dir vclk_ref.py] --tt $::ot_vmh_dir} ref]} { ot_vclk_tt_mark "NOT MEASURED, plan value used: vclk_ref.py --tt failed: [string map {\n { }} $ref]"; return "" }
  if {[string trim $ref] eq "sdc"} { puts "OT_TT_VCLK sdc (TT sign-off of this kit keeps the SDC latency)"; return "" }
  if {[string trim $ref] ne "rebind"} { ot_vclk_tt_mark "NOT MEASURED, plan value used: bad vclk_ref.py --tt answer '$ref'"; return "" }
  if {[catch {ot_vmt_measure} m]} { ot_vclk_tt_mark "NOT MEASURED, plan value used: [string map {\n { }} $m]"; return "" }
  lassign $m mean n fam
  set_clock_latency -source $mean $virt
  puts [format "OT_TT_VCLK measured %.3f samples %d clock %s plan %s" $mean $n $fam [expr {[info exists ::env(OT_VCLK_TT)] ? $::env(OT_VCLK_TT) : "-"}]]
  return $mean
}
# the value the step worked with must still be the built tree's when the step ends
# -> 1 = keep the repaired database, 0 = the tree moved: the caller hands back the database from before the repair
proc ot_vclk_tt_check {used} {
  if {$used eq ""} { return 1 }
  if {[catch {ot_vmt_measure} m]} { ot_vclk_tt_mark "NOT CHECKED at the end of the step: [string map {\n { }} $m]"; return 1 }
  lassign $m mean n fam
  if {abs($mean - $used) > 20.0} { ot_vclk_tt_mark [format "MOVED: port timing used %.3f ps, the built tree arrives at %.3f ps (limit 20); the database from before the repair stays" $used $mean]; return 0 }
  puts [format "OT_TT_VCLK check used %.3f built %.3f PASS" $used $mean]
  return 1
}
