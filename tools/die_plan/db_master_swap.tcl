# db_master_swap.tcl : exchange macro masters inside a database (S81-LEAF viewswap.tcl, unchanged below).  /o/list.txt = "master lefname"; env IN, OUT.
set VT [clock seconds]
read_db $::env(IN)
set tech [ord::get_db_tech]; set block [ord::get_db_block]
proc key {b u} { set l [[$b getTechLayer] getName]; return "$l [$b xMin] [$b yMin] [$b xMax] [$b yMax]" }
proc load_f {f u av} { upvar $av a; array unset a; set h [open $f]; while {[gets $h l]>=0} { set c [lindex $l 0]
  if {$c eq "M"} {set a(M) [lindex $l 1]} elseif {$c eq "S"} {set a(S) "[expr round([lindex $l 1]*$u)] [expr round([lindex $l 2]*$u)]"} else {
   lassign $l c p y x1 y1 x2 y2; dict set ::D $c,$p "$y [expr round($x1*$u)] [expr round($y1*$u)] [expr round($x2*$u)] [expr round($y2*$u)]" 1 } }; close $h }
proc dbset {m} { set r [dict create]; foreach b [$m getObstructions] {dict set r O,- [key $b 0] 1}
  foreach t [$m getMTerms] { foreach p [$t getMPins] { foreach b [$p getGeometry] { dict set r P,[$t getName] [key $b 0] 1 } } }; return $r }
proc same {a b} { set n 0; foreach k [lsort -unique [concat [dict keys $a] [dict keys $b]]] { set x [expr {[dict exists $a $k]?[dict get $a $k]:{}}]; set y [expr {[dict exists $b $k]?[dict get $b $k]:{}}]
  set d 0; dict for {q _} $x { if {![dict exists $y $q]} {incr d} }; dict for {q _} $y { if {![dict exists $x $q]} {incr d} }; if {$d} { incr n $d; if {$n<200} {puts "  DIFF $k $d"} } }; return $n }
proc state {names} { set r [dict create]; foreach i [$::block getInsts] { set m [[$i getMaster] getName]; if {[lsearch -exact $names $m]<0} continue
  set c {}; foreach t [$i getITerms] { set n [$t getNet]; lappend c "[[$t getMTerm] getName]=[expr {$n eq {NULL}?{-}:[$n getName]}]" }
  dict set r [$i getName] [list $m [$i getOrigin] [$i getOrient] [$i getPlacementStatus] [$i isDoNotTouch] [$i getSourceType] [lsort $c]] }; return $r }
set bad 0; set ni [llength [$block getInsts]]; set nn [llength [$block getNets]]
set h [open /o/list.txt]; set L [split [string trim [read $h]] "\n"]; close $h
set names {}; foreach e $L {lappend names [lindex $e 0]}
foreach e $L { lassign $e mn f; set m [[ord::get_db] findMaster $mn]; if {$m eq "NULL"} {puts "VSW $mn NO MASTER"; set bad 1; continue}
  set u [[$m getLib] getDbUnitsPerMicron]; set ::D [dict create]; load_f /o/$f.old $u A; set c [same [dbset $m] $::D]
  if {$c || "[$m getWidth] [$m getHeight]" ne $A(S)} {puts "VSW $mn CONTROL FAIL $c"; set bad 1} }
if {$bad} {puts "VSW RESULT FAIL"; exit 3}
set S0 [state $names]; puts "VSW control: database equals the old kit views, [dict size $S0] core instances"
foreach i [$block getInsts] { if {[lsearch -exact $names [[$i getMaster] getName]]>=0 && [$i isDoNotTouch]} {$i setDoNotTouch 0; lappend dnt $i} }
proc swapto {from to} { set n 0; foreach i [$::block getInsts] { if {[[$i getMaster] getName] eq $from} { if {![$i swapMaster $to]} {puts "VSW swap refused [$i getName]"; set ::bad 1}; incr n } }; return $n }
foreach e $L { lassign $e mn f; set m [[ord::get_db] findMaster $mn]
  file copy -force /o/$f.tmp.lef /o/$f.v$VT.tmp.lef; read_lef -library /o/$f.v$VT.tmp.lef; file delete /o/$f.v$VT.tmp.lef; set t [[ord::get_db] findMaster ${mn}__vswtmp]; if {$t eq "NULL"} {puts "VSW $mn no temp"; exit 3}
  set a [swapto $mn $t]; odb::dbMaster_destroy $m; if {[[ord::get_db] findMaster $mn] ne "NULL"} {puts "VSW $mn old master still there"; exit 3}
  file copy -force /o/$f.fin.lef /o/$f.v$VT.fin.lef; read_lef -library /o/$f.v$VT.fin.lef; file delete /o/$f.v$VT.fin.lef; set k [[ord::get_db] findMaster $mn]; if {$k eq "NULL"} {puts "VSW $mn no new"; exit 3}
  set b [swapto ${mn}__vswtmp $k]; odb::dbMaster_destroy $t
  set u [[$k getLib] getDbUnitsPerMicron]; set ::D [dict create]; load_f /o/$f.old $u A; set old $::D; set ::D [dict create]; load_f /o/$f.new $u B
  set c2 [same [dbset $k] $::D]; puts "VSW $mn instances $a $b differing_from_corrected $c2 obs [llength [$k getObstructions]]"; if {$c2 || $a!=$b || !$a} {set bad 1} }
if {[info exists dnt]} {foreach i $dnt {$i setDoNotTouch 1}}
set S1 [state $names]; set d 0; dict for {k v} $S0 { if {![dict exists $S1 $k] || [dict get $S1 $k] ne $v} {incr d; if {$d<4} {puts "  STATE $k [lrange $v 0 5] -> [lrange [dict get $S1 $k] 0 5]"}} }
puts "VSW core instances with changed place/orientation/connections: $d"; if {$d || [dict size $S0]!=[dict size $S1]} {set bad 1}
if {$bad || $ni != [llength [$block getInsts]] || $nn != [llength [$block getNets]]} { puts "VSW RESULT FAIL"; exit 3 }
write_db $::env(OUT); puts "VSW RESULT OK insts $ni nets $nn"
