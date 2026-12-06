# Reconstitute the local OR3 with the macro busy term on its own buffered wire.
set cpin [$reduction findITerm D];set cnet [$cpin getNet]
set core [$b findInst u_bound.u_u_red.u_core];set cp [$core findITerm busy];set raw [$cp getNet]
if {[signature $cnet] ne [list [$core getName] busy 0]} {error "old macro busy fanin differs"}
set nA [[$cell findITerm A] getNet];set nB [[$cell findITerm B] getNet];set nY [[$cell findITerm Y] getNet]
set o [$cell getOrient];set xy [$cell getLocation]
set n3 NULL
foreach name {OR3x4_ASAP7_75t_SL OR3x2_ASAP7_75t_SL OR3x1_ASAP7_75t_SL} {
 set n3 [$db findMaster $name]; if {$n3 ne "NULL"} break
}
if {$n3 eq "NULL"} {error "no OR3"}
set replacement [odb::dbInst_create $b $n3 cl19_busy_local_or3]
$replacement setOrient $o;$replacement setLocation {*}$xy;$replacement setPlacementStatus PLACED
proc add_pg {i} {global snapshot;foreach t [$i getITerms] {set mt [$t getMTerm];if {[$mt getSigType] in {POWER GROUND}} {$t connect [dict get $snapshot [$mt getName]]}}}
add_pg $replacement
$cpin disconnect;$cpin connect [[$reduction findITerm A] getNet]
odb::dbInst_destroy $cell
[$replacement findITerm A] connect $nA
[$replacement findITerm B] connect $nB
[$replacement findITerm Y] connect $nY
set f [open /work/core_busy_seats.tsv];set prev $raw;set chain {}
while {[gets $f row]>=0} {
 lassign [split $row "\t"] idx sx sy
 set kind [expr {$idx==1 ? "BUFx4f_ASAP7_75t_SL" : "BUFx12f_ASAP7_75t_SL"}]
 set g [odb::dbInst_create $b [$db findMaster $kind] cl19_core_busy_$idx]
 $g setOrient R0;$g setLocation [expr {round($sx*$u)}] [expr {round($sy*$u)}];$g setPlacementStatus PLACED;add_pg $g
 set nn [odb::dbNet_create $b cl19_core_busy_net_$idx];$nn setSigType SIGNAL
 [$g findITerm A] connect $prev;[$g findITerm Y] connect $nn
 lappend chain $g;set prev $nn
}
close $f
[$replacement findITerm C] connect $prev
if {[signature $prev] ne [list [$core getName] busy 0]} {error "new macro busy branch differs"}
# Remove only the old loadless resizer buffer tail with its driven net.
set pruned 0
while {$cnet ne $raw && [llength [$cnet getITerms]]==1 && ![llength [$cnet getBTerms]]} {
 set t [lindex [$cnet getITerms] 0];set i [$t getInst]
 if {![$t isOutputSignal] || ![regexp {^(BUF|INV)x} [[$i getMaster] getName]] || [$i isDoNotTouch] || [$cnet isDoNotTouch] || [$i getPlacementStatus] ne "PLACED"} break
 set next [[$i findITerm A] getNet];odb::dbInst_destroy $i;odb::dbNet_destroy $cnet;set cnet $next;incr pruned
}
puts "CL19_OR3 core branch [llength $chain] buffers pruned $pruned boolean identity C=core_busy B=rd_v A=other_state"
