# Optional placement-only experiment on a disposable pre-CTS ODB.
# Source loop_strip.tcl and return_branch.tcl before this file.
# No placement changes on source or export. Use the same database on
# replay. Discard any failed trial and check Verilog and STA independently.
namespace eval repeater_rows {}

proc repeater_rows::movable {i} {
    if {$i eq "NULL" || ![regexp {(^|/)wire[0-9]+$} [$i getName]]
        || [$i getPlacementStatus] ne "PLACED" || ![ls_strippable $i]
        || [return_branch::kind $i] ne "BUF"} {return 0}
    foreach pin {A Y} {
        set n [[$i findITerm $pin] getNet]
        if {![return_branch::signal $n] || [llength [$n getITerms]] != 2
            || [return_branch::driver $n] eq "NULL"} {return 0}
    }
    return 1
}

proc repeater_rows::box {f tag b args} {
    puts $f [join [list $tag [$b xMin] [$b yMin] [$b xMax] [$b yMax] {*}$args] "\t"]
}

# All original footprints remain occupied. The graph only includes
# single-load buffers. The final control-cone guard runs again on replay.
proc repeater_rows::export {path} {
    write_snapshot [open $path {WRONLY CREAT EXCL}]
    return
}

proc repeater_rows::write_snapshot {f} {
    try {
        set b [ord::get_db_block]
        if {[llength [$b getRegions]] || [llength [$b getGroups]]} {
            error "repeater_rows: unsupported regions or groups"
        }
        set site ""
        foreach row [$b getRows] {
            set s [$row getSite]
            if {[$s getClass] ne "CORE"} {continue}
            if {$site eq ""} {
                set site [$s getName]
                puts $f "G\t[$s getWidth]\t[$s getHeight]\t[$b getDbUnitsPerMicron]"
            }
            if {[$s getName] ne $site || [$row getDirection] ne "HORIZONTAL"
                || [$row getSpacing] != [$s getWidth] || [$row getOrient] ni {R0 MX}} {
                error "repeater_rows: need one dense horizontal CORE grid"
            }
            box $f R [$row getBBox] [$row getOrient]
        }
        if {$site eq ""} {error "repeater_rows: no rows"}
        foreach blk [$b getBlockages] {box $f B [$blk getBBox]}
        set starts {}
        set driven {}
        foreach i [$b getInsts] {
            box $f B [$i getBBox]
            if {[movable $i]} {
                set a [[[$i findITerm A] getNet] getId]
                set y [[return_branch::output $i] getId]
                dict set starts $a [list $i $y]
                dict set driven $y 1
            }
        }
        set eligible {}
        # Walk each maximal chain exactly once. Cycles have no start.
        dict for {a item} $starts {
            if {[dict exists $driven $a]} {continue}
            set run {}
            set n $a
            while {[dict exists $starts $n]} {
                lassign [dict get $starts $n] i next
                lappend run $i
                set n $next
            }
            if {[llength $run] < 7} {continue}
            set head [lindex $run 0]
            if {[return_branch::key [return_branch::output $head]] eq "" || ![return_branch::data_tree $head]} {continue}
            foreach i $run {box $f W [$i getBBox] [$i getName]}
            foreach i [lrange $run 1 end-1] {dict set eligible [$i getName] 1}
            puts $f E
        }
        puts $f END
        return $eligible
    } finally {close $f}
}

proc repeater_rows::apply {path} {
    set b [ord::get_db_block]
    set scratch [file tempfile tmp]
    try {
        set eligible [write_snapshot $scratch]
        set digest [lindex [exec sha256sum -- $tmp] 0]
    } finally {file delete -force $tmp}
    set f [open $path r]
    set edits {}
    try {
        if {[gets $f] ne "SOURCE\t$digest"} {error "repeater_rows: stale source snapshot"}
        while {[gets $f line] >= 0} {
            set fields [split $line "\t"]
            if {[llength $fields] != 5} {error "repeater_rows: invalid move"}
            lassign $fields name x y X Y
            set i [$b findInst $name]
            if {![dict exists $eligible $name] || ![movable $i] || [dict exists $edits $name]
                || [$i getLocation] ne [list $x $y]
                || ![string is integer -strict $X] || ![string is integer -strict $Y]} {
                error "repeater_rows: invalid cell or source position $name"
            }
            if {[return_branch::key [return_branch::output $i]] eq "" || ![return_branch::data_tree $i]} {
                error "repeater_rows: unsafe control tree $name"
            }
            dict set edits $name [list $i $X $Y]
        }
    } finally {close $f}
    if {![dict size $edits]} {error "repeater_rows: empty move list"}
    dict for {n edit} $edits {
        lassign $edit i X Y
        $i setLocation $X $Y
    }
    check_placement -verbose
    puts "REPEATER_ROWS moved [dict size $edits] buffers"
}
