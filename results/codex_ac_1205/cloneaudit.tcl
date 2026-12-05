read_db /work/$::env(DB).odb
set b [ord::get_db_block]
set regs {}
foreach i [$b getInsts] {dict set regs [string map {\\ {}} [$i getName]] $i}
proc term {name} {
 global regs
 set ix [string last / $name]
 if {![dict exists $regs [string range $name 0 [expr {$ix-1}]]]} {return NULL}
 return [[dict get $regs [string range $name 0 [expr {$ix-1}]]] findITerm [string range $name [expr {$ix+1}] end]]
}
proc driver {net} {
 set out {}
 foreach t [$net getITerms] {if {[$t isOutputSignal]} {lappend out $t}}
 if {[llength $out]!=1} {error "expected single driver [$net getName]"}
 return [lindex $out 0]
}
proc clock_root {net} {
 set visited {}
 set polarity 0
 while {1} {
  if {[dict exists $visited $net]} {error "cyclic clock net"}
  dict set visited $net 1
  set ports [$net getBTerms]
  if {[llength $ports]} {return [list [[lindex $ports 0] getName] $polarity]}
  set buf [[driver $net] getInst]
  set typ [[$buf getMaster] getName]
  if {![regexp {^(BUF|INV|HB)} $typ]} {return [list [$net getName] $polarity]}
  if {[string match INV* $typ]} {set polarity [expr {!$polarity}]}
  set net [[$buf findITerm A] getNet]
 }
}

set f [open /work/cu-grt-tt.tsv]
set wanted {}
while {[gets $f line]>=0} {
 lassign [split $line "\t"] slack ep sp
 if {$slack < -25 && [string match *ti_b* $sp] && [string match lkf_* $ep]} {dict set wanted $ep $sp}
}
close $f
set out [open /work/clone-audit-$::env(DB).tsv w]
dict for {ep start} $wanted {
 set it [driver [[term $ep] getNet]]
 set inv 0
 while {1} {
  set i [$it getInst]
  set master [[$i getMaster] getName]
  if {![regexp {^(BUF|INV|HB)} $master]} break
  if {[string match INV* $master]} {set inv [expr {!$inv}]}
  set it [driver [[$i findITerm A] getNet]]
 }
 set ck [clock_root [[$i findITerm CLK] getNet]]
 set d [[$i findITerm D] getNet]
 while {[string match ac_clone_* [$d getName]]} {
  set dr [[driver $d] getInst]
  if {![string match BUFx* [[$dr getMaster] getName]]} {error "unexpected D predecessor"}
  set d [[$dr findITerm A] getNet]
 }
 puts $out [join [list $ep $master [[$it getMTerm] getName] $inv $ck [$d getName]] "\t"]
}
close $out
