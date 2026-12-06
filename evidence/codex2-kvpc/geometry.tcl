read_db /seed/4_cts.odb
set b [ord::get_db_block]
set units [$b getDbUnitsPerMicron]
proc coord {it} {
    set bb [$it getBBox]
    return [list [expr {([$bb xMin]+[$bb xMax])/2}] [expr {([$bb yMin]+[$bb yMax])/2}]]
}
set out [open /out/sites.tsv w]
foreach i [$b getInsts] {
    set m [[$i getMaster] getName]
    if {[string match DFF* $m]} {
        set p [$i findITerm CLK]
        if {$p ne "NULL" && [$p getNet] ne "NULL" && [string match clknet* [[$p getNet] getName]]} {
            puts $out "[join [coord $p] \t]\t[[$p getNet] getName]\t[$i getName]"
        }
    }
    if {[[$i getMaster] getType] eq "BLOCK"} {puts "obstacle [$i getName] [[$i getBBox] xMin] [[$i getBBox] yMin] [[$i getBBox] xMax] [[$i getBBox] yMax]"}
}
close $out
puts "units $units"
foreach name [list {u_bound.u_lpad_i_host_hbm_rst_n.q\[0\]$_DFF_P_} {_221474_} {u_bound.u_lrg_slg_8/_0_}] {
    set i [$b findInst $name]
    if {$i eq "NULL"} {error "instance missing $name"}
    foreach p [$i getITerms] {
        if {[$p getNet] eq "NULL" || [[$p getNet] getSigType] in {POWER GROUND}} continue
        puts "anchor $name/[[$p getMTerm] getName] [coord $p] net [[$p getNet] getName]"
        if {[[$p getMTerm] getName] in {D A B}} {
            set wire [$p getNet]
            for {set step 0} {$step<100} {incr step} {
                set ds {}
                foreach peer [$wire getITerms] {if {[[$peer getMTerm] getIoType] eq "OUTPUT"} {lappend ds $peer}}
                if {[llength $ds]!=1} break
                set driver [lindex $ds 0]
                set head [$driver getInst]
                puts "  upstream [$head getName]/[[$driver getMTerm] getName] [[$head getMaster] getName] [coord $driver]"
                if {![string match BUFx* [[$head getMaster] getName]]} break
                set wire [[$head findITerm A] getNet]
            }
        }
    }
}
