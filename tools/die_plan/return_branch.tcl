# Optional pre-CTS trial in a disposable placed OpenROAD database.
# Source loop_strip.tcl and this file. No hooks run on source.
#   set proposals [return_branch::propose]  ;# or supply a list of wire names
# An explicit list can include single-load tails with a tap within 100 um.
# Automatic discovery still considers only multi-load tails.
# Review the reported instance positions, logic and STA. In a separate replay:
#   return_branch::apply $reviewed           ;# exact subset of proposals
# Follow with normal unstick, DPL, check_placement, parasitics and max/min STA.
# Require eco_struct_equiv.py EQUIVALENT on the saved pre/post ODBs. On any
# error discard the trial. Never reuse a partially modified database.
#
# Shape: local tap -> shared trunk -> distant fork -> single-load wire*
# -> local tail -> one or more sinks. Keep the fork and its other loads. The
# local tap must be an ancestor through pure buffers/inverters. For odd
# inversion parity, change the local tail from a BUF to an INV at the
# same A/Y pins. No new sequential element or clock action is permitted.
namespace eval return_branch {}

proc return_branch::signal {net} {
    if {$net in {NULL {}} || [$net getSigType] ne "SIGNAL" || [$net isSpecial]
        || [$net isDoNotTouch] || [llength [$net getBTerms]]} {return 0}
    return 1
}

proc return_branch::driver {net} {
    if {![signal $net]} {return NULL}
    set out NULL
    foreach p [$net getITerms] {
        if {[$p getIoType] eq "OUTPUT"} {
            if {$out ne "NULL"} {return NULL}
            set out $p
        } elseif {[$p getIoType] ne "INPUT" || [$p isClocked]
            || [regexp -nocase {^(clk|ck|reset|rst|setn|clear|preset)} [[$p getMTerm] getName]]} {
            return NULL
        }
    }
    return $out
}

proc return_branch::kind {i} {
    if {[regexp {^(BUF|INV)x[0-9p]+f?_ASAP7_75t_(R|L|SL)$} [[$i getMaster] getName] -> k]} {return $k}
    return CELL
}

proc return_branch::output {i} {
    return [[$i findITerm Y] getNet]
}

# Independent driver and accumulated polarity, checked again after repair.
proc return_branch::key {net} {
    set parity 0
    for {set j 0} {$j < 256} {incr j} {
        set pin [driver $net]
        if {$pin eq "NULL"} {return {}}
        set cell [$pin getInst]
        set k [kind $cell]
        if {$k eq "CELL"} {
            return [list [$cell getName] [[$pin getMTerm] getName] $parity]
        }
        if {$k eq "INV"} {set parity [expr {1 - $parity}]}
        set net [[$cell findITerm A] getNet]
    }
    return {}
}

proc return_branch::position {i} {
    set r [$i getBBox]
    return [list [expr {([$r xMin] + [$r xMax])/2}] [expr {([$r yMin] + [$r yMax])/2}]]
}

# Path is ordered from tail towards source. Each entry is name, kind,
# x, y, load count, removable flag. Distance thresholds are in microns.
proc return_branch::select {path dbu} {
    if {[llength $path] < 9} {return {}}
    lassign [lindex $path 0] tail k x y loads ok
    if {!$ok || $loads < 1 || $loads > 10} {return {}}
    set limit [expr {($loads == 1 ? 100 : 150)*$dbu}]
    set parity 0
    set cut {}
    set fork {}
    foreach item [lrange $path 1 end] {
        lassign $item name k u v count ok
        set d [expr {abs($u-$x)+abs($v-$y)}]
        if {$fork eq ""} {
            if {$count == 1 && $ok} {lappend cut $name; continue}
            if {$count < 2 || $d < 1200*$dbu || [llength $cut] < 6} {return {}}
            set fork [list $name $u $v]
        } elseif {$k eq "BUF" && $d < $limit && $count <= 5} {
            return [list $tail $name $parity $loads $cut [list $x $y] $fork [list $u $v]]
        }
        if {$k eq "INV"} {set parity [expr {1-$parity}]}
    }
    return {}
}

# A SIGNAL net may feed a buffer whose OUTPUT is a clock or async
# control. Check the entire tap tree, including the shared fork and its
# other loads. Decline specialized clock / hold cells outright.
proc return_branch::data_tree {tap} {
    set pending [list [output $tap]]
    set seen {}
    for {set j 0} {$j < [llength $pending]} {incr j} {
        set net [lindex $pending $j]
        if {[driver $net] eq "NULL"} {return 0}
        set id [$net getId]
        if {[dict exists $seen $id]} {return 0}
        dict set seen $id 1
        foreach pin [$net getITerms] {
            if {[$pin getIoType] ne "INPUT"} {continue}
            set sink [$pin getInst]
            if {[regexp {^(HB|CK|ICG|CLK)} [[$sink getMaster] getName]]} {return 0}
            if {[kind $sink] ne "CELL"} {
                lappend pending [output $sink]
            }
        }
    }
    return 1
}

proc return_branch::candidate {b tail {single 1}} {
    if {![regexp {^wire[0-9]+$} $tail]} {return {}}
    set i [$b findInst $tail]
    if {$i eq "NULL" || [kind $i] ne "BUF"} {return {}}
    set initial [output $i]
    if {$initial in {NULL {}} || [llength [$initial getITerms]] < ($single ? 2 : 3)} {return {}}
    set path {}
    set visited {}
    for {set j 0} {$j < 256} {incr j} {
        set k [kind $i]
        if {$k eq "CELL"} {break}
        set n [$i getName]
        if {[dict exists $visited $n] || [$i isDoNotTouch] || [$i getPlacementStatus] ne "PLACED"
            || [regexp {(^|/)(hold|u_hdly_|u_hb)} $n]} {return {}}
        dict set visited $n 1
        set out [output $i]
        set pin [driver $out]
        if {$pin eq "NULL" || [[$pin getInst] getId] != [$i getId]} {return {}}
        set ok [expr {[regexp {^wire[0-9]+$} $n] && [ls_strippable $i]}]
        lappend path [list $n $k {*}[position $i] [expr {[llength [$out getITerms]]-1}] $ok]
        set prev [driver [[$i findITerm A] getNet]]
        if {$prev eq "NULL"} {return {}}
        set i [$prev getInst]
    }
    if {[kind $i] ne "CELL"} {return {}}
    set proposal [select $path [$b getDbUnitsPerMicron]]
    if {$proposal ne "" && ![data_tree [$b findInst [lindex $proposal 1]]]} {return {}}
    return $proposal
}

proc return_branch::propose {{tails {}}} {
    set b [ord::get_db_block]
    set explicit [expr {[llength $tails] > 0}]
    if {!$explicit} {
        foreach i [$b getInsts] {
            if {[regexp {^wire[0-9]+$} [$i getName]]} {lappend tails [$i getName]}
        }
    }
    set proposals {}
    foreach tail [lsort -unique $tails] {
        set p [candidate $b $tail $explicit]
        if {$p ne ""} {lappend proposals $p}
    }
    return $proposals
}

proc return_branch::verify {b witnesses} {
    dict for {name old} $witnesses {
        if {$old eq "" || [key [output [$b findInst $name]]] ne $old} {
            error "return_branch: driver or polarity changed at $name"
        }
    }
}

proc return_branch::apply {reviewed} {
    if {![llength $reviewed]} {error "return_branch: empty review"}
    set b [ord::get_db_block]
    set inv [[ord::get_db] findMaster INVx6_ASAP7_75t_SL]
    set witnesses {}
    set remove {}
    set used {}
    foreach row $reviewed {
        lassign $row n tap invert loads cut
        if {$row ne [candidate $b $n]} {error "return_branch: stale or invalid review at $n"}
        if {$invert && $inv eq "NULL"} {error "return_branch: missing INV master"}
        foreach name [list $n $tap {*}$cut] {
            if {[dict exists $used $name]} {error "return_branch: overlapping changes at $name"}
            dict set used $name 1
        }
        set a [key [output [$b findInst $n]]]
        set z [key [output [$b findInst $tap]]]
        if {$a eq "" || $z eq "" || [lrange $a 0 1] ne [lrange $z 0 1]
            || ([lindex $a 2] ^ [lindex $z 2]) != $invert} {
            error "return_branch: invalid ancestry at $n"
        }
        dict set witnesses $n $a
        lappend remove {*}$cut
    }
    set count [ls_remove $b $remove]
    if {$count != [llength $remove]} {error "return_branch: incomplete strip"}
    verify $b $witnesses
    set ends {}
    foreach row $reviewed {
        lassign $row n tap invert
        set tail [$b findInst $n]
        if {$invert && ![$tail swapMaster $inv]} {error "return_branch: failed to invert $n"}
        set a [$tail findITerm A]
        set upstream [$b findInst $tap]
        $a disconnect
        $a connect [output $upstream]
        lappend ends [$tail findITerm Y] [$upstream findITerm Y]
    }
    verify $b $witnesses
    set repaired [ls_repair $b $ends]
    if {$repaired != [llength $ends]} {error "return_branch: incomplete repair scope"}
    verify $b $witnesses
    puts "RETURN_BRANCH tails [llength $reviewed] removed $count repair_scope $repaired"
    return $witnesses
}
