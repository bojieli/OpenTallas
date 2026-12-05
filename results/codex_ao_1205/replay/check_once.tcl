read_db $::env(AO_DB)
drt::check_drc -output_file $::env(AO_REPORT)
puts AO_CHECK_COMPLETE
exit
