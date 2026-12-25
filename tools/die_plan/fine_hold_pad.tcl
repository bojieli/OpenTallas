# fine_hold_pad.tcl: insert the PLAN rows of fine_hold_pad.py (verdict PAD) as chains of n cells of the named HBnxp67 in front of the capture D pin.
# env OT_FHP_PLAN = plan tsv (end cell n est_ff_ps est_tt_ps verdict), run on a placed DB (in-place; DPL legalises later; re-time TT setup + FF hold after).
# Fail closed: an end not in the DB, or a master that is missing, stops the run (OT_FHP_ALLOW_MISSING=1 lists and continues).
proc ::ot_fhp_master {nm} { foreach l [[ord::get_db] getLibs] { set m [$l findMaster $nm]; if {$m ne "NULL"} { return $m } }; return "NULL" }
proc ::ot_fhp_io {m} {
  set i ""; set o ""
  foreach t [$m getMTerms] {
    if {[$t getSigType] ne "SIGNAL"} continue
    if {[$t getIoType] eq "INPUT"} {set i [$t getName]} elseif {[$t getIoType] eq "OUTPUT"} {set o [$t getName]}
  }
  return [list $i $o]
}
set ot_fhp_blk [ord::get_db_block]
set ot_fhp_f [open $::env(OT_FHP_PLAN) r]
gets $ot_fhp_f ot_fhp_hdr
set ot_fhp_seq 0; set ot_fhp_done 0; set ot_fhp_miss {}
while {[gets $ot_fhp_f ot_fhp_l] >= 0} {
  lassign [split $ot_fhp_l "\t"] ot_fhp_end ot_fhp_cell ot_fhp_n ot_fhp_ff ot_fhp_tt ot_fhp_v
  if {$ot_fhp_v ne "PAD" || $ot_fhp_n <= 0} continue
  set ot_fhp_inst [$ot_fhp_blk findInst $ot_fhp_end]
  set ot_fhp_m [::ot_fhp_master $ot_fhp_cell]
  if {$ot_fhp_m eq "NULL"} { puts "OT_FHP ERROR master $ot_fhp_cell missing"; error "OT_FHP master" }
  if {$ot_fhp_inst eq "NULL"} { lappend ot_fhp_miss $ot_fhp_end; continue }
  set ot_fhp_dt [$ot_fhp_inst findITerm D]
  set ot_fhp_net [$ot_fhp_dt getNet]
  if {$ot_fhp_net eq "NULL"} { lappend ot_fhp_miss $ot_fhp_end; continue }
  lassign [::ot_fhp_io $ot_fhp_m] ot_fhp_in ot_fhp_out
  set ot_fhp_bb [$ot_fhp_inst getBBox]
  $ot_fhp_dt disconnect
  set ot_fhp_prev $ot_fhp_net
  for {set k 0} {$k < $ot_fhp_n} {incr k} {
    incr ot_fhp_seq
    set b [odb::dbInst_create $ot_fhp_blk $ot_fhp_m "ot_fhp_$ot_fhp_seq"]
    $b setOrigin [$ot_fhp_bb xMin] [$ot_fhp_bb yMin]
    $b setPlacementStatus PLACED
    set nn [odb::dbNet_create $ot_fhp_blk "ot_fhp_n$ot_fhp_seq"]
    [$b findITerm $ot_fhp_in] connect $ot_fhp_prev
    [$b findITerm $ot_fhp_out] connect $nn
    set ot_fhp_prev $nn
  }
  $ot_fhp_dt connect $ot_fhp_prev
  incr ot_fhp_done
}
close $ot_fhp_f
puts "OT_FHP ends padded $ot_fhp_done cells $ot_fhp_seq missing [llength $ot_fhp_miss]"
if {[llength $ot_fhp_miss] && !([info exists ::env(OT_FHP_ALLOW_MISSING)] && $::env(OT_FHP_ALLOW_MISSING) eq "1")} {
  error "OT_FHP: ends not in the DB: [lrange $ot_fhp_miss 0 5]"
}
