read_db /in/final.odb
puts "OT_OBSTRUCTIONS [llength [[ord::get_db_block] getObstructions]]"
foreach o [[ord::get_db_block] getObstructions] {
 set b [$o getBBox]; set l [$b getTechLayer]; set i [$o getInstance]
 puts "OT_OBS [expr {$l eq {NULL} ? {-} : [$l getName]}] [$b xMin] [$b yMin] [$b xMax] [$b yMax] [expr {$i eq {NULL} ? {-} : [$i getName]}] [$o isSlotObstruction] [$o isFillObstruction]"
}
set f [open /w/ndr.txt w]
foreach n [[ord::get_db_block] getNets] {
  set r [$n getNonDefaultRule]
  if {[$n getSigType] eq "CLOCK" || ($r ne "NULL" && $r ne "")} { puts $f [$n getName] }
}
close $f
set top auto
if {$top eq "auto"} {
  write_def /w/top.def
  set top M[exec awk {/^NETS /{f=1} /^END NETS/{f=0} f{for(i=1;i<NF;i++)if(($i=="ROUTED"||$i=="NEW")&&$(i+1)~/^M[0-9]+$/){n=substr($(i+1),2)+0;if(n>m)m=n}} END{if(m<3)m=3;print m}} /w/top.def]
  file delete /w/top.def
}
puts "OT_TOP_LAYER $top"
set_routing_layers -signal M2-$top -clock M2-$top
detailed_route -droute_end_iter 0 -output_drc /w/check.drc.rpt -verbose 1
if {[catch {check_antennas} n]} { puts "OT_ANT_ERROR $n" } else { puts "OT_ANT_NETS $n" }
write_db /w/after.odb
puts OT_CHECK_DONE
