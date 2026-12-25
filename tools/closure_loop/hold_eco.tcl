# CLOSURE-LOOP post-detailed-route FF hold ECO, ONE PASS (hold_eco.sh runs up to OT_PASSES of these, each followed by
# the sign-off corner_sta, and keeps the best result).  Adapted from the hub recipe
# physical/hbm_accel_die_views/common/post_route_hold_eco.tcl.
#
# Rev 2 (2026-10-07, systemic "ECO buffers destroy setup" class, 9 blocks):
#  * CONSTRAINTS = SIGN-OFF.  The session reads the corners' EFFECTIVE sign-off SDCs (hold_eco_corner.tcl: each built
#    in its own single-corner session exactly as corner_sta.py builds it, then write_sdc).  OT_SESSION=two: one
#    two-corner session on the SS/FF merge (hold_eco_sdc.py), used only when it reproduces sign-off (SS max and FF min
#    worst slack within 0.5 ps of the corner sessions).  Otherwise OT_SESSION=ff: an FF-only session on the FF file,
#    and setup is protected from the SS session's data (OT_SS_SLACK: SS setup slack per endpoint; OT_SS_CRIT: nets on
#    SS paths under the guard, dont_touch here).  Before rev 2 corner-conditional post-SDCs (vclk_corner_true.sdc)
#    were read once into a two-corner session: idxq_b1 saw SS vclk setup -414.69 where sign-off read +107.23, the
#    setup guard was void and 14,557 buffers took SS to -275.
#  * ENDPOINT FILTER (hold_eco_window.tcl): only endpoints with SS setup slack > r x deficit + OT_SETUP_FILTER (40) are
#    repaired, r = OT_SS_FF_RATIO (2.4: a ps of FF hold delay costs ~2.4 ps at SS; with r = 1 the FF-only session on
#    idxq_b1 took SS +107 -> -142).  Endpoints that cannot reach accept_ff with SS >= accept_ss are INFEASIBLE.
#  * HOLD TARGET 15 (OT_HOLD_MARGIN; was 22): the acceptance line, not 7 ps over it (hold_eco.sh re-passes residue).
#  * DELAY CELLS: HB1-4xp67 (ASAP7 hold buffers) are allowed for the repair (OT_HOLD_CELLS=1): one delay cell at the
#    capture pin replaces a chain of BUFx2 on the net.
#  * RESISTANCE-AWARE RE-ROUTE (OT_RES_AWARE=1), as the ORFS route's GRT: rev 1's plain re-route of all 47k nets put
#    ctrl_pc's worst SS path (k_rdy -> k_wdata[107]/D) on slower wires although no ECO cell sat on it: -77 ps
#    (data +97: _30517_ 44.5 -> 76.8 ps, place5356 58.5 -> 113.9 ps; clock +20).
#  * ITERATION: hold_eco.sh re-signs after each pass and runs a 2nd pass from the 1st pass's route.
# env: OT_DB, OT_SDC (effective / merged SDC), OT_SESSION (two|ff), OT_OUT, OT_MACROS, OT_HOLD_MARGIN (15),
#      OT_SETUP_MARGIN (40), OT_SETUP_FILTER (40), OT_ACCEPT_SS (15), OT_ACCEPT_FF (15), OT_HOLD_CELLS (1),
#      OT_RES_AWARE (1), OT_KEEP_CLOCK (0), OT_SS_SLACK, OT_SS_CRIT (ff session),
#      OT_SETUP_FIX (0; 1: a two-corner pass that starts under accept_ss + 10 first resizes setup -- segfaulted once in
#      repair_timing -setup on capt_x, so off by default), OT_GUIDES (1: keep the route's GRT guides, see below),
#      OT_WINDOW_ONLY (1: report the endpoint windows and stop), OT_THREADS (8), OT_MAX_BUF_PCT (30), OT_MINL/OT_MAXL (M2/M7), OT_MINCLKL (M4), OT_CL (helper dir)
set P /OpenROAD-flow-scripts/flow/platforms/asap7
proc ot_libc {c} {   ;# OWNER OPTION B: the setup scene ("ss") reads OT_SETUP_LIB (SS default, TT under option B)
  if {$c eq "ss" && [info exists ::env(OT_SETUP_LIB)] && $::env(OT_SETUP_LIB) ne ""} { return [string toupper $::env(OT_SETUP_LIB)] }
  return [string toupper $c]
}
proc envd {n d} { expr {[info exists ::env($n)] && $::env($n) ne "" ? $::env($n) : $d} }
# OT_PG_STRICT_LOADER_BEGIN
# Opt-in source prototype. Frozen/copied ECO scripts must set OT_PG_HELPER
# explicitly unless this script retains its repository-relative location.
if {[envd OT_PG_STRICT 0] eq "1"} {
  set ot_pg_helper [envd OT_PG_HELPER [file join [file dirname [info script]] .. .. physical common_flow native_pg_binding.tcl]]
  if {![file isfile $ot_pg_helper]} { error "OT_PG_HELPER_MISSING: $ot_pg_helper" }
  source $ot_pg_helper
  foreach ot_pg_api {ot_pg_prepare ot_pg_assert_all_native} {
    if {![llength [info commands $ot_pg_api]]} { error "OT_PG_HELPER_API_MISSING: $ot_pg_api" }
  }
}
# OT_PG_STRICT_LOADER_END
# read_db replaces LEF libraries with the ODB's inventory. Add any declared
# new VT AFTER read_db, as vtswap_eco.tcl does, before swapping a master.
proc ot_load_extra_vt_lefs {} {
  foreach vt [envd OT_VT RVT] {
    if {$vt eq "RVT"} continue
    set tag [string map {SLVT SL LVT L} $vt]
    if {[[ord::get_db] findMaster BUFx2_ASAP7_75t_$tag] eq "NULL"} {
      read_lef -library $::P/lef/asap7sc7p5t_28_${tag}_1x_220121a.lef
    }
  }
}
proc ot_vt_libs {C} {
  set r {}
  foreach vt [envd OT_VT RVT] {
    lappend r asap7sc7p5t_AO_${vt}_${C}_nldm_211120.lib.gz asap7sc7p5t_INVBUF_${vt}_${C}_nldm_220122.lib.gz \
      asap7sc7p5t_OA_${vt}_${C}_nldm_211120.lib.gz asap7sc7p5t_SEQ_${vt}_${C}_nldm_220123.lib \
      asap7sc7p5t_SIMPLE_${vt}_${C}_nldm_211120.lib.gz
  }
  return $r
}
set hm [envd OT_HOLD_MARGIN 21]; set sm [envd OT_SETUP_MARGIN 40]; set filt [envd OT_SETUP_FILTER 40]
set acc_ss [envd OT_ACCEPT_SS 15]; set acc_ff [envd OT_ACCEPT_FF 15]
set session [envd OT_SESSION two]
set_thread_count [envd OT_THREADS 8]
read_lef $P/lef/asap7_tech_1x_201209.lef
read_lef $P/lef/asap7sc7p5t_28_R_1x_220121a.lef
# MULTI-VT: OT_VT (hold_eco.sh, from the odb) adds the LVT/SLVT LEFs and libraries; default RVT only
foreach vt [envd OT_VT RVT] { if {$vt ne "RVT"} { read_lef $P/lef/asap7sc7p5t_28_[string map {VT ""} $vt]_1x_220121a.lef } }
foreach m [envd OT_MACROS ""] { read_lef $m/[file tail $m].lef }
set corners [expr {$session in {two mm} ? {ss ff} : {ff}}]
if {$session eq "mm"} {
  # REV 3 MULTI-MODE session (default): scene ss = mode ss (the SS effective sign-off SDC, hold false-pathed) on SS libs,
  # scene ff = mode ff (the FF effective SDC, setup false-pathed) on FF libs.  Every check is timed exactly as sign-off
  # times it, so repair_timing's own -setup_margin guard sees real SS setup when it places each hold cell.  (FF-only
  # session: dshead-ctl-r6 gained 27 ps FF hold on commit_warm with 6 HB4 cells and lost 423 ps SS setup, +87.9 ->
  # -335.7; the same repair in this session ends SS +41.9 / FF +21.0.)
  foreach c $corners {
    set C [ot_libc $c]; set L($c) {}
    foreach l [ot_vt_libs $C] { read_liberty $P/lib/NLDM/$l; lappend L($c) $P/lib/NLDM/$l }
    foreach m [envd OT_MACROS ""] { read_liberty $m/[file tail $m]_[string tolower [ot_libc $c]].lib; lappend L($c) $m/[file tail $m]_[string tolower [ot_libc $c]].lib }
  }
  read_db $::env(OT_DB)
  ot_load_extra_vt_lefs
  read_sdc -mode ss $::env(OT_SDC_SS)
  read_sdc -mode ff $::env(OT_SDC_FF)
  define_scene ss -mode ss -liberty $L(ss)
  define_scene ff -mode ff -liberty $L(ff)
  # port loads / drivers / input slews read before the scenes exist do not reach them (ctl r6 o_we[3]: output buffer
  # 13.4 ps unloaded vs 18.4 ps at sign-off, FF hold -65.95 vs -60.14): re-apply them per mode after define_scene
  foreach m {ss ff} f [list $::env(OT_SDC_SS) $::env(OT_SDC_FF)] {
    set envf $::env(OT_OUT)/env_$m.sdc
    set fi [open $f]; set fo [open $envf w]
    foreach l [split [read $fi] "\n"] { if {[regexp {^(set_load|set_driving_cell|set_input_transition)\M} $l]} { puts $fo $l } }
    close $fi; close $fo
    set_mode $m
    source $envf
  }
} else {
define_corners {*}$corners
foreach c $corners {
  set C [ot_libc $c]
  foreach l [ot_vt_libs $C] { read_liberty -corner $c $P/lib/NLDM/$l }
  foreach m [envd OT_MACROS ""] { read_liberty -corner $c $m/[file tail $m]_[string tolower [ot_libc $c]].lib }
}
read_db $::env(OT_DB)
ot_load_extra_vt_lefs
read_sdc $::env(OT_SDC)
}
# no set_propagated_clock here: the effective SDC carries each clock's sign-off propagation state (write_sdc)
source $P/setRC.tcl
set_dont_use {*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*}
# rev 3: only the SMALL hold cells HB1/HB2 (HB3/HB4 add ~70-110 ps at SS each; ctl r6 stacked six HB4 for 27 ps of FF)
if {[envd OT_HOLD_CELLS 1]} { unset_dont_use [get_lib_cells {*/HB1xp67_ASAP7_75t_R */HB2xp67_ASAP7_75t_R}] }
catch {remove_fillers}
source [envd OT_CL /cl]/hold_eco_window.tcl
proc rep {tag} {
  puts "OT_ECO $tag session $::session"
  report_worst_slack -max -digits 2
  report_worst_slack -min -digits 2
  catch {report_checks -path_delay min -scenes ff -format slack_only -digits 2}
  if {$::session in {two mm}} { catch {report_checks -path_delay max -scenes ss -format slack_only -digits 2} }
}
proc ws {check scene} {
  # worst over every path group (find_timing_paths returns one path per group)
  set w 1e6
  foreach p [find_timing_paths -path_delay $check -scenes $scene -group_path_count 1] { set w [expr {min($w, [get_property $p slack])}] }
  return $w
}
set lo [envd OT_MINL M2]; set hi [envd OT_MAXL M7]
set_global_routing_layer_adjustment $lo-$hi 0.25
set_routing_layers -clock [envd OT_MINCLKL M4]-$hi
set_routing_layers -signal $lo-$hi
# parasitics of the route: the SAME SPEF the sign-off / corner sessions read (OT_PRE_SPEF, rev 3), so the session's
# worst slacks reproduce sign-off exactly (a fresh RCX of 5_2_route.odb read FF -65.95 against sign-off -60.14 on
# dshead-ctl-r6); fresh RCX only when no SPEF is given
if {[file exists [envd OT_PRE_SPEF ""]]} {
  foreach c $corners { read_spef -corner $c $::env(OT_PRE_SPEF) }
} else {
  extract_parasitics -ext_model_file $P/rcx_patterns.rules
  write_spef $::env(OT_OUT)/pre_eco.spef
  foreach c $corners { read_spef -corner $c $::env(OT_OUT)/pre_eco.spef }
}
rep pre
set ff0 [ws min ff]; set ss0 [expr {$session in {two mm} ? [ws max ss] : "n/a"}]
puts "OT_ECO pre_ws ss $ss0 ff $ff0"
if {$session in {two mm} && [envd OT_EXPECT_SS ""] ne ""} {
  # the two-corner session is exact only if its worst setup over BOTH corners is the SS sign-off and its worst hold over
  # both corners the FF sign-off (otherwise repair_timing also chases SS hold / guards FF setup)
  set amax [expr {[sta::worst_slack_cmd max] * 1e12}]; set amin [expr {[sta::worst_slack_cmd min] * 1e12}]
  if {abs($amax - $::env(OT_EXPECT_SS)) > 1.0 || abs($amin - $::env(OT_EXPECT_FF)) > 1.0} {
    puts [format "OT_ECO session_mismatch: two-corner worst setup %.2f / hold %.2f vs sign-off SS %s / FF %s -> FF-only session" \
      $amax $amin $::env(OT_EXPECT_SS) $::env(OT_EXPECT_FF)]
    exit
  }
}

# ---- setup protection data
if {$session eq "ff"} {
  # SS setup slack per endpoint (written by the SS corner session): the window filter reads it instead of slack_max
  set ::ot_ss_slack [dict create]
  if {[file exists [envd OT_SS_SLACK ""]]} {
    set f [open $::env(OT_SS_SLACK)]; while {[gets $f ln] >= 0} { if {[llength $ln] == 2} { dict set ::ot_ss_slack {*}$ln } }; close $f
  }
  set ncrit 0
  if {[file exists [envd OT_SS_CRIT ""]]} {
    set f [open $::env(OT_SS_CRIT)]
    while {[gets $f n] >= 0} { set nn [get_nets -quiet $n]; if {[llength $nn]} { set_dont_touch $nn; incr ncrit } }
    close $f
  }
  puts "OT_ECO ff session: [dict size $::ot_ss_slack] SS endpoint slacks, $ncrit SS-critical nets dont_touch"
}

# ---- optional setup recovery first (a pass that starts under the acceptance line + 10)
set n0 [llength [get_cells *]]
if {$session eq "two" && [envd OT_SETUP_FIX 0] && $ss0 < $acc_ss + 10} {
  puts "OT_ECO setup_fix: SS $ss0 < [expr {$acc_ss + 10}]: resize / swap only"
  catch {repair_timing -setup -setup_margin [expr {$acc_ss + 10}] -skip_buffering -skip_gate_cloning -verbose} err
}

# ---- endpoint filter: repair only endpoints whose setup can absorb the deficit + filt
# window: endpoints under the repair target (post-route goal + allowance, from hold_eco.sh)
set ::ot_ss_ff_ratio [envd OT_SS_FF_RATIO 2.4]
set win [ot_window $hm $filt $acc_ss pre $acc_ff]
if {[envd OT_WINDOW_ONLY 0]} { puts "OT_ECO window_only"; exit }
set nx 0
foreach k {tight infeasible nodata} { foreach ep [dict get $win $k] { set_false_path -hold -to $ep; incr nx } }
puts "OT_ECO filter: [llength [dict get $win fixable]] endpoints repaired, $nx excluded (tight/infeasible stay as they are)"

# ---- snapshot, repair, legalise
set block [ord::get_db_block]
set ot_gate_existing [lmap i [[ord::get_db_block] getInsts] {$i getName}]
# GUIDE-PRESERVING re-route (OT_GUIDES=1, default): the routed db still holds the route's GRT guides (grt::have_routes).
# Incremental GRT around the repair re-guides only the nets the ECO touches; every wire is then stripped and DRT routes
# from scratch on the ORIGINAL guides for all untouched nets.  Measured on ctrl_pc 3f0455126 with NO ECO cell at all:
# strip + fresh GRT + DRT alone took SS +70.18 -> +5.98 and FF -4.20 -> -2.06, i.e. the whole "ECO kills setup" loss
# was the fresh global route, not the hold buffers.  (Keeping untouched WIRES instead fails in DRT: 1,300-2,800
# 'pin not visited' + checkConnectivity on untouched nets; keeping clock wires fails checkConnectivity.)
# FACE-PIN KEEPOUT (hold_eco.sh OT_ECO_PK=1, el1011-ds-misc 2026-10-12): re-apply the route's face-pin keepout, ABOVE ONLY,
# for this pass's GRT/DRT (stn_pin_keepout.tcl is a toggle: the first source adds the obstructions, the second removes
# exactly those), so the ECO re-route keeps the layer above every face pin clear as the route did (child_lint (f)).
set ot_pk_stn /src/physical/hbm_accel_die_views/stations/bench/stn_pin_keepout.tcl
# Sourced inside a proc: the hook's scratch variables (a b c d f k l x0 ...) stay local and cannot clobber this session's.
proc ot_pk_toggle {} { source $::ot_pk_stn }
set ot_eco_pk [expr {[envd OT_ECO_PK 0] && [file exists $ot_pk_stn]}]
if {$ot_eco_pk} { puts "OT_ECO face-pin keepout: add (above only [envd OT_PK_ABOVE_ONLY 0])"; ot_pk_toggle }
# S81-LEAF-OVF F5: DIE PAD KEEPOUT.  A block routed with the plan key pad_keepout (block property OT_PAD_KEEPOUT_ROUTE, set by
# pad_keepout.tcl) lost its M8 / M9 pad obstructions before 5_2_route.odb was written: lay them again for this pass's GRT / DRT and
# remove them before 6_final.odb (ot_pad_eco_begin / _end; OT_PAD_ECO=0 opts out).  Any other block: no-op.
foreach c [list [envd OT_PAD_KEEPOUT_TCL ""] /src/tools/die_plan/pad_keepout.tcl /work/pad_keepout.tcl] {
  if {$c ne "" && [file exists $c]} { unset -nocomplain ::ot_pad_keepout_version; source $c
    if {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2} break }   ;# review-177 M1: an older copy -> next candidate
}
# review-177 M1: a pad_keepout.tcl counts only at ::ot_pad_keepout_version >= 2 (its ot_pad_eco_end drops tagged leftovers); an older copy
# (a kit's /work copy from #168: begin / end without the drop) is treated like a missing file, so the fallback below decides.
proc ot_pad_eco_file_ok {} {
  expr {[info exists ::ot_pad_keepout_version] && $::ot_pad_keepout_version >= 2 && [llength [info procs ot_pad_eco_begin]] && [llength [info procs ot_pad_eco_end]]}
}
# S81-LEAF-OVF N3 (same proc in hold_eco.tcl, eco2_session.tcl, eco_drt_guard.tcl, eco_reroute.tcl): no pad_keepout.tcl reachable.
# FAIL CLOSED: a block that wants the keepout (OT_PAD_KEEPOUT_ROUTE) or already holds tagged keepouts is refused at begin, before
# anything is routed or written.  OT_PAD_ECO=0 re-routes without it and removes the tagged leftovers by property (pure OpenDB), so no
# output carries them; at end any tagged leftover is removed the same way.  A block with neither: nothing happens.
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
if {[ot_pad_eco_file_ok]} { ot_pad_eco_begin hold_eco } else { ot_pad_eco_nofile begin hold_eco }
# LAYER-CAP LEAK REFUSAL (s81su qnq/qbe v2, hrow5_cbe/cbw r5c, 2026-10-13): a route whose kit predates dc5594311 detail-
# routed on the layer ABOVE its cap (GRT top shadow not restored: 281 / 401 / 350 M6 segments under an M5 cap).  The ECO's
# GRT has only $lo-$hi, so the first incremental update that removed such a wire indexed a per-layer vector out of range
# and OpenROAD aborted inside repair_timing (grt::GlobalRouter::removeWireUsage, "hold ECO MISS: no result (rc=9)", three
# times per job).  Such a route already violates its layer cap (child_lint (c) at collect): no ECO can close it; say so.
set ot_hi_lvl [[[ord::get_db_tech] findLayer $hi] getRoutingLevel]
set ot_leak [dict create]
foreach nt [$block getNets] {
  if {[$nt getSigType] in {POWER GROUND}} continue
  set w [$nt getWire]; if {$w eq "NULL"} continue
  # count wire SEGMENTS only (a point that follows a point on the same path): a via up to a granted pin on the layer
  # above the cap is not a leak and GRT does not index it
  set dec [odb::dbWireDecoder]; $dec begin $w
  set prev 0
  while {[set op [$dec next]] != $odb::dbWireDecoder_END_DECODE} {
    if {$op == $odb::dbWireDecoder_POINT || $op == $odb::dbWireDecoder_POINT_EXT} {
      if {$prev} { set tl [$dec getLayer]; if {[$tl getRoutingLevel] > $ot_hi_lvl} { dict incr ot_leak [$tl getName] } }
      set prev 1
    } else { set prev 0 }
  }
}
if {[dict size $ot_leak]} {
  puts "OT_ECO layer_cap_leak $ot_leak above $hi: the route detail-routed above its layer cap (kit older than dc5594311?)"
  error "OT_ECO refused: routed signal wire above the route's max routing layer $hi ($ot_leak); regenerate the kit and re-route"
}
# MACRO-EDGE VIA GUARD (hold_eco.sh OT_ECO_MEG=1 when the route's hooks carried physical/common_flow/
# macro_edge_via_guard.tcl): re-apply it for this pass's GRT/DRT, as the face-pin keepout above -- the ECO strips and
# re-routes nets next to the macro edges, and without the guard its DRT bridges M4 through the macro obstruction again
# (swe_sp8 ECO pass 1 came back with DRC 3 from a DRC-0 route).
set ot_meg_tcl /src/physical/common_flow/macro_edge_via_guard.tcl
if {![file exists $ot_meg_tcl]} { set ot_meg_tcl [envd OT_CL /cl]/macro_edge_via_guard.tcl }
proc ot_meg_apply {mode} { set ::env(OT_MEG_LAYER) $::hi; set ::env(OT_MEG_MODE) $mode; source $::ot_meg_tcl }
set ot_eco_meg [envd OT_ECO_MEG 0]
if {$ot_eco_meg && ![file exists $ot_meg_tcl]} { error "OT_ECO macro-edge guard requested but $ot_meg_tcl is missing" }
if {$ot_eco_meg} { puts "OT_ECO macro-edge via guard: add"; ot_meg_apply add }
# The route removes its temporary M6 interior obstruction before writing ODB.
# Reinstate it for every ECO reroute and remove explicitly before export.
set ot_m6_stub [envd OT_ECO_M6_STUB_UM ""]
set ot_m6_hook [envd OT_CL /cl]/m6_pin_access.tcl
proc ot_m6_apply {mode} {
  set ::ot_m6_stub_um $::ot_m6_stub
  set ::ot_m6_pin_access_mode $mode
  source $::ot_m6_hook
}
if {$ot_m6_stub ne ""} {
  if {$hi ne "M6" || ![file exists $ot_m6_hook]} {error "OT_ECO M6 stub policy cannot be applied"}
  ot_m6_apply add
}
set guides [expr {[envd OT_GUIDES 1] && [grt::have_routes]}]
set allow_fresh [envd OT_ALLOW_FRESH_GRT 0]
puts "OT_ECO route guides from the db: $guides"
set snap [dict create]
foreach i [$block getInsts] { dict set snap [$i getName] [list {*}[$i getLocation] [$i getOrient] [[$i getMaster] getName]] }
# Source-pinned opt-in for diagnosed input overpadding. It changes
# physical buffers, not constraints or RTL stages. Normal repair follows; the
# resulting netlist must be rerouted/extracted and judged by unchanged signoff.
set ot_native [envd OT_ECO_NATIVE_NORMALIZE ""]
if {$ot_native ne ""} {
  set ot_native_block [envd OT_ECO_NATIVE_NORMALIZE_BLOCK qkd_ectl_a_tp8_epoch_direct]
  if {$ot_native_block ni {qkd_ectl_a_tp8_epoch_direct hfd_ep_static} || [$block getName] ne $ot_native_block} {
    error "native normalization block mismatch or unsupported block"
  }
  if {![file isfile $ot_native]} {error "native normalization source missing"}
  set ot_native_sha [envd OT_ECO_NATIVE_NORMALIZE_SHA256 ""]
  if {![regexp {^[0-9a-f]{64}$} $ot_native_sha] || [lindex [exec sha256sum $ot_native] 0] ne $ot_native_sha} {
    error "native normalization source hash mismatch"
  }
  # Reconnected sinks keep their instance location/master, so the dirty census
  # below would miss their nets: kept or frozen wires would be stale topology.
  if {[envd OT_KEEP_UNTOUCHED 0] || [envd OT_FREEZE_MACRO_NETS 0]} {
    error "native normalization rejects OT_KEEP_UNTOUCHED/OT_FREEZE_MACRO_NETS (full strip required; OT_KEEP_CLOCK allowed)"
  }
  # Default: apply the plan INSIDE the incremental GRT session of the original guides (as the resizer's own buffer
  # removal does), so only the changed nets re-route and the routed clock tree / untouched guides stand. Measured
  # 2026-10-15 (ECTL A r1): a fresh GRT of the whole tile re-routed the clock tree to reg2reg TT -106 / FF -297 ps,
  # and fresh GRT + KEEPCLK left kept clock wires without guides (DRT-0206 on 596 terms). OT_NATIVE_FRESH_GRT=1 keeps
  # the explicit fresh-route variant (requires OT_ALLOW_FRESH_GRT=1).
  if {[envd OT_NATIVE_FRESH_GRT 0]} {
    if {![envd OT_ALLOW_FRESH_GRT 0]} { error "native normalization fresh variant requires OT_ALLOW_FRESH_GRT=1" }
    set guides 0
  } elseif {!$guides} {
    error "native normalization (incremental) needs the original route guides in the db"
  }
}
if {$guides} {
  puts "OT_ECO route_strategy incremental_original_guides"
  global_route -start_incremental
} elseif {$allow_fresh} {
  set native_reason [expr {$ot_native ne "" ? "native_topology_normalization" : "missing_original_guides"}]
  puts "OT_ECO route_strategy fresh_global reason $native_reason explicit_opt_in 1"
} else {
  error "OT_ECO original guides unavailable; fresh GRT requires OT_ALLOW_FRESH_GRT=1"
}
if {$ot_native ne ""} {
  source $ot_native
  puts "OT_ECO native normalization applied ([expr {$guides ? {incremental, original guides} : {fresh GRT}}]); canonical route/signoff still required"
}

if {[llength [dict get $win fixable]]} {
  if {[catch {repair_timing -hold -hold_margin $hm -setup_margin $sm -max_buffer_percent [envd OT_MAX_BUF_PCT 30] -verbose} err]} {
    # the buffer cap (RSZ-0060) keeps what was inserted: continue and let the sign-off judge it (hfd_stn_r38 pass 2 died
    # here at target +35); any other repair error stays fatal
    if {![string match {*RSZ-0060*} $err]} { error "OT_ECO repair_timing failed: $err" }
    puts "OT_ECO repair_timing hit the buffer cap (RSZ-0060): continuing with the cells inserted"
  }
}
# rev 3 SETUP GUARD (a): every SS path that now sits under the setup margin loses the ECO cells on it (they are removed
# with remove_buffers); its hold endpoint stays as it was and the verdict reports it.  Needs SS timing: mm/two only.
if {$session in {two mm} && [envd OT_SETUP_GUARD 1]} {
  set newc [dict create]
  foreach i [$block getInsts] { if {![dict exists $snap [$i getName]]} { dict set newc [$i getName] 1 } }
  set undo [dict create]
  set guard_paths [find_timing_paths -path_delay max -scenes ss -slack_max $sm -group_path_count 100000 -endpoint_path_count 1]
  set rows {}
  foreach pe $guard_paths { if {![catch {set pts [get_property $pe points]}]} { lappend rows $pts } }
  foreach pts $rows {
    foreach pt $pts {
      if {[catch {set pin [get_property $pt pin]}] || $pin eq "NULL"} continue
      if {[catch {set inst [get_full_name [get_cells -of_objects $pin]]}]} continue
      if {[dict exists $newc $inst]} { dict set undo $inst 1 }
    }
  }
  if {[dict size $undo]} {
    # close the incremental GRT round that saw the repair (its new nets get guides), then remove the guarded cells in a
    # second round: remove_buffers inside the first round dropped nets GRT had not registered (router dv12 pass 2:
    # GRT-0127 'net_id for db_net not found')
    if {$guides} {
      global_route -end_incremental -allow_congestion {*}[expr {[envd OT_RES_AWARE 1] ? "-resistance_aware" : ""}]
      global_route -start_incremental
    }
    # names as SEPARATE arguments: one list argument is taken as a single unknown name, and remove_buffers with no valid
    # instance removes EVERY buffer of the design (measured: 49,885 -> 32,195 cells; router dv12 pass 2)
    set n_before [llength [get_cells *]]
    remove_buffers {*}[dict keys $undo]
    if {$n_before - [llength [get_cells *]] > [dict size $undo]} {
      error "OT_ECO setup_guard removed [expr {$n_before - [llength [get_cells *]]}] cells for [dict size $undo] requested"
    }
    puts "OT_ECO setup_guard removed [dict size $undo] ECO cells on [llength $rows] SS paths under $sm ps"
  } else { puts "OT_ECO setup_guard: no ECO cell on an SS path under $sm ps" }
  puts "OT_ECO after_guard ss [ws max ss] ff [ws min ff]"
}
# ---- opt-in DRV repair (OT_REPAIR_DRV=1; default OFF, so the default ECO is unchanged).  mtp-lead 2026-10-09: a route
# whose only misses are FF hold and a few max-slew pins (WFC SOURCE: long rec-SRAM read-data repeater segments and tie
# nets) never reached this ECO, and the ECO had no DRV repair.  Runs inside the same incremental GRT round as the hold
# repair, so the new buffers get guides and are re-routed with the rest; placement-estimated parasitics (the session's
# SPEF predates the repair); the sign-off corner_sta + the job's electrical check judge the result.
if {[envd OT_REPAIR_DRV 0]} {
  estimate_parasitics -placement
  set drv_args [list -slew_margin [envd OT_DRV_SLEW_MARGIN 30] -cap_margin [envd OT_DRV_CAP_MARGIN 20]]
  if {[envd OT_DRV_MAX_WIRE 0] > 0} { lappend drv_args -max_wire_length [envd OT_DRV_MAX_WIRE 0] }
  set nd0 [llength [get_cells *]]
  repair_design -verbose {*}$drv_args
  puts "OT_ECO repair_drv args $drv_args cells_added [expr {[llength [get_cells *]] - $nd0}]"
}
puts "OT_ECO cells_added [expr {[llength [get_cells *]] - $n0}]"
detailed_placement
check_placement -verbose

# ---- re-route: every signal wire stripped and re-routed (OT_KEEP_CLOCK=1 keeps the clock's detailed wires).
# A partial re-route (wires of untouched nets kept) does not work with this DRT: kept wires + fresh or incremental GRT
# guides gave 1,300-2,800 'pin not visited' and checkConnectivity breaks on UNTOUCHED nets (ctrl_pc, 2026-10-07).
# The re-route is RESISTANCE-AWARE like the ORFS route's GRT (global_route -resistance_aware): rev 1 re-routed without
# it, and ctrl_pc's worst SS path (k_rdy -> k_wdata[107]/D, no ECO cell on it) lost 77 ps on new, slower wires.
set ninst 0; set dirty [dict create]
foreach i [$block getInsts] {
  set n [$i getName]
  if {![dict exists $snap $n] || [dict get $snap $n] ne [list {*}[$i getLocation] [$i getOrient] [[$i getMaster] getName]]} {
    incr ninst
    foreach it [$i getITerms] { set nt [$it getNet]; if {$nt ne "NULL"} { dict set dirty [$nt getName] 1 } }
  }
}
# rev 3 MACRO-NET FREEZE (OT_FREEZE_MACRO_NETS=1, OFF by default: on hbm_cmdproc_n with 64 frozen nets DRT finished but
# the session then failed with a corrupted Tcl command name ('filler_plf') -- not safe to enable yet): nets driven by a macro output keep their detailed wires unless the ECO
# touched them (a new / moved / resized cell on the net).  Qwen slab s14 (guide-preserving ECO): the re-route
# re-detoured ROM -> capture-register nets, worst register-D setup +44.55 -> +4.66 while reg2reg stayed +122.  If DRT
# rejects the kept wires, the shell retries from the original route in a fresh process (logged).
set frozen {}
if {[envd OT_KEEP_UNTOUCHED 0]} {
  # NARROW RE-ROUTE (OT_KEEP_UNTOUCHED=1): every signal/clock net the ECO did not touch keeps its detailed wires; only
  # the dirty nets (a new / moved / resized cell on them) are re-routed.  The guide-preserving full re-route still moves
  # untouched critical wires (ctl r6 SS +87.9 route -> +16.0 after a 6-cell repair).
  foreach nt [$block getNets] {
    if {[$nt getSigType] in {POWER GROUND} || [dict exists $dirty [$nt getName]]} continue
    if {[$nt getWire] ne "NULL"} { lappend frozen $nt }
  }
} elseif {[envd OT_FREEZE_MACRO_NETS 0]} {
  foreach i [$block getInsts] {
    if {![[$i getMaster] isBlock]} continue
    foreach it [$i getITerms] {
      if {![$it isOutputSignal]} continue
      set nt [$it getNet]
      if {$nt eq "NULL" || [dict exists $dirty [$nt getName]] || [$nt getSigType] in {POWER GROUND CLOCK}} continue
      lappend frozen $nt
    }
  }
}
set fz [dict create]; foreach nt $frozen { dict set fz [$nt getName] 1 }
set nstrip 0
foreach net [$block getNets] {
  if {[$net getSigType] in {POWER GROUND}} continue
  # KEEPCLK keeps the routed clock tree, except a clock net on a new / moved / resized instance (the repair's DPL can move
  # a clock buffer: its kept wire no longer reaches the pin -> DRT-0206, ECTL A recovery 2026-10-15); those re-route.
  if {[envd OT_KEEP_CLOCK 0] && [$net getSigType] eq "CLOCK" && ![dict exists $dirty [$net getName]]} continue
  if {[dict exists $fz [$net getName]]} continue
  set w [$net getWire]; if {$w ne "NULL"} { odb::dbWire_destroy $w; incr nstrip }
}
puts "OT_ECO reroute: $ninst new/moved/resized instances, $nstrip wires stripped, [dict size $fz] nets frozen"
set ra [expr {[envd OT_RES_AWARE 1] ? "-resistance_aware" : ""}]
# ECO PLACE GATE (tools/die_plan/eco_place_gate.tcl): no route on an illegal placement or on new cells without power/ground.
# Loader: OT_ECO_GATE_TCL, this script's directory, every ancestor of it that has tools/die_plan/eco_place_gate.tcl, /work, /out, cwd.  Fails closed.
if {![llength [info procs ot_eco_place_gate]]} {
  set ot_gw [file normalize [file dirname [info script]]]
  set ot_gc [expr {[info exists ::env(OT_ECO_GATE_TCL)] && $::env(OT_ECO_GATE_TCL) ne "" ? [list $::env(OT_ECO_GATE_TCL)] : {}}]
  lappend ot_gc [file join $ot_gw eco_place_gate.tcl]
  while {1} { lappend ot_gc [file join $ot_gw tools die_plan eco_place_gate.tcl]; set ot_up [file dirname $ot_gw]; if {$ot_up eq $ot_gw} break; set ot_gw $ot_up }
  lappend ot_gc /work/eco_place_gate.tcl /out/eco_place_gate.tcl [file join [pwd] eco_place_gate.tcl]
  foreach g $ot_gc { if {[file exists $g]} { source $g; break } }
  if {![llength [info procs ot_eco_place_gate]]} { puts "ECO PLACE GATE FAIL eco_place_gate.tcl not found (tried: $ot_gc)"; exit 1 }
}
ot_eco_place_gate $ot_gate_existing {hold_eco.tcl}
if {$guides} { global_route -end_incremental -allow_congestion {*}$ra } else { global_route -allow_congestion -congestion_iterations 30 {*}$ra }
# Preserve guides by default because fresh GRT has measured setup-regression
# risk. An explicitly requested fallback is valid if the unchanged final
# timing, DRC, IO and context checks pass; route strategy is not acceptance.
set drt_err [catch {detailed_route -output_drc $::env(OT_OUT)/eco_drc.rpt -verbose 1} err]
if {$drt_err && [dict size $fz]} {
  # a second detailed_route in the same session is not safe (cmdproc_n: the session's Tcl state was corrupted after a
  # DRT re-run, 'filler_plf'): stop here; hold_eco.sh re-runs this pass in a fresh process with the wires stripped
  puts "OT_ECO freeze_rejected by DRT ($err): [dict size $fz] kept nets"
  exit 3
}
if {$drt_err} {
  if {!$guides || !$allow_fresh} { error "OT_ECO detailed_route failed: $err" }
  puts "OT_ECO guide re-route failed ($err): explicitly requested fresh global route"
  puts "OT_ECO route_strategy fresh_global reason rejected_guides explicit_opt_in 1"
  foreach net [$block getNets] {
    if {[$net getSigType] in {POWER GROUND}} continue
    set w [$net getWire]; if {$w ne "NULL"} { odb::dbWire_destroy $w }
  }
  global_route -allow_congestion -congestion_iterations 30 {*}$ra
  detailed_route -output_drc $::env(OT_OUT)/eco_drc.rpt -verbose 1
}
if {$ot_m6_stub ne ""} { ot_m6_apply remove }
if {$ot_eco_pk} { puts "OT_ECO face-pin keepout: remove"; ot_pk_toggle }
if {[llength [info procs ot_pad_eco_file_ok]] && [ot_pad_eco_file_ok]} { ot_pad_eco_end hold_eco } elseif {[llength [info procs ot_pad_eco_nofile]]} { ot_pad_eco_nofile end hold_eco }
if {$ot_eco_meg} { puts "OT_ECO macro-edge via guard: remove"; ot_meg_apply remove }
# MULTI-VT: one filler pair per VT present (OT_VT); RVT-only fillers leave LVTN/SLVTN implant gaps -> DPL-0050
# "No fillers found for LVTN" (dshead-ep-r6-60f5a0a90-tt-lvt hold ECO, drive-2041)
set ot_fill {}
foreach vt [envd OT_VT RVT] { set t [string map {SLVT SL LVT L RVT R} $vt]; lappend ot_fill FILLERxp5_ASAP7_75t_$t FILLER_ASAP7_75t_$t }
filler_placement $ot_fill
check_placement -verbose
# OT_PG_DEFAULT_CONNECT_BEGIN
# KV-HOST2 10-19 (KV-CLOSED-PG-AUDIT): hold/vt ECO cells and re-placed fillers were written with NULL VDD/VSS ITerms
# (cdc_pc 589,522 / cdc_host 957,466 unbound native PG terminals in CLOSED 6_final.odb).  Bind every instance to the
# DB's own global-connect rules before any final artifact, in DEFAULT jobs too; the strict block below still asserts.
if {[envd OT_ECO_GLOBAL_CONNECT 1] eq "1"} {
  if {[catch {global_connect} ot_gc_err]} { error "OT_ECO global_connect failed: $ot_gc_err" }
  puts "OT_ECO global_connect: native PG terminals bound by the DB global-connect rules"
}
# OT_PG_DEFAULT_CONNECT_END
# OT_PG_STRICT_FINAL_BEGIN
# Insertion, master replacement and filler placement invalidate earlier maps.
# The final check visits native MASTER PG terminals, independent of PSM.
if {[envd OT_PG_STRICT 0] eq "1"} {
  global_connect
  set ot_pg_final_block [ord::get_db_block]
  set ot_pg_final_mapping [ot_pg_prepare $ot_pg_final_block]
  ot_pg_assert_all_native $ot_pg_final_block $ot_pg_final_mapping
}
# OT_PG_STRICT_FINAL_END
extract_parasitics -ext_model_file $P/rcx_patterns.rules
write_spef $::env(OT_OUT)/6_final.spef
foreach c $corners { read_spef -corner $c $::env(OT_OUT)/6_final.spef }
rep post
puts "OT_ECO post_ws ss [expr {$session in {two mm} ? [ws max ss] : "n/a"}] ff [ws min ff]"
write_def $::env(OT_OUT)/6_final.def
write_db $::env(OT_OUT)/6_final.odb
write_verilog $::env(OT_OUT)/6_final.v
puts "OT_ECO done"
