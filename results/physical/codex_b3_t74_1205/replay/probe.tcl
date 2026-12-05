# OpenROAD 26Q3-1510-g6cb3f2b704, archived t74 court2 CTS.
# OT_T74_CTS is the input ODB, OT_T74_KIT the native kit, and OT_T74_LIBS
# a Tcl file loading its FF libraries. OT_T74_OUT is a new writable directory.
# OT_T74_ARM accepts ft6 (existing macros) or shift (rebuild the power grid).
set arm $::env(OT_T74_ARM)
if {$arm ni {ft6 shift}} { error "unknown t74 arm $arm" }
set cts $::env(OT_T74_CTS)
set sha [lindex [exec sha256sum -- $cts] 0]
if {$sha ne "9e94dee63409572f728a94efebf63f157517c0fc298bf48ca71678de349b1c8c"} {
    error "unexpected t74 input checkpoint $sha"
}
set kit $::env(OT_T74_KIT)
set out $::env(OT_T74_OUT)
set inputs [file dirname [info script]]
file mkdir $out
source $::env(OT_T74_LIBS)
read_db $cts

proc t74_move_and_legalize {path expected} {
    set block [ord::get_db_block]
    set moves [open $path r]
    set count 0
    while {[gets $moves line] >= 0} {
        lassign [split $line "\t"] name x y
        set inst [$block findInst $name]
        if {$inst eq "NULL"} { error "missing t74 instance $name" }
        $inst setPlacementStatus PLACED
        $inst setLocation $x $y
        incr count
    }
    close $moves
    if {$count != $expected} { error "expected $expected moves in $path, got $count" }
    detailed_placement
    check_placement
}
t74_move_and_legalize [file join $inputs west_moves.tsv] 640
if {$arm eq "ft6"} {
    t74_move_and_legalize [file join $inputs ft6_moves.tsv] 215
} else {
    source [file join $inputs shift_pdn.tcl]
}

set ::env(MAX_ROUTING_LAYER) M8
set ::env(MIN_ROUTING_LAYER) M2
source [file join $kit grt_layers.tcl]
set ::env(OT_PG_TRACK_TRUTH) 1
set ::env(OT_PG_TRACK_TRUTH_WIDE_SPACING) 1
source [file join $kit pg_track_truth.tcl]
ot_pgtt_add
source [file join $kit obs_gcell_cap.tcl]
ot_obsgc_add
source [file join $kit pg_pair_cap.tcl]
ot_pgcap_add
global_route -congestion_report_file [file join $out congestion.rpt] -congestion_iterations 50 -congestion_report_iter_step 5 -allow_congestion -verbose
write_db [file join $out west_grt.odb]
write_guides [file join $out route.guide]
ot_pgtt_remove
write_db [file join $out west_drt.odb]
