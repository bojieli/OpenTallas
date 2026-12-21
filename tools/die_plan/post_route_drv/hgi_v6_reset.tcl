# Private HGI V6 i3 placement experiment. Source only defines the command.
# Call hgi_v6_reset::split in a fresh disposable session after read_db.
# On error discard that session. On success, reroute all three returned net
# names via OT_HEI_EXTRA_NETS and an empty (header only) OT_HEI_CELLS file.
# Regenerate the netlist, check equivalence, DRC, PG and all timing corners.
namespace eval hgi_v6_reset {
    proc inst {b name master} {
        set i [$b findInst $name]
        if {$i eq "NULL" || ![$i isPlaced] || [[$i getMaster] getName] ne $master} {
            error "unexpected or missing $name (expected $master)"
        }
        return $i
    }
    proc signal {i pin} {
        set it [$i findITerm $pin]
        if {$it eq "NULL"} {error "missing [$i getName]/$pin"}
        set n [$it getNet]
        if {$n eq "NULL" || [$n isSpecial] || [$n getNonDefaultRule] ne "NULL" || [$n getSigType] ne "SIGNAL" ||
            [llength [$n getBTerms]] || [llength [$n getSWires]]} {
            error "expected internal signal at [$i getName]/$pin"
        }
        return $n
    }
    proc fanout {net driver loads} {
        set names {}
        foreach it [$net getITerms] {
            set name "[[$it getInst] getName]/[[$it getMTerm] getName]"
            set dir [expr {$name eq $driver ? "OUTPUT" : "INPUT"}]
            if {[[$it getMTerm] getIoType] ne $dir} {error "wrong direction $name"}
            lappend names $name
        }
        if {[lsort $names] ne [lsort [linsert $loads 0 $driver]]} {
            error "unexpected connections on [$net getName]"
        }
    }

    # Consume only a complete, same-row span of spacers. No active cell,
    # fixed object or partial filler is removed. Prefer the nearest span.
    proc seat {b sink inv} {
        lassign [$sink getLocation] sx sy
        set m [$inv getMaster]
        set w [$m getWidth]
        set step [$b getDbUnitsPerMicron]
        set sites {}
        foreach i [$b getInsts] {
            lassign [$i getLocation] x y
            if {abs($sx-$x)+abs($sy-$y)>10*$step} continue
            set fm [$i getMaster]
            if {[$fm getType] ne "CORE_SPACER" || [$i isFixed] || ![$i isPlaced] ||
                [$fm getWidth] <= 0 ||
                [$fm getHeight] != [$m getHeight] || [$i getOrient] ni {R0 MX}} continue
            set ok 1
            foreach t [$i getITerms] {
                set mt [$t getMTerm]
                if {[$mt getSigType] ni {POWER GROUND} || [$t getNet] eq "NULL" ||
                    [[$t getNet] getName] ne [$mt getName] || [$mt getName] ni {VDD VSS}} {set ok 0}
            }
            if {$ok} {dict set sites [list $x $y [$i getOrient]] $i}
        }
        set choices {}
        dict for {key i} $sites {
            lassign $key x y orient
            set span {}
            set px $x
            while {$px < $x+$w && [dict exists $sites [list $px $y $orient]]} {
                set f [dict get $sites [list $px $y $orient]]
                lappend span $f
                incr px [[$f getMaster] getWidth]
            }
            if {$px == $x+$w} {
                lappend choices [list [expr {abs($sx-$x)+abs($sy-$y)}] $x $y $orient $span]
            }
        }
        if {![llength $choices]} {error "no exact local spacer span"}
        return [lindex [lsort -integer -index 0 $choices] 0]
    }

    proc split {} {
        set b [ord::get_db_block]
        set root u_bound.u_rrl_401
        set name v6_ft2_rst_inv
        set branch v6_ft2_rst_local
        if {[$b findInst $name] ne "NULL" || [$b findNet $branch] ne "NULL"} {
            error "existing split"
        }
        set q [inst $b {u_bound.u_rrl_401/q$_DFF_P_} DFFHQNx3_ASAP7_75t_R]
        set source [signal $q QN]
        set n $source
        set driver "[$q getName]/QN"
        # Walk the complete noninverting buffer chain. A logic gate, extra
        # sink or changed polarity anywhere disqualifies this experiment.
        for {set k 0} {$k < 15} {incr k} {
            set loads {}
            foreach it [$n getITerms] {
                if {[$it isInputSignal]} {lappend loads [$it getInst]}
            }
            if {[llength $loads] != 1} {error "unexpected buffer fanout"}
            set i [lindex $loads 0]
            if {![regexp {^BUFx(2|6f|12|12f|16f)_ASAP7_75t_(L|SL)$} [[$i getMaster] getName]]} {
                error "unexpected reset chain master"
            }
            fanout $n $driver [list "[$i getName]/A"]
            if {$k == 0} {set first "[$i getName]/A"}
            set driver "[$i getName]/Y"
            set n [signal $i Y]
        }
        set inv [inst $b $root/_1_ INVx3_ASAP7_75t_R]
        fanout $n $driver [list "$root/_1_/A"]
        set old [signal $inv Y]
        set remote [inst $b place238879 BUFx6f_ASAP7_75t_L]
        set remotePin "[$remote getName]/A"
        set pins {}
        set loads {}
        foreach bit {6 7} {
            set s [inst $b [format {u_bound.u_ft_ft2_o_%d/eq$_DFF_PN0_} $bit] DFFASRHQNx1_ASAP7_75t_R]
            lassign [$q getLocation] x y
            lassign [$s getLocation] a c
            if {abs($x-$a)+abs($y-$c)>80*[$b getDbUnitsPerMicron]} {error "distant FT2 sink"}
            lappend pins [$s findITerm RESETN]
            lappend loads "[$s getName]/RESETN"
        }
        fanout $old "$root/_1_/Y" [linsert $loads 0 $remotePin]
        set rails {}
        foreach rail {VDD VSS} kind {POWER GROUND} {
            set r [[$inv findITerm $rail] getNet]
            if {$r eq "NULL" || [$r getSigType] ne $kind || [$r getName] ne $rail} {
                error "invalid $rail connection"
            }
            dict set rails $rail $r
        }
        lassign [seat $b $s $inv] distance x y orient fillers
        foreach f $fillers {odb::dbInst_destroy $f}
        set clone [odb::dbInst_create $b [$inv getMaster] $name]
        $clone setOrient $orient
        $clone setLocation $x $y
        $clone setPlacementStatus PLACED
        dict for {rail r} $rails {[$clone findITerm $rail] connect $r}
        set local [odb::dbNet_create $b $branch]
        $local setSigType SIGNAL
        [$clone findITerm A] connect $source
        [$clone findITerm Y] connect $local
        foreach p $pins {$p disconnect; $p connect $local}
        fanout $source "[$q getName]/QN" [list $first "$name/A"]
        fanout $local "$name/Y" $loads
        fanout $old "$root/_1_/Y" [list $remotePin]
        foreach net [list $source $old] {
            set w [$net getWire]
            if {$w ne "NULL"} {odb::dbWire_destroy $w}
            foreach g [$net getGuides] {odb::dbGuide_destroy $g}
        }
        check_placement -verbose
        return [list [$source getName] [$old getName] $branch]
    }
}
