read_db /out/input.odb
source /out/geometry_procs.tcl
set b [ord::get_db_block]
set root [$b findInst _068528_]
if {![string match AO21* [[$root getMaster] getName]]} {error "fault guard changed"}
set sink [$root findITerm A2]
puts "sink [$root getName]/A2 [center $sink]"
set todo [list [$sink getNet]]
set seen {}
set leaves {}
while {[llength $todo]} {
    set net [lindex $todo end]
    set todo [lreplace $todo end end]
    if {[dict exists $seen [$net getId]]} continue
    dict set seen [$net getId] 1
    set out [driver $net]
    set inst [$out getInst]
    set name [[$inst getMaster] getName]
    if {[string match BUFx* $name]} {
        lappend todo [[$inst findITerm A] getNet]
    } elseif {[regexp {^OR[2-5]x} $name]} {
        foreach p [$inst getITerms] {
            if {[[$p getMTerm] getIoType] eq "INPUT"} {lappend todo [$p getNet]}
        }
        puts "node [$inst getName] $name [center $out]"
    } else {
        dict set leaves [$net getId] $net
        puts "leaf [$net getName] [$inst getName]/[[$out getMTerm] getName] $name [center $out]"
    }
}
puts "unique leaves [dict size $leaves]"
