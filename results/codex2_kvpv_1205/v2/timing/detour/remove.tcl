set corner tt
set odb_file /eco/winning.odb
source /eco/common.tcl
set b [ord::get_db_block]
source /eco/clock_proc.tcl
clock_signature $b /eco/clock_before.tsv
set ::env(MIN_ROUTING_LAYER) M2
set ::env(MAX_ROUTING_LAYER) M8
source /work/grt_layers.tcl
source /work/grt_pg_replay.tcl
ot_grt_pg_replay_begin /work
global_route -start_incremental -allow_congestion
set f [open /eco/candidates.tsv]
set out [open /eco/actual.tsv w]
set nt 0; set ct 0; set hpwl 0; set nets {}
while {[gets $f line]>=0} {
 incr nt
 lassign [split $line \t] delta wt name master nin nout driver sink expect
 set i [$b findInst $name]
 if {$i eq "NULL" || [$i isDoNotTouch] || [$i getPlacementStatus] ne "PLACED" || [[$i getMaster] getName] ne $master || ![string match "BUFx*" $master]} continue
 set a [$i findITerm A]; set z [$i findITerm Y]
 if {$a eq "NULL" || $z eq "NULL"} continue
 set in [$a getNet]; set outnet [$z getNet]
 if {$in eq "NULL" || $outnet eq "NULL" || [$in getName] ne $nin || [$outnet getName] ne $nout} continue
 if {[$in isDoNotTouch] || [$outnet isDoNotTouch] || [$in getNonDefaultRule] ne "NULL" || [$outnet getNonDefaultRule] ne "NULL" || [$in getSigType] ne "SIGNAL" || [$outnet getSigType] ne "SIGNAL" || [$outnet getITermCount]!=2 || [$in getITermCount]!=$expect || [llength [$in getBTerms]] || [llength [$outnet getBTerms]]} continue
 set d [$in getFirstOutput]; set s {}
 foreach p [$outnet getITerms] {if {[$p getIoType] eq "INPUT"} {set s $p}}
 if {$d eq "NULL" || ![llength $s] || [[$d getInst] getName] ne $driver || [[$s getInst] getName] ne $sink} continue
 set old {}
 foreach p [$in getITerms] {if {$p ne $a} {lappend old $p}}
 lappend old $s
 $s disconnect; $s connect $in
 odb::dbInst_destroy $i
 if {[$outnet getITermCount] || [lsort $old] ne [lsort [$in getITerms]] || [$in getFirstOutput] ne $d} {error "changed terminals $name"}
 odb::dbNet_destroy $outnet
 lappend nets $nin; incr ct; set hpwl [expr {$hpwl+$delta}]
 puts $out $line
}
close $f; close $out
if {$ct<20} {error "insufficient verified candidate count $ct"}
puts "DETOUR_REAL $ct / $nt nonoverlapping BUFs estimated HPWL reduction $hpwl um"
check_placement -verbose
global_route -end_incremental -allow_congestion -verbose
ot_grt_pg_replay_end
set missing 0
foreach n $nets {if {![llength [[$b findNet $n] getGuides]]} {incr missing}}
if {$missing} {error "missing routes on $missing edited nets"}
clock_signature $b /eco/clock_after.tsv
exec cmp /eco/clock_before.tsv /eco/clock_after.tsv
foreach nn {net255867 net255888 net255849 net458863 net458859 net458866} {
 set n [$b findNet $nn]
 if {$n eq "NULL"} {error "missing setup-critical data net $nn"}
 foreach {k v} {ot_grt_min_layer 6 ot_grt_max_layer 8} {
  set p [odb::dbIntProperty_find $n $k]
  if {$p eq "NULL" || [$p getValue]!=$v} {error "range loss $nn $k"}
 }
}
write_db /eco/5_1_grt.odb
