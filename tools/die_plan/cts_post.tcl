# GENERATED-COPY of tools/die_plan/cts_post.tcl (POST_CTS hook, FLOW 2026-10-25): in-tap subtrees balanced (subtree_balance.tcl,
# DIE-CORETAP-1119), tap trees balanced to the bound insertion (tap_balance.tcl), then register pairs with no logic between them moved onto one clock leaf
# (leaf_affinity.tcl, F4; OT_LEAF_AFFINITY=0 turns it off).
# ORFS sources POST_CTS inside a procedure. Both helpers define global procs
# whose state must live at global scope too.
set cp_dir [file dirname [file normalize [info script]]]
# LOCKUP-STATION-1130 (OT_HOP_LATCH_LEAF=1): parked hop latches onto their launch flop's leaf, before every balance pass
if {[info exists ::env(OT_HOP_LATCH_LEAF)] && $::env(OT_HOP_LATCH_LEAF) eq "1" && [file exists [file join $cp_dir hop_latch_leaf.tcl]]} {
  uplevel #0 [list source [file join $cp_dir hop_latch_leaf.tcl]]; hop_latch_leaf cts
}
# DIE-CORETAP-1119 (FABLE-CLOSURE lever 1, kit side): in-tap range.  TritonCTS balances each tap tree, then the post-CTS
# clock edits (clk_leaf_repeat.tcl repeaters, repair_clock_nets long-wire buffers) add 1-3 stages on SOME branches only; the
# tap balance pads the whole tap at its root and caps the pad at the LATEST sink (target + window), so the unedited majority
# stays early.  S81 D8i col_h9_r1 pve3f8a86c (4_1_cts, placement RC): 11 of 31 taps over 60 ps in-tap range (clk_t9 165,
# clk_t27 107, clk_t14 100); in 10 of the 11 the sinks behind no post-CTS edit span <= 58 ps (clk_t14: 1,000 sinks in 13 ps,
# 15 repeated sinks 100 ps later), FF hold -120.21 on 3,603 ends.  Fix: the subtree latency balance (subtree_balance.tcl,
# default on in core kits and in the GRT-RC pre-pass) runs here first, on placement RC, per tap port: every subtree early by
# a stage or more is padded at its highest editable node up to that tap's latest register (hard-core subtrees fixed: their
# internal latency is the tap pass's job).  Then the tap balance below moves the now-narrow tap as a whole.
# OT_CTS_STB=0 (config.mk) = off (old behaviour).
if {(![info exists ::env(OT_CTS_STB)] || $::env(OT_CTS_STB) ne "0") && [file exists [file join $cp_dir subtree_balance.tcl]]} {
  set cp_stb_env {}
  foreach {k v} {OT_STB_EST placement OT_STB_BLOCK_SINKS fixed OT_STB_TAG c} {
    dict set cp_stb_env $k [expr {[info exists ::env($k)] ? $::env($k) : "OT_UNSET"}]
    set ::env($k) $v
  }
  uplevel #0 [list source [file join $cp_dir subtree_balance.tcl]]
  # restore, so a later in-process pass (rck_balance.tcl) reads its own settings
  dict for {k v} $cp_stb_env { if {$v eq "OT_UNSET"} { unset ::env($k) } else { set ::env($k) $v } }
}
uplevel #0 [list source [file join $cp_dir tap_balance.tcl]]
if {![info exists ::env(OT_LEAF_AFFINITY)] || $::env(OT_LEAF_AFFINITY) ne "0"} { uplevel #0 [list source [file join $cp_dir leaf_affinity.tcl]] }
if {[info exists ::env(OT_HOP_LATCH_LEAF)] && $::env(OT_HOP_LATCH_LEAF) eq "1" && [llength [info procs hop_latch_leaf]]} { hop_latch_leaf after_leaf_affinity }
# S81 AM half-cycle correction, opt-in and guarded by the baseline affinity checks.
if {[info exists ::env(OT_S81_RCK_AM_COHORT)] && $::env(OT_S81_RCK_AM_COHORT) eq "1"} { uplevel #0 [list source [file join $cp_dir rck_am_cohort.tcl]] }
# Kit-built pad-clock trunk (plan die_trunk host type, pad_clock_trunk.tcl at PRE_CTS): report the trunk-end arrival.
if {[llength [info commands pct_report]]} { pct_report }
# S81 rck depth balance (INV-pair pads, span acceptance), opt-in, after the leaf-repeat hook and the tap balance.
if {[info exists ::env(OT_S81_RCK_BALANCE)] && $::env(OT_S81_RCK_BALANCE) eq "1"} { uplevel #0 [list source [file join $cp_dir rck_balance.tcl]] }
# The GPL placement helper is loaded as a library in this fresh CTS process;
# report every actual root14 tail without moving any post-DPL register.
if {[info exists ::env(OT_SERDES_RM_LOCAL)] && $::env(OT_SERDES_RM_LOCAL) eq "1"} {
 set ::env(OT_SERDES_RM_LOCAL) 0
 uplevel #0 [list source [file join $cp_dir serdes_rm_local.tcl]]
 set ::env(OT_SERDES_RM_LOCAL) 1
 uplevel #0 {ot_rm_local::visibility clk_t14}
}
# KV-Q2-CLK-1115 (opt-in, OT_CTS_TAP_CENTROID=1): branch buffers to the centre of their loads (cts_tap_centroid.tcl)
if {[info exists ::env(OT_CTS_TAP_CENTROID)] && $::env(OT_CTS_TAP_CENTROID) eq "1" && [file exists [file join $cp_dir cts_tap_centroid.tcl]]} { uplevel #0 [list source [file join $cp_dir cts_tap_centroid.tcl]] }
# Optional reset FF/driver pairs must retain the registered405um reach after CTS.
if {[info exists ::env(OT_RESET_PAIR_FIXED)] && $::env(OT_RESET_PAIR_FIXED) eq "1"} {
  uplevel #0 [list source [file join $cp_dir reset_pair_place.tcl]]
  ot_reset_pair_verify_hops [ord::get_db_block] 405
}
# C-FWDCLK-PHASE-BALANCE 11-29 (default on via gen_phys; gen env OT_FWDCLK_BALANCE=0 opts out): early forwarded-clock export branches padded at their port until
# data minus forwarded clock at the export pins is inside the target (fwdclk_balance.tcl), after the tap balance, before PG connect
if {[info exists ::env(OT_FWDCLK_BALANCE)] && $::env(OT_FWDCLK_BALANCE) eq "1"} {
  if {[file exists [file join $cp_dir fwdclk_balance.tcl]]} { uplevel #0 [list source [file join $cp_dir fwdclk_balance.tcl]] } else { puts "OT_FWB WARN: fwdclk_balance.tcl is not in the kit" }
}
# WAVE-FLOW-R2 11-17 (COORD lever 6): per-tap insertion after the tap balance, ADVISORY (OT_TAP_INSERTION lines; never an edit, never a gate)
if {[file exists [file join $cp_dir tap_insertion.tcl]]} { uplevel #0 [list source [file join $cp_dir tap_insertion.tcl]] }
# LATCH-SWAP-0045: resizer latch -> flop swaps of this stage's repair passes go back to latches before PG connect (latch_restore.tcl)
if {[file exists [file join $cp_dir latch_restore.tcl]]} { set ::ot_lr_tag post_cts; uplevel #0 [list source [file join $cp_dir latch_restore.tcl]] }
# S81-SERDES 12-01 (opt-in OT_S81_CHN_CK_PAD=1): delay the u_dec.u_chn macro clock pin until its falling-edge lockups meet
# timing (chn_ck_pad.tcl). After every clock balance pass (nothing re-balances the padded branch), before PG connect.
if {[info exists ::env(OT_S81_CHN_CK_PAD)] && $::env(OT_S81_CHN_CK_PAD) eq "1"} { uplevel #0 [list source [file join $cp_dir chn_ck_pad.tcl]] }
# XTAP2 12-05 (opt-in plan row hard_cores[].clk_pin_delay): delay cell on hard-core clock pins, after the balance passes
if {[info exists ::env(OT_CORE_CK_DELAY)] && $::env(OT_CORE_CK_DELAY) eq "1"} { uplevel #0 [list source [file join $cp_dir core_ck_delay.tcl]] }
# FLOW 2026-10-26 PG: every clock/pad/leaf cell created up to here gets its supplies before 4_1_cts.odb is written
# (global_connect skips dont_touch cells: s8b ot_ms_* spine buffers), then a hard check (OT_PG_OPEN fails CTS).
# TOOL-RESET T2b (COORD 506f8ff, default on with the reset tree): removal repair on the async group after CTS (rst_removal.tcl:
# one HB cell per violating net group, only where recovery has room); the kit ships rst_removal.tcl and OT_RST_REMOVAL = 1
if {[info exists ::env(OT_RST_REMOVAL)] && $::env(OT_RST_REMOVAL) eq "1" && [file exists [file join $cp_dir rst_removal.tcl]]} {
  uplevel #0 [list source [file join $cp_dir rst_removal.tcl]]
}
# PORT-HOLD-PAD 12-25 (opt-in OT_PORT_HOLD_PAD="port port ...", unset = unchanged): single-bit input ports that end at one register get delay cells in front of
# that register's D until the port hold slack is >= OT_PORT_HOLD_MARGIN_PS (default 30); no cell is added that would take its setup slack below
# OT_PORT_HOLD_SETUP_PS (default 100). The cells are legalised here, re-measured, and topped up when legalisation cost margin (3 rounds). This block must
# stay after the clock balance and BEFORE the supply connection and its check below: a cell made later has no VDD/VSS in 4_1_cts.odb.
# OT_PORT_HOLD_PAD_BEFORE_GATE=1 (opt-in, unset = the cells stand at the register as before): the cells stand in front of the first gate where the port path meets
# another path, so a register path through that gate keeps its setup slack; without such a gate they stand at the register.
if {[info exists ::env(OT_PORT_HOLD_PAD)] && $::env(OT_PORT_HOLD_PAD) ne ""} {
  proc ot_php_slack {port mode} {
    set pe [lindex [find_timing_paths -path_delay $mode -from [get_ports $port] -group_path_count 1] 0]
    if {$pe eq ""} { return "" }
    return [list [get_property $pe slack] [get_full_name [get_property $pe endpoint]]]
  }
  # the pins only this port drives: behind it, past one-input cells (buffers, earlier pads), up to the first register or gate with more inputs
  proc ot_php_pins {blk port} {
    set q [list [[$blk findBTerm $port] getNet]]; set pins {}
    while {[llength $q]} {
      set net [lindex $q 0]; set q [lrange $q 1 end]
      foreach it [$net getITerms] {
        if {![$it isInputSignal]} continue
        set in 0; set out {}
        foreach o [[$it getInst] getITerms] { if {[$o isInputSignal]} { incr in } elseif {[$o isOutputSignal] && [$o getNet] ne "NULL"} { lappend out [$o getNet] } }
        if {$in > 1 || ![llength $out]} { lappend pins $it } else { lappend q {*}$out }
      }
    }
    return $pins
  }
  # the one of these pins with the worst hold path
  proc ot_php_pin {blk port} {
    set pins [ot_php_pins $blk $port]; set best ""; set worst 1e30
    if {[llength $pins] == 1} { return [lindex $pins 0] }
    foreach it $pins {
      set n "[[$it getInst] getName]/[[$it getMTerm] getName]"
      set pe [lindex [find_timing_paths -path_delay min -from [get_ports $port] -through [get_pins $n] -group_path_count 1] 0]
      if {$pe ne "" && [get_property $pe slack] < $worst} { set worst [get_property $pe slack]; set best $it }
    }
    return $best
  }
  # add cells to one port; returns the number added, ::ot_php_why($port) says why it stopped
  proc ot_php_port {blk m port mg su} {
    set n 0
    while 1 {
      set s [ot_php_slack $port min]; set x [ot_php_slack $port max]
      if {$s eq ""} { set ::ot_php_why($port) "no timing path from this port"; break }
      if {[lindex $s 0] >= $mg} { set ::ot_php_why($port) ""; break }
      if {$::ot_php_n($port) >= 24} { set ::ot_php_why($port) "24 cells are not enough"; break }
      if {$x ne "" && [lindex $x 0] - 30.0 < $su} { set ::ot_php_why($port) "one more cell would take setup under $su"; break }
      set e [lindex $s 1]; set i [string last / $e]
      set inst [expr {$i > 0 ? [$blk findInst [string range $e 0 [expr {$i - 1}]]] : "NULL"}]
      if {$inst eq "NULL" || [[$inst getMaster] isBlock]} { set ::ot_php_why($port) "path ends at $e, not at a register of this block"; break }
      if {[info exists ::env(OT_PORT_HOLD_PAD_BEFORE_GATE)] && $::env(OT_PORT_HOLD_PAD_BEFORE_GATE) eq "1"} { set it [ot_php_pin $blk $port] } else { set it [$inst findITerm [string range $e [expr {$i + 1}] end]] }
      if {$it eq ""} { set ::ot_php_why($port) "no pin behind this port"; break }
      set inst [$it getInst]
      set old [$it getNet]; set k 0
      while {[$blk findInst "ot_php_${port}_$k"] ne "NULL"} { incr k }
      set b [odb::dbInst_create $blk $m "ot_php_${port}_$k"]; $b setSourceType TIMING
      set nn [odb::dbNet_create $blk "ot_php_n_${port}_$k"]
      lassign [$inst getLocation] px py
      $b setLocation $px $py; $b setPlacementStatus PLACED
      set dt [$old isDoNotTouch]; $old setDoNotTouch 0
      $it disconnect; [$b findITerm A] connect $old; [$b findITerm Y] connect $nn; $it connect $nn
      $old setDoNotTouch $dt
      incr n; incr ::ot_php_n($port)
      estimate_parasitics -placement
    }
    return $n
  }
  proc ot_php_run {} {
    set blk [ord::get_db_block]
    set mg [expr {[info exists ::env(OT_PORT_HOLD_MARGIN_PS)] ? double($::env(OT_PORT_HOLD_MARGIN_PS)) : 30.0}]
    set su [expr {[info exists ::env(OT_PORT_HOLD_SETUP_PS)] ? double($::env(OT_PORT_HOLD_SETUP_PS)) : 100.0}]
    set m [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
    if {$m eq "NULL"} { error "OT_PORT_HOLD_PAD: no HB4 master" }
    set ports {}
    foreach port $::env(OT_PORT_HOLD_PAD) {
      if {[$blk findBTerm $port] eq "NULL"} { puts "OT_PORT_HOLD_PAD $port: no such port"; continue }
      lappend ports $port; set ::ot_php_n($port) 0
    }
    if {![llength $ports]} return
    estimate_parasitics -placement
    foreach port $ports { set ::ot_php_s0($port) [lindex [ot_php_slack $port min] 0] }
    for {set round 0} {$round < 3} {incr round} {
      set new 0
      foreach port $ports { incr new [ot_php_port $blk $m $port $mg $su] }
      if {!$new} break
      detailed_placement; check_placement -verbose; estimate_parasitics -placement
    }
    foreach port $ports {
      set s1 [ot_php_slack $port min]; set s2 [ot_php_slack $port max]
      puts "OT_PORT_HOLD_PAD $port: $::ot_php_n($port) HB4 cells legalised in $round round(s), hold $::ot_php_s0($port) -> [lindex $s1 0] (wanted $mg), setup [lindex $s2 0] at [lindex $s1 1]"
      if {$::ot_php_why($port) ne ""} { puts "OT_PORT_HOLD_PAD WARN $port: $::ot_php_why($port)" }
      if {[lindex $s1 0] ne "" && [lindex $s1 0] < $mg} { puts "OT_PORT_HOLD_PAD WARN $port: hold under $mg" }
      if {[lindex $s2 0] ne "" && [lindex $s2 0] < $su} { puts "OT_PORT_HOLD_PAD WARN $port: setup under $su" }
    }
    foreach port $ports { for {set k 0} {$k < $::ot_php_n($port)} {incr k} { [$blk findInst "ot_php_${port}_$k"] setDoNotTouch 1 } }
  }
  ot_php_run
}
uplevel #0 [list source [file join $cp_dir pg_connect.tcl]]
ot_pg_connect_all cts_post
ot_pg_require_bound cts_post
# FWDCLK-1: stop the kit here when a forwarded clock output lost its driver in CTS (generated per kit by gen_phys).
if {[file exists [file join $cp_dir landing_export_check.tcl]]} { uplevel #0 [list source [file join $cp_dir landing_export_check.tcl]] }
# CLOCK-INPUT-CHECK 12-25: a cell that lost an input in CTS, or a register without a clock, stops the kit here (clock_input_check.tcl)
if {[file exists [file join $cp_dir clock_input_check.tcl]]} {
  uplevel #0 [list source [file join $cp_dir clock_input_check.tcl]]
} else { puts "OT_CLOCK_INPUT WARN: clock_input_check.tcl is not in the kit, lost clock sinks are not checked" }
# CLAND-FCLK-SLEW 12-03 (begin check): any hard-macro forwarded-clock pin over the slew limit stops the kit (OT_CLAND_FCLK_SLEW_FAIL)
if {[file exists [file join $cp_dir cland_fclk_slew.tcl]]} {
  uplevel #0 [list source [file join $cp_dir cland_fclk_slew.tcl]]
  uplevel #0 ot_cfs_check
}
# CLAND-FCLK-SLEW (end check)
# VSN6-B 11-11 S7: loud non-tap cell census against the 400k run cap (cell_census.tcl, ADVISORY)
if {[file exists [file join $cp_dir cell_census.tcl]]} {
  uplevel #0 [list source [file join $cp_dir cell_census.tcl]]; ot_cell_census cts
} else { puts "OT_CELL_CENSUS WARN stage=cts: cell_census.tcl is not in the kit, no recount" }
# CTS-POST-RPT-1 11-19: CTS-stage timing on the post-hook netlist (4_cts_final.rpt is written before this hook)
if {[file exists [file join $cp_dir cts_post_report.tcl]]} { uplevel #0 [list source [file join $cp_dir cts_post_report.tcl]] }
