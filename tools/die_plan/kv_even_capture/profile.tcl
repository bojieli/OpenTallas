# Save actual TT GRT signal arrivals on the combinational input distribution trees.
# Output keys use the ODB spelling for exact reuse by the rank generator.
foreach lib $::env(LIBS) {read_liberty $lib}
read_db $::env(DB)
read_sdc /work/constraint.sdc
set_propagated_clock [get_clocks clk]
source /work/setRC_rcx.tcl
if {[info exists ::env(SPEF)]} {
    read_spef $::env(SPEF)
} else {
    set_routing_layers -signal M2-M7 -clock M4-M7
    set_macro_extension 0
    set_global_routing_layer_adjustment M4-M7 0
    global_route -allow_congestion -start_incremental
    global_route -allow_congestion -end_incremental
    estimate_parasitics -global_routing
}
report_worst_slack -max
set b [ord::get_db_block]
set want {}
foreach port [$b getBTerms] {
    if {[$port getIoType] ne "INPUT" || [regexp {^clk($|_)} [$port getName]]} continue
    set todo [list [$port getNet]]
    set seen {}
    while {[llength $todo]} {
        set net [lindex $todo end]
        set todo [lreplace $todo end end]
        if {[dict exists $seen $net]} continue
        dict set seen $net 1
        foreach p [$net getITerms] {
            if {[$p getIoType] ne "INPUT" || [$p getSigType] in {POWER GROUND}} continue
            set i [$p getInst]
            set dbname "[$i getName]/[[$p getMTerm] getName]"
            dict set want [string map {\\ ""} $dbname] $dbname
            if {![regexp {^(BUF|INV|HB)} [[$i getMaster] getName]]} continue
            set out [$i findITerm Y]
            if {$out ne "NULL" && [$out getNet] ne "NULL"} {lappend todo [$out getNet]}
        }
    }
}
set f [open /work/input-arrivals.tsv w]
set found 0
foreach p [get_pins -hierarchical *] {
    set name [string map {\\ ""} [get_full_name $p]]
    if {![dict exists $want $name]} continue
    set r [get_property $p arrival_max_rise]
    set v [get_property $p arrival_max_fall]
    if {![string is double -strict $r] || ![string is double -strict $v]} continue
    puts $f "[dict get $want $name]\t[expr {max($r,$v)}]"
    incr found
}
close $f
puts "PROFILE timed=$found needed=[dict size $want]"
if {$found < 0.99*[dict size $want]} {error "incomplete timing profile"}
