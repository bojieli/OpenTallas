# COUNT: registers without a synthesis name ($_): OBS = output drives nothing; CONST = D comes from a tie cell; DUP = another synthesized register has the same D source and polarity, same clock-independent resets; ODD = none of these
read_db $::env(DBQ); set b [ord::get_db_block]
proc src {net} { set inv 0; for {set h 0} {$h<200} {incr h} { set d ""; foreach t [$net getITerms] { if {[$t getIoType] in {OUTPUT INOUT}} { set d $t; break } }
  if {$d eq ""} { foreach t [$net getBTerms] { return [list P[$t getName] $inv] }; return [list N[$net getName] $inv] }
  set i [$d getInst]; set m [[$i getMaster] getName]
  if {[string match TIE* $m]} { return [list TIE $inv] }
  if {![regexp {^(BUF|HB|INV|CKINV)} $m]} { return [list "[$i getName]/[[$d getMTerm] getName]" $inv] }
  if {[regexp {^(INV|CKINV)} $m]} { set inv [expr {1-$inv}] }
  set net [[$i findITerm A] getNet]; if {$net eq "NULL"} { return [list OPEN $inv] } }
 return [list LOOP 0] }
set X {}
foreach i [$b getInsts] { set m [[$i getMaster] getName]; if {![string match *DFF* $m] && ![regexp {^(DLL|DHL)} $m]} continue
 set n [[$i findITerm D] getNet]; if {$n eq "NULL"} { puts "NOD [$i getName]"; continue }
 set rs {}; foreach p {RESETN SETN} { set t [$i findITerm $p]; if {$t ne "NULL" && [$t getNet] ne "NULL"} { lappend rs [src [$t getNet]] } }
 set k [list [src $n] $rs]
 if {[string match {*$_*} [$i getName]]} { set S($k) [$i getName] } else { lappend X [list $i $k] } }
foreach e $X { lassign $e i k; set o 0; foreach t [$i getITerms] { if {[$t getIoType] eq "OUTPUT" && [$t getNet] ne "NULL"} { set n [$t getNet]; incr o [expr {[llength [$n getITerms]]-1+[llength [$n getBTerms]]}] } }
 set fam [regsub -all {[0-9]+} [$i getName] {#}]
 if {$o==0} { set c OBS } elseif {[lindex $k 0 0] eq "TIE"} { set c CONST } elseif {[info exists S($k)]} { set c DUP } else { set c ODD; if {[incr od]<=12} { puts "ODDREG [$i getName] D from [lindex $k 0]" } }
 incr C([list $fam $c]) }
foreach k [lsort [array names C]] { puts "DUPCHK $C($k) $k" }
puts CC_DONE; exit
