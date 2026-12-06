# Source last in PRE_DETAIL_PLACE_TCL. Preserve fixed geometry and let ORFS run
# detailed_placement and its ordinary placement checks on the resulting sites.
namespace eval svc_site_pack {}

proc svc_site_pack::rank_paths {} {
    set rank {}
    set priority 0
    estimate_parasitics -placement
    foreach path [find_timing_paths -path_delay max -slack_max 0 -group_path_count 3000 \
                      -endpoint_path_count 1 -sort_by_slack] {
        foreach pt [get_property $path points] {
            set pin [get_full_name [get_property $pt pin]]
            set slash [string last / $pin]
            if {$slash < 0} continue
            set name [string range $pin 0 $slash-1]
            if {![dict exists $rank $name]} { dict set rank $name $priority }
        }
        incr priority
    }
    return $rank
}

proc svc_site_pack::obstacle {file box} {
    puts $file [list F [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
}

proc svc_site_pack::collect {block file} {
    if {[llength [$block getRegions]]} {
        error "SVC_SITE_PACK cannot honor placement regions"
    }
    set site NULL
    foreach row [$block getRows] {
        set row_site [$row getSite]
        if {$site eq "NULL"} {set site $row_site}
        set pitch [$row_site getWidth]
        if {$site ne $row_site || [$row getDirection] ne "HORIZONTAL" ||
            [$row getSpacing] ni [list 0 $pitch] || [$row getOrient] ni {MX R0}} {
            error "SVC_SITE_PACK unsupported row [$row getName]"
        }
        lassign [$row getOrigin] x y
        puts $file [list R $x $y $pitch [$row getSiteCount] [$row_site getHeight] [$row getOrient]]
    }
    foreach obstacle [$block getBlockages] {
        if {![$obstacle isSoft]} {obstacle $file [$obstacle getBBox]}
    }
    set rank [rank_paths]
    set movable {}
    foreach inst [$block getInsts] {
        set master [$inst getMaster]
        set box [$inst getBBox]
        if {[$master isBlock] || [$inst getPlacementStatus] in {FIRM FIXED LOCKED COVER}} {
            obstacle $file $box
            continue
        }
        if {[$master getSite] ne $site || [$master getHeight] != [$site getHeight]} {
            error "SVC_SITE_PACK unsupported movable master [$master getName]"
        }
        set name [$inst getName]
        if {[dict exists $rank $name]} {
            set priority [dict get $rank $name]
        } elseif {[regexp {(^|/)(wire|load_slew|fanout|rebuffer|gain)[0-9]+$} $name]} {
            set priority 100001
        } else {
            set priority 100000
        }
        puts $file [list C [$box xMin] [$box yMin] [$master getWidth] [$master getHeight] $priority]
        lappend movable $inst
    }
    return $movable
}

proc svc_site_pack::run {src work} {
    file mkdir $work
    set file [open $work/rows.in w]
    try {set movable [collect [ord::get_db_block] $file]} finally {close $file}

    # Compile the shipped source in the same image that executes the packer.
    exec g++ -std=c++17 -O2 $src -o $work/pack
    puts [exec $work/pack $work/rows.in $work/seats.out]
    set file [open $work/seats.out r]
    set seated 0
    try {
        while {[gets $file line] >= 0} {
            lassign $line id x y orient
            set inst [lindex $movable $id]
            $inst setOrient $orient
            $inst setLocation $x $y
            $inst setPlacementStatus PLACED
            incr seated
        }
    } finally {close $file}
    if {$seated != [llength $movable]} {error "SVC_SITE_PACK incomplete seat coverage"}
    check_placement
    puts "SVC_SITE_PACK legal movable instances $seated"
}
svc_site_pack::run [file join [file dirname [info script]] svc_site_pack.cpp] \
    [file join $::env(OBJECTS_DIR) svc_site_pack]
