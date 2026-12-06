proc src_signature {net} {
 set reverse 0; set seen {}
 for {set i 0} {$i<100} {incr i} {
  if {$net eq "NULL" || [dict exists $seen $net]} { error "missing/cyclic reset source" }
  dict set seen $net 1
  set outs {}
  foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend outs $t}}
  if {![llength $outs] && [llength [$net getBTerms]]==1} {return [list port [[lindex [$net getBTerms] 0] getName] $reverse]}
  if {[llength $outs]!=1} {error "ambiguous reset net [$net getName]"}
  set pin [lindex $outs 0]; set inst [$pin getInst];set master [[$inst getMaster] getName]
  if {![regexp {^(INV|BUF|HB)[0-9x]} $master]} {return [list [$inst getName] [[$pin getMTerm] getName] $reverse]}
  if {[string match "INV*" $master]} {set reverse [expr {!$reverse}]}
  set in {}
  foreach t [$inst getITerms] {if {[$t isInputSignal]} {lappend in $t}}
  if {[llength $in]!=1} {error "nonunary reset buffer [$inst getName]"}
  set net [[lindex $in 0] getNet]
 }
 error "reset chain length exceeded"
}
proc exact_reset_bind {} {
 set b [ord::get_db_block]; set original [$b findNet u_bound.rst_n]
 if {$original eq "NULL"} {error "original rst_n identity unavailable"}
 set raw [src_signature $original]
 set edits {}
 foreach {tag tap rr} {rsa 16 118 rsb 11 136 rsbt 57 272 rsc 4 114 rsh1 58 151 rsl1 12 85} {
  set n [format {u_bound.u_u_suvm_u_vm8q_u_%s.q$_DFF_P_} $tag]
  set i [$b findInst $n];set target [$b findNet u_bound.rst_n_t$tap]
  if {$i eq "NULL" || $target eq "NULL" || ![[$i getMaster] isSequential]} {error "missing capture or tap $tag/$tap"}
  set d [$i findITerm D]
  if {$d eq "NULL" || [src_signature [$d getNet]] ne $raw} {error "unexpected prior reset capture $n"}
  set expected [format {u_bound.u_rrl_%d/q$_DFF_P_} $rr]
  if {[src_signature $target] ne [list $expected QN 1]} {error "unexpected target reset polarity $n: [src_signature $target]"}
  lappend edits [list $d $target $n]
 }
 foreach row $edits {
  lassign $row pin target name
  set old [[$pin getNet] getName]
  $pin disconnect; $pin connect $target
  if {[$pin getNet] ne $target} {error "failed to bind $name"}
  puts "CL19_RESET $name/D $old -> [$target getName]"
 }
}
