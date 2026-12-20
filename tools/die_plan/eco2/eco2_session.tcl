# TOOL-ECO 2026-11-29 (OWNER via COORD: incremental post-route timing ECO, commercial PrimeTime/Tempus style).
# ONE OpenROAD session on a ROUTED DB, both sign-off corners at once (TT setup, FF hold; the sign-off's own libraries,
# golden SDC, routed RCX SPEF and uncertainty policy: setup 0 / hold 25), moves in rising order of disturbance:
#   vt    VT swap on setup-critical cells (same footprint: no legalisation, no reroute)          [OT_ECO2_VT=lvt|lvt+slvt]
#   vtpath  direct VT swap of every cell off the clock nets on every TT data path below the target (the resizer's vt_swap move changed
#         nothing on hd_lep0N_w, 62 failing endpoints): same footprint, routed wires and clock wires kept
#   size  sizing in place (sizeup / pin swap; footprint may change -> legalise + reroute touched nets)
#   hold  hold buffers, setup-guarded in the same session (no -allow_setup_violations)
#   buf   setup buffering / gate cloning
# After each phase the TT setup WNS and the FF hold WNS of the session are measured; the loop stops at the first phase
# that meets the targets (OT_ECO2_TARGET_SETUP default -42 + margin, hold 0 + margin).  The clock network is frozen
# (clk_freeze.tcl: FIXED wires, LOCKED instances, dont_touch), every ECO change is recorded (eco_changes.tcl,
# schema opentallas.eco_change.v1, for LEC guidance), and only the nets the ECO touched are re-routed:
#   their wires are destroyed, GRT routes exactly those nets (grt::add_net_to_route), DRT starts with every other net as
#   initial routing (its INCR iterations route only the unrouted nets; later iterations repair markers locally).
# A VT-only result needs no route at all: the session writes the DB with the routed SPEF unchanged.
# Env (all set by eco2.py):
#   OT_ECO2_ODB seed DB (routed, fillers allowed)   OT_ECO2_SPEF routed RCX SPEF   OT_ECO2_SDC golden SDC
#   OT_ECO2_TT_LIBS / OT_ECO2_FF_LIBS  sign-off library lists     OT_ECO2_VT_TT_LIBS / _FF_LIBS / OT_ECO2_VT_LEFS
#   OT_ECO2_OUT results dir (written: 5_2_route.odb, eco_changes.jsonl, eco2_result.json, clk_freeze_*.tsv)
#   OT_ECO2_PHASES (default "vt size hold buf")  OT_ECO2_SETUP_MARGIN (ps, default 15)  OT_ECO2_HOLD_MARGIN (ps, 10)
#   OT_ECO2_TARGET_SETUP (ps, -42)  OT_ECO2_HOLD_UNC (ps, 25)  OT_ECO2_THREADS  OT_ECO2_TOOLS (dir with clk_freeze.tcl)
#   OT_ECO2_DRT_END_ITER (default 64)  OT_ECO2_FILL_CELLS (filler masters to re-place; empty = do-finish places fill)
set ::t0 [clock seconds]
proc env_or {k d} { expr {[info exists ::env($k)] && $::env($k) ne "" ? $::env($k) : $d} }
proc say {args} { puts "OT_ECO2 [expr {[clock seconds]-$::t0}]s [join $args]"; flush stdout }
set tools [env_or OT_ECO2_TOOLS [file dirname [info script]]]
source [file join $tools clk_freeze.tcl]
source [file join $tools eco_changes.tcl]
source [file join $tools pg_connect.tcl]
# PG-AUDIT/GATE2 12-03: cells this session creates (buffers, pads, fillers) get their supply ITerms bound by the
# database's stored global-connect rules (dont_touch cells included) before every DB it writes; supply ITerms only,
# no geometry change.  Never blocks the ECO (OWNER 12-03): what cannot be bound is reported; the sign-off judges.
proc ot_eco2_pg {} {
  if {![llength [[ord::get_db_block] getGlobalConnects]]} { say "pg: no stored global-connect rules"; return }
  if {[catch {ot_pg_connect_all eco2; ot_pg_require_bound eco2} err]} { say "pg: WARNING $err" }
}
set out $::env(OT_ECO2_OUT)
set_thread_count [env_or OT_ECO2_THREADS 8]

# ---- design + both sign-off corners: one MODE + one SCENE per corner (tt, ff) ----
# Each mode gets the kit sign-off's OWN constraint block (signoff/<c>/session.tcl from its golden SDC read up to its
# STD timing: corner SDCs, uncertainty policy, propagated clocks, the FF_VCLK pin-flop-mean reference measured in that
# scene, the boundary-hold overlay), so the ECO times exactly what the sign-off times (correlation checked below).
# Without a sign-off session (older kit): golden SDC + uncertainty setup 0 / hold OT_ECO2_HOLD_UNC in both modes.
proc so {k args} { puts "SO $k [join $args { }]" }
proc so_ps {t} { if {$t eq "" || [regexp -nocase {inf|nan} $t]} { return "nan" }; return [format %.2f [sta::time_sta_ui $t]] }
proc ot_eco2_so_block {session sdcdir} {
  set fh [open $session]; set lines [split [read $fh] \n]; close $fh
  set on 0; set out {}; set skip 0
  foreach l $lines {
    if {!$on && [regexp {^read_sdc /sdc/} $l]} { set on 1 }
    if {!$on} continue
    if {[regexp {^so_timing STD} $l]} break
    # reporting only (no constraint): timing summaries and full path dumps
    if {[regexp {^so_timing } $l]} continue
    if {[regexp {^puts "SO_PATH_BEGIN} $l]} { set skip 1; continue }
    if {$skip} { if {[regexp {^puts "SO_PATH_END"} $l]} { set skip 0 }; continue }
    lappend out [string map [list /sdc/ $sdcdir/] $l]
  }
  if {!$on} { error "OT_ECO2 $session: no 'read_sdc /sdc/' constraint block" }
  return [join $out \n]
}
set ::corners {tt ff}
set libs(tt) $::env(OT_ECO2_TT_LIBS); set libs(ff) $::env(OT_ECO2_FF_LIBS)
set vt [env_or OT_ECO2_VT ""]
if {$vt ne ""} {
  lappend libs(tt) {*}[env_or OT_ECO2_VT_TT_LIBS ""]; lappend libs(ff) {*}[env_or OT_ECO2_VT_FF_LIBS ""]
}
foreach c $::corners { foreach f $libs($c) { read_liberty $f } }
read_db $::env(OT_ECO2_ODB)
# S81-LEAF-OVF F5: a block routed with the die pad keepout (block property OT_PAD_KEEPOUT_ROUTE) gets it again around every re-route
# below and loses it before any write_db (pad_keepout.tcl ot_pad_eco_begin / _end); any other block: no-op
# pad_keepout.tcl from OT_PAD_KEEPOUT_TCL, else the kit's /work copy, else beside this file (eco2_run.sh / eco2.py copy it) or one up
foreach c [list [env_or OT_PAD_KEEPOUT_TCL ""] /work/pad_keepout.tcl [file join [file dirname [info script]] pad_keepout.tcl] \
               [file join [file dirname [info script]] .. pad_keepout.tcl]] {
  if {$c ne "" && [file exists $c]} { unset -nocomplain ::ot_pad_keepout_version; source $c
    if {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2} break }   ;# review-177 M1: an older copy -> next candidate
}
proc ot_eco2_pad {step} {
  if {[ot_pad_eco_file_ok]} { return [ot_pad_eco_$step eco2] }
  return [ot_pad_eco_nofile $step eco2]
}
# review-177 M1: a pad_keepout.tcl counts only at ::ot_pad_keepout_version >= 2 (its ot_pad_eco_end drops tagged leftovers); an older copy
# (a kit's /work copy from #168: begin / end without the drop) is treated like a missing file, so the fallback below decides.
proc ot_pad_eco_file_ok {} {
  expr {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2 && [llength [info procs ot_pad_eco_begin]] && [llength [info procs ot_pad_eco_end]]}
}
# S81-LEAF-OVF N3 (same proc in hold_eco.tcl, eco_drt_guard.tcl, eco_reroute.tcl): no pad_keepout.tcl reachable.  FAIL CLOSED: a block
# that wants the keepout (OT_PAD_KEEPOUT_ROUTE) or already holds tagged keepouts is refused at begin, before anything is routed or
# written.  OT_PAD_ECO=0 re-routes without it and removes the tagged leftovers by property (pure OpenDB), so no output carries them.
proc ot_pad_eco_nofile {step tag} {
  if {[info commands odb::dbIntProperty_find] eq ""} { return 0 }
  set b [ord::get_db_block]
  set tagged {}
  foreach o [$b getObstructions] { if {[odb::dbIntProperty_find $o OT_PAD_KEEPOUT] ne "NULL"} { lappend tagged $o } }
  set off [expr {[info exists ::env(OT_PAD_ECO)] && $::env(OT_PAD_ECO) ne "" && !$::env(OT_PAD_ECO)}]
  if {$step eq "begin" && !$off && ([llength $tagged] || [odb::dbIntProperty_find $b OT_PAD_KEEPOUT_ROUTE] ne "NULL")} {
    error "OT_PAD_ECO REFUSED ($tag): the block wants the die pad keepout (OT_PAD_KEEPOUT_ROUTE, [llength $tagged] tagged obstructions) but no pad_keepout.tcl is reachable: nothing routed or written (OT_PAD_ECO=0 re-routes without it)"
  }
  foreach o $tagged { odb::dbObstruction_destroy $o }
  if {[llength $tagged]} { puts "OT_PAD_ECO $tag: [llength $tagged] tagged pad keepouts removed (no pad_keepout.tcl)" }
  return [llength $tagged]
}
if {$vt ne ""} {
  foreach f [env_or OT_ECO2_VT_LEFS ""] { read_lef -library $f }
  set probe [expr {$vt eq "lvt" ? "BUFx2_ASAP7_75t_L" : "BUFx2_ASAP7_75t_SL"}]
  if {[[ord::get_db] findMaster $probe] eq "NULL"} { error "OT_ECO2 VT LEF not loaded: no master $probe" }
  # TOOL-MULTIVT 11-29 00:41: this build excludes higher-leakage equivalents from sizing unless the limit is raised
  set_opt_config -sizing_leakage_limit 1000
  say "VT libraries loaded ($vt): [llength [env_or OT_ECO2_VT_TT_LIBS {}]] TT [llength [env_or OT_ECO2_VT_FF_LIBS {}]] FF"
}
foreach c $::corners { set_mode $c }
foreach c $::corners { define_scene $c -mode $c -liberty $libs($c) }
# ABUT-NET (S81-COL-SEAMPAD): a database older than the rule gets its abutted macro-pin nets marked here
if {[file isfile [file join $tools abut_nets.tcl]]} { source [file join $tools abut_nets.tcl]; ot_abut_dont_touch eco2 }
# resizer RC: platform layer / wire RC (ORFS SET_RC_TCL) + placement estimate for every net, then the routed SPEF into
# every scene over it: nets the ECO creates or changes keep the estimate, all others time on their routed RCX parasitics
if {[env_or OT_ECO2_SETRC ""] ne ""} { source $::env(OT_ECO2_SETRC) } else { error "OT_ECO2 no SET_RC_TCL: ECO nets would be timed with zero wire RC" }
# (called again after the clock freeze / filler removal: every DB edit before the repairs leaves nets marked invalid in
# the estimator, and repair_timing refuses an inconsistent state, EST-0104)
proc ot_eco2_rc {} {
  estimate_parasitics -placement
  foreach sc $::corners { read_spef -corner $sc $::env(OT_ECO2_SPEF) }
}
ot_eco2_rc
# SEAM ECO (S81-MDRC-R3 12-03): OT_ECO2_SEAM_TCL = obs.tcl of tools/die_plan/merged_seam_obs.py: parent routing blockages at the
# merged-layout DRC markers a tip trim cannot repair, and the owning nets to re-route.  The blockages exist only for this
# session's GRT / DRT and are destroyed before the routed DB is written.  Timing phases: pass OT_ECO2_PHASES=" " for route-only.
set ::seam_obs {}; set ::seam_nets {}; set ::seam_trim {}
# patch-tip trim in the database (merged_seam_obs ::seam_trim {net rect_index old_offsets new_offsets}): the net's wire is
# decoded (clk_freeze.tcl ot_clk_wire_ops), the named RECT patch gets its new offsets (old ones asserted), and the wire is
# re-encoded as ROUTED.  Clock (FIXED) nets are never touched.
proc ot_eco2_seam_trim {} {
  set per [dict create]
  foreach t $::seam_trim { dict lappend per [lindex $t 0] [lrange $t 1 end] }
  set n 0; set skip 0
  dict for {nm edits} $per {
    if {[dict exists $::clk_names $nm]} { incr skip [llength $edits]; continue }
    set net [[ord::get_db_block] findNet $nm]
    if {$net eq "NULL" || $net eq ""} { error "OT_ECO2 seam trim: no net $nm" }
    if {[ot_clk_wire_types $net] ne {96}} { error "OT_ECO2 seam trim: $nm wire types [ot_clk_wire_types $net], expected plain ROUTED" }
    set ops [ot_clk_wire_ops $net]
    set rects [lsearch -all -index 0 $ops addRect]
    foreach e $edits {
      lassign $e k old new
      set i [lindex $rects $k]
      if {$i eq "" || [lrange [lindex $ops $i] 1 end] ne $old} { error "OT_ECO2 seam trim: rect $k of $nm is not $old" }
      lset ops $i [list addRect {*}$new]
      incr n
    }
    set nw [odb::dbWire_create [$net getBlock]]
    set enc [odb::dbWireEncoder]
    $enc begin $nw
    set props {}
    foreach a $ops {
      if {[lindex $a 0] eq "wireProperty"} { lappend props [lrange $a 1 2]; continue }
      if {[string match newPath* [lindex $a 0]]} { set j [lsearch -exact $a FIXED]; lset a $j ROUTED }
      $enc {*}$a
    }
    $enc end
    foreach p $props { if {![$nw setProperty {*}$p]} { error "OT_ECO2 seam trim: property lost on $nm" } }
    set w [$net getWire]; set len [$w length]
    odb::dbWire_destroy $w
    $nw attach $net
    if {[$nw length] != $len} { error "OT_ECO2 seam trim: $nm re-encode changed length $len -> [$nw length]" }
  }
  say "seam trim: $n RECT patch tips pulled back on [dict size $per] nets ($skip on clock nets skipped)"
}
# SEAM-TIP-FINAL: the macro-seam patch tips DRT writes back on every route are cut right before the routed DB is saved (after the last DRT)
proc ot_eco2_seam_tip {} {
  if {[env_or OT_SEAM_TIP 0] ne "1"} return   ;# OFF: the cut leaves M5 corner-spacing violations (hd_host_e)
  set f [file join $::env(OT_ECO2_TOOLS) seam_tip_final.tcl]
  if {![llength [info procs ot_seam_tip_final]]} { set ::ot_seam_tip_no_run 1; source $f }
  ot_seam_tip_final
}
proc ot_eco2_seam_clear {} { foreach o $::seam_obs { odb::dbObstruction_destroy $o }; set ::seam_obs {} }
set ::so_form {}
proc ot_eco2_constrain {c} {
  set_mode $c; set_scene $c
  set k OT_ECO2_SO_[string toupper $c]
  if {[env_or $k ""] ne "" && [file isfile $::env($k)]} {
    uplevel #0 [ot_eco2_so_block $::env($k) $::env(${k}_SDC)]
    lappend ::so_form "$c=signoff_session"
  } else {
    read_sdc $::env(OT_ECO2_SDC)
    set_clock_uncertainty 0 -setup [all_clocks]
    set_clock_uncertainty [expr {[env_or OT_ECO2_HOLD_UNC 25]}] -hold [all_clocks]
    set_propagated_clock [all_clocks]
    lappend ::so_form "$c=golden_sdc"
  }
}
# the sign-off block runs at global level (its own foreach over clocks reuses short names): corner names stay local here
foreach ::ot_eco2_corner $::corners { ot_eco2_constrain $::ot_eco2_corner }
set_mode tt; set_scene tt
say "constraints $::so_form"
say "loaded [llength [get_cells *]] cells"

proc wns {corner kind} {
  # slack of one scene, seconds -> ps
  set s [sta::worst_slack_scene [sta::find_scene $corner] [expr {$kind eq "setup" ? "max" : "min"}]]
  return [format %.2f [expr {$s * 1e12}]]
}
proc tns_tt {} { return [format %.1f [expr {1e12 * [sta::total_negative_slack_scene_cmd [sta::find_scene tt] max]}]] }
proc measure {tag} {
  set r [dict create tag $tag tt_setup [wns tt setup] tt_tns [tns_tt] ff_hold [wns ff hold] t [expr {[clock seconds]-$::t0}]]
  say "MEASURE $tag tt_setup [dict get $r tt_setup] tt_tns [dict get $r tt_tns] ff_hold [dict get $r ff_hold]"
  lappend ::measures $r
  return $r
}
set ::measures {}
set tgt_s [env_or OT_ECO2_TARGET_SETUP -42]
set sm [env_or OT_ECO2_SETUP_MARGIN 15]
set hm [env_or OT_ECO2_HOLD_MARGIN 10]
# OT_ECO2_GATES: the sign-off gates this kit FAILS ("setup", "hold"; eco2.py from the seed's sign-off fails list).
# A gate the sign-off passes (e.g. port hold outside its scope) is neither a target nor a repair phase here.
set ::gates [env_or OT_ECO2_GATES "setup hold"]
proc meets {r} {
  expr {("setup" ni $::gates || [dict get $r tt_setup] >= $::tgt_s + $::sm) && ("hold" ni $::gates || [dict get $r ff_hold] >= $::hm)}
}

# ---- freeze the clock network; remove fillers so new cells have sites ----
ot_clk_freeze $out
set nfill 0
foreach i [[ord::get_db_block] getInsts] {
  if {[[$i getMaster] getType] eq "CORE_SPACER"} { odb::dbInst_destroy $i; incr nfill }
}
say "fillers removed $nfill"
# clock sinks keep their masters: every master family used by a sink on a clock net is dont_use for this session
set fams [dict create]
foreach n [ot_clk_dbnets] {
  foreach it [$n getITerms] {
    set m [[[$it getInst] getMaster] getName]
    if {[regexp {^(BUF|INV|HB[0-9]|CKINV)} $m]} continue
    if {[regsub {x[0-9][0-9A-Za-z]*_ASAP7_75t_[A-Z]+$} $m {x*_ASAP7_75t_*} f]} { dict set fams $f 1 } else { dict set fams $m 1 }
  }
}
set ndu 0
foreach f [dict keys $fams] { set lc [get_lib_cells -quiet */$f]; if {[llength $lc]} { set_dont_use $lc; incr ndu [llength $lc] } }
say "sink guard: [dict size $fams] families, $ndu lib cells dont_use"

ot_eco2_rc
set ::clk_names [dict create]; foreach n [ot_clk_dbnets] { dict set ::clk_names [$n getName] 1 }
set ref [ot_eco_snapshot]
set base [measure base]
# correlation with the kit's own sign-off record (eco2.py passes its TT setup / FF hold WNS): an ECO is only as good as
# the timing it optimises; beyond OT_ECO2_CORR_PS (default 5 ps) the session stops unless OT_ECO2_CORR_STRICT=0
set corr {}
foreach {k e} {tt_setup OT_ECO2_REF_TT ff_hold OT_ECO2_REF_FF} {
  if {[env_or $e ""] eq ""} continue
  set d [expr {[dict get $base $k] - $::env($e)}]
  lappend corr $k [format %.2f $d]
  if {abs($d) > [env_or OT_ECO2_CORR_PS 5] && [env_or OT_ECO2_CORR_STRICT 1] ne "0"} {
    error "OT_ECO2 CORRELATION $k session [dict get $base $k] vs sign-off $::env($e) (delta [format %.2f $d] ps > [env_or OT_ECO2_CORR_PS 5]): not timing what the sign-off times"
  }
}
say "CORRELATION [expr {[llength $corr] ? $corr : {no reference}}]"
# OT_ECO2_HOLD_NONPORT=1 (PLATEAU-ECO 12-05): hold paths that start at an input port are the parent's obligation (sign-off:
# port_only_needs_parent): after the correlation against the sign-off record they are taken out of the session's hold
# analysis, so the hold phase pads and the stop rule judge core-owned (register-start) hold only.  The sign-off is unchanged.
if {[env_or OT_ECO2_HOLD_NONPORT 0] eq "1"} {
  foreach c $::corners { set_mode $c; set_scene $c; set_false_path -hold -from [all_inputs -no_clocks] }
  set_mode tt; set_scene tt
  say "hold scope: input-port starts excluded (parent obligation)"
  set base [measure base_nonport]
}
set phases [env_or OT_ECO2_PHASES "vt vtpath size hold buf"]
if {$vt eq ""} { foreach x {vt vtpath} { set phases [lsearch -all -inline -not $phases $x] } }
if {"hold" ni $::gates} { set phases [lsearch -all -inline -not $phases hold] }
if {"setup" ni $::gates} { foreach x {vt vtpath size buf} { set phases [lsearch -all -inline -not $phases $x] } }
say "gates $::gates phases $phases"
# vtpath: swap to the fastest allowed flavour every standard cell on the TT setup paths below target + margin.  Cells
# on a clock net (drivers and sinks: clk_freeze_check.sh refuses a changed instance there) are never touched.  Re-times on the routed SPEF after each pass; a path that becomes critical
# only after the first pass is swapped in the next one.  Returns the number of instances swapped.
proc ot_eco2_vtpath {limit} {
  set to [expr {$::vt eq "lvt" ? "L" : "SL"}]
  set db [ord::get_db]; set total 0
  for {set pass 1} {$pass <= [env_or OT_ECO2_VTPATH_PASSES 6]} {incr pass} {
    set_mode tt; set_scene tt
    set todo [dict create]
    foreach e [find_timing_paths -path_delay max -slack_max $limit -sort_by_slack \
               -group_path_count [env_or OT_ECO2_VTPATH_PATHS 5000] -endpoint_path_count 1] {
      foreach pin [[$e path] pins] {
        if {[$pin is_top_level_port]} continue
        set inst [$pin instance]
        dict set todo [get_full_name $inst] [sta::sta_to_db_inst $inst]
      }
    }
    set n 0
    dict for {name i} $todo {
      if {$i eq "NULL" || $i eq ""} continue
      set m [[$i getMaster] getName]
      if {![regsub "_ASAP7_75t_(R|[expr {$to eq {SL} ? {L} : {R}}])\$" $m "_ASAP7_75t_$to" m2] || $m2 eq $m} continue
      set clk 0
      foreach t [$i getITerms] {
        set net [$t getNet]
        if {$net ne "NULL" && $net ne "" && [dict exists $::clk_names [$net getName]]} { set clk 1 }
      }
      if {$clk} continue
      set mm [$db findMaster $m2]
      if {$mm eq "NULL" || $mm eq "" || ![llength [get_lib_cells -quiet */$m2]]} continue
      if {![$i swapMaster $mm]} { error "OT_ECO2 vtpath: swapMaster refused $name $m -> $m2" }
      incr n
    }
    foreach sc $::corners { read_spef -corner $sc $::env(OT_ECO2_SPEF) }
    incr total $n
    say "vtpath pass $pass limit $limit paths_instances [dict size $todo] swapped $n tt_setup [wns tt setup]"
    if {!$n || [wns tt setup] >= $limit} break
  }
  return $total
}
if {[env_or OT_ECO2_SEAM_TCL ""] ne ""} {
  source $::env(OT_ECO2_SEAM_TCL)
  say "seam: [llength $::seam_obs] blockages, [llength $::seam_nets] nets to re-route"
  if {[llength $::seam_trim]} { ot_eco2_seam_trim }
}
# A marker owned by a clock net (a parent clock via at a macro clock pin) can only be repaired by re-routing that net.
# OT_ECO2_SEAM_CLOCK=1 declares exactly those nets: unfrozen (wire only; their cells stay locked), listed in
# $out/clk_seam_allow.txt for the clock geometry check (wire diff allowed there only; pins and instances stay blocking),
# and re-timed by the propagated-clock sign-off.  Default 0: they are not ripped.
set ::seam_clk {}
if {[env_or OT_ECO2_SEAM_CLOCK 0] eq "1"} {
  foreach nm $::seam_nets {
    if {![dict exists $::clk_names $nm]} continue
    lappend ::seam_clk $nm
    [[ord::get_db_block] findNet $nm] setDoNotTouch 0
    set i [lsearch -exact $::ot_clk_frozen_nets $nm]
    if {$i >= 0} { set ::ot_clk_frozen_nets [lreplace $::ot_clk_frozen_nets $i $i] }
    dict unset ::clk_names $nm
  }
  set fh [open $out/clk_seam_allow.txt w]; foreach nm $::seam_clk { puts $fh $nm }; close $fh
  say "seam clock nets unfrozen for re-route: $::seam_clk"
}
# ---- ECO rounds (FABLE-FLOW-0447 1.5, commercial ECO timer): repair -> legalise -> incremental GRT/DRT of the touched
# nets -> RCX re-extraction in this session -> re-time both scenes on the extracted RC.  The repairs see Steiner RC on the
# nets they touch, which the routed result need not keep (hd_lep0N_w: session -63.84, routed -116.96): only the
# re-extracted timing counts.  A round whose extracted timing is worse than the base on a gate the kit fails is refused
# after the last round (no finish, no sign-off); a round that does not meet may repair again on the extracted RC, up to
# OT_ECO2_ROUNDS (default 1, see below).
# OT_ECO2_ROUNDS default 1: a second detailed_route in the same session re-writes every net of the design, the frozen
# clock included (KV kv3_sys_SD_v1 rcx3: round 2 changed 64398 kept nets and all 1497 clock wires; clk_freeze_check
# refused the DB).  Further rounds go through eco_loop iterations, each a fresh session on the finished, extracted DB.
set rounds [env_or OT_ECO2_ROUNDS 1]
set rcx [env_or OT_ECO2_RCX_RULES ""]
set done_phase ""
set routed 0
set ::rerouted_total 0
set ::last_routed_round 0
set ::routed_measures {}
# worse = below the base AND failing the sign-off gate (TT setup >= target, FF hold >= 0): a setup that slips from -34 to
# -41.7 while hold goes -8.3 -> +12.2 still passes both gates (KV kv3_sys_SD_v1 11-29)
proc gate_worse {r b} {
  set s [dict get $r tt_setup]; set h [dict get $r ff_hold]
  expr {("setup" in $::gates && $s < [dict get $b tt_setup] && $s < $::tgt_s) || ("hold" in $::gates && $h < [dict get $b ff_hold] && $h < 0)}
}
for {set ::round 1} {$::round <= $rounds} {incr ::round} {
  # a later round starts from the extracted RC of the previous one (estimate first: no EST-0104 after the DB edits)
  if {$::round > 1} { ot_eco2_rc }
  set ::rref [ot_eco_snapshot]
  set done_phase ""
  say "ROUND $::round"
  set route_needed 0
  foreach ph $phases {
    if {[meets [lindex $::measures end]]} { set done_phase [dict get [lindex $::measures end] tag]; break }
    # the repairs re-estimate only the nets they touch, from Steiner trees: the routed nets keep their RCX SPEF, and a
    # buffering move never builds its tree from (absent, partial) global routes (RSZ-0074 on kv3_sys_SD 11-29)
    est::set_parasitics_src placement
    switch $ph {
      vt   { repair_timing -setup -setup_margin $sm -sequence vt_swap -skip_last_gasp -verbose }
      size { repair_timing -setup -setup_margin $sm -sequence "sizeup,swap" -skip_last_gasp -verbose }
      hold { repair_timing -hold -hold_margin $hm -verbose }
      buf  { repair_timing -setup -setup_margin $sm -repair_tns 100 -skip_buffer_removal -skip_gate_cloning -verbose }
      vtpath { ot_eco2_vtpath [expr {$tgt_s + $sm}] }
      default { error "OT_ECO2 unknown phase $ph" }
    }
    # a VT swap / same-place change keeps the routed wires: give its nets back their routed RCX before measuring
    if {$ph in {vt vtpath}} { foreach sc $::corners { read_spef -corner $sc $::env(OT_ECO2_SPEF) } }
    measure $ph
    # a phase that touched a frozen clock net is refused at once (not after all phases)
    foreach nm [ot_eco_dirty_nets [ot_eco_changes $ref]] { if {[dict exists $::clk_names $nm]} { error "OT_ECO2 phase $ph touched frozen clock net $nm" } }
  }
  if {$done_phase eq "" && [meets [lindex $::measures end]]} { set done_phase [dict get [lindex $::measures end] tag] }
  set changes [ot_eco_changes $ref]
  set cnt [ot_eco_count $changes]
  say "changes $cnt"
  if {![ot_eco_lec_safe $changes]} { error "OT_ECO2 non-buffer insert/remove in the change list: not a sizing/buffering ECO" }
  # geometry: any insert / remove / move / non-VT resize needs legalisation (a VT swap keeps footprint and pins)
  set geo 0
  foreach c $changes { if {[dict get $c kind] in {insert_buffer remove_buffer resize move}} { incr geo } }
  if {$geo} {
    detailed_placement
    check_placement -verbose
    set changes [ot_eco_changes $ref]
    set cnt [ot_eco_count $changes]
    say "after legalisation changes $cnt"
  }
  set dirty [ot_eco_dirty_nets [ot_eco_changes $::rref]]
  # DRC near miss (G5 item 4): the signal nets named by the routed DRC markers are ripped and re-routed with the ECO nets
  set drcn {}
  set rpt [expr {$::round == 1 ? [env_or OT_ECO2_DRC_RPT ""] : ""}]
  if {$rpt ne "" && [file isfile $rpt]} {
    set fh [open $rpt]; set txt [read $fh]; close $fh
    foreach {- srcs} [regexp -all -inline -line {^\s*srcs:\s*(.*)$} $txt] {
      # split on blanks, not as a Tcl list: list parsing would drop the backslashes of a\[3\]
      foreach t [regexp -all -inline {\S+} $srcs] {
        if {![string match net:* $t]} continue
        # OpenDB keeps the escaped bus-bit name (a\[3\]) the DRT report prints; the unescaped form is the fallback
        set nm [string range $t 4 end]
        set n [[ord::get_db_block] findNet $nm]
        if {$n eq "NULL" || $n eq ""} { set nm [string map {\\\[ \[ \\\] \]} $nm]; set n [[ord::get_db_block] findNet $nm] }
        if {$n eq "NULL" || $n eq ""} { say "DRC marker net $nm not in the DB"; continue }
        if {[$n getSigType] in {POWER GROUND} || [$n isSpecial]} continue
        if {$nm ni $drcn} { lappend drcn $nm }
      }
    }
    say "DRC markers name [llength $drcn] signal nets"
  }
  set clk [dict create]; foreach n [ot_clk_dbnets] { dict set clk [$n getName] 1 }
  foreach nm $::seam_clk { dict unset clk $nm }
  if {$::round == 1} {
    foreach nm $::seam_nets {
      if {[dict exists $clk $nm]} { say "seam net $nm is a frozen clock net: not ripped"; continue }
      if {$nm ni $drcn} { lappend drcn $nm }
    }
  }
  # a routed-DRC marker between a signal net and a frozen clock net is repaired from the signal side: the clock wire
  # stays (a marker nothing but frozen nets can clear remains in the report and fails the DRC gate)
  set drck {}
  foreach nm $drcn {
    if {[dict exists $clk $nm]} { say "DRC marker net $nm is a frozen clock net: kept, not ripped"; continue }
    lappend drck $nm
  }
  set drcn $drck
  foreach nm [concat $dirty $drcn] {
    if {[dict exists $clk $nm]} { error "OT_ECO2 ECO/DRC rip would touch frozen clock net $nm" }
  }
  set rip {}
  foreach nm [lsort -unique [concat $dirty $drcn]] {
    set n [[ord::get_db_block] findNet $nm]
    if {$n ne "NULL" && $n ne ""} { lappend rip $n }
  }
  if {![llength $rip]} {
    say "no dirty net: route kept as is (VT swap / no geometry change): no GRT, no DRT"
  } else {
    set routed 1
    incr ::rerouted_total [llength $rip]
    set ::last_routed_round $::round
    foreach n $rip { set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { odb::dbWire_destroy $w } }
    say "re-route [llength $rip] nets ([llength $dirty] ECO, [llength $drcn] DRC)"
    # the kit routing setup (ORFS global_route.tcl: FASTROUTE_TCL or the layer range)
    if {[env_or OT_ECO2_FASTROUTE_TCL ""] ne ""} { source $::env(OT_ECO2_FASTROUTE_TCL) } elseif {[env_or OT_ECO2_MIN_LAYER ""] ne ""} {
      set_routing_layers -signal $::env(OT_ECO2_MIN_LAYER)-$::env(OT_ECO2_MAX_LAYER)
    }
    set keep_sig [dict create]
    foreach n [[ord::get_db_block] getNets] {
      if {[$n getSigType] in {POWER GROUND} || [lsearch -exact $rip $n] >= 0} continue
      set w [$n getWire]; if {$w ne "NULL" && $w ne ""} { dict set keep_sig [$n getName] [list [$w length] [$w count]] }
    }
    # $rip already holds the exact dbNets, so hand them to GRT and skip STA name resolution altogether, as
    # tools/physloop/actions/eco_reroute.tcl:366 does for the same reason.  Every name-based form marshals the names
    # through get_nets, which re-parses its argument as a Tcl list of patterns and drops whatever that mangles: the
    # list form doubled the backslashes of escaped bus bits (ci\[203\]) and lost 94 of 167 nets, and the join form
    # that replaced it splits any name holding a space.  Either way get_nets warns STA-0361 for a net that is in the
    # DB, GRT never gets it, DRT leaves it with no wire, and an unrouted net cannot violate spacing: the run then
    # reports DRC 0 over nets it destroyed and never re-routed.  set_nets_to_route adds no setup of its own -- its
    # whole body is get_nets plus one grt::add_net_to_route per resolved net (test_eco2_grt_net_names.py proves that
    # both ways round: the GRT commands it reaches, and byte-identical guides on a plain-name design).
    foreach n $rip { grt::add_net_to_route $n }
    ot_eco2_pad begin
    global_route -allow_congestion -verbose
    ot_clk_freeze_assert eco2_grt
    set noguide {}
    foreach n $rip { if {[llength [$n getITerms]] + [llength [$n getBTerms]] >= 2 && ![llength [$n getGuides]]} { lappend noguide [$n getName] } }
    # FABLE-FLOW-0447 1.6 C-ECO2-GRT-NOGUIDE: incremental GRT keeps no route for some nets the repairs CREATED (hd_lep0N_w
    # iteration 2: 9 new buffer nets, none in the seed DB); DRT routes only nets with guides, so they stayed open.  Such a
    # net gets the guide GRT would give a local net: the gcell box around its pins, on the two lowest signal layers.
    if {[llength $noguide]} {
      set b [ord::get_db_block]
      set gx [[$b getGCellGrid] getGridX]; set gy [[$b getGCellGrid] getGridY]
      set px [expr {[lindex $gx 1] - [lindex $gx 0]}]; set py [expr {[lindex $gy 1] - [lindex $gy 0]}]
      set ox [lindex $gx 0]; set oy [lindex $gy 0]
      set tech [[ord::get_db] getTech]
      set lmin [expr {[env_or OT_ECO2_MIN_LAYER ""] ne "" ? $::env(OT_ECO2_MIN_LAYER) : "M2"}]
      set l0 [$tech findLayer $lmin]
      set l1 [$tech findRoutingLayer [expr {[$l0 getRoutingLevel] + 1}]]
      foreach nm $noguide {
        set n [$b findNet $nm]
        set xs {}; set ys {}
        foreach it [$n getITerms] { set bb [[$it getInst] getBBox]; lappend xs [$bb xMin] [$bb xMax]; lappend ys [$bb yMin] [$bb yMax] }
        foreach bt [$n getBTerms] { set bb [$bt getBBox]; lappend xs [$bb xMin] [$bb xMax]; lappend ys [$bb yMin] [$bb yMax] }
        set x0 [expr {$ox + $px * int(floor(([tcl::mathfunc::min {*}$xs] - $ox) / double($px)))}]
        set y0 [expr {$oy + $py * int(floor(([tcl::mathfunc::min {*}$ys] - $oy) / double($py)))}]
        set x1 [expr {$ox + $px * int(ceil(([tcl::mathfunc::max {*}$xs] - $ox) / double($px)))}]
        set y1 [expr {$oy + $py * int(ceil(([tcl::mathfunc::max {*}$ys] - $oy) / double($py)))}]
        if {$x1 <= $x0} { set x1 [expr {$x0 + $px}] }; if {$y1 <= $y0} { set y1 [expr {$y0 + $py}] }
        foreach l [list $l0 $l1] { odb::dbGuide_create $n $l $l [odb::new_Rect $x0 $y0 $x1 $y1] 0 }
      }
      say "GRT gave [llength $noguide] ripped nets no guide (first [lindex $noguide 0]): gcell-box guides on [$l0 getName]/[$l1 getName] added; open check after DRT"
    }
    # ECO-SHORT 12-05: with the clock FIXED the route ends before DRT's first NEARDRC iteration (clk_freeze.tcl
    # ot_drt_fixed_end_iter): from there the router re-routes frozen nets in its own model and reports markers of that
    # model (sle_hc0 pvcaa93304: "violations = 0" over 6 real shorts).  What is left at 22 is reported and the route is dirty.
    set ::drt_end_iter [ot_drt_fixed_end_iter [env_or OT_ECO2_DRT_END_ITER 64]]
    detailed_route -droute_end_iter $::drt_end_iter -verbose 1 -output_drc $out/eco2_drc.rpt {*}[env_or OT_ECO2_DRT_ARGS ""]
    ot_clk_freeze_assert eco2_drt
    set drvs [drt::detailed_route_num_drvs]
    ot_eco2_pad end
    say "DRT violations $drvs"
    # opens: every ripped net with 2+ terminals has a wire again; kept nets keep theirs (DRC iterations may re-route a
    # kept net near a marker: counted, not an error)
    set open {}
    foreach n $rip { if {[llength [$n getITerms]] + [llength [$n getBTerms]] >= 2 && ([$n getWire] eq "NULL" || [$n getWire] eq "")} { lappend open [$n getName] } }
    set kept_lost 0; set kept_changed 0
    dict for {nm sig} $keep_sig {
      set w [[[ord::get_db_block] findNet $nm] getWire]
      if {$w eq "NULL" || $w eq ""} { incr kept_lost } elseif {[list [$w length] [$w count]] ne $sig} { incr kept_changed }
    }
    say "route check: [llength $open] open ripped nets, kept nets lost wire $kept_lost, re-routed by DRC repair $kept_changed"
    if {[llength $open] || $kept_lost} { error "OT_ECO2 unrouted nets after DRT: [llength $open] ripped (first [lindex $open 0]), $kept_lost kept" }
    set ::eco2_ant [check_antennas -report_file $out/eco2_antennas.log]
    say "antenna violating nets $::eco2_ant"
  }
  if {!$routed || ![llength $rip]} { if {$::round > 1} { say "round $::round: no change" }; break }
  if {$drvs || $::eco2_ant} { say "round $::round: route not clean ($drvs DRC, $::eco2_ant antenna nets): no re-extraction"; break }
  if {$rcx eq ""} { say "no RCX rules (OT_ECO2_RCX_RULES): no in-session re-extraction; the sign-off re-times"; break }
  # the routed DB is written BEFORE the RCX: extract_parasitics re-orders every dbWire of the design (KV kv3_sys_SD_v1
  # rcx4: clk_freeze_check saw all 1497 clock wires changed with 0 kept nets re-routed); the finish extracts its own
  ot_eco2_seam_clear
  ot_eco2_seam_tip
  ot_eco2_pg
  write_db $out/5_2_route.odb
  set ::db_written $::round
  # RCX of the routed DB (ORFS final_report form), then both scenes re-timed on it
  if {![info exists ::rcx_corner]} { define_process_corner -ext_model_index 0 X; set ::rcx_corner 1 }
  extract_parasitics -ext_model_file $rcx
  write_spef $out/eco2_rcx.spef
  foreach sc $::corners { read_spef -corner $sc $out/eco2_rcx.spef }
  set ::env(OT_ECO2_SPEF) $out/eco2_rcx.spef
  set rm [measure "routed$::round"]
  lappend ::routed_measures $rm
  if {[gate_worse $rm $base] && $::round < $rounds} { say "round $::round: extracted timing worse than the base on a failing gate: next round repairs on the extracted RC"; continue }
  if {[gate_worse $rm $base]} {
    error "OT_ECO2 REJECTED round $::round: re-extracted timing (TT [dict get $rm tt_setup] / FF [dict get $rm ff_hold]) worse than the base (TT [dict get $base tt_setup] / FF [dict get $base ff_hold]) on a failing gate: no finish"
  }
  # on extracted RC the sign-off gates are the target (the repair margins cover estimate error only)
  if {("setup" ni $::gates || [dict get $rm tt_setup] >= $::tgt_s) && ("hold" ni $::gates || [dict get $rm ff_hold] >= 0)} { set done_phase "routed$::round"; break }
}
if {[llength $::routed_measures] && [gate_worse [lindex $::routed_measures end] $base]} {
  set rm [lindex $::routed_measures end]
  error "OT_ECO2 REJECTED: re-extracted timing (TT [dict get $rm tt_setup] / FF [dict get $rm ff_hold]) worse than the base (TT [dict get $base tt_setup] / FF [dict get $base ff_hold]) on a failing gate: no finish"
}
# a session that routed and re-extracted wrote its DB before the RCX (above); otherwise (no route / no RCX) write it now
ot_eco2_seam_clear
ot_eco2_pg
if {![info exists ::db_written] || $::db_written != $::last_routed_round} {
  if {$::last_routed_round > 0} { ot_eco2_seam_tip }
  write_db $out/5_2_route.odb
}
ot_eco_write_changes $out/eco_changes.jsonl $changes [dict create seed $::env(OT_ECO2_ODB) phases $phases]
set fh [open $out/eco2_result.json w]
set ms [lmap m $::measures {format "{\"tag\":\"%s\",\"tt_setup\":%s,\"tt_tns\":%s,\"ff_hold\":%s,\"t\":%s}" [dict get $m tag] [dict get $m tt_setup] [dict get $m tt_tns] [dict get $m ff_hold] [dict get $m t]}]
puts $fh "{\"schema\":\"opentallas.eco2.v1\",\"met_after\":\"$done_phase\",\"routed\":$routed,\"constraints\":\"$::so_form\",\"correlation\":\"$corr\",\"measures\":\[[join $ms ,]\],\"changes\":{[join [lmap {k v} $cnt {format "\"%s\":%s" $k $v}] ,]},\"drvs\":[expr {$routed ? $drvs : 0}],\"antenna_nets\":[expr {$routed ? $::eco2_ant : 0}],\"kept_rerouted\":[expr {$routed ? $kept_changed : 0}],\"rerouted_nets\":$::rerouted_total,\"rounds\":[llength $::routed_measures],\"wall_s\":[expr {[clock seconds]-$::t0}]}"
close $fh
say "done"
