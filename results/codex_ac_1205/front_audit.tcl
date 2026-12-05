read_db /work/$::env(DB).odb
set b [ord::get_db_block]
set db [ord::get_db]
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
proc pincell {name} {
 global b
 set j [string last / $name]
 set i [$b findInst [string range $name 0 [expr {$j-1}]]]
 if {$i eq "NULL"} {error "no cell for $name"}
 return [$i findITerm [string range $name [expr {$j+1}] end]]
}
set f [open /work/front_cut.tsv]
set expected {}
while {[gets $f line] >= 0} {
 lassign [split $line "\t"] cut net x y ep fan
 dict set expected $cut [list $net $ep]
}
close $f
set fout [open /work/front-audit-$::env(DB).tsv w]
set checked 0
foreach i [$b getInsts] {
 if {[string match ac_frontstage_* [$i getName]]} continue
 foreach t [$i getITerms] {
  if {[$t getSigType] in {POWER GROUND}} continue
  set name "[$i getName]/[[$t getMTerm] getName]"
  set net [$t getNet]
  if {$net eq "NULL"} {puts $fout "$name\t-"; continue}
  if {[dict exists $expected $name]} {
   lassign [dict get $expected $name] raw ep
   if {$::env(DB) eq "frontstage"} {
    set inv [[driver $net] getInst]
    if {![string match ac_frontstage_i* [$inv getName]] || [[$inv getMaster] getName] ne "INVx5_ASAP7_75t_R"} {error "$name missing polarity restore"}
    set qn [driver [[$inv findITerm A] getNet]]
    set ff [$qn getInst]
    if {![string match ac_frontstage_f* [$ff getName]] || [[$qn getMTerm] getName] ne "QN" || [[$ff getMaster] getName] ne "DFFHQNx1_ASAP7_75t_R"} {error "$name positive-edge stage"}
    set ck [clock_root [[$ff findITerm CLK] getNet]]
    set target [[pincell $ep] getInst]
    if {$ck ne [clock_root [[$target findITerm CLK] getNet]]} {error "$name clock"}
    set net [[$ff findITerm D] getNet]
   }
   if {[$net getName] ne $raw} {error "$name data mismatch"}
   incr checked
  }
  puts $fout "$name\t[$net getName]"
 }
}
foreach t [$b getBTerms] {puts $fout "PORT/[$t getName]\t[[$t getNet] getName]"}
close $fout
if {$checked!=[dict size $expected]} {error "missing cutoff endpoints"}
puts "AC_VERIFIED $checked physical cuts"
