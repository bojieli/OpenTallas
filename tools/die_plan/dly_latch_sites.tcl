# Exact opt-in DLY latch sites. The post-spread pass seats existing cells;
# the pre-CTS pass checks the stock assignment without changing any nets.
namespace eval ot_dly_site {
    proc die_error {message} { error "OT_DLY_LATCH_SITE $message" }

    # DLY-SITE-LEAD (FRK-DPL 12-03, kv3_pv_v6): kit_dly_ram names a RAM lead chain u_pd<L>_ram_<chunk>_<bit>, L = the
    # pin -> RAM stage count at THIS kit's macro site; a later plan moves the macro, L changes and the chain does not (pv_v6:
    # 75 rows named pd3_ram_pdram_3_*, the netlist pd2_ram_pdram_3_*).  A table name that is not in the block resolves to
    # the one instance that differs from it in L only; none or several: the name stays and the check fails as before.
    proc lead_key {name} {
        # DLY-SITE-LEAD-ASTK (12-12, kv3_pv_v6): the same lead drift hits the station-chain latches
        # u_[fl_]pd<L>_<chain>_sg<n> (astk chains, no _ram_ in the name)
        # DLY-SITE-DEPTH (12-12, kv3_pv_v6): a pvg<g>_p<k>_<depth>_sg<n> chain also drifts in <depth> (the ASTK chain stage count of
        # the bound plan: table _50, netlist _67/_79/_86/_92).  The depth is wildcarded too; it stays unique per (bit, pvg, p).
        if {[regexp {^(.*u_(?:fl_)?pd)[0-9]+(_.*_pvg[0-9]+_p[0-9]+_)[0-9]+(_sg[0-9]+(?:[./].*)?)$} $name -> pre mid post]} {
            return "$pre#$mid#$post"
        }
        if {![regexp {^(.*u_(?:fl_)?pd)[0-9]+(_ramw?_.*|_.*_sg[0-9]+(?:[./].*)?)$} $name -> pre post]} { return "" }
        return "$pre#$post"
    }

    # DLY-SITE-SPELL (12-16, kv3_pv_v6 KV-PV6): a D1 dly_keep flop is named <chain>_sg<n>.q$_DFF_P_ or <chain>_sg<n>.r[0]$_DFF_P_
    # depending on the synthesis image (ot6 + rt 6a99adab8d0f: .q; the 12-13 canary: .r[0]); odb stores the brackets escaped.
    # flop_spellings -> every spelling of that flop, exact name first; {} when the name is not a dly_keep flop.
    proc flop_spellings {name} {
        if {![regexp {^(.*_sg[0-9]+)\.(?:q|r\\?\[0\\?\])(\$_DFF_P_)$} $name -> head tail]} { return {} }
        return [list $name $head.q$tail "$head.r\\\[0\\\]$tail" "$head.r\[0\]$tail"]
    }

    # the spelling-neutral form of a name (flop spelling replaced by a token); other names unchanged
    proc neutral {name} {
        regsub {\.(?:q|r\\?\[0\\?\])(\$_DFF_P_)$} $name {.@F@\1} name
        return $name
    }

    proc resolve {block name} {
        variable leads
        if {[$block findInst $name] ne "NULL"} { return $name }
        # same-lead spelling alternates: one other spelling resolves; two different instances is a netlist we cannot judge
        set hits {}
        foreach cand [lrange [flop_spellings $name] 1 end] {
            set i [$block findInst $cand]
            if {$i ne "NULL" && [lsearch -exact -index 0 $hits $i] < 0} { lappend hits [list $i $cand] }
        }
        if {[llength $hits] > 1} {
            die_error "ambiguous flop spelling for $name: [join [lmap h $hits {lindex $h 1}] { and }]"
        }
        if {[llength $hits] == 1} { return [lindex $hits 0 1] }
        set key [lead_key [neutral $name]]
        if {$key eq ""} { return $name }
        if {![info exists leads]} {
            set leads [dict create]
            foreach i [$block getInsts] {
                set n [$i getName]
                set k [lead_key [neutral $n]]
                if {$k ne ""} { dict lappend leads $k $n }
            }
        }
        if {![dict exists $leads $key] || [llength [dict get $leads $key]] != 1} { return $name }
        return [lindex [dict get $leads $key] 0]
    }

    # DLY-SITE-DRIVE (FRK-DPL 12-03, kv3_pv_v6): OT_DLY_SPREAD_REPAIR (repair_design) resizes a listed latch before the
    # place seat (75 DLLx1 -> DLLx2).  Same latch function (DLL / DHL), other drive / Vt: back to the reviewed master.
    # Any other master (a flop swap, the other phase) still fails the check.
    proc restore_master {i master} {
        set have [[$i getMaster] getName]
        if {$have eq $master || ![regexp {^(D[HL]L)x} $have -> a] || ![regexp {^(D[HL]L)x} $master -> b] || $a ne $b} { return 0 }
        set m [[ord::get_db] findMaster $master]
        if {$m eq "NULL" || ![$i swapMaster $m]} { return 0 }
        return 1
    }

    proc cell {block name pattern} {
        set i [$block findInst $name]
        if {$i eq "NULL" || ![regexp $pattern [[$i getMaster] getName]]} {
            die_error "missing or wrong master for $name"
        }
        return $i
    }

    proc signal_net {i pin} {
        set t [$i findITerm $pin]
        if {$t eq "NULL" || [$t getNet] eq "NULL" || [[$t getNet] getSigType] ne "SIGNAL"} {
            die_error "missing signal [$i getName]/$pin"
        }
        return [$t getNet]
    }

    proc buffer {inst} {
        return [regexp {^(BUF|INV|HB)} [[$inst getMaster] getName]]
    }

    proc buffer_net {i want} {
        set ns {}
        foreach t [$i getITerms] {
            if {($want eq "in" && ![$t isInputSignal]) || ($want eq "out" && ![$t isOutputSignal])} continue
            set n [$t getNet]
            if {$n ne "NULL" && [$n getSigType] eq "SIGNAL"} { lappend ns $n }
        }
        if {[llength $ns] != 1} { die_error "ambiguous repeater [$i getName]/$want" }
        return [lindex $ns 0]
    }

    proc check_data {latch launch capture} {
        set n [signal_net $latch D]
        set walked {}
        for {set depth 0} {$depth < 40} {incr depth} {
            if {[dict exists $walked $n]} { die_error "cycle before [$latch getName]" }
            dict set walked $n 1
            set drivers {}
            foreach t [$n getITerms] {
                if {[$t isOutputSignal]} { lappend drivers [$t getInst] }
            }
            if {[llength $drivers] != 1 || [llength [$n getBTerms]]} {
                die_error "ambiguous data launch before [$latch getName]"
            }
            set i [lindex $drivers 0]
            if {$i eq $launch} break
            if {![buffer $i]} { die_error "wrong data launch before [$latch getName]: [$i getName]" }
            set n [buffer_net $i in]
        }
        if {$depth >= 40} { die_error "deep data launch before [$latch getName]" }

        set n [buffer_net $latch out]
        set end [signal_net $capture D]
        set walked {}
        for {set depth 0} {$depth < 40} {incr depth} {
            if {[dict exists $walked $n]} { die_error "cycle after [$latch getName]" }
            dict set walked $n 1
            set loads {}
            foreach t [$n getITerms] {
                if {[$t isInputSignal] && ![$t isOutputSignal]} { lappend loads $t }
            }
            if {[llength $loads] != 1 || [llength [$n getBTerms]]} {
                die_error "ambiguous data capture after [$latch getName]"
            }
            set t [lindex $loads 0]
            set i [$t getInst]
            if {$i eq $capture && $n eq $end && [[$t getMTerm] getName] eq "D"} { return }
            if {![buffer $i]} { die_error "wrong data capture after [$latch getName]: [$i getName]" }
            set n [buffer_net $i out]
        }
        die_error "deep data capture after [$latch getName]"
    }

    proc box {rect} {
        return [list [$rect xMin] [$rect yMin] [$rect xMax] [$rect yMax]]
    }

    proc overlaps {a b} {
        lassign $a x0 y0 x1 y1
        lassign $b u0 v0 u1 v1
        return [expr {$x0 < $u1 && $u0 < $x1 && $y0 < $v1 && $v0 < $y1}]
    }

    # name of the net on an instance's CLK pin, "none" when it has none (for messages only)
    proc clk_net_name {i} {
        set pin [$i findITerm CLK]
        if {$pin eq "NULL" || [$pin getNet] eq "NULL"} { return none }
        return [[$pin getNet] getName]
    }

    proc check_tap {block i tap} {
        set root [$block findBTerm $tap]
        set pin [$i findITerm CLK]
        if {$root eq "NULL" || $pin eq "NULL" || [$root getNet] eq "NULL" ||
            [$pin getNet] ne [$root getNet]} {
            set want [expr {$root eq "NULL" || [$root getNet] eq "NULL" ? "none" : [[$root getNet] getName]}]
            die_error "clock tap changed for [$i getName], expected $tap (net $want), found net [clk_net_name $i]"
        }
    }

    # DLY-TAP-INVARIANT (12-16, kv3_pv_v6): clock_taps.tcl hangs every hop latch on its LAUNCH station's tap, and each kit re-solves
    # its own tap grid, so the table's clk_t<N> literal is a stale record (clk_t4 here, clk_t7 in the 12-13 canary for the same rows).
    # The latch side asserts the invariant the flow enforces: the latch CLK net IS the launch flop's CLK net.
    proc check_latch_tap {i launch} {
        set lp [$i findITerm CLK]
        set sp [$launch findITerm CLK]
        if {$lp eq "NULL" || $sp eq "NULL" || [$lp getNet] eq "NULL" || [$sp getNet] eq "NULL" ||
            [$lp getNet] ne [$sp getNet]} {
            die_error "clock tap changed for [$i getName], expected the tap of its launch [$launch getName] (net [clk_net_name $launch]), found net [clk_net_name $i]"
        }
    }

    # DLY-SEAT-CHECK (12-16, kv3_pv_v6): the seat judgement shared by `run place` and `validate`.  A seat can land on a fixed object
    # when the table was recorded from an older macro arrangement (well-tap columns, FIRM station seats, macro footprints).
    # rows needed -> dict y -> list of {rect site_width site_height orient}
    proc row_sites {block needed} {
        set sites {}
        foreach row [$block getRows] {
            set rect [box [$row getBBox]]
            set y [lindex $rect 1]
            if {[dict exists $needed $y]} {
                set site [$row getSite]
                dict lappend sites $y [list $rect [$site getWidth] [$site getHeight] [$row getOrient]]
            }
        }
        return $sites
    }

    # fixed objects a seat may not touch: {box description} for block masters, FIRM/LOCKED/COVER instances, hard blockages.
    # skip: dict of instance names that are never blockers (the table's own latches)
    proc occupied_list {block skip} {
        set occupied {}
        foreach inst [$block getInsts] {
            set m [$inst getMaster]
            if {[$m isBlock] || [$inst getPlacementStatus] in {FIRM LOCKED COVER}} {
                set n [$inst getName]
                if {[dict exists $skip $n]} continue
                lappend occupied [list [box [$inst getBBox]] "[$inst getPlacementStatus] [expr {[$m isBlock] ? "macro" : "instance"}] $n ([$m getName])"]
            }
        }
        foreach blockage [$block getBlockages] {
            if {![$blockage isSoft]} { lappend occupied [list [box [$blockage getBBox]] "hard blockage"] }
        }
        return $occupied
    }

    # "x 2125.656..2125.762 um (0.106 um) y 558.090..558.360 um (0.270 um)": the intersection of two boxes, in um
    proc overlap_text {dbu a b} {
        lassign $a x0 y0 x1 y1
        lassign $b u0 v0 u1 v1
        set lx [expr {max($x0,$u0)}]; set hx [expr {min($x1,$u1)}]
        set ly [expr {max($y0,$v0)}]; set hy [expr {min($y1,$v1)}]
        return [format "x %.3f..%.3f um (%.3f um) y %.3f..%.3f um (%.3f um)" [expr {double($lx)/$dbu}] [expr {double($hx)/$dbu}] \
            [expr {double($hx-$lx)/$dbu}] [expr {double($ly)/$dbu}] [expr {double($hy)/$dbu}] [expr {double($hy-$ly)/$dbu}]]
    }

    # the one legal orientation of the row slot holding `area`, "" when none or several
    proc seat_orient {sites area} {
        lassign $area a b c d
        if {![dict exists $sites $b]} { return "" }
        set orientations {}
        foreach slot [dict get $sites $b] {
            lassign $slot rect step h orientation
            lassign $rect lo _ hi top
            if {$a >= $lo && $c <= $hi && $d <= $top && $d-$b==$h && ($a-$lo)%$step==0} {
                lappend orientations $orientation
            }
        }
        set orientations [lsort -unique $orientations]
        if {[llength $orientations] != 1} { return "" }
        return [lindex $orientations 0]
    }

    # -> list of problem messages (empty: seatable).  area = {x0 y0 x1 y1} in dbu.
    proc seat_problems {dbu sites core occupied name area} {
        lassign $area a b c d
        lassign $core ca cb cc cd
        if {$a<$ca || $b<$cb || $c>$cc || $d>$cd || ![dict exists $sites $b]} {
            return [list "outside legal rows for $name"]
        }
        if {[seat_orient $sites $area] eq ""} { return [list "off-grid or ambiguous row for $name"] }
        set hits {}
        foreach r $occupied {
            lassign $r rbox desc
            if {[overlaps $area $rbox]} { lappend hits "$desc, overlap [overlap_text $dbu $area $rbox]" }
        }
        if {[llength $hits]} {
            return [list "occupied or blocked row for $name at $a $b: blocked by [join $hits {; and by }]"]
        }
        return {}
    }

    # DLY-SEAT-CHECK: judge EVERY table row against the current block exactly as `run place` will, without moving anything,
    # and die once listing all offenders (seat, blocker, overlap in um).  Meant to run BEFORE the spread (OT_DLY_SPREAD burns
    # the place runtime; the old single die at the end of 3_5 cost the whole stage).  Rows whose instances are not in the
    # block yet are skipped (the later checks own them).
    proc validate {table} {
        set block [ord::get_db_block]
        set dbu [$block getDbUnitsPerMicron]
        set f [open $table r]
        set text [read $f]
        close $f
        variable leads
        unset -nocomplain leads
        set found {}; set skipped 0; set n 0
        set rows {}; set needed {}; set own {}
        foreach line [split [string trimright $text "\n"] "\n"] {
            set fields [split $line "\t"]
            if {[llength $fields] != 8} { lappend found "malformed table line: $line"; continue }
            incr n
            lassign $fields name master src dst tap dst_tap x_um y_um
            if {[catch {resolve $block $name} r]} { lappend found $r; continue }
            set i [$block findInst $r]
            if {$i eq "NULL"} { incr skipped; continue }
            set bad 0
            foreach {v label} [list $x_um x $y_um y] {
                if {![string is double -strict $v] || abs($v*$dbu-round($v*$dbu)) > 0.000001} {
                    lappend found "invalid $label site for $r"; set bad 1
                }
            }
            if {$bad} continue
            set x [expr {round($x_um*$dbu)}]
            set y [expr {round($y_um*$dbu)}]
            set m [$i getMaster]
            # the place pass restores the reviewed master first; judge with its footprint when the library has it
            if {![catch {[ord::get_db] findMaster $master} tm] && $tm ne "NULL" && $tm ne ""} { set m $tm }
            lappend rows [list $r $x $y [expr {$x+[$m getWidth]}] [expr {$y+[$m getHeight]}]]
            dict set needed $y 1
            dict set own $r 1
        }
        set sites [row_sites $block $needed]
        set occupied [occupied_list $block $own]
        set core [box [$block getCoreArea]]
        foreach row $rows {
            lassign $row name x y x1 y1
            set area [list $x $y $x1 $y1]
            foreach msg [seat_problems $dbu $sites $core $occupied $name $area] { lappend found $msg }
            lappend occupied [list $area "peer seat $name"]
        }
        puts "OT_DLY_LATCH_SITE validate: [llength $rows] of $n seats judged, $skipped skipped (instance not in block), [llength $found] problem(s)"
        if {[llength $found]} {
            die_error "validate: [llength $found] seat problem(s), nothing moved:\n  [join $found "\n  "]"
        }
    }

    # DLY-TAP-INVARIANT: {net -> tap port} of the block's clk_t<N> tap ports (the nets clock_taps.tcl distributes onto)
    proc tap_nets {block} {
        variable tapnets
        if {![info exists tapnets]} {
            set tapnets [dict create]
            foreach b [$block getBTerms] {
                if {[regexp {^clk_t[0-9]+$} [$b getName]] && [$b getNet] ne "NULL"} { dict set tapnets [[$b getNet] getName] [$b getName] }
            }
        }
        return $tapnets
    }

    # the tap port an instance's CLK pin hangs on; dies when it is on no tap port (NOCLK, or still the undistributed clock net),
    # the defect clock_taps.tcl counts as "without a tapped launch flop"
    proc real_tap {block i role} {
        set n [clk_net_name $i]
        set taps [tap_nets $block]
        if {$n eq "none" || ![dict exists $taps $n]} {
            die_error "clock tap changed for [$i getName], expected its $role on a clk_t<N> tap port, found net $n"
        }
        return [dict get $taps $n]
    }

    # taps the plan pins explicitly (OT_TAP_GROUP_FIXED = group:clk_tN,...): there the table literal is reviewed intent
    proc pinned_taps {} {
        set out {}
        if {[info exists ::env(OT_TAP_GROUP_FIXED)]} {
            foreach e [split $::env(OT_TAP_GROUP_FIXED) ,] { lappend out [lindex [split $e :] end] }
        }
        return $out
    }

    # the table's literal tap vs the built one.  Pinned by the plan: a HARD check (the old message).  Elsewhere the literal is a
    # per-grid record: ADVISORY line (up to 20 printed), returns 1 when it differs.
    proc literal_tap {block i literal actual role} {
        if {$literal eq $actual} { return 0 }
        if {$literal in [pinned_taps]} { check_tap $block $i $literal; return 0 }
        variable shown
        if {![info exists shown]} { set shown 0 }
        if {[incr shown] <= 20} {
            puts "OT_DLY_LATCH_SITE advisory: table $role tap $literal but [$i getName] is on $actual (plan row recorded from another tap grid)"
        }
        return 1
    }

    proc run {mode table} {
        if {$mode ni {place phase}} { die_error "unexpected mode $mode" }
        set block [ord::get_db_block]
        set dbu [$block getDbUnitsPerMicron]
        set f [open $table r]
        set text [read $f]
        close $f
        set rows {}
        set needed {}
        set names {}
        variable leads
        unset -nocomplain leads
        set renamed 0; set restored 0; set advisory 0
        variable tapnets; variable shown; unset -nocomplain tapnets shown
        foreach line [split [string trimright $text "\n"] "\n"] {
            set fields [split $line "\t"]
            if {[llength $fields] != 8} { die_error "malformed placement table" }
            lassign $fields name master src dst tap dst_tap x_um y_um
            if {[dict exists $names $name]} { die_error "repeated latch $name" }
            dict set names $name 1
            foreach v {name src dst} {
                set r [resolve $block [set $v]]
                if {$r ne [set $v]} { set $v $r; incr renamed }
            }
            set i [cell $block $name {^(DLL|DHL)}]
            if {$mode eq "place"} { incr restored [restore_master $i $master] }
            set launch [cell $block $src {^(ASYNC_)?DFF}]
            set capture [cell $block $dst {^(ASYNC_)?DFF}]
            if {[[$i getMaster] getName] ne $master} { die_error "master drift for $name" }
            check_data $i $launch $capture
            foreach {v label} [list $x_um x $y_um y] {
                if {![string is double -strict $v] || abs($v*$dbu-round($v*$dbu)) > 0.000001} {
                    die_error "invalid $label site for $name"
                }
            }
            set x [expr {round($x_um*$dbu)}]
            set y [expr {round($y_um*$dbu)}]
            if {$mode eq "phase"} {
                if {[$i getLocation] ne [list $x $y] || [$i getPlacementStatus] ni {FIRM LOCKED}} {
                    die_error "reviewed site changed for $name"
                }
                check_latch_tap $i $launch
                set at_launch [real_tap $block $launch launch]
                set at_capture [real_tap $block $capture capture]
                incr advisory [literal_tap $block $launch $tap $at_launch launch]
                incr advisory [literal_tap $block $capture $dst_tap $at_capture capture]
            } else {
                if {[$i getPlacementStatus] ni {PLACED SUGGESTED}} {
                    die_error "unexpected placement status for $name: [$i getPlacementStatus]"
                }
                lappend rows [list $name $i $x $y]
                dict set needed $y 1
            }
        }
        if {$renamed || $restored} {
            puts "OT_DLY_LATCH_SITE $mode: $renamed table names resolved to this netlist's RAM lead index, $restored resized latches restored to the reviewed master"
        }
        if {$mode eq "phase"} {
            puts "OT_DLY_LATCH_SITE phase PASS [dict size $names] rows: latch on its launch tap, launch and capture on real taps; $advisory table tap literal(s) differ from the built tap (advisory, regenerate the plan row)"
            return
        }

        set sites [row_sites $block $needed]
        set occupied [occupied_list $block {}]
        set core [box [$block getCoreArea]]
        set moves {}
        foreach row $rows {
            lassign $row name i x y
            set m [$i getMaster]
            set area [list $x $y [expr {$x+[$m getWidth]}] [expr {$y+[$m getHeight]}]]
            set bad [seat_problems $dbu $sites $core $occupied $name $area]
            if {[llength $bad]} { die_error [lindex $bad 0] }
            lappend occupied [list $area "peer seat $name"]
            lappend moves [list $i $x $y [seat_orient $sites $area]]
        }
        foreach move $moves {
            lassign $move i x y orient
            $i setOrient $orient
            $i setLocation $x $y
            $i setPlacementStatus FIRM
        }
        puts "OT_DLY_LATCH_SITE placed [llength $moves] existing latches on exact rows"
    }
}
