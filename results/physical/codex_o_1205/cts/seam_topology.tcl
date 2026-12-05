set tblock [ord::get_db_block]
set tf [open /out/seam_topology.tsv w]
puts $tf "side\tpin\tsource\tthrough"
foreach side {e w} {
 set ei [$tblock findInst [format {u_bound.u_u_e13%s.u_view} $side]]
 if {$ei eq "NULL"} continue
 set direct 0
 set total 0
 foreach inp [$ei getITerms] {
  set pn [[$inp getMTerm] getName]
  if {![regexp {^(ze_d|issue|a_ctr|i1_v|i1_b[kf]|i1_t|i2x_[qe][01]|so_row|so_idx|so_n)(\[|$)} $pn]} continue
  incr total
  set tail {}
  set seen {}
  set net [$inp getNet]
  set source {}
  while {$net ne "NULL"} {
   if {[$net getName] in $seen} {error "cycle at [$net getName]"}
   lappend seen [$net getName]
   set drivers {}
   foreach it [$net getITerms] {
    if {[[$it getMTerm] getIoType] eq "OUTPUT"} {lappend drivers $it}
   }
   if {[llength $drivers] != 1} {set source "drivers_[llength $drivers]"; break}
   set driver [lindex $drivers 0]
   set inst [$driver getInst]
   set source "[$inst getName]/[[$driver getMTerm] getName]"
   if {[$inst getName] eq "u_bound.u_u_e13"} {
    if {![llength $tail]} {incr direct}
    break
   }
   set master [[$inst getMaster] getName]
   if {![regexp {^(HB|BUF|INV|CKINV)} $master]} break
   lappend tail "[$inst getName]/$master"
   set sig {}
   foreach it [$inst getITerms] {if {[[$it getMTerm] getIoType] eq "INPUT" && [[$it getMTerm] getSigType] eq "SIGNAL"} {lappend sig $it}}
   if {[llength $sig]!=1} break
   set net [[lindex $sig 0] getNet]
  }
  puts $tf [join [list $side $pn $source $tail] "\t"]
 }
 puts "CODEX_TOPOLOGY side=$side direct_front=$direct total=$total"
 if {$total!=776} {error "$side incomplete wing data pin census $total"}
}
close $tf
