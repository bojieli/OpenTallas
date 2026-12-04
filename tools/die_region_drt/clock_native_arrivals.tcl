# Read routed arrivals at actual native clock inputs. The caller supplies the
# exact merged checkpoint, its SPEF, driving constraints, and liberty paths.
# NATIVE_BINDINGS_TSV rows are: original_tap partition pin provider_net.

set stdlib /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
set corner $::env(CORNER)
foreach library [glob $stdlib/*RVT_${corner}_nldm*.lib*] {
    read_liberty $library
}
if {[info exists ::env(NATIVE_ENDPOINT_LIBS)]} {
    foreach library [split $::env(NATIVE_ENDPOINT_LIBS) "\n"] {
        if {$library ne ""} { read_liberty $library }
    }
}
read_db $::env(NATIVE_ROUTED_ODB)
read_spef $::env(NATIVE_ROUTED_SPEF)
source $::env(NATIVE_CLOCK_SDC)

set block [ord::get_db_block]
set file [open $::env(NATIVE_BINDINGS_TSV) r]
set resolved {}
while {[gets $file row] >= 0} {
    if {$row eq ""} { continue }
    if {[llength $row] != 4} { error "Invalid clock binding row: $row" }
    lassign $row tap part terminal expected_net
    set inst [$block findInst $part]
    if {$inst eq "NULL"} { error "Missing native clock partition $part" }
    set iterm [$inst findITerm $terminal]
    if {$iterm eq "NULL"} { error "Missing native clock ITerm $part/$terminal" }
    set net [$iterm getNet]
    if {$net eq "NULL" || [$net getName] ne $expected_net || [$net getWire] eq "NULL"} {
        error "Unrouted or differently bound clock terminal $part/$terminal"
    }
    if {[$block findBTerm $tap] ne "NULL"} { error "Synthetic partition clock terminal retained: $tap" }
    set pin [get_pins $part/$terminal]
    if {[llength $pin] != 1} { error "Missing STA input $part/$terminal" }
    lappend resolved [list $tap $part $terminal $pin]
}
close $file
if {![llength $resolved]} { error "No native clock terminals to measure" }

# Query the actual source-to-pin path end. Pin-wide arrival_min can report the
# unconstrained default (zero) for this combinational input endpoint.
set source_name root
if {[info exists ::env(NATIVE_CLOCK_SOURCE)]} { set source_name $::env(NATIVE_CLOCK_SOURCE) }
set root [get_ports $source_name]
if {[llength $root] != 1} { error "Missing clock source $source_name" }

proc native_path_arrival {root pin mode} {
    set paths [find_timing_paths -from $root -to $pin -path_delay $mode \
                   -group_path_count 1 -endpoint_path_count 1 -unconstrained]
    if {[llength $paths] != 1} {
        error "Expected a unique source to endpoint path in mode $mode"
    }
    set path [lindex $paths 0]
    return [sta::time_sta_ui [sta::PathEnd_data_arrival_time $path]]
}

set output $::env(NATIVE_ARRIVALS_OUT)
set file [open "${output}.partial" w]
puts $file "tap\tpartition\tpin\tedge\tearly_ps\tlate_ps\tslew_max_ps"
foreach resolved_pin $resolved {
    lassign $resolved_pin tap part terminal pin
    foreach edge {rise fall} {
        set early [native_path_arrival $root $pin min_$edge]
        set late [native_path_arrival $root $pin max_$edge]
        set slew [get_property $pin slew_max_$edge]
        if {![string is double -strict $early] || ![string is double -strict $late]
            || ![string is double -strict $slew] || abs($early) >= 1.0e9
            || abs($late) >= 1.0e9 || abs($slew) >= 1.0e9 || $early > $late} {
            error "Unresolved routed arrival at $part/$terminal edge $edge"
        }
        puts $file "$tap\t$part\t$terminal\t$edge\t$early\t$late\t$slew"
    }
}
close $file
file rename -force "${output}.partial" $output
puts "OT_NATIVE_ROUTED_ARRIVALS $corner [llength $resolved]"
