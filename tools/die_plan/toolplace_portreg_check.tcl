# TOOLPLACE-PORTREG-1129: post-detailed-place check (kits with OT_TOOLPLACE_UNSEAT=1).  For every pin register (a face row N/E/S/W of
# ot_face_flops.txt, or a flop the unseat kept because a port sits on its D/Q net, ot_toolplace_portregs.txt) report the distance from
# the cell to its port (port found through up to 16 buffer-like cells: repair_design adds wire buffers).  Advisory: one summary line + RESULTS_DIR/toolplace_portreg_check.json; over OT_TOOLPLACE_PORTREG_MAX_UM
# (default 60 um) is a WARN, never a stop (only sign-off blockers stop a kit).
source /work/toolplace_portreg_procs.tcl
proc ff_tp_check {} {
  set blk [ord::get_db_block]
  set u [expr {double([[ord::get_db_tech] getDbUnitsPerMicron])}]
  set lim 60.0
  if {[info exists ::env(OT_TOOLPLACE_PORTREG_MAX_UM)] && $::env(OT_TOOLPLACE_PORTREG_MAX_UM) ne ""} { set lim $::env(OT_TOOLPLACE_PORTREG_MAX_UM) }
  set names {}
  set ff $::env(RESULTS_DIR)/ot_face_flops.txt
  if {[file exists $ff]} {
    set fh [open $ff r]
    foreach ln [split [read $fh] "\n"] { set f [split $ln "\t"]; if {[regexp {^[NESW]$} [lindex $f 1]]} { lappend names [lindex $f 0] } }
    close $fh
  }
  set kf $::env(RESULTS_DIR)/ot_toolplace_portregs.txt
  if {[file exists $kf]} {
    set fh [open $kf r]
    foreach ln [split [read $fh] "\n"] { if {$ln ne ""} { lappend names [lindex [split $ln "\t"] 0] } }
    close $fh
  }
  set n 0; set over 0; set worst 0.0; set wname ""; set rows {}
  foreach nm [lsort -unique $names] {
    set i [$blk findInst $nm]
    if {$i eq "NULL" || $i eq ""} continue
    set bt [ff_tp_port_of $i 16]
    if {$bt eq ""} continue
    set bb [$bt getBBox]; set ib [$i getBBox]
    set d [expr {(abs(([$bb xMin]+[$bb xMax])/2.0 - ([$ib xMin]+[$ib xMax])/2.0) + abs(([$bb yMin]+[$bb yMax])/2.0 - ([$ib yMin]+[$ib yMax])/2.0)) / $u}]
    incr n
    if {$d > $worst} { set worst $d; set wname $nm }
    if {$d > $lim} { incr over; if {[llength $rows] < 200} { lappend rows [format {{"inst": "%s", "port": "%s", "um": %.1f}} [string map {\\ \\\\ \" \\\"} $nm] [$bt getName] $d] } }
  }
  set fh [open $::env(RESULTS_DIR)/toolplace_portreg_check.json w]
  puts $fh [format {{"pin_registers": %d, "over": %d, "limit_um": %s, "worst_um": %.1f, "worst": "%s", "rows": [%s]}} $n $over $lim $worst [string map {\\ \\\\ \" \\\"} $wname] [join $rows ", "]]
  close $fh
  set v [expr {$over ? "WARN" : "PASS"}]
  puts "OT_TOOLPLACE_PORTREG_CHECK $v: $n pin registers, $over farther than $lim um from their port (worst [format %.1f $worst] um $wname)"
}
ff_tp_check
