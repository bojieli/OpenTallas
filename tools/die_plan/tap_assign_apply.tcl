# tap_assign_apply.tcl -- T3 placement-driven clock tap assignment, kit side (TOOL-TAPASSIGN 11-28, FABLE-TOOLING item 3).
# Default OFF.  clock_taps.tcl sources this file and calls ::ot_tap_assign::run only with OT_TAP_ASSIGN=report|apply
# (gen env OT_TAP_ASSIGN, gen_phys.install_tap_assign), right after the nearest-tap split and the group / follower pass and
# BEFORE the cap pass:
#   1. dump the live placement (D/M/T/S/P lines, plus G inst key for the group-owned cohort sinks and F key tap for the plan-pinned
#      groups) to $OT_TAP_ASSIGN_DIR (default $RESULTS_DIR, else /tmp);
#   2. python3 tap_assign.py report on it with the plan's OWN tap ports as the only candidates (--pitch 0): the dense candidate grid
#      lives in the plan (clock.added_taps), so the kit never invents a port;
#   3. apply: every sink's clock pin moves to its assigned tap net (groups whole, fixed groups stay on their tap); followers re-vote
#      (ct_follow).  report: log only, DB unchanged.
# The later clock_taps.tcl passes (cap pass, pair / chain / reset affinity, landing seam, reset split, hop latches, pinreg, relay
# cohort) still run after it; with the assignment inside cap and span the cap pass has nothing to move.
# The standalone dumper tap_assign_dump.tcl uses ::ot_tap_assign::dump on a db read from disk.
namespace eval ::ot_tap_assign {
 proc dump {path {port clk}} {
  set blk [ord::get_db_block]
  set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set f [open $path w]
  puts $f "A\t[expr {[info exists ::ct_taps] ? "split" : "nosplit"}]"
  set da [$blk getDieArea]
  puts $f [format "D\t%.3f\t%.3f\t%.3f\t%.3f" [expr {[$da xMin]/$dbu}] [expr {[$da yMin]/$dbu}] [expr {[$da xMax]/$dbu}] [expr {[$da yMax]/$dbu}]]
  set taprx "^${port}(_t\[0-9\]+)?\$"
  set tapnets {}
  foreach bt [$blk getBTerms] {
   set n [$bt getName]
   if {![regexp $taprx $n]} continue
   # a core-only tap carries hard-core clock pins only (clock_taps.tcl OT_CORE_ONLY_TAPS): never an assignment candidate
   if {[info exists ::env(OT_CORE_ONLY_TAPS)] && $n in $::env(OT_CORE_ONLY_TAPS)} continue
   set bb [$bt getBBox]
   puts $f [format "T\t%s\t%.3f\t%.3f" $n [expr {([$bb xMin]+[$bb xMax])/2.0/$dbu}] [expr {([$bb yMin]+[$bb yMax])/2.0/$dbu}]]
   set net [$bt getNet]
   if {$net ne "NULL" && $net ne ""} { dict set tapnets [$net getName] $n }
  }
  set flops {}
  foreach inst [$blk getInsts] {
   set m [$inst getMaster]
   set b [$inst getBBox]
   if {[$m isBlock]} {
    puts $f [format "M\t%s\t%s\t%.3f\t%.3f\t%.3f\t%.3f" [$inst getName] [$m getName] [expr {[$b xMin]/$dbu}] [expr {[$b yMin]/$dbu}] [expr {[$b xMax]/$dbu}] [expr {[$b yMax]/$dbu}]]
    continue
   }
   foreach it [$inst getITerms] {
    if {![$it isInputSignal]} continue
    set net [$it getNet]
    if {$net eq "NULL" || $net eq ""} continue
    if {![dict exists $tapnets [$net getName]]} continue
    puts $f [format "S\t%s\t%s\t%.3f\t%.3f\t%s" [$inst getName] [$m getName] [expr {([$b xMin]+[$b xMax])/2.0/$dbu}] [expr {([$b yMin]+[$b yMax])/2.0/$dbu}] [dict get $tapnets [$net getName]]]
    if {[regexp {^(DFF|SDF|DHL|DLL|ASYNC)} [$m getName]]} { dict set flops [$inst getName] 1 }
    break
   }
  }
  # cohorts of clock_taps.tcl (OT_TAP_GROUP_RE / SerDes cohorts): whole groups; F = the plan pin of a fixed group
  if {[info exists ::ct_grp]} {
   dict for {g its} $::ct_grp {
    foreach it $its { puts $f "G\t[[$it getInst] getName]\t$g" }
    if {[llength [info commands ::ct_fixed_target]]} {
     set tp [::ct_fixed_target $g]
     if {[llength $tp]} { puts $f "F\t$g\t[lindex $tp 0]" }
    }
   }
  }
  # register adjacency: from every flop output, walk forward through <= depth logic cells (BUF / INV / HB are transparent: they cost no
  # depth); a flop DATA / reset input reached = one pair.  Clock pins are never captures and an ICG is an endpoint (no walk through it);
  # a net over the fanout cap still yields its flop endpoints but is not expanded.  P launch capture class (D data, R set/reset).
  set depth [expr {[info exists ::env(OT_TA_PAIR_DEPTH)] ? $::env(OT_TA_PAIR_DEPTH) : 2}]
  set fomax [expr {[info exists ::env(OT_TA_PAIR_FANOUT)] ? $::env(OT_TA_PAIR_FANOUT) : 32}]
  set vmax [expr {[info exists ::env(OT_TA_PAIR_VISIT)] ? $::env(OT_TA_PAIR_VISIT) : 512}]
  set np 0
  dict for {name _} $flops {
   set inst [$blk findInst $name]
   set front {}
   foreach it [$inst getITerms] { if {[$it isOutputSignal] && [$it getNet] ne "NULL"} { lappend front [list [$it getNet] 0] } }
   set seen {}; set visits 0; set caps {}; set nseen {}
   while {[llength $front] && $visits <= $vmax} {
    lassign [lindex $front 0] net d; set front [lrange $front 1 end]
    set nn [$net getName]
    if {[dict exists $tapnets $nn] || [dict exists $nseen $nn]} continue
    dict set nseen $nn 1
    set its [$net getITerms]
    set expand [expr {[llength $its] <= $fomax + 1}]
    foreach it $its {
     if {![$it isInputSignal]} continue
     set ci [$it getInst]; set cn [$ci getName]
     if {[incr visits] > $vmax} break
     set pn [[$it getMTerm] getName]
     if {[dict exists $flops $cn]} {
      if {$cn ne $name && $pn ni {CLK CLKN CK CKN GCLK}} { dict set caps $cn [expr {[regexp {^(RESET|SET|RN|SN|R|S|CLR|PRE)} $pn] ? "R" : "D"}] }
      continue
     }
     set mn [[$ci getMaster] getName]
     if {!$expand || [[$ci getMaster] isBlock] || [regexp {^ICG} $mn] || [dict exists $seen $cn]} continue
     dict set seen $cn 1
     set nd [expr {[regexp {^(BUF|INV|HB)} $mn] ? $d : $d + 1}]
     if {$nd <= $depth} { foreach ot [$ci getITerms] { if {[$ot isOutputSignal] && [$ot getNet] ne "NULL"} { lappend front [list [$ot getNet] $nd] } } }
    }
   }
   dict for {cn cl} $caps { puts $f "P\t$name\t$cn\t$cl"; incr np }
  }
  close $f
  puts "OT_TAP_ASSIGN_DUMP sinks_flops [dict size $flops] pairs $np depth $depth"
  return $np
 }

 # inst -> the ITerm of its pin on a tap net (the clock pin clock_taps.tcl moved), or "" (a sink that left the tap family)
 proc tap_iterm {inst tapnets} {
  foreach it [$inst getITerms] {
   if {![$it isInputSignal]} continue
   set n [$it getNet]
   if {$n ne "NULL" && $n ne "" && [dict exists $tapnets [$n getName]]} { return $it }
  }
  return ""
 }

 # apply an assignment file (inst<TAB>tap) to the live db; taps = ct_taps rows {name net x y}.  -> {moved missing unknown}
 proc apply {path taps} {
  set blk [ord::get_db_block]
  set bynm {}; set tapnets {}
  foreach tp $taps { dict set bynm [lindex $tp 0] [lindex $tp 1]; dict set tapnets [[lindex $tp 1] getName] [lindex $tp 0] }
  set fh [open $path]; set rows [split [read $fh] "\n"]; close $fh
  set moved 0; set missing 0; set unknown 0
  foreach ln $rows {
   if {$ln eq ""} continue
   lassign [split $ln "\t"] iname tap
   if {![dict exists $bynm $tap]} { incr unknown; continue }
   set inst [$blk findInst $iname]
   if {$inst eq "NULL" || $inst eq ""} { incr missing; continue }
   set it [tap_iterm $inst $tapnets]
   if {$it eq ""} { incr missing; continue }
   set net [dict get $bynm $tap]
   if {[$it getNet] ne $net} { $it disconnect; $it connect $net; incr moved }
  }
  return [list $moved $missing $unknown]
 }

 proc run {taps port} {
  set mode $::env(OT_TAP_ASSIGN)
  set dir [expr {[info exists ::env(OT_TAP_ASSIGN_DIR)] ? $::env(OT_TAP_ASSIGN_DIR) : ([info exists ::env(RESULTS_DIR)] ? $::env(RESULTS_DIR) : "/tmp")}]
  set py [expr {[info exists ::env(OT_TAP_ASSIGN_PY)] ? $::env(OT_TAP_ASSIGN_PY) : [file join [file dirname [info script]] tap_assign.py]}]
  if {![file exists $py]} { set py /work/tap_assign.py }
  set d $dir/tap_assign_dump.tsv; set a $dir/tap_assign.assign.tsv; set j $dir/tap_assign.json
  dump $d $port
  set args [list python3 -I $py report $d --pitch 0 --json $j --assign $a]
  # the kit cap pass runs after us at OT_TAP_MAX_SINKS: assign under it (target 85 % of it, headroom for hop latches) unless set
  if {(![info exists ::env(OT_TAP_ASSIGN_CAP)] || $::env(OT_TAP_ASSIGN_CAP) eq "") && [info exists ::env(OT_TAP_MAX_SINKS)] && [string is integer -strict $::env(OT_TAP_MAX_SINKS)]} {
   lappend args --cap $::env(OT_TAP_MAX_SINKS)
   if {![info exists ::env(OT_TAP_ASSIGN_TARGET)] || $::env(OT_TAP_ASSIGN_TARGET) eq ""} { lappend args --target [expr {int(0.85 * $::env(OT_TAP_MAX_SINKS))}] }
  }
  if {(![info exists ::env(OT_TAP_ASSIGN_SPAN_UM)] || $::env(OT_TAP_ASSIGN_SPAN_UM) eq "") && [info exists ::env(OT_TAP_SPAN_UM)] && [string is double -strict $::env(OT_TAP_SPAN_UM)] && $::env(OT_TAP_SPAN_UM) > 0} {
   lappend args --span $::env(OT_TAP_SPAN_UM)
  }
  foreach {k o} {OT_TAP_ASSIGN_TARGET --target OT_TAP_ASSIGN_CAP --cap OT_TAP_ASSIGN_SPAN_UM --span OT_TAP_ASSIGN_REACH_UM --reach
                 OT_TAP_ASSIGN_PAIR_UM --pair-um OT_TAP_ASSIGN_MIN_SINKS --min-sinks} {
   if {[info exists ::env($k)] && $::env($k) ne ""} { lappend args $o $::env($k) }
  }
  # exit 2 = some sink unassigned / over cap: still a valid partial assignment (unassigned sinks keep their nearest-split tap)
  if {[catch {exec {*}$args 2>@1} out opts]} {
   set code [lindex [dict get $opts -errorcode] 2]
   if {$code ne "2"} { error "OT_TAP_ASSIGN tap_assign.py failed ($code): $out" }
  }
  puts "OT_TAP_ASSIGN $mode: [string trim $out]"
  if {$mode ne "apply"} { return }
  lassign [apply $a $taps] moved missing unknown
  if {$unknown} { error "OT_TAP_ASSIGN assignment names $unknown taps that are not ports of this kit" }
  set fm 0
  if {[llength [info commands ::ct_follow]]} { lassign [::ct_follow] fn fm }
  puts "OT_TAP_ASSIGN apply: $moved clock pins moved, $missing not on a tap net, followers re-hung $fm"
 }
}
