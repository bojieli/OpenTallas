puts "CODEX_RESET_BEFORE setup [pg_setup] hold [pg_hold]"
set_mode tt
set ::env(OT_SINKLAT_FILE) /work/sinks.tsv
source /work/sink_latency.tcl
unset ::env(OT_SINKLAT_FILE)
set_mode ff
estimate_parasitics -placement
puts "CODEX_RESET_AFTER setup [pg_setup] hold [pg_hold]"
pg_classes tuned /work/open-after-skew.tsv
check_placement -verbose
write_db /work/tuned.odb
