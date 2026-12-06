source /work/reset_reconcile.tcl
proc cl19_r4_resets {} {
 set b [ord::get_db_block];set edits {};set nmatch 0
 # Golden R4 contacts are the D connections in its synthesized netlist. The pre-ECO
 # physical origins were traced independently, including their inverter parity.
 foreach {tag tap desired prior} {rsa 16 118 136 rsb 11 136 136 rsbt 57 272 272 rsc 4 114 108 rsh1 58 151 151 rsl1 12 85 85} {
  set name [format {u_bound.u_u_suvm_u_vm8q_u_%s.q$_DFF_P_} $tag]
  set i [$b findInst $name];set dest [$b findNet u_bound.rst_n_t$tap]
  if {$i eq "NULL" || $dest eq "NULL" || ![[$i getMaster] isSequential]} {error "missing $tag/$tap"}
  set d [$i findITerm D];set old [$d getNet]
  set want [list [format {u_bound.u_rrl_%d/q$_DFF_P_} $desired] QN 1]
  set was [list [format {u_bound.u_rrl_%d/q$_DFF_P_} $prior] QN 1]
  if {[src_signature $dest] ne $want || [src_signature $old] ne $was} {error "source mismatch $name: [src_signature $old] -> [src_signature $dest]"}
  if {$want ne $was} {lappend edits [list $d $dest $want $name]} else {incr nmatch}
 }
 foreach row $edits {
  lassign $row d net expected name
  set old [[$d getNet] getName]
  $d disconnect;$d connect $net
  if {[src_signature [$d getNet]] ne $expected} {error "incomplete reset ECO"}
  puts "CL19_R4_RESET $name/D $old -> [$net getName] $expected"
 }
 puts "CL19_R4_RESET all 6 synthesized paths matched: [llength $edits] reconnected, $nmatch already matched"
}
