set fd [open /work/tt_setup_repair.tcl]; set full [read $fd]; close $fd
set marker "proc ot_tt_wns {tag}"
set stop [string first $marker $full]
if {$stop<0} {error "missing kit timing frame"}
eval [string range $full 0 [expr {$stop-1}]]
source /out/geometry_procs.tcl
set fd [open /out/arcs.tsv w]
set count 0
foreach pe [find_timing_paths -path_delay max -group_path_count 128 -slack_max -30 -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack] {
    set sp [get_full_name [get_property $pe startpoint]]
    set ep [get_full_name [$pe pin]]
    set slack [expr {[$pe slack]*1e12}]
    set live 0
    foreach pt [get_property $pe points] {
        set pin [get_property $pt pin]
        set name [get_full_name $pin]
        if {$name eq $sp} {set live 1}
        if {!$live} continue
        if {[catch {set t [sta::sta_to_db_pin $pin]; set inst [$t getInst]; lassign [center $t] x y}]} continue
        set arr [get_property $pt arrival]
        puts $fd [join [list $count $slack $sp $ep $name [[$inst getMaster] getName] $x $y $arr] \t]
    }
    incr count
}
close $fd
puts "ARC_CENSUS $count failing or near-limit paths"
