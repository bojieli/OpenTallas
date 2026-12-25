read_db /w/5_2_route.odb
detailed_route -output_drc /w/C_route_drc.rpt -droute_end_iter 1 -verbose 1
write_db /w/C_out.odb
drt::check_drc -output_file /w/C_after.rpt
