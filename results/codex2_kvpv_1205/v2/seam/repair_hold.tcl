read_db /out/pg_legal.odb
source /work/pg_connect.tcl
ot_pg_require_bound cell_delay_source
set b [ord::get_db_block]
set master [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]
if {$master eq "NULL" || [[$master findMTerm A] getIoType] ne "INPUT" || [[$master findMTerm Y] getIoType] ne "OUTPUT"} {error "unexpected hold buffer master"}
set idx 0;set cells 0
set f [open /out/sta/ff_violations.tsv]
set log [open /out/changes.tsv w]
while {[gets $f l]>=0} {
    lassign [split $l "\t"] launch path slack
    if {![regexp {^(.+)/(D|RESETN)$} $path -> name port]} {error "unknown capture $path"}
    set i [$b findInst $name]
    if {$i eq "NULL"} {
        set i [$b findInst [string map [list {[} {\[} {]} {\]}] $name]]
    }
    if {$i eq "NULL"} {error "missing $name"}
    set t [$i findITerm $port];set old [$t getNet];set net $old
    if {[$old getSigType] ne "SIGNAL" || [$old getNonDefaultRule] ne "NULL" || [$old isSpecial]} {error "protected capture net $path"}
    lassign [$i getLocation] x y
    set copies [expr {$slack < -45 ? 2 : 1}]
    for {set j 0} {$j<$copies} {incr j} {
        set n "codex2_kvpv_seam_hold_${idx}_${j}"
        set cell [odb::dbInst_create $b $master $n]
        set fresh [odb::dbNet_create $b ${n}_y]
        if {$cell eq "NULL" || $fresh eq "NULL"} {error "create failed"}
        [$cell findITerm A] connect $net
        [$cell findITerm Y] connect $fresh
        $cell setOrient [$i getOrient]
        $cell setLocation [expr {$x+2160*($j+1)}] $y
        $cell setPlacementStatus PLACED
        set net $fresh
        incr cells
    }
    $t disconnect;$t connect $net
    puts $log "$path\t$slack\t[$old getName]\t[$net getName]\t$copies"
    incr idx
}
close $f;close $log
if {$idx!=22 || $cells!=23} {error "unexpected capture/cell counts $idx $cells"}
detailed_placement -use_diamond_legalizer
check_placement -verbose
ot_pg_connect_all cell_delay_final
ot_pg_require_bound cell_delay_final
write_db /out/hold_legal.odb
puts "SEAM_HOLD_ECO captures=$idx buffers=$cells"
