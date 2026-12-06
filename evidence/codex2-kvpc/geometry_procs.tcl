proc center {pin} {
    set box [$pin getBBox]
    return [list [expr {([$box xMin]+[$box xMax])/2}] [expr {([$box yMin]+[$box yMax])/2}]]
}
proc driver {net} {
    set outputs {}
    foreach pin [$net getITerms] {
        if {[[$pin getMTerm] getIoType] eq "OUTPUT"} {lappend outputs $pin}
    }
    if {[llength $outputs] != 1} {error "ambiguous driver [$net getName]"}
    return [lindex $outputs 0]
}
