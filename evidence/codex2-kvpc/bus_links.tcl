read_db /out/input.odb
source /out/geometry_procs.tcl
set b [ord::get_db_block]
set mac [$b findInst {u_bound.u_kvpc3}]
set output [open /out/bus.tsv w]
proc trace {bit stage dest start} {
    global output
    if {$dest eq "NULL"} {return}
    set pins [list $dest]; set p $dest
    for {set i 0} {$i<140} {incr i} {
        if {[catch {set out [driver [$p getNet]]}]} break
        lappend pins $out
        set cell [$out getInst]; set master [[$cell getMaster] getName]
        if {![regexp {^(BUF|INV|HB[0-9]*)x} $master]} break
        set p [$cell findITerm A]
    }
    foreach pin $pins {
        set inst [$pin getInst]
        set actual [$inst getName]
        set kind [[$inst getMaster] getName]
        set clk {}
        if {[string match DFF* $kind]} {set clk [[[$inst findITerm CLK] getNet] getName]}
        puts $output [join [list $bit $stage $start $actual [[$pin getMTerm] getName] $kind {*}[center $pin] $clk [llength [[$pin getNet] getITerms]]] \t]
    }
}
foreach i [$b getInsts] {
    set name [string map [list "\\" ""] [$i getName]]
    if {![regexp {^u_bound.u_y_xd_kvpc3_i_next_0_([01])\.q\[([0-9]+)\]} $name -> stage bit]} continue
    trace $bit $stage [$i findITerm D] $name
    if {$stage == 1} {
        set pin [$mac findITerm [format {i_next[%d]} $bit]]
        if {$pin eq "NULL"} {set pin [$mac findITerm [format {i_next\[%d\]} $bit]]}
        trace $bit macro $pin $name
    }
}
close $output
