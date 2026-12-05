source /out/load.tcl
set b [ord::get_db_block]
set f [open /out/sinks.tsv w]
for {set i 0} {$i<8} {incr i} {
 set instname "u_bound.u_kvpc[expr {$i%4}]"
 if {$i>=4} {append instname _f}
 set inst [$b findInst $instname]
 foreach pin [$inst getITerms] {
  set n [[$pin getMTerm] getName]
  if {![string match {ck*} $n]} continue
  set net [$pin getNet]
  set hops {}
  for {set j 0} {$j<64 && $net ne "NULL"} {incr j} {
   lappend hops [$net getName]
   set ports {}
   foreach bt [$net getBTerms] {lappend ports [$bt getName]}
   if {[llength $ports]} {lappend hops "ports=$ports"; break}
   set dn NULL; set ty ""
   foreach it [$net getITerms] {if {[[$it getMTerm] getIoType] eq "OUTPUT"} {set dn [$it getInst]; set ty [[$dn getMaster] getName]; break}}
   if {$dn eq "NULL"} {lappend hops NO_DRIVER; break}
   lappend hops $ty
   if {![regexp {^(BUF|INV|CLKBUF|CLKINV)} $ty]} break
   set in [$dn findITerm A]; if {$in eq "NULL"} break
   set net [$in getNet]
  }
  set names {}
  set pp [get_pins -quiet [list "$instname/$n"]]
  if {[llength $pp]} {catch {foreach c [get_property $pp clocks] {lappend names [get_full_name $c]}}}
  puts $f "$instname/$n\t$names\t$hops"
 }
}
close $f
