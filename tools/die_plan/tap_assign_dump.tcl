# tap_assign_dump.tcl -- T3 (TOOL-TAPASSIGN 11-28, FABLE-TOOLING item 3): dump what tap_assign.py needs from a PLACED db on disk.
# Report only: never writes the db.  Run in the kit image (openroad -no_init -exit), see tap_assign_dump.sh:
#   OT_TA_ODB=<3_place.odb> OT_TA_OUT=<file.tsv> [OT_TA_CLOCK_TAPS=<kit clock_taps.tcl> + the kit's OT_* env]
#   [OT_TAP_PORT=clk] [OT_TA_PAIR_DEPTH=2] [OT_TA_PAIR_FANOUT=32] [OT_TA_PAIR_VISIT=256]
#   [OT_TA_LIBS="<lib> ..."] [OT_TA_SDC=<3_place.sdc>]   the kit's TT liberty files and placed SDC: the passes before the hook use STA in
#   some kits (QC tt_ctlm: tap_chain_affinity.tcl all_registers, the core-tap pin check); tap_assign_dump.sh passes both
# REPLAY (COORD 11-29: one sink set).  With OT_TA_CLOCK_TAPS the kit's own PRE_CTS clock_taps.tcl runs in memory UP TO its tap-assign
# hook, where ::ot_tap_assign::run (this directory's tap_assign_apply.tcl, report mode) writes the dump the kit itself would write
# at that point and prints the kit's own `OT_TAP_ASSIGN report: ... TAP_ASSIGN ACCEPT ...` verdict on it; then the replay stops.
# OT_TA_OUT is that dump (`X stage hook`), next to tap_assign.json / .assign.tsv / .lat.tsv.  A kit that never reaches the hook
# (fewer than two taps, a clock_taps.tcl older than the hook) is an error: there is no in-kit sink set to judge.
# Without OT_TA_CLOCK_TAPS: the unsplit placement (`X stage nosplit`), for a candidate-grid study only (tap_assign.py --kit refuses it).
# Lines (tab separated, um):
#   X stage hook|final|nosplit          where in the flow the dump was taken
#   D x0 y0 x1 y1                       die area
#   M inst master x0 y0 x1 y1           hard macro (master isBlock)
#   T port x y                          clock tap port (OT_TAP_PORT family: clk, clk_t<i>; core-only taps left out)
#   S inst master x y tap               standard-cell input pin on a tap net (clock sink), inst centre, its tap port
#   G inst key / F key tap              clock_taps.tcl cohort members / plan-pinned cohort tap (only after a split)
#   P launch capture                    register -> register through <= depth combinational cells (fanout-capped walk)
source [file join [file dirname [info script]] tap_assign_apply.tcl]
set ta_here [file dirname [file normalize [info script]]]
if {[info exists ::env(OT_TA_LIBS)]} { foreach ta_lib $::env(OT_TA_LIBS) { read_liberty $ta_lib } }
read_db $::env(OT_TA_ODB)
if {[info exists ::env(OT_TA_SDC)] && $::env(OT_TA_SDC) ne "" && [file exists $::env(OT_TA_SDC)]} { read_sdc $::env(OT_TA_SDC) }
if {[info exists ::env(OT_TA_CLOCK_TAPS)] && $::env(OT_TA_CLOCK_TAPS) ne ""} {
  set ::env(OT_TAP_ASSIGN) report
  set ::env(OT_TAP_ASSIGN_REPLAY) 1
  set ::env(OT_TAP_ASSIGN_DIR) [file dirname [file normalize $::env(OT_TA_OUT)]]
  set ::env(OT_TAP_ASSIGN_PY) [file join $ta_here tap_assign.py]
  # the kit's clock_taps.tcl sources ITS copy of tap_assign_apply.tcl at the hook: keep the one loaded above (same tool both sides)
  rename source ::ot_ta_source
  proc source {args} {
    if {[file tail [lindex $args end]] eq "tap_assign_apply.tcl"} { return }
    uplevel 1 [list ::ot_ta_source {*}$args]
  }
  set ta_rc [catch {uplevel #0 [list source $::env(OT_TA_CLOCK_TAPS)]} ta_msg]
  rename source {}; rename ::ot_ta_source source
  if {$ta_rc && ![string match "*OT_TAP_ASSIGN_REPLAY_DONE*" $ta_msg]} { error $ta_msg }
  if {!$ta_rc} { error "OT_TAP_ASSIGN replay: $::env(OT_TA_CLOCK_TAPS) ran to its end without reaching the tap-assign hook (fewer than two taps, or a clock_taps.tcl older than the hook): no in-kit sink set" }
  set ta_hook [file join $::env(OT_TAP_ASSIGN_DIR) tap_assign_dump.tsv]
  if {[file normalize $ta_hook] ne [file normalize $::env(OT_TA_OUT)]} { file copy -force $ta_hook $::env(OT_TA_OUT) }
  puts "OT_TAP_ASSIGN_REPLAY dump at the clock_taps hook -> $::env(OT_TA_OUT)"
} else {
  ::ot_tap_assign::dump $::env(OT_TA_OUT) [expr {[info exists ::env(OT_TAP_PORT)] ? $::env(OT_TAP_PORT) : "clk"}] nosplit
}
