# SERDES-ECO 12-05 (arm4 recipe): after the ORFS finish, before abstract / merged DRC / sign-off, make the exported 6_final.* ONE database.
# 1. ot_output_net_identity (post_route_drv/output_net_identity.tcl): an output BTerm moved onto an inserted output delay buffer's net must
#    not leave the old internal net carrying the port name, or write_verilog aliases the old driver onto the port (alias cycle,
#    netlist_alias FAIL on serdes fwd pads).  Only internal net NAMES change.
# 2. 6_final.odb / .v / .def are written from that same database (".bind" files; serdes_final_bind.py swap moves them over).
# 3. check_antennas on it (count -> final_bind.antenna.json).
set base [file dirname [lindex [glob /work/run/results/asap7/*/base/6_final.odb] 0]]
read_db $base/6_final.odb
source /work/output_net_identity.tcl
set n [ot_output_net_identity]
if {$n > 0} {
  write_db $base/6_final.odb.bind
  write_verilog $base/6_final.v.bind
  write_def $base/6_final.def.bind
}
set ant -1
if {[catch {check_antennas} a]} { puts "OT_ANT_ERROR $a" } else { set ant $a; puts "OT_ANT_NETS $a" }
set f [open /work/final_bind.antenna.json w]
puts $f "{\"renamed\": $n, \"antenna_nets\": $ant}"
close $f
puts SERDES_FINAL_BIND_DONE
