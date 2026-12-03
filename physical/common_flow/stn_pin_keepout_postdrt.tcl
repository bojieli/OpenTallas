# POST_DETAIL_ROUTE form of stn_pin_keepout.tcl: save the router database first (SIGNOFF-INTEG A), then remove the keepout
# OT_PREHOOK (SIGNOFF-INTEG A): at POST_DETAIL_ROUTE keep the router's database before any hook edits it; the sign-off compares with it
if {![info exists ::ot_prehook_saved] && [info exists ::all_args] && [lsearch -exact $::all_args -output_drc] >= 0} {
  set ::ot_prehook_saved 1
  write_db $::env(RESULTS_DIR)/5_2_route.prehook.odb
  puts "OT_PREHOOK_ODB sha1 [lindex [exec sha1sum $::env(RESULTS_DIR)/5_2_route.prehook.odb] 0] 5_2_route.prehook.odb"
}
source /src/physical/common_flow/stn_pin_keepout.tcl
