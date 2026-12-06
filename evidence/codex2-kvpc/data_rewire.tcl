set fd [open /scripts/split_gate.tcl]; set full [read $fd]; close $fd
set stop [string first "set groups {}" $full]
if {$stop<0} {error "missing geometry helpers"}
eval [string range $full 0 [expr {$stop-1}]]
set fh [open /seed/paths.tsv]
set n 0
set removed 0
while {[gets $fh line] >= 0} {
    set fields [split $line \t]
    if {[lindex $fields 0] ne "E" || [lindex $fields 2]>=-60.0} continue
    set path [lindex $fields 1]
    if {![regexp {u_bound.u_(y_xd_kvpc3_i_next_|kvpc3/i_next|prg_kvpc2_f_8/)} $path]} continue
    set split [string last / $path]
    set instance [string range $path 0 [expr {$split-1}]]
    set pin [string range $path [expr {$split+1}] end]
    set inst [$b findInst $instance]
    if {$inst eq "NULL"} {
        set escaped [string map [list "\[" "\\\[" "\]" "\\\]"] $instance]
        set inst [$b findInst $escaped]
    }
    if {$inst eq "NULL"} {error "missing instance $instance"}
    set dest [$inst findITerm $pin]
    if {$dest eq "NULL"} {
        set pin [string map [list "\[" "\\\[" "\]" "\\\]"] $pin]
        set dest [$inst findITerm $pin]
    }
    if {$dest eq "NULL"} {error "missing sink $path"}
    set old [$dest getNet]
    set options [candidates $dest]
    if {[llength $options]==1} {puts "straight unbuffered $path"; continue}
    feed $options $inst $pin kvpc_datapath_[incr n]
    if {[[$dest getNet] getId]==[$old getId]} continue
    while {![llength [$old getBTerms]] && [llength [$old getITerms]]==1} {
        set out [driver $old]
        set orphan [$out getInst]
        if {![string match BUFx* [[$orphan getMaster] getName]] || [$orphan getPlacementStatus] ne "PLACED"} break
        set prev [[$orphan findITerm A] getNet]
        odb::dbInst_destroy $orphan
        odb::dbNet_destroy $old
        set old $prev
        incr removed
    }
}
close $fh
puts "DATA_REWIRE selected $n dead positive buffers removed $removed"
if {!$n} {error "no eligible data paths"}
set off [string first "set fixed {}" $full]
eval [string range $full $off end]
