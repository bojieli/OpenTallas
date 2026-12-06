# Use the kit's exact TT import, propagated clocks and calibrated placement RC.
set f [open /work/tt_setup_repair.tcl]
set whole [read $f]; close $f
set marker "proc ot_tt_wns {tag}"
set stop [string first $marker $whole]
if {$stop<0 || [string first $marker $whole [expr {$stop+1}]]>=0} {error "unexpected native TT script"}
eval [string range $whole 0 [expr {$stop-1}]]
set blk [ord::get_db_block]
set db [ord::get_db]
set initial [sta::worst_slack -max]
set initial_tns [sta::total_negative_slack -max]
set candidates {}
foreach pe [find_timing_paths -path_delay max -group_path_count 128 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
    if {[sta::time_sta_ui [$pe slack]] >= -38} continue
    set start [get_full_name [get_property $pe startpoint]]
    set data 0
    foreach point [get_property $pe points] {
        set pin [get_property $point pin]
        if {[get_full_name $pin] eq $start} {set data 1}
        if {!$data || [$pin is_load]} continue
        if {[catch {set term [sta::sta_to_db_pin $pin]}] || $term in {NULL {}}} continue
        if {[catch {set inst [$term getInst]}] || $inst in {NULL {}}} continue
        set master [$inst getMaster]
        set name [$master getName]
        if {![regexp {^(.*_ASAP7_75t_)(R|L)$} $name -> stem family]} continue
        set replacement [$db findMaster ${stem}SL]
        if {$replacement eq "NULL" || [$master getWidth]!=[$replacement getWidth] || [$master getHeight]!=[$replacement getHeight]} continue
        # The kit has SLVT combinational timing but RVT sequential timing.
        if {![llength [get_lib_cells -quiet */[$replacement getName]]]} continue
        if {[[$term getNet] getSigType] eq "CLOCK"} continue
        dict set candidates [$inst getId] [list $inst $master $replacement]
    }
}
set fd [open /out/changes.tsv w]
dict for {id pair} $candidates {
    lassign $pair inst master replacement
    if {![$inst swapMaster $replacement]} {error "cell swap failed: [$inst getName]"}
    puts $fd "[$inst getName]\t[$master getName]\t[$replacement getName]"
}
close $fd
puts "POLISH data-path exact-footprint swaps [dict size $candidates]"
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all kvpc_polish
ot_pg_require_bound kvpc_polish
estimate_parasitics -placement
set final [sta::worst_slack -max]
set final_tns [sta::total_negative_slack -max]
puts "POLISH native calibrated TT WNS $initial -> $final TNS $initial_tns -> $final_tns"
source /work/tt_path_dump.tcl
ot_tt_path_dump /out/polish.tsv 70
write_db /out/polish.odb
