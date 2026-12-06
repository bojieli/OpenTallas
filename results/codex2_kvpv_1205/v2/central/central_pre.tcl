source /work/pg_connect.tcl
ot_pg_require_bound central_reloaded_CTS
source /work/exact_pre.tcl
rename ::global_route ::central_original_route
proc global_route {args} {
    set rc [catch {uplevel 1 [list ::central_original_route {*}$args]} value opt]
    if {$rc} {return -options $opt $value}
    if {![info exists ::central_saved_pass] && [info exists ::ot_gcf::done] && $::ot_gcf::done &&
        [lsearch -exact $args -end_incremental]<0 && [lsearch -exact $args -start_incremental]<0} {
        set ::central_saved_pass 1
        write_guides /out/pre_repair.guide
        write_db /out/pre_repair.odb
        puts "CENTRAL_SAVED complete merged pre-repair signal guides and DB"
    }
    return $value
}
