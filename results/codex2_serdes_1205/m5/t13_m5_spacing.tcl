# Run after read_db on the S81 t13 routed seed or a descendant retaining these two wires.
# Preserve the existing signal wires; append two small touching M5 rectangles.
proc ot_s81_t13_m5_spacing {} {
    set blk [ord::get_db_block]
    set tech [[ord::get_db] getTech]
    if {[$blk getName] ne "s81p_serdes__t13" || [$blk getDbUnitsPerMicron] != 1000} {
        error "T13_M5_WRONG_BLOCK [$blk getName] dbu [$blk getDbUnitsPerMicron]"
    }
    set metal [$tech findLayer M5]
    if {$metal eq "NULL"} { error "T13_M5_MISSING_LAYER" }
    set verified {}
    foreach {bit number x y low high nops crc} {
        16 61846 1335864 820960 -114 -62 542 3050361194
        21 61648 1356264 809056  -75 -23 465  617244985
    } {
        set net NULL
        foreach pattern {{u_bound.u_core.u_dec.u_lpl_6_r.g_ck\[%d\].u_local/net%d} {u_bound.u_core.u_dec.u_lpl_6_r.g_ck[%d].u_local/net%d}} {
            set net [$blk findNet [format $pattern $bit $number]]
            if {$net ne "NULL"} { break }
        }
        if {$net eq "NULL" || [$net getITermCount] != 2 || [$net getBTermCount] != 0 || [$net getSigType] ne "SIGNAL"} {
            error "T13_M5_NET_MISMATCH $number"
        }
        set wire [$net getWire]
        if {$wire eq "NULL" || [$wire length] != $nops} {
            error "T13_M5_SOURCE_WIRE_MISMATCH $number expected_opcodes $nops"
        }
        set prefix {}
        for {set k 0} {$k < $nops} {incr k} { lappend prefix [$wire getOpcode $k] [$wire getData $k] }
        if {[zlib crc32 $prefix] != $crc} { error "T13_M5_SOURCE_CRC_MISMATCH $number" }
        lappend verified [list $wire $prefix $nops $number $x $y $low $high]
    }
    foreach row $verified {
        lassign $row wire prefix nops number x y low high
        set encoder [odb::dbWireEncoder]
        $encoder append $wire
        $encoder newPath $metal ROUTED
        $encoder addPoint $x $y
        $encoder addRect -12 $low 12 $high
        $encoder end
        set actual {}
        for {set k 0} {$k < $nops} {incr k} { lappend actual [$wire getOpcode $k] [$wire getData $k] }
        if {$actual ne $prefix || [$wire length] != $nops+7} { error "T13_M5_INCONSISTENT_APPEND $number" }
        puts "T13_M5_PATCH net $number preserved_opcodes $nops appended 7 M5_rect_nm [list [expr {$x-12}] [expr {$y+$low}] [expr {$x+12}] [expr {$y+$high}]]"
    }
}
ot_s81_t13_m5_spacing

