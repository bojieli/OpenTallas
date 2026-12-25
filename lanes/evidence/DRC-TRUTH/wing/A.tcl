read_db /w/5_1_grt.odb
detailed_route -output_drc /w/A_route_drc.rpt -droute_end_iter 64 -verbose 1
drt::check_drc -output_file /w/A_insession.rpt
write_db /w/A_route.odb
