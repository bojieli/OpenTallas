proc apply_joined_rects {filename helper} {
    source $helper
    set fp [open $filename]
    set table {}
    foreach line [split [string trim [read $fp]] "\n"] {
        lassign [split $line "\t"] name layer x y a b c d
        if {$a>$x || $x>$c || $b>$y || $y>$d} {error "junction outside patch $line"}
        dict lappend table $name [list $layer $x $y $a $b $c $d]
    }
    close $fp
    set block [ord::get_db_block]
    set total 0
    dict for {name edits} $table {
        set net [$block findNet $name]
        set w [$net getWire]
        set dec [odb::dbWireDecoder]
        $dec begin $w
        set points {}
        set via {}
        while {1} {
            set op [$dec next]
            if {$op==$odb::dbWireDecoder_END_DECODE} break
            if {$op==4} {lassign [$dec getPoint] x y}
            if {$op==5} {lassign [$dec getPoint_ext] x y}
            if {$op in {4 5 6 7}} {
                set layer [[$dec getLayer] getName]
                dict set points [list $layer $x $y] [$dec getJunctionId]
                if {$op in {6 7}} {dict set via [list $x $y] yes}
            }
        }
        set types [ot_clk_wire_types $net]
        if {$types ni {{96} {64}}} {error "wire type $name $types"}
        set wt [expr {$types eq {64}?"FIXED":"ROUTED"}]
        set ops [ot_clk_wire_ops $net]
        set nw [odb::dbWire_create $block]
        set enc [odb::dbWireEncoder]
        $enc begin $nw
        set props {}
        foreach a $ops {
            if {[lindex $a 0] eq "wireProperty"} {lappend props [lrange $a 1 2]; continue}
            if {[string match newPath* [lindex $a 0]]} {set i [lsearch -exact $a FIXED]; lset a $i $wt}
            $enc {*}$a
        }
        foreach e $edits {
            lassign $e layer x y a b c d
            if {![dict exists $via [list $x $y]]} {error "no physical via at $name $layer $x $y"}
            set key [list $layer $x $y]
            if {![dict exists $points $key]} {error "missing raw junction $name $layer $x $y"}
            $enc newPath [dict get $points $key] $wt
            $enc addRect [expr {$a-$x}] [expr {$b-$y}] [expr {$c-$x}] [expr {$d-$y}]
        }
        $enc end
        foreach p $props {if {![$nw setProperty {*}$p]} {error "failed restoring property $name"}}
        for {set i 0} {$i<[$w length]} {incr i} {
            if {[$w getOpcode $i]!=[$nw getOpcode $i] || [$w getData $i]!=[$nw getData $i]} {error "unexpected change to prefix $name $i"}
        }
        # Re-read the entire appended branches and match their decoded geometry and layer.
        set verify {}
        $dec begin $nw
        while {1} {
            set op [$dec next]
            if {$op==$odb::dbWireDecoder_END_DECODE} break
            if {$op==4} {lassign [$dec getPoint] x y}
            if {$op==5} {lassign [$dec getPoint_ext] x y}
            if {$op!=8} continue
            set i [$dec getJunctionId]
            if {$i<[$w length]} continue
            set abs {}
            foreach o {0 1 2 3} {lappend abs [expr {[$nw getData [expr {$i+$o}]]+($o%2?$y:$x)}]}
            lappend verify [list [[$dec getLayer] getName] $x $y {*}$abs]
        }
        if {$verify ne $edits} {error "attached shape mismatch $name: $verify vs $edits"}
        odb::dbWire_destroy $w
        $nw attach $net
        incr total [llength $edits]
    }
    puts "JOINED_REAL_VIA $total"
}
