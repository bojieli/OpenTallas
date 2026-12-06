# ODB input is open. Each row names a net, metal layer and full old and new patch boxes (nm).
proc apply_grow {filename helper} {
    source $helper
    set fp [open $filename r]
    set lookup {}
    foreach line [split [string trim [read $fp]] "\n"] {
        lassign [split $line "\t"] net layer x0 y0 x1 y1 u0 v0 u1 v1
        if {$x0<$u0 || $y0<$v0 || $x1>$u1 || $y1>$v1 || $u1<=$u0 || $v1<=$v0} {error "bad additive edit $line"}
        set key [list $layer $x0 $y0 $x1 $y1]
        if {[dict exists $lookup $net $key]} {error "duplicate request $line"}
        dict set lookup $net $key [list $u0 $v0 $u1 $v1]
    }
    close $fp
    set block [ord::get_db_block]
    set done 0
    dict for {name targets} $lookup {
        set net [$block findNet $name]
        set w [$net getWire]
        set types [ot_clk_wire_types $net]
        if {$types ne {96} && $types ne {64}} {error "net $name has unexpected types $types"}
        set wt [expr {$types eq {64} ? "FIXED" : "ROUTED"}]
        set dec [odb::dbWireDecoder]
        $dec begin $w
        set rectidx 0
        set ordinals {}
        set raw {}
        while {1} {
            set op [$dec next]
            if {$op == $odb::dbWireDecoder_END_DECODE} break
            if {$op==4} {lassign [$dec getPoint] x y}
            if {$op==5} {lassign [$dec getPoint_ext] x y}
            if {$op!=8} continue
            set layer [[$dec getLayer] getName]
            set j [$dec getJunctionId]
            set old {}
            for {set i 0} {$i<4} {incr i} {lappend old [$w getData [expr {$j+$i}]]}
            lassign $old a b c d
            set key [list $layer [expr {$x+min($a,$c)}] [expr {$y+min($b,$d)}] [expr {$x+max($a,$c)}] [expr {$y+max($b,$d)}]]
            if {[dict exists $targets $key]} {
                lassign [dict get $targets $key] u0 v0 u1 v1
                set new [list [expr {($a<=$c?$u0:$u1)-$x}] [expr {($b<=$d?$v0:$v1)-$y}] [expr {($a<=$c?$u1:$u0)-$x}] [expr {($b<=$d?$v1:$v0)-$y}]]
                dict set ordinals $rectidx $new
                for {set i 0} {$i<4} {incr i} {dict set raw [expr {$j+$i}] [lindex $new $i]}
                dict unset targets $key
            }
            incr rectidx
        }
        if {[dict size $targets]} {error "seed mismatch at $name: $targets"}
        set ops [ot_clk_wire_ops $net]
        set nw [odb::dbWire_create $block]
        set enc [odb::dbWireEncoder]
        $enc begin $nw
        set props {}
        set rectidx 0
        foreach a $ops {
            set typ [lindex $a 0]
            if {$typ eq "wireProperty"} {lappend props [lrange $a 1 2]; continue}
            if {[string match newPath* $typ]} {set i [lsearch -exact $a FIXED]; lset a $i $wt}
            if {$typ eq "addRect"} {
                if {[dict exists $ordinals $rectidx]} {set a [linsert [dict get $ordinals $rectidx] 0 addRect]}
                incr rectidx
            }
            $enc {*}$a
        }
        $enc end
        foreach p $props {if {![$nw setProperty {*}$p]} {error "cannot preserve wire property $name"}}
        if {[$nw length]!=[$w length]} {error "raw wire length differs on $name"}
        for {set i 0} {$i<[$w length]} {incr i} {
            set expected [$w getData $i]
            if {[dict exists $raw $i]} {set expected [dict get $raw $i]}
            if {[$nw getOpcode $i]!=[$w getOpcode $i] || [$nw getData $i]!=$expected} {error "unexpected raw wire edit $name index $i"}
        }
        odb::dbWire_destroy $w
        $nw attach $net
        incr done [dict size $ordinals]
    }
    puts "GROW_EDITED $done patches [dict size $lookup] nets"
}
