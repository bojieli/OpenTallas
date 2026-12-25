# MACRO-PORT-CHAIN (QC-R3-PHYSB-F 11-30), appended to face_flops.tcl (PRE_GLOBAL_PLACE) of a kit whose plan type carries
# partition_types.<t>.macro_port_chain.  Class: a hard-wrapper tile whose only cell area is a strip beside its one macro.
# The resizer places the repair buffers of a block-port <-> macro-pin net on the straight route, i.e. OVER the macro; DPL
# then cannot reach them (DPL-0033) or drags them to the strip with a broken chain (phy_serdes_b: TT -613 ps after CTS).
# Here each such net gets its buffer chain seated along  port -> (port x, strip) -> (pin x, strip) -> pin  from the kit's
# own netlist: first/last repeater at the corner by the port, then equal pitch along the strip, one by the pin.
# Logic unchanged (non-inverting BUF only).  Cells stay PLACED through GPL (a FIRM chain leaves GPL almost nothing to
# place: GPL-0304 diverged); macro_port_chain_reseat.tcl puts them back on the recorded seats before DPL.  The chain
# nets are dont_touch.  Only a macro with its pins on the top edge and a strip above it: else an error.
uplevel #0 {
set mpc_cell $::mpc_cfg_cell
set mpc_port_cell $::mpc_cfg_port_cell
set mpc_pitch $::mpc_cfg_pitch_um
set mpc_blk [ord::get_db_block]
set mpc_dbu [$mpc_blk getDbUnitsPerMicron]
set mpc_m [[ord::get_db] findMaster $mpc_cell]
set mpc_pm [[ord::get_db] findMaster $mpc_port_cell]
if {$mpc_m eq "NULL" || $mpc_pm eq "NULL"} { error "MACRO_PORT_CHAIN: no master $mpc_cell / $mpc_port_cell" }
set mpc_macros {}
foreach i [$mpc_blk getInsts] { if {[[$i getMaster] isBlock]} { lappend mpc_macros $i } }
if {[llength $mpc_macros] != 1} { error "MACRO_PORT_CHAIN: [llength $mpc_macros] macros, expected 1" }
set mpc_macro [lindex $mpc_macros 0]
set mpc_top [[$mpc_macro getBBox] yMax]
set mpc_core [$mpc_blk getCoreArea]
set mpc_ymax [$mpc_core yMax]
if {$mpc_ymax - $mpc_top < $mpc_dbu} { error "MACRO_PORT_CHAIN: no strip above the macro" }
set mpc_ys [expr {($mpc_top + $mpc_ymax) / 2}]
# seats are dealt over the strip's rows (one row per chain, round robin) so DPL starts from an even spread
set mpc_rows {}
foreach r [$mpc_blk getRows] { set y [lindex [$r getOrigin] 1]; if {$y >= $mpc_top} { lappend mpc_rows $y } }
set mpc_rows [lsort -integer -unique $mpc_rows]
if {![llength $mpc_rows]} { error "MACRO_PORT_CHAIN: no cell row above the macro" }
set mpc_xmax [expr {[$mpc_core xMax] - 2 * $mpc_dbu}]
proc mpc_xy {t} { set r [$t getBBox]; list [expr {([$r xMin] + [$r xMax]) / 2}] [expr {([$r yMin] + [$r yMax]) / 2}] }
set mpc_nets {}
foreach bt [$mpc_blk getBTerms] {
  if {[$bt getSigType] ne "SIGNAL"} continue
  set net [$bt getNet]
  if {$net eq "NULL" || [$net getSigType] ne "SIGNAL"} continue
  set mits {}
  foreach i [$net getITerms] { if {[$i getInst] eq $mpc_macro} { lappend mits $i } }
  if {[llength $mits] != 1} continue
  set it [lindex $mits 0]
  if {[$it getSigType] eq "CLOCK" || [$net getSigType] eq "CLOCK"} continue   ;# the clock pin keeps its net (CTS owns it)
  # other loads on the net (feed-through copies) stay on the port side; only an input port may have them
  if {[$bt getIoType] ne "INPUT" && [llength [$net getITerms]] != 1} continue
  # the chain's block end: the net's input port when it has one (feed-through copies stay on the port net), else its port
  if {![dict exists $mpc_nets [$net getName]] || [$bt getIoType] eq "INPUT"} { dict set mpc_nets [$net getName] [list $net $bt $it] }
}
# The port-end buffers of all chains would stack at the port column: they get their own seats, one per row in columns
# going west from the port face, longest route first (it keeps the shortest run to its port).
set mpc_order {}
dict for {name v3} $mpc_nets {
  lassign $v3 net bt it
  lassign [mpc_xy $bt] bx by
  lassign [mpc_xy $it] mx my
  lappend mpc_order [list [expr {abs($by - $mpc_ys) + abs(min($bx, $mpc_xmax) - $mx)}] $name]
}
set mpc_order [lsort -integer -decreasing -index 0 $mpc_order]
set mpc_col [expr {[$mpc_pm getWidth] + [[[lindex [$mpc_blk getRows] 0] getSite] getWidth]}]
set mpc_n 0; set mpc_k -1; set mpc_cells 0; set mpc_seated {}
foreach o $mpc_order {
  set name [lindex $o 1]
  lassign [dict get $mpc_nets $name] net bt it
  set in [expr {[$bt getIoType] eq "INPUT"}]
  if {!$in && [llength [$net getBTerms]] != 1} continue
  lassign [mpc_xy $bt] bx by
  lassign [mpc_xy $it] mx my
  if {$my < $mpc_top - 2 * $mpc_dbu} { error "MACRO_PORT_CHAIN: [$it getName] is not a top-edge pin" }
  incr mpc_k
  set cx [expr {int(min($bx, $mpc_xmax) - (1 + $mpc_k / [llength $mpc_rows]) * $mpc_col)}]
  set h [expr {abs($cx - $mx)}]
  set nh [expr {max(1, int(ceil($h / ($mpc_pitch * $mpc_dbu))))}]
  # x of each repeater from the port corner to above the pin
  set xs {}
  for {set k 0} {$k <= $nh} {incr k} { lappend xs [expr {int($cx + ($mx - $cx) * double($k) / $nh)}] }
  if {!$in} { set xs [lreverse $xs] }
  set ry [lindex $mpc_rows [expr {$mpc_k % [llength $mpc_rows]}]]
  $it disconnect
  set cur $net
  if {!$in} { set cur [odb::dbNet_create $mpc_blk "mpc_n[incr mpc_n]"]; $it connect $cur; lappend mpc_seated $cur }
  set last [expr {[llength $xs] - 1}]
  for {set j 0} {$j <= $last} {incr j} {
    set port_end [expr {$in ? $j == 0 : $j == $last}]
    set m [expr {$port_end ? $mpc_pm : $mpc_m}]
    set bi [odb::dbInst_create $mpc_blk $m "mpc_b[incr mpc_cells]"]
    $bi setLocation [lindex $xs $j] $ry
    $bi setPlacementStatus PLACED
    if {!$in && $j == $last} { set nxt $net } else { set nxt [odb::dbNet_create $mpc_blk "mpc_n[incr mpc_n]"] }
    [$bi findITerm A] connect $cur
    [$bi findITerm Y] connect $nxt
    lappend mpc_seated $nxt
    set cur $nxt
  }
  if {$in} { $it connect $cur }
  lappend mpc_seated $net
}
foreach n $mpc_seated { $n setDoNotTouch true }
set mpc_out [open $::env(RESULTS_DIR)/ot_mpc_seats.tsv w]
foreach i [$mpc_blk getInsts] {
  if {[string match mpc_b* [$i getName]]} { lassign [$i getLocation] x y; puts $mpc_out "[$i getName]\t$x\t$y" }
}
close $mpc_out
puts "MACRO_PORT_CHAIN nets [dict size $mpc_nets] buffers $mpc_cells cell $mpc_cell port_cell $mpc_port_cell pitch $mpc_pitch um rows [llength $mpc_rows]"
if {$mpc_cells == 0} { error "MACRO_PORT_CHAIN: no block-port <-> macro-pin net" }
}
