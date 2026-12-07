source /arm/clk_freeze.tcl
read_db /seed/5_1_grt.odb
set block [ord::get_db_block]
set dirty [dict create]
foreach tap {clk_c8 clk_c17} {
    set names [list "$tap\_tb1_d0"]
    for {set i 0} {$i < 8} {incr i} { lappend names "$tap\_tb0_d$i" }
    foreach name $names {
        set inst [$block findInst $name]
        if {$inst eq "NULL"} { error "Missing seated clock instance $name" }
        foreach port [$inst getITerms] {
            set net [$port getNet]
            if {$net ne "NULL" && [$net getSigType] ni {POWER GROUND}} {
                dict set dirty [$net getName] $net
            }
        }
    }
}
if {[dict size $dirty] != 20} { error "Expected the same 20 dirty clock nets" }
dict for {name net} $dirty {
    if {[$net getWire] ne "NULL" || ![llength [$net getGuides]]} {
        error "Expected guide-only physical input for $name"
    }
}
set fixed 0
set already_fixed 0
set additional_guided {}
foreach net [$block getNets] {
    if {[$net getSigType] in {POWER GROUND}} { continue }
    set name [$net getName]
    if {[dict exists $dirty $name]} { continue }
    set wire [$net getWire]
    if {$wire eq "NULL"} {
        if {[llength [$net getGuides]]} { lappend additional_guided $name }
        continue
    }
    set types [ot_clk_wire_types $net]
    if {$types eq {64}} {
        incr already_fixed
        continue
    }
    if {$types ne {96}} { error "Unexpected existing wire types $types for $name" }
    set length [$wire length]
    set tokens [ot_clk_wire_tokens $net]
    ot_clk_encode_wire $net [ot_clk_wire_ops $net] $tokens
    if {[[$net getWire] length] != $length} {
        error "Existing wire record count changed for $name"
    }
    incr fixed
    if {$fixed % 25000 == 0} { puts "FIXED_EXISTING_PROGRESS $fixed" }
}
if {[llength $additional_guided]} {
    error "Unexpected additional guide-only nets: [llength $additional_guided] [lrange $additional_guided 0 9]"
}
if {$fixed + $already_fixed < 100000} { error "Existing route inventory is incomplete" }
puts "FIXED_EXISTING_COMPLETE $fixed already_fixed $already_fixed guide_only [dict size $dirty]"
write_db /out/5_1_grt.odb
