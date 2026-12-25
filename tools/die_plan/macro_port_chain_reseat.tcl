# MACRO-PORT-CHAIN (QC-R3-PHYSB-F 11-30), appended to face_flops_release.tcl (PRE_DETAIL_PLACE): the chain buffers go back
# to the seats macro_port_chain.tcl recorded (GPL moved them); DPL legalises from there.
uplevel #0 {
set mpc_blk [ord::get_db_block]
set mpc_in [open $::env(RESULTS_DIR)/ot_mpc_seats.tsv r]
set mpc_n 0
foreach ln [split [read $mpc_in] "\n"] {
  if {$ln eq ""} continue
  lassign [split $ln "\t"] name x y
  set i [$mpc_blk findInst $name]
  if {$i eq "NULL"} { error "MACRO_PORT_CHAIN reseat: no instance $name" }
  $i setLocation $x $y
  $i setPlacementStatus PLACED
  incr mpc_n
}
close $mpc_in
puts "MACRO_PORT_CHAIN reseat $mpc_n buffers"
}
