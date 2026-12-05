read_db /w/6_final.odb
write_verilog /w/final.v
drt::check_drc -output_file /w/fresh.rpt
puts DRC_CHECK_COMPLETE
