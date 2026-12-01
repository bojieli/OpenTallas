# S81-SERDES 12-01 (opt-in OT_S81_CHN_CK_PAD=1; sourced last by cts_post.tcl, after every clock balance pass).
# Class: the OT_S81_DCHN_KLOCK falling-edge lockups u_dec.k_*__l_chn__lk launch half a cycle into the u_chn hard macro
# (library setup 310 ps), so they pass only while their clock insertion is not much later than the macro clock pin's. CTS
# balances them into their own placement taps: post-CTS TT -68..-182 ps on the S81 serdes types. u_chn is the only hard
# load that needs a later clock and its pin sits at the end of its own branch, so this step delays only that pin: buffers are
# inserted between the pin and its net until the worst lockup path reaches OT_CHN_PAD_TARGET (-30 ps; legalisation then gains about +20), never letting a setup
# path launched by u_chn fall below OT_CHN_PAD_FROM_FLOOR (-10 ps) or a hold path into u_chn below OT_CHN_PAD_HOLD_FLOOR
# (-40 ps, left to the later data-side hold repair). Netlist logic, flops and cycles are unchanged (measured post-CTS on
# serdes__t13 / t14: lockup -75 -> +8 with 4 buffers, -182 -> +13 with 11; from-macro setup +12 / +45, into-macro hold +92 / -56).
if {![info exists ::env(OT_S81_CHN_CK_PAD)] || $::env(OT_S81_CHN_CK_PAD) ne "1"} { return }
proc ot_chn_env {name def} { if {[info exists ::env($name)] && $::env($name) ne ""} { return $::env($name) }; return $def }
proc ot_chn_worst {args} {
  with_output_to_variable rpt [list report_checks {*}$args -format summary -digits 3]
  set w ""
  foreach line [split $rpt "\n"] {
    if {[string first "(" $line] < 0} continue
    set v [lindex [regexp -all -inline {\S+} $line] end]
    if {[string is double -strict $v] && ($w eq "" || $v < $w)} { set w $v }
  }
  if {$w eq ""} { error "OT_CHN_CK_PAD no timing path for: $args" }
  return $w
}
proc ot_chn_ck_pad {} {
  set target [ot_chn_env OT_CHN_PAD_TARGET -30]; set from_floor [ot_chn_env OT_CHN_PAD_FROM_FLOOR -10]
  set hold_floor [ot_chn_env OT_CHN_PAD_HOLD_FLOOR -40]; set max [ot_chn_env OT_CHN_PAD_MAX 14]
  set blk [ord::get_db_block]
  set chn {}
  foreach i [$blk getInsts] { if {[[$i getMaster] isBlock] && [regexp {(^|[./])u_dec[./]u_chn$} [string map {\\ {}} [$i getName]]]} { lappend chn $i } }
  if {[llength $chn] != 1} { error "OT_CHN_CK_PAD expected one u_chn macro, found [llength $chn]" }
  set it [[lindex $chn 0] findITerm clk]
  if {$it eq "NULL" || [$it getNet] eq "NULL"} { error "OT_CHN_CK_PAD u_chn/clk unconnected" }
  set master ""; foreach lib [[ord::get_db] getLibs] { set m [$lib findMaster BUFx2_ASAP7_75t_R]; if {$m ne "NULL"} { set master $m; break } }
  if {$master eq ""} { error "OT_CHN_CK_PAD no BUFx2" }
  set n 0
  while 1 {
    estimate_parasitics -placement
    set cap [get_cells [[lindex $chn 0] getName]]
    set lk [get_cells -hierarchical -quiet *k_*__l_chn__lk*]
    if {[llength $lk] < 300} { error "OT_CHN_CK_PAD lockup flops not found: [llength $lk]" }
    set s_lk [ot_chn_worst -from $lk -to $cap -path_delay max]
    set s_from [ot_chn_worst -from $cap -path_delay max]
    set s_hold [ot_chn_worst -to $cap -path_delay min]
    puts "OT_CHN_CK_PAD buffers $n lockup_setup $s_lk from_macro_setup $s_from into_macro_hold $s_hold"
    if {$s_lk >= $target || $n >= $max || $s_from - 25 < $from_floor || $s_hold - 18 < $hold_floor} break
    set prev [$it getNet]
    set b [odb::dbInst_create $blk $master ot_chn_ckpad$n]; $b setSourceType TIMING
    set xy [$it getAvgXY]; $b setLocation [lindex $xy 1] [lindex $xy 2]; $b setPlacementStatus PLACED
    set net [odb::dbNet_create $blk ot_chn_ckpad${n}_n]; $net setSigType CLOCK
    foreach t [$b getITerms] { if {[$t isInputSignal]} { $t connect $prev } elseif {[$t isOutputSignal]} { $t connect $net } }
    $it disconnect; $it connect $net
    incr n
  }
  if {$n} { detailed_placement; check_placement; estimate_parasitics -placement }
  set cap [get_cells [[lindex $chn 0] getName]]
  puts "OT_CHN_CK_PAD DONE buffers $n lockup_setup [ot_chn_worst -from [get_cells -hierarchical *k_*__l_chn__lk*] -to $cap -path_delay max] from_macro_setup [ot_chn_worst -from $cap -path_delay max] into_macro_hold [ot_chn_worst -to $cap -path_delay min]"
}
ot_chn_ck_pad
