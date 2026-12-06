set lane_job /job
source /job/clk_freeze.tcl
source /job/seam_trim.tcl
proc say {msg} { puts $msg }

read_db /seed/$::env(TRIM_INPUT)
set ::clk_names {}
set expected {}
set trim_file [open "/edits/$::env(TRIM_EDITS)"]
set lines [split [read $trim_file] \n]
close $trim_file
set ::seam_trim {}
foreach line $lines {
    if {[string match {lappend ::seam_trim *} $line]} { eval $line }
}
if {![llength $::seam_trim]} { error "No parent RECT trims were identified" }

foreach edit $::seam_trim {
    lassign $edit name rect_index prior updated
    set net [[ord::get_db_block] findNet $name]
    if {$net eq "NULL" || [$net getSigType] ne "SIGNAL"} {
        error "Expected a routed signal net for $name"
    }
    set wire [$net getWire]
    if {![dict exists $expected $name]} {
        set ops {}
        for {set i 0} {$i < [$wire length]} {incr i} {
            lappend ops [list [$wire getOpcode $i] [$wire getData $i]]
        }
        dict set expected $name $ops
    }
    set decoder [odb::dbWireDecoder]
    $decoder begin $wire
    set index -1
    set found 0
    while {[set op [$decoder next]] != $odb::dbWireDecoder_END_DECODE} {
        if {$op != $odb::dbWireDecoder_RECT || [incr index] != $rect_index} { continue }
        set j [$decoder getJunctionId]
        set want [dict get $expected $name]
        foreach old $prior new $updated {
            set encoded [lindex $want $j]
            if {[lindex $encoded 1] != $old} { error "Unexpected RECT offset for $name at $j" }
            lset want $j [list [lindex $encoded 0] $new]
            incr j
        }
        dict set expected $name $want
        set found 1
        break
    }
    if {!$found} { error "RECT $rect_index missing in $name" }
}

ot_eco2_seam_trim
dict for {name ops} $expected {
    set wire [[[ord::get_db_block] findNet $name] getWire]
    if {[$wire length] != [llength $ops]} { error "Wire length changed on $name" }
    for {set i 0} {$i < [$wire length]} {incr i} {
        if {[lindex $ops $i] ne [list [$wire getOpcode $i] [$wire getData $i]]} {
            error "Unexpected wire change on $name at opcode $i"
        }
    }
    puts "TRIM_WIRE_ENCODING_VERIFIED $name [$wire length]"
}
write_db /out/trimmed.odb
write_def /out/trimmed.def

