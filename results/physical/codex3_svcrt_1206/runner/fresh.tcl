read_db $::env(SVC_ROUTE_DB)
drt::check_drc -output_file /audit/fresh.rpt
if {![file isfile /audit/fresh.rpt]} {error "fresh DRC report missing"}
puts "SVC_FRESH_DRC_COMPLETE"
