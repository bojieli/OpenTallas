proc shape_key {obstruction} {
    set box [$obstruction getBBox]
    return [list [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
}

read_db /probe/candidate.odb
set block [ord::get_db_block]
set saved {}
set m9_before 0
foreach obstruction [$block getObstructions] {
    set key [shape_key $obstruction]
    dict lappend saved $key $obstruction
    if {[lindex $key 0] eq "M9"} { incr m9_before }
}

source /kit/grt_pg_replay.tcl
ot_grt_pg_replay_config /kit
set ::env(MAX_ROUTING_LAYER) M9
source /kit/pg_track_truth.tcl
ot_pgtt_add
if {[llength $::ot_pgtt_obs] != 2728} {
    error "replayed temporary obstruction census differs from source GRT log"
}
set remove {}
foreach obstruction $::ot_pgtt_obs {
    set key [shape_key $obstruction]
    if {[lindex $key 0] ni {M5 M6 M7} || ![dict exists $saved $key] || ![llength [dict get $saved $key]]} {
        error "could not match saved temporary obstruction: $key"
    }
    set matches [dict get $saved $key]
    lappend remove [lindex $matches end]
    dict set saved $key [lrange $matches 0 end-1]
}
ot_pgtt_remove
foreach obstruction $remove { odb::dbObstruction_destroy $obstruction }
set m9_after 0
foreach obstruction [$block getObstructions] {
    if {[lindex [shape_key $obstruction] 0] eq "M9"} { incr m9_after }
}
if {$m9_before != $m9_after || $m9_after == 0} {
    error "M9 obstruction census changed or empty"
}

source /kit/grt_post.tcl
set guided 0
set guides 0
foreach net [$block getNets] {
    set count [llength [$net getGuides]]
    if {$count > 0} { incr guided }
    incr guides $count
}
puts "SVCRT_M9_GUIDE_CHECK guided_nets=$guided guides=$guides driver_routes=[grt::have_routes] gcell_grid=[$block getGCellGrid]"
if {$guided != 395276 || $guides != 5400480} {
    error "recovered database changed the verified global guide census"
}
write_db /probe/prepared_grt.odb
puts "SVCRT_M9_PREPARED guided_nets=$guided guides=$guides removed=[llength $remove] m9_preserved=$m9_after"
