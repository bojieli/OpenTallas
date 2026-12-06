source /scripts/pg.tcl
# Save the first actual global route before ORFS changes cells for timing.
# It stays an intermediate checkpoint, with its own guides and metric.
proc kvpc_preserve_grt {cmd code result op} {
    if {$code ne "0" || [lsearch -exact $cmd -global_routing]<0} return
    trace remove execution estimate_parasitics leave kvpc_preserve_grt
    set base $::env(RESULTS_DIR)
    check_placement
    write_guides $base/grt_pre_repair.guide
    write_db $base/grt_pre_repair.odb
    set fd [open $base/grt_pre_repair_timing.txt w]
    puts $fd "ORFS global-route max slack [sta::worst_slack -max] ps"
    close $fd
}
trace add execution estimate_parasitics leave kvpc_preserve_grt
