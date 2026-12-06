set source_i [$b findInst [lindex $srd 0]]
set qn [$source_i findITerm QN]
if {[lindex $srd 1] ne "QN" || [lindex $srd 2]!=1 || $qn eq "NULL"} {error "local rd_v inverter required"}
set prev [$qn getNet]
set builder {}
foreach {idx kind x y} {
 1 INVx6_ASAP7_75t_SL 536 706
 2 BUFx12f_ASAP7_75t_SL 443 685
 3 BUFx12f_ASAP7_75t_SL 332 670
 4 BUFx6f_ASAP7_75t_SL 332 610
} {
 set mg [$db findMaster $kind];if {$mg eq "NULL"} {error "missing $kind"}
 set g [odb::dbInst_create $b $mg cl19_rdv_west_$idx]
 $g setOrient R0; $g setLocation [expr {round($x*$u)}] [expr {round($y*$u)}];$g setPlacementStatus PLACED
 set n [odb::dbNet_create $b cl19_rdv_west_net_$idx];$n setSigType SIGNAL
 foreach t [$g getITerms] {
  set mt [$t getMTerm];if {[$mt getSigType] in {POWER GROUND}} {
   set pg [dict get $snapshot [$mt getName]];$t connect $pg
  }
 }
 [$g findITerm A] connect $prev; [$g findITerm Y] connect $n
 set prev $n;lappend builder $g
}
foreach p [list [$su8 findITerm rd_v] [$cell findITerm B]] {
 if {[$p getNet] ne $rd} {error "rd_v branch split identity"}
 $p disconnect;$p connect $prev
}
if {[signature $prev] ne $srd} {error "buffer branch polarity"}
puts "CL19_RDV_BRANCH [llength $builder] cells from [$source_i getName]/QN to rd_v and local busy gate"
