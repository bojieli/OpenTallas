# tap_assign_apply.tcl -- T3 placement-driven clock tap assignment, kit side (TOOL-TAPASSIGN 11-28, FABLE-TOOLING item 3).
# Default OFF.  clock_taps.tcl sources this file and calls ::ot_tap_assign::run only with OT_TAP_ASSIGN=report|apply|force
# (gen env OT_TAP_ASSIGN, gen_phys.install_tap_assign), right after the nearest-tap split and the group / follower pass and
# BEFORE the cap pass:
#   1. dump the live placement (D/M/T/S/P lines, plus G inst key for the group-owned cohort sinks and F key tap for the plan-pinned
#      groups) to $OT_TAP_ASSIGN_DIR (default $RESULTS_DIR, else /tmp);
#   2. python3 tap_assign.py report on it with the plan's OWN tap ports as the only candidates (--pitch 0): the dense candidate grid
#      lives in the plan (clock.added_taps), so the kit never invents a port;
#   3. apply: every sink's clock pin moves to its assigned tap net (groups whole, fixed groups stay on their tap); followers re-vote
#      (ct_follow).  report: log only, DB unchanged.
# ACCEPTANCE GATE (COORD 11-29): tap_assign.py exits 3 with `TAP_ASSIGN ACCEPT FAIL: ...` when the assignment has fallback sinks, taps
# under the minimum, over cap or over span, or unassigned sinks (S81 leaf t27 kit 1129133738 applied such a FAIL: fallback 47,
# under_min 49, over_span 6, post-CTS WNS -713 vs -442 as built).
# COORD ruling 506f8ff (11-29): in the kit the gate is ADVISORY.  apply logs the verdict line (the `TAP_ASSIGN ACCEPT FAIL` text is
# kept for the log readers) plus `OT_TAP_ASSIGN ADVISORY ...` and applies the assignment; the stage never stops on fallback,
# under-minimum, over-span or unassigned.  ONE check stays blocking: a tap over the cap (over_cap > 0 in the ACCEPT line) errors the
# stage with nothing moved, because an over-cap tree at CTS is a sign-off blocker; a verdict line that cannot be read is treated
# the same way.  A named waiver (OT_TAP_ASSIGN_WAIVE "check=reason;check=reason") still turns the line into ACCEPT WAIVED.
# OT_TAP_ASSIGN=force is an accepted alias of apply.  The hard pre-launch check is the offline tool: tap_assign.py --kit exits 3.
# Latency (COORD 11-29): the tool balances predicted tap insertion (tap_assign.py item 5; OT_TAP_ASSIGN_LAT_ROUNDS 0 = off,
# OT_TAP_ASSIGN_LAT_WINDOW_PS, OT_TAP_ASSIGN_LAT_XPAIR_PS) and writes $dir/tap_assign.lat.tsv: per tap the predicted insertion and the
# delay to add to reach OT_TAP_TARGET_PS (information for the plan; the kit pads on measured insertion in tap_balance.tcl).
# Merge cost (opt-in, OWNER 11-29: worse post-CTS timing as a default): a merge or move that takes a tap's predicted insertion over the reference tap (the target
# load on a OT_TAP_ASSIGN_LAT_REF_BOX_UM box, 110 um W+H when opted in) must be paid by the cross-tap pairs it joins; unset / 0 = off.  The fallback
# keeps the span (ACCEPT line: fallback_overspan = the sinks no tap could take inside it).
# The later clock_taps.tcl passes (cap pass, pair / chain / reset affinity, landing seam, reset split, hop latches, pinreg, relay
# cohort) still run after it; with the assignment inside cap and span the cap pass has nothing to move.
# The standalone dumper tap_assign_dump.tcl uses ::ot_tap_assign::dump on a db read from disk.
# ONE SINK SET (COORD 11-29): the assignment is judged on the dump written HERE, at the hook, from the kit's own placed DB: the sinks,
# taps and cohorts as the earlier clock_taps.tcl passes left them.  The dump says so (line `X stage hook`); a dump taken after the
# whole of clock_taps.tcl says `final` (the later passes add reset copies and move pins: S81 t27 26,029 sinks at the hook, 26,061 at
# the end), one taken before any split `nosplit`.  tap_assign.py --kit (the pre-launch check) takes a hook dump only.  The offline
# path to the same dump is tap_assign_dump.tcl / .sh: it replays clock_taps.tcl on the placed ODB up to this hook and stops
# (OT_TAP_ASSIGN_REPLAY=1), so the offline and the in-kit verdict come from the same bytes.
namespace eval ::ot_tap_assign {
 proc dump {path {port clk} {stage ""}} {
  set blk [ord::get_db_block]
  set dbu [expr {double([$blk getDbUnitsPerMicron])}]
  set f [open $path w]
  if {$stage eq ""} { set stage [expr {[info exists ::ct_taps] ? "final" : "nosplit"}] }
  puts $f "X\tstage\t$stage"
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

 # SPAN GUARD (TOOL-TAPASSIGN 11-29, COORD: later passes honour the assignment like a CTS sink group).  Measured on S81 leaf t27 (kit
 # 1129133738, the passes replayed on its 3_place.odb): the assignment left 6 of 90 taps over the 300 um span (max 426); ct_follow
 # right after it re-hung 360 reset relays on the tap of their sinks' majority, wherever that is: 70 taps over, max 597; the cap
 # block (its own ct_follow, 310 more) 73 over, max 812; pair affinity +1, reset affinity +1; CTS then built 60 of 87 trees on a
 # region over 300 um.  With an assignment applied, checkpoint is called after each of those passes: a register clock pin the pass
 # moved onto another tap stays there only while that tap's register sink box (the OT_TAP_SPAN box: DFF* instance centres) stays
 # within max(span, its box before the pass); otherwise the pin goes BACK to the tap it had before the pass (the assigned tap, whose
 # box held it), and the line OT_TAP_ASSIGN_GUARD counts it.  Sinks a pass created are counted, never moved.
 # The CAP wins over the span: a pin is never put back onto a tap that is at OT_TAP_MAX_SINKS (clock input pins on its net), so the
 # moves of the cap pass and the cap recheck stand (QC tt_ctlm B5: 24 of the cap recheck's 61 moves were put back and 3 taps ended
 # at 1,001-1,027 of 1,000).  Span = the
 # assignment's (OT_TAP_ASSIGN_SPAN_UM, else OT_TAP_SPAN_UM, else 300).  Off: no assignment applied (report mode, or a kit without
 # OT_TAP_ASSIGN: this file is not even sourced), or OT_TAP_ASSIGN_GUARD=0.
 variable applied 0
 variable snap {}
 # LOAD-SCALED SPAN (COORD 11-29): per-tap limits the tool wrote (--span-limits: tap load limit_um); a tap not in it uses span_um
 variable spanlim {}
 proc read_span_limits {path} {
  variable spanlim
  set spanlim {}
  if {![file exists $path]} { return 0 }
  set f [open $path]
  foreach ln [split [read $f] "\n"] { if {[llength $ln] == 3 && [string is double -strict [lindex $ln 2]]} { dict set spanlim [lindex $ln 0] [lindex $ln 2] } }
  close $f
  return [dict size $spanlim]
 }
 proc span_um {} {
  foreach k {OT_TAP_ASSIGN_SPAN_UM OT_TAP_SPAN_UM} {
   if {[info exists ::env($k)] && [string is double -strict $::env($k)] && $::env($k) > 0} { return [expr {double($::env($k))}] }
  }
  return 300.0
 }
 # {iterm tap x y} of every register (DFF*) clock pin on a tap net, um
 proc reg_sinks {taps} {
  set dbu [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set out {}
  foreach tp $taps {
   foreach it [[lindex $tp 1] getITerms] {
    if {[[$it getMTerm] getIoType] ne "INPUT"} continue
    set ci [$it getInst]
    if {[[$ci getMaster] isBlock] || ![string match {DFF*} [[$ci getMaster] getName]]} continue
    set bb [$ci getBBox]
    lappend out [list $it [lindex $tp 0] [expr {([$bb xMin] + [$bb xMax]) / 2.0 / $dbu}] [expr {([$bb yMin] + [$bb yMax]) / 2.0 / $dbu}]]
   }
  }
  return $out
 }
 proc snapshot {taps} {
  variable snap
  set snap {}
  foreach s [reg_sinks $taps] { dict set snap [lindex $s 0] [lindex $s 1] }
 }
 proc box_join {b x y} {
  if {![llength $b]} { return [list $x $y $x $y] }
  lassign $b x0 y0 x1 y1
  return [list [expr {min($x0, $x)}] [expr {min($y0, $y)}] [expr {max($x1, $x)}] [expr {max($y1, $y)}]]
 }
 proc box_wh {b} { if {![llength $b]} { return 0.0 }; lassign $b x0 y0 x1 y1; return [expr {($x1 - $x0) + ($y1 - $y0)}] }
 # after a pass: undo the moves that grow a tap's register sink box past the span (see SPAN GUARD above) -> {moved kept reverted new}
 proc checkpoint {label taps} {
  variable applied; variable snap; variable spanlim
  if {!$applied || ([info exists ::env(OT_TAP_ASSIGN_GUARD)] && $::env(OT_TAP_ASSIGN_GUARD) eq "0")} { return {} }
  set span [span_um]
  set bynm {}; foreach tp $taps { dict set bynm [lindex $tp 0] [lindex $tp 1] }
  # the box every tap had BEFORE the pass (its snapshot members at today's locations), and the pins that changed tap
  set pre {}; set movers {}; set nnew 0
  foreach s [reg_sinks $taps] {
   lassign $s it tap x y
   if {![dict exists $snap $it]} { incr nnew; continue }
   set old [dict get $snap $it]
   dict set pre $old [box_join [expr {[dict exists $pre $old] ? [dict get $pre $old] : {}}] $x $y]
   if {$old ne $tap} { dict lappend movers $tap [list $it $old $x $y] }
  }
  set nm 0; set kept 0; set rev 0; set rtaps {}; set capkept 0
  set cap [expr {[info exists ::env(OT_TAP_MAX_SINKS)] && [string is integer -strict $::env(OT_TAP_MAX_SINKS)] ? $::env(OT_TAP_MAX_SINKS) : 0}]
  set load {}
  if {$cap > 0} {
   foreach tp $taps {
    set k 0
    foreach it [[lindex $tp 1] getITerms] { if {[[$it getMTerm] getIoType] eq "INPUT"} { incr k } }
    dict set load [lindex $tp 0] $k
   }
  }
  dict for {tap ms} $movers {
   set box [expr {[dict exists $pre $tap] ? [dict get $pre $tap] : {}}]
   set tspan [expr {[dict exists $spanlim $tap] ? [dict get $spanlim $tap] : $span}]
   set limit [expr {max($tspan, [box_wh $box])}]
   # nearest the box first, so one far pin never spends the room the near ones need
   set order {}
   foreach m $ms { lassign $m it old x y; lappend order [list [expr {[box_wh [box_join $box $x $y]] - [box_wh $box]}] $m] }
   foreach o [lsort -real -index 0 $order] {
    lassign [lindex $o 1] it old x y
    incr nm
    set nb [box_join $box $x $y]
    if {[box_wh $nb] <= $limit + 1e-6} { set box $nb; incr kept; continue }
    if {$cap > 0 && [dict get $load $old] + 1 > $cap} { incr kept; incr capkept; continue }
    $it disconnect; $it connect [dict get $bynm $old]
    incr rev; dict incr rtaps $tap
    if {$cap > 0} { dict incr load $old; dict incr load $tap -1 }
   }
  }
  set worst {}
  foreach t [lrange [lsort -stride 2 -index 1 -integer -decreasing $rtaps] 0 11] { lappend worst $t }
  puts "OT_TAP_ASSIGN_GUARD $label: $nm register clock pins changed tap, $kept kept, $rev put back on their assigned tap (the receiving tap's sink box would pass [expr {[dict size $spanlim] ? "its load-scaled span" : "[format %g $span] um"}] W+H), new sinks $nnew[expr {$capkept ? "; $capkept left where the pass put them (their assigned tap is at the cap $cap)" : ""}][expr {$rev ? "; receiving taps: $worst" : ""}]"
  snapshot $taps
  return [list $nm $kept $rev $nnew]
 }

 # taps over the cap in the tool's `TAP_ASSIGN ACCEPT ...: ... over_cap N ...` line; "" when the line is missing
 proc over_cap_of {out} {
  if {[regexp -line {^TAP_ASSIGN ACCEPT [A-Z]+: .*\mover_cap ([0-9]+)} $out -> n]} { return $n }
  return ""
 }
 # what to do with the tool's exit code rc (0 pass / waived, 3 ACCEPT FAIL) and its over-cap count in this mode:
 # report (log only) | apply | advisory (ACCEPT FAIL: log it, apply) | refuse (a tap over the cap, or no verdict line) | error
 proc gate {mode rc over_cap} {
  if {$rc ni {0 3}} { return error }
  if {$mode eq "report"} { return report }
  if {$over_cap eq "" || $over_cap > 0} { return refuse }
  return [expr {$rc == 0 ? "apply" : "advisory"}]
 }

 proc run {taps port} {
  set mode $::env(OT_TAP_ASSIGN)
  set dir [expr {[info exists ::env(OT_TAP_ASSIGN_DIR)] ? $::env(OT_TAP_ASSIGN_DIR) : ([info exists ::env(RESULTS_DIR)] ? $::env(RESULTS_DIR) : "/tmp")}]
  set py [expr {[info exists ::env(OT_TAP_ASSIGN_PY)] ? $::env(OT_TAP_ASSIGN_PY) : [file join [file dirname [info script]] tap_assign.py]}]
  if {![file exists $py]} { set py /work/tap_assign.py }
  set d $dir/tap_assign_dump.tsv; set a $dir/tap_assign.assign.tsv; set j $dir/tap_assign.json
  dump $d $port hook
  set args [list python3 -I $py report $d --kit --json $j --assign $a --lat-targets $dir/tap_assign.lat.tsv --span-limits $dir/tap_assign.span.tsv]
  if {[info exists ::env(OT_TAP_TARGET_PS)] && [string is double -strict $::env(OT_TAP_TARGET_PS)]} { lappend args --lat-target-ps $::env(OT_TAP_TARGET_PS) }
  if {[info exists ::env(OT_TAP_ASSIGN_WAIVE)]} {
   foreach w [split $::env(OT_TAP_ASSIGN_WAIVE) ";"] { if {[string trim $w] ne ""} { lappend args --waive [string trim $w] } }
  }
  # the kit cap pass runs after us at OT_TAP_MAX_SINKS: assign under it (target 85 % of it, headroom for hop latches) unless set
  if {(![info exists ::env(OT_TAP_ASSIGN_CAP)] || $::env(OT_TAP_ASSIGN_CAP) eq "") && [info exists ::env(OT_TAP_MAX_SINKS)] && [string is integer -strict $::env(OT_TAP_MAX_SINKS)]} {
   lappend args --cap $::env(OT_TAP_MAX_SINKS)
   if {![info exists ::env(OT_TAP_ASSIGN_TARGET)] || $::env(OT_TAP_ASSIGN_TARGET) eq ""} { lappend args --target [expr {int(0.85 * $::env(OT_TAP_MAX_SINKS))}] }
  }
  if {(![info exists ::env(OT_TAP_ASSIGN_SPAN_UM)] || $::env(OT_TAP_ASSIGN_SPAN_UM) eq "") && [info exists ::env(OT_TAP_SPAN_UM)] && [string is double -strict $::env(OT_TAP_SPAN_UM)] && $::env(OT_TAP_SPAN_UM) > 0} {
   lappend args --span $::env(OT_TAP_SPAN_UM)
  }
  foreach {k o} {OT_TAP_ASSIGN_TARGET --target OT_TAP_ASSIGN_CAP --cap OT_TAP_ASSIGN_SPAN_UM --span OT_TAP_ASSIGN_REACH_UM --reach
                 OT_TAP_ASSIGN_PAIR_UM --pair-um OT_TAP_ASSIGN_MIN_SINKS --min-sinks OT_TAP_ASSIGN_LAT_ROUNDS --lat-rounds
                 OT_TAP_ASSIGN_LAT_WINDOW_PS --lat-window-ps OT_TAP_ASSIGN_LAT_XPAIR_PS --lat-xpair-ps OT_TAP_ASSIGN_SPAN_HEAVY_UM --span-heavy
                 OT_TAP_ASSIGN_LAT_REF_BOX_UM --lat-ref-box} {
   if {[info exists ::env($k)] && $::env($k) ne ""} { lappend args $o $::env($k) }
  }
  # exit 3 = ACCEPT FAIL: a complete assignment that failed the tool's own acceptance gate (see the header)
  set code 0
  if {[catch {exec {*}$args 2>@1} out opts]} { set code [lindex [dict get $opts -errorcode] 2] }
  set act [gate $mode $code [over_cap_of $out]]
  if {$act eq "error"} { error "OT_TAP_ASSIGN tap_assign.py failed ($code): $out" }
  puts "OT_TAP_ASSIGN $mode: [string trim [string map [list "child process exited abnormally" ""] $out]]"
  # offline replay (tap_assign_dump.tcl): the dump and the verdict of this hook are what was asked for; nothing after it runs
  if {[info exists ::env(OT_TAP_ASSIGN_REPLAY)] && $::env(OT_TAP_ASSIGN_REPLAY) eq "1"} { error OT_TAP_ASSIGN_REPLAY_DONE }
  if {$act eq "report"} { return }
  if {$act eq "refuse"} {
   error "OT_TAP_ASSIGN apply REFUSED: the assignment leaves a tap over the cap (or printed no ACCEPT line), nothing was moved.  An over-cap tap is a sign-off blocker: raise OT_TAP_ASSIGN_CAP / OT_TAP_MAX_SINKS to the plan cap or add plan taps"
  }
  if {$act eq "advisory"} { puts "OT_TAP_ASSIGN ADVISORY: the assignment failed its acceptance gate (TAP_ASSIGN ACCEPT FAIL above) and is applied anyway (COORD 506f8ff: advisory in kits; only a tap over the cap blocks)" }
  lassign [apply $a $taps] moved missing unknown
  if {$unknown} { error "OT_TAP_ASSIGN assignment names $unknown taps that are not ports of this kit" }
  variable applied 1
  read_span_limits $dir/tap_assign.span.tsv
  snapshot $taps
  set fm 0
  if {[llength [info commands ::ct_follow]]} { lassign [::ct_follow] fn fm }
  checkpoint followers $taps
  puts "OT_TAP_ASSIGN apply: $moved clock pins moved, $missing not on a tap net, followers re-hung $fm"
 }
}
