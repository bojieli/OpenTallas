# bridge_cts_rrl_pad.tcl (SVC-LO-C 12-25; bridge_cts.py, OT_GEN_BRIDGE_CTS=1): two HB4xp67 delay cells in front of D of every reset relay fed by another reset relay (no register, no cycle)
proc rp_run {} {
  set blk [ord::get_db_block]; set ms [[ord::get_db] findMaster HB4xp67_ASAP7_75t_R]; if {$ms eq "NULL"} {error "OT_RP no HB4"}
  set c 0; set r 0; set skip 0
  foreach i [$blk getInsts] {
    set n [string map {\\ {}} [$i getName]]; if {![regexp {u_rrl_[0-9]+(_t)?[/.]q} $n] || ![string match DFF* [[$i getMaster] getName]]} continue
    set d [$i findITerm D]; if {$d eq "NULL" || [$d getNet] eq "NULL"} {incr skip; continue}
    # driver register through buffers / inverters
    set net [$d getNet]; set src ""; for {set k 0} {$k<12} {incr k} { set o [$net getFirstOutput]; if {$o eq "NULL" || $o eq ""} break; set di [$o getInst]
      if {[string match DFF* [[$di getMaster] getName]]} {set src [string map {\\ {}} [$di getName]]; break}
      set nx ""; foreach t [$di getITerms] { if {[$t isInputSignal] && [$t getNet] ne "NULL"} {set nx [$t getNet]} }; if {$nx eq ""} break; set net $nx }
    if {![string match "*u_rrl_*" $src]} {incr skip; continue}
    incr r; lassign [$i getLocation] x y
    for {set k 0} {$k<2} {incr k} { set old [$d getNet]; set b [odb::dbInst_create $blk $ms "ot_rrlpad_$c"]; set nn [odb::dbNet_create $blk "ot_rrlpad_n_$c"]; $nn setSigType SIGNAL
      $d disconnect; $d connect $nn; [$b findITerm Y] connect $nn; [$b findITerm A] connect $old; $b setLocation $x $y; $b setPlacementStatus PLACED; incr c } }
  puts "OT_RP relays padded $r cells $c relays without relay driver $skip"
}
rp_run
