# tap_assign_dump.tcl -- T3 (TOOL-TAPASSIGN 11-28, FABLE-TOOLING item 3): dump what tap_assign.py needs from a PLACED db on disk.
# Report only: never writes the db.  Run in the kit image (openroad -no_init -exit), see tap_assign_dump.sh:
#   OT_TA_ODB=<3_place.odb> OT_TA_OUT=<file.tsv> [OT_TA_CLOCK_TAPS=<kit clock_taps.tcl> + the kit's OT_* env]
#   [OT_TAP_PORT=clk] [OT_TA_PAIR_DEPTH=2] [OT_TA_PAIR_FANOUT=32] [OT_TA_PAIR_VISIT=256]
# With OT_TA_CLOCK_TAPS the kit's own PRE_CTS split runs first (in memory), so the S lines carry Arm A's real tap per sink.
# Lines (tab separated, um):
#   D x0 y0 x1 y1                       die area
#   M inst master x0 y0 x1 y1           hard macro (master isBlock)
#   T port x y                          clock tap port (OT_TAP_PORT family: clk, clk_t<i>; core-only taps left out)
#   S inst master x y tap               standard-cell input pin on a tap net (clock sink), inst centre, its tap port
#   G inst key / F key tap              clock_taps.tcl cohort members / plan-pinned cohort tap (only after a split)
#   P launch capture                    register -> register through <= depth combinational cells (fanout-capped walk)
source [file join [file dirname [info script]] tap_assign_apply.tcl]
read_db $::env(OT_TA_ODB)
if {[info exists ::env(OT_TA_CLOCK_TAPS)] && $::env(OT_TA_CLOCK_TAPS) ne ""} {
  uplevel #0 [list source $::env(OT_TA_CLOCK_TAPS)]
}
::ot_tap_assign::dump $::env(OT_TA_OUT) [expr {[info exists ::env(OT_TAP_PORT)] ? $::env(OT_TAP_PORT) : "clk"}]
