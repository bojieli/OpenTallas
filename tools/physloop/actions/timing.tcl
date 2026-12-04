# information only: WNS of one database at one corner on the kit SDC and in-session RCX extraction (not the sign-off numbers)
foreach f $::env(ER_LIBS) { read_liberty $f }
read_db $::env(ER_DB)
read_sdc $::env(ER_SDC)
set_propagated_clock [all_clocks]
source $::env(ER_SETRC)
extract_parasitics -ext_model_file $::env(ER_RCX)
write_spef /tmp/er.spef
read_spef /tmp/er.spef
set dl $::env(ER_DELAY)
puts "ER TIMING [expr {$dl eq {max} ? {setup} : {hold}}] wns [sta::time_sta_ui [sta::worst_slack_cmd $dl]] tns [sta::time_sta_ui [sta::total_negative_slack_cmd $dl]]"
