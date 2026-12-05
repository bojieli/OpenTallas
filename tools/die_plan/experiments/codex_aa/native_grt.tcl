source /out/libs.tcl
read_db /src/5_1_grt.odb
read_sdc /src/5_1_grt.sdc
global_route -start_incremental
source /out/seat_local.tcl
global_route -end_incremental -allow_congestion -congestion_report_file /out/congestion.rpt
write_guides /out/route.guide
write_db /out/5_1_grt.odb
